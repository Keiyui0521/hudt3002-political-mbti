"""Merge multiple compatible study runs into a single combined run directory.

Validates bank_sha256 consistency, checks/deduplicates trial_key records, and writes
manifest.json, quick_summary.json, and responses.jsonl atomically without touching figures/.

Usage:
  python -m analysis.merge_runs --runs runs/live-full-20261205T104636Z-5dcf59 runs/live-full-v2-gemini4 runs/live-full-deepseek-v4.1-flash --out-dir runs/combined-v1-v2-deepseek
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
from study_eval.runner import atomic


def resolve_run_dir(run_ref: str | Path, base_dir: Path | None = None) -> Path:
    p = Path(run_ref)
    if p.exists():
        return p
    root = base_dir or STUDY_ROOT
    candidate = root / "runs" / str(run_ref)
    return candidate if candidate.exists() else p


def merge_runs(
    source_refs: Sequence[str | Path],
    out_dir: str | Path,
    run_id: str | None = None,
    dedup: bool = False,
    base_dir: Path | None = None,
) -> dict[str, Any]:
    """Merge source run directories into `out_dir` after validating bank_sha256 and trial_keys."""
    if not source_refs:
        raise ValueError("At least one source run directory is required.")

    src_dirs = [resolve_run_dir(ref, base_dir=base_dir) for ref in source_refs]
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    manifests: list[dict[str, Any]] = []
    for d in src_dirs:
        m_path = d / "manifest.json"
        r_path = d / "responses.jsonl"
        if not m_path.exists():
            raise FileNotFoundError(f"manifest.json not found at {m_path}")
        if not r_path.exists():
            raise FileNotFoundError(f"responses.jsonl not found at {r_path}")
        manifests.append(json.loads(m_path.read_text(encoding="utf-8")))

    # Validate bank_sha256 across all manifests
    shas = {m.get("bank_sha256") for m in manifests}
    if len(shas) != 1 or None in shas:
        raise ValueError(f"bank_sha256 mismatch across source manifests: {[m.get('bank_sha256') for m in manifests]}")
    bank_sha256 = next(iter(shas))

    # Merge profiles & items preserving order
    merged_profiles: list[dict[str, Any]] = []
    seen_profile_ids: set[str] = set()
    for m in manifests:
        for prof in m.get("profiles", []):
            pid = prof["profile_id"]
            if pid not in seen_profile_ids:
                seen_profile_ids.add(pid)
                merged_profiles.append(prof)

    merged_items: list[str] = []
    seen_items: set[str] = set()
    for m in manifests:
        for iid in m.get("items", []):
            if iid not in seen_items:
                seen_items.add(iid)
                merged_items.append(iid)

    # Merge records and check/dedup trial_key
    records_by_key: dict[str, dict[str, Any]] = {}
    ordered_keys: list[str] = []
    duplicates_resolved = 0

    for d in src_dirs:
        with (d / "responses.jsonl").open("r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                tk = rec["trial_key"]
                if tk in records_by_key:
                    if not dedup:
                        raise ValueError(f"Duplicate trial_key {tk!r} encountered when merging {d}")
                    duplicates_resolved += 1
                    prev = records_by_key[tk]
                    # Prefer non-error record over error record; otherwise keep newer
                    if prev.get("error") and not rec.get("error"):
                        records_by_key[tk] = rec
                    elif not prev.get("error") and rec.get("error"):
                        pass
                    else:
                        records_by_key[tk] = rec
                else:
                    records_by_key[tk] = rec
                    ordered_keys.append(tk)

    merged_rows = [records_by_key[k] for k in ordered_keys]

    first = manifests[0]
    merged_manifest = {
        "run_id": run_id or out_path.name,
        "protocol_version": first.get("protocol_version", "3.0"),
        "mode": first.get("mode", "full"),
        "mock": any(bool(m.get("mock")) for m in manifests),
        "bank_sha256": bank_sha256,
        "include_stress": all(bool(m.get("include_stress", True)) for m in manifests),
        "items": merged_items,
        "profiles": merged_profiles,
        "api_parity": first.get("api_parity", {}),
        "expected_records": sum(int(m.get("expected_records", 0)) for m in manifests),
    }

    summary = quick_summary(merged_rows, merged_manifest)
    atomic(out_path / "manifest.json", json.dumps(merged_manifest, ensure_ascii=False, indent=2))
    atomic(out_path / "responses.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in merged_rows))
    atomic(out_path / "quick_summary.json", json.dumps(summary, ensure_ascii=False, indent=2))

    return {
        "out_dir": str(out_path),
        "run_id": merged_manifest["run_id"],
        "bank_sha256": bank_sha256,
        "n_profiles": len(merged_profiles),
        "total_records": len(merged_rows),
        "expected_records": merged_manifest["expected_records"],
        "duplicates_resolved": duplicates_resolved,
        "errors": sum(bool(r.get("error")) for r in merged_rows),
    }


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Merge multiple study run directories into a combined run.")
    parser.add_argument("--runs", nargs="+", required=True, help="Source run directories or run IDs under runs/")
    parser.add_argument("--out-dir", type=Path, required=True, help="Destination run directory")
    parser.add_argument("--run-id", default=None, help="Override run_id in merged manifest.json")
    parser.add_argument("--dedup", action="store_true", help="Deduplicate overlapping trial_keys instead of failing")
    args = parser.parse_args(argv)

    res = merge_runs(args.runs, args.out_dir, run_id=args.run_id, dedup=args.dedup)
    print(
        f"Merged {res['n_profiles']} profiles -> {res['out_dir']} | "
        f"{res['total_records']}/{res['expected_records']} records | "
        f"errors={res['errors']} | dedup={res['duplicates_resolved']}"
    )


if __name__ == "__main__":
    main()
