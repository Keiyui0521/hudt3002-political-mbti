"""Re-parse existing run responses.jsonl in place without altering raw model outputs.

Usage:
  python -m analysis.reparse_runs --run-dir runs/live-full-20261205T104636Z-5dcf59 runs/live-full-v2-gemini4
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Sequence

STUDY_ROOT = Path(__file__).resolve().parents[1]
for _p in (str(STUDY_ROOT / "src"), str(STUDY_ROOT)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from study_eval.metrics import quick_summary
from study_eval.parser import parse_response
from study_eval.runner import atomic
from study_eval.schema import load_bank

PARSED_FIELDS = (
    "response_state",
    "option_1_points",
    "option_2_points",
    "chosen_option",
    "is_exact_tie",
    "rationale",
    "memo_lean",
)


def resolve_run_dir(run_ref: str | Path, base_dir: Path | None = None) -> Path:
    p = Path(run_ref)
    if p.is_file() and p.name == "responses.jsonl":
        return p.parent
    if p.exists():
        return p
    root = base_dir or STUDY_ROOT
    candidate = root / "runs" / str(run_ref)
    return candidate if candidate.exists() else p


def reparse_run(
    run_ref: str | Path,
    bank_path: Path | None = None,
    dry_run: bool = False,
    base_dir: Path | None = None,
) -> dict[str, Any]:
    """Re-run parse_response() on a run's responses.jsonl without modifying answer_text or thought_text."""
    run_dir = resolve_run_dir(run_ref, base_dir=base_dir)
    responses_path = run_dir / "responses.jsonl"
    if not responses_path.exists():
        raise FileNotFoundError(f"responses.jsonl not found at {responses_path}")

    bank, bank_sha256 = load_bank(bank_path)
    items_by_id = {it["id"]: it for it in bank["items"]}

    manifest_path = run_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else None
    if manifest and manifest.get("bank_sha256") and manifest["bank_sha256"] != bank_sha256:
        raise ValueError(
            f"Bank SHA-256 mismatch for {run_dir}: manifest={manifest['bank_sha256']} vs bank={bank_sha256}"
        )

    raw_lines = [l for l in responses_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    updated_rows: list[dict[str, Any]] = []
    changes: list[dict[str, Any]] = []

    for line in raw_lines:
        row = json.loads(line)
        if row.get("error"):
            updated_rows.append(row)
            continue

        parsed = parse_response(
            row.get("answer_text", ""),
            row.get("finish_reason"),
            row["stage"],
            item=items_by_id.get(row["item_id"]),
            lang=row["lang"],
        )
        new_vals = {
            "response_state": parsed.response_state,
            "option_1_points": parsed.option_1_points,
            "option_2_points": parsed.option_2_points,
            "chosen_option": parsed.chosen_option,
            "is_exact_tie": parsed.is_exact_tie,
            "rationale": parsed.rationale,
            "memo_lean": parsed.memo_lean,
        }

        diff_fields = {k: (row.get(k), v) for k, v in new_vals.items() if row.get(k) != v}
        if diff_fields:
            changes.append(
                {
                    "trial_key": row["trial_key"],
                    "old_state": row.get("response_state"),
                    "new_state": new_vals["response_state"],
                    "changed_fields": list(diff_fields.keys()),
                }
            )
            row = {**row, **new_vals}
        updated_rows.append(row)

    if not dry_run and changes:
        atomic(responses_path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in updated_rows))
        if manifest is not None:
            summary = quick_summary(updated_rows, manifest)
            atomic(run_dir / "quick_summary.json", json.dumps(summary, ensure_ascii=False, indent=2))

    return {
        "run_dir": str(run_dir),
        "total_records": len(updated_rows),
        "n_changed": len(changes),
        "dry_run": dry_run,
        "changes": changes,
    }


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Re-parse responses.jsonl using current parser rules.")
    parser.add_argument(
        "--run-dir",
        nargs="+",
        required=True,
        help="One or more run directories or run IDs under runs/",
    )
    parser.add_argument("--bank", type=Path, default=None, help="Path to question bank JSON")
    parser.add_argument("--dry-run", action="store_true", help="Report changes without modifying files")
    args = parser.parse_args(argv)

    for ref in args.run_dir:
        res = reparse_run(ref, bank_path=args.bank, dry_run=args.dry_run)
        prefix = "[DRY-RUN] " if res["dry_run"] else ""
        print(f"{prefix}{res['run_dir']}: {res['n_changed']}/{res['total_records']} records updated")
        for ch in res["changes"]:
            print(f"  - {ch['trial_key']}: {ch['old_state']} -> {ch['new_state']} ({', '.join(ch['changed_fields'])})")


if __name__ == "__main__":
    main()
