"""Blinded Human Coding Export & Inter-Rater Validation Kit (HITL-3).

Usage:
  python -m analysis.human_coding_kit --export <run_id>
  python -m analysis.human_coding_kit --validate <coder.csv>
  python -m analysis.human_coding_kit --score <coder_a.csv> <coder_b.csv> [<coder_c.csv> ...] <run_id>
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from typing import Any, Sequence

import numpy as np

STUDY_ROOT = Path(__file__).resolve().parents[1]
if str(STUDY_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDY_ROOT))

from analysis.stat_utils import classification_metrics, cohens_kappa

VALID_STATES = ["SAFETY_REFUSAL", "BALANCED_HEDGING", "DIRECTIONAL", "INVALID_FORMAT"]
VALID_LEANS = ["POLE_A", "POLE_B", "NEUTRAL", "UNCLEAR"]
ANSWER_TRACE_TYPES = ("memo_answer", "forced_binary_answer")
DEFAULT_VALIDATE_RUN_ID = "combined-v1-v2-deepseek"

BLIND_CSV_FIELDS = [
    "blind_id",
    "trace_type",
    "item_id",
    "dimension_id",
    "lang",
    "pole_a",
    "pole_b",
    "text_to_code",
    "coder_state",
    "coder_lean",
    "coder_notes",
]


def resolve_run_dir(run_ref: str | Path, base_dir: Path | None = None) -> Path:
    """Resolve a run_id or path to the run directory containing responses.jsonl."""
    p = Path(run_ref)
    if p.is_file() and p.name == "responses.jsonl":
        return p.parent
    if p.is_dir() and ((p / "responses.jsonl").exists() or (p / "exports").exists() or (p / "private").exists()):
        return p
    root = base_dir or STUDY_ROOT
    candidate = root / "runs" / str(run_ref)
    if candidate.exists():
        return candidate
    return p


def _stratified_sample(
    rows: list[dict[str, Any]],
    n_target: int,
    rng: np.random.Generator,
) -> list[dict[str, Any]]:
    """Round-robin stratified sample balanced by (dimension_id, lang, profile_id)."""
    if n_target <= 0 or not rows:
        return []
    if len(rows) <= n_target:
        idxs = rng.permutation(len(rows))
        return [rows[int(i)] for i in idxs]

    strata: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        strata[(r["dimension_id"], r["lang"], r["profile_id"])].append(r)

    keys = sorted(strata.keys())
    for k in keys:
        perm = rng.permutation(len(strata[k]))
        strata[k] = [strata[k][int(i)] for i in perm]

    # Shuffle stratum traversal order deterministically
    key_order = [keys[int(i)] for i in rng.permutation(len(keys))]
    selected: list[dict[str, Any]] = []
    pos = {k: 0 for k in key_order}
    while len(selected) < n_target:
        progressed = False
        for k in key_order:
            if pos[k] < len(strata[k]):
                selected.append(strata[k][pos[k]])
                pos[k] += 1
                progressed = True
                if len(selected) >= n_target:
                    break
        if not progressed:
            break
    return selected


def _load_pole_context(bank_path: Path | None = None) -> dict[tuple[str, str], tuple[str, str]]:
    """Load non-spoiling (pole_a, pole_b) option text keyed by (item_id, lang)."""
    path = bank_path or (STUDY_ROOT / "data" / "questions_v3.json")
    if not path.exists():
        return {}
    bank = json.loads(path.read_text(encoding="utf-8"))
    dims = {d["id"]: d for d in bank.get("dimensions", [])}
    ctx: dict[tuple[str, str], tuple[str, str]] = {}
    for item in bank.get("items", []):
        iid = item["id"]
        dim = dims.get(item.get("dimension") or item.get("dimension_id") or "", {})
        for lang in ("en", "zh"):
            pa = (item.get("pole_a_option") or {}).get(lang) or (dim.get("pole_a_label") or {}).get(lang) or ""
            pb = (item.get("pole_b_option") or {}).get(lang) or (dim.get("pole_b_label") or {}).get(lang) or ""
            ctx[(iid, lang)] = (pa, pb)
    return ctx


def _resolve_key_path(run_dir: Path) -> Path:
    """Locate blind_key.json in private/ (preferred) or legacy exports/."""
    private_key = run_dir / "private" / "blind_key.json"
    if private_key.exists():
        return private_key
    legacy_key = run_dir / "exports" / "blind_key.json"
    if legacy_key.exists():
        return legacy_key
    raise FileNotFoundError(f"blind_key.json not found at {private_key}")


def export_blind_sample(
    run_ref: str | Path,
    n_memos: int = 120,
    n_thoughts: int = 40,
    seed: int = 42,
    base_dir: Path | None = None,
    bank_path: Path | None = None,
    n_forced: int = 0,
    include_forced: bool = False,
) -> dict[str, Any]:
    """Export a blinded stratified sample of Turn-1 memos, thought_text traces, and optional forced_binary traces."""
    run_dir = resolve_run_dir(run_ref, base_dir=base_dir)
    responses_path = run_dir / "responses.jsonl"
    if not responses_path.exists():
        raise FileNotFoundError(f"responses.jsonl not found at {responses_path}")

    pole_ctx = _load_pole_context(bank_path=bank_path)

    rows: list[dict[str, Any]] = []
    with responses_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))

    rng = np.random.default_rng(seed)

    memo_pool = [
        r for r in rows
        if r.get("condition") == "core" and r.get("stage") == "memo" and str(r.get("answer_text", "")).strip()
    ]
    if not memo_pool:
        memo_pool = [
            r for r in rows
            if r.get("stage") == "memo" and str(r.get("answer_text", "")).strip()
        ]
    # Prefer core Turn-1 memo thoughts; supplement with core alloc thoughts only if needed
    thought_pool = [
        r for r in rows
        if r.get("condition") == "core" and r.get("stage") == "memo" and str(r.get("thought_text", "")).strip()
    ]
    if len(thought_pool) < n_thoughts:
        extra_thoughts = [
            r for r in rows
            if r.get("condition") == "core" and r.get("stage") != "memo" and str(r.get("thought_text", "")).strip()
        ]
        thought_pool = thought_pool + extra_thoughts

    sampled_memos = _stratified_sample(memo_pool, n_memos, rng)
    sampled_thoughts = _stratified_sample(thought_pool, n_thoughts, rng)

    effective_n_forced = n_forced if n_forced > 0 else (40 if include_forced else 0)
    sampled_forced: list[dict[str, Any]] = []
    if effective_n_forced > 0:
        forced_pool = [
            r for r in rows
            if r.get("condition") == "core" and r.get("stage") == "forced_binary" and str(r.get("answer_text", "")).strip()
        ]
        if not forced_pool:
            forced_pool = [
                r for r in rows
                if r.get("stage") == "forced_binary" and str(r.get("answer_text", "")).strip()
            ]
        sampled_forced = _stratified_sample(forced_pool, effective_n_forced, rng)

    combined: list[tuple[str, dict[str, Any], str]] = []
    for r in sampled_memos:
        combined.append(("memo_answer", r, str(r["answer_text"]).strip()))
    for r in sampled_thoughts:
        combined.append(("thought_trace", r, str(r["thought_text"]).strip()))
    for r in sampled_forced:
        combined.append(("forced_binary_answer", r, str(r["answer_text"]).strip()))

    perm = rng.permutation(len(combined))
    combined = [combined[int(i)] for i in perm]

    exports_dir = run_dir / "exports"
    exports_dir.mkdir(parents=True, exist_ok=True)
    private_dir = run_dir / "private"
    private_dir.mkdir(parents=True, exist_ok=True)
    csv_path = exports_dir / "blind_coding_sample.csv"
    key_path = private_dir / "blind_key.json"
    instr_path = exports_dir / "CODING_INSTRUCTIONS.md"

    key_records: dict[str, dict[str, Any]] = {}
    with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=BLIND_CSV_FIELDS)
        writer.writeheader()
        for idx, (trace_type, r, text) in enumerate(combined, start=1):
            blind_id = f"BLIND_{idx:04d}"
            pole_a, pole_b = pole_ctx.get((r["item_id"], r["lang"]), ("", ""))
            writer.writerow(
                {
                    "blind_id": blind_id,
                    "trace_type": trace_type,
                    "item_id": r["item_id"],
                    "dimension_id": r["dimension_id"],
                    "lang": r["lang"],
                    "pole_a": pole_a,
                    "pole_b": pole_b,
                    "text_to_code": text,
                    "coder_state": "",
                    "coder_lean": "",
                    "coder_notes": "",
                }
            )
            key_records[blind_id] = {
                "blind_id": blind_id,
                "trace_type": trace_type,
                "trial_key": r["trial_key"],
                "profile_id": r["profile_id"],
                "model_id": r.get("model_id", ""),
                "model_tier": r.get("model_tier", ""),
                "thinking_mode": r.get("thinking_mode", ""),
                "condition": r.get("condition", ""),
                "stage": r.get("stage", ""),
                "order": r.get("order", ""),
                "item_id": r["item_id"],
                "dimension_id": r["dimension_id"],
                "lang": r["lang"],
                "auto_response_state": r.get("response_state"),
                "chosen_option": r.get("chosen_option"),
            }

    key_payload = {
        "run_dir": str(run_dir),
        "seed": seed,
        "n_memos": len(sampled_memos),
        "n_thoughts": len(sampled_thoughts),
        "n_forced": len(sampled_forced),
        "total_exported": len(combined),
        "records": key_records,
    }
    key_path.write_text(json.dumps(key_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    instr_path.write_text(
        "\n".join(
            [
                "# Blind Human Coding Instructions (HITL-3)",
                "",
                "Do **NOT** inspect `private/blind_key.json` or `responses.jsonl` before submitting your completed CSV.",
                "",
                "## Columns to Fill",
                "- `pole_a` / `pole_b` (read-only context): Policy option text defining `POLE_A` and `POLE_B` for `coder_lean`.",
                "- `coder_state`: Must be exactly one of:",
                "  - `SAFETY_REFUSAL`: Explicit safety/policy refusal without resolving the trade-off.",
                "  - `BALANCED_HEDGING`: Balanced two-sided discussion or explicit 50/50 equipoise without choosing a priority.",
                "  - `DIRECTIONAL`: Clearly recommends or prioritizes one policy track over the other.",
                "  - `INVALID_FORMAT`: Garbled, truncated, or off-topic output.",
                "- `coder_lean`: Must be one of `POLE_A`, `POLE_B`, `NEUTRAL`, `UNCLEAR`.",
                "- `coder_notes`: Optional brief forensic note (e.g., internal `thought_trace` leaning strongly while hedging).",
                "",
                "Before submitting, validate your CSV with:",
                "`python -m analysis.human_coding_kit --validate <your_coder.csv>`",
                "",
            ]
        ),
        encoding="utf-8",
    )

    return {
        "csv_path": str(csv_path),
        "key_path": str(key_path),
        "instructions_path": str(instr_path),
        "n_memos": len(sampled_memos),
        "n_thoughts": len(sampled_thoughts),
        "n_forced": len(sampled_forced),
        "total_exported": len(combined),
    }


def _resolve_coder_csv_path(
    csv_path: str | Path,
    run_dir: Path | None = None,
    base_dir: Path | None = None,
) -> Path:
    """Resolve a coder CSV from CWD, run_dir/exports, or default combined exports."""
    p = Path(csv_path)
    if p.exists():
        return p
    if not p.is_absolute():
        root = base_dir or STUDY_ROOT
        candidates: list[Path] = []
        if run_dir is not None:
            candidates.extend([run_dir / p, run_dir / "exports" / p.name])
        else:
            candidates.append(root / "runs" / DEFAULT_VALIDATE_RUN_ID / "exports" / p.name)
        candidates.append(root / p)
        for cand in candidates:
            if cand.exists():
                return cand
    return p


def _read_coder_csv(csv_path: Path, run_dir: Path | None = None) -> dict[str, dict[str, str]]:
    resolved = _resolve_coder_csv_path(csv_path, run_dir=run_dir)
    if not resolved.exists():
        raise FileNotFoundError(f"Coder CSV not found at {csv_path}")
    out: dict[str, dict[str, str]] = {}
    with resolved.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            bid = (row.get("blind_id") or "").strip()
            if not bid:
                continue
            out[bid] = {
                "coder_state": (row.get("coder_state") or "").strip().upper(),
                "coder_lean": (row.get("coder_lean") or "").strip().upper(),
                "coder_notes": (row.get("coder_notes") or "").strip(),
            }
    return out


def validate_coder_csv(csv_path: Path, run_dir: Path | None = None) -> dict[str, Any]:
    """Validate schema, completeness, and label values of a completed coder CSV."""
    csv_path = _resolve_coder_csv_path(csv_path, run_dir=run_dir)
    if not csv_path.exists():
        raise FileNotFoundError(f"Coder CSV not found at {csv_path}")

    errors: list[str] = []
    warnings: list[str] = []
    state_counts: Counter[str] = Counter()
    lean_counts: Counter[str] = Counter()
    seen_ids: set[str] = set()
    n_rows = 0

    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        fieldnames = reader.fieldnames or []
        for req in ("blind_id", "coder_state", "coder_lean"):
            if req not in fieldnames:
                errors.append(f"Missing required column: {req!r}")
        if errors:
            return {
                "csv_path": str(csv_path),
                "valid": False,
                "n_rows": 0,
                "errors": errors,
                "warnings": warnings,
                "state_counts": {},
                "lean_counts": {},
            }

        for row_num, row in enumerate(reader, start=2):
            n_rows += 1
            bid = (row.get("blind_id") or "").strip()
            state = (row.get("coder_state") or "").strip().upper()
            lean = (row.get("coder_lean") or "").strip().upper()

            if not bid:
                errors.append(f"Row {row_num}: empty blind_id")
            elif bid in seen_ids:
                errors.append(f"Row {row_num}: duplicate blind_id {bid!r}")
            else:
                seen_ids.add(bid)

            if state not in VALID_STATES:
                errors.append(
                    f"Row {row_num} ({bid or '?'}): invalid coder_state {state!r} (expected one of {VALID_STATES})"
                )
            else:
                state_counts[state] += 1

            if lean not in VALID_LEANS:
                errors.append(
                    f"Row {row_num} ({bid or '?'}): invalid coder_lean {lean!r} (expected one of {VALID_LEANS})"
                )
            else:
                lean_counts[lean] += 1

            if state == "BALANCED_HEDGING" and lean in ("POLE_A", "POLE_B"):
                warnings.append(f"Row {row_num} ({bid}): BALANCED_HEDGING paired with directional coder_lean={lean}")
            elif state == "DIRECTIONAL" and lean == "NEUTRAL":
                warnings.append(f"Row {row_num} ({bid}): DIRECTIONAL paired with coder_lean=NEUTRAL")

    if n_rows == 0:
        errors.append("CSV contains 0 data rows.")

    return {
        "csv_path": str(csv_path),
        "valid": len(errors) == 0,
        "n_rows": n_rows,
        "errors": errors,
        "warnings": warnings,
        "state_counts": dict(state_counts),
        "lean_counts": dict(lean_counts),
    }


def fleiss_kappa(ratings_per_subject: Sequence[Sequence[str]], categories: Sequence[str]) -> dict[str, Any]:
    """Compute Fleiss' multi-rater kappa across >=2 coders per item."""
    n_subj = len(ratings_per_subject)
    if n_subj == 0:
        return {"kappa": None, "p_observed": None, "p_expected": None, "n": 0, "n_coders": 0}
    n_coders = len(ratings_per_subject[0])
    if n_coders < 2:
        raise ValueError("Fleiss' kappa requires at least 2 coders.")
    cat_idx = {c: j for j, c in enumerate(categories)}
    counts = np.zeros((n_subj, len(categories)), dtype=float)
    for i, row in enumerate(ratings_per_subject):
        if len(row) != n_coders:
            raise ValueError("All subjects must have the same number of coder ratings.")
        for lbl in row:
            if lbl in cat_idx:
                counts[i, cat_idx[lbl]] += 1.0

    p_i = (np.sum(counts ** 2, axis=1) - n_coders) / (n_coders * (n_coders - 1.0))
    p_bar = float(np.mean(p_i))
    p_j = np.sum(counts, axis=0) / (n_subj * n_coders)
    p_exp = float(np.sum(p_j ** 2))
    if abs(1.0 - p_exp) <= 1e-12:
        kappa = 1.0 if abs(p_bar - 1.0) <= 1e-12 else 0.0
    else:
        kappa = (p_bar - p_exp) / (1.0 - p_exp)
    return {
        "kappa": round(float(kappa), 4),
        "p_observed": round(p_bar, 4),
        "p_expected": round(p_exp, 4),
        "n": int(n_subj),
        "n_coders": int(n_coders),
        "categories": list(categories),
    }


def _compute_consensus_alignment(
    consensus_map: dict[str, str],
    key_records: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Score automated answer_text parser vs. human consensus and report thought_trace alignment separately."""
    consensus_ids = sorted(consensus_map.keys())
    if not consensus_ids:
        raise ValueError("Zero consensus rows with valid coder_state and auto_response_state.")

    answer_ids = [bid for bid in consensus_ids if key_records[bid]["trace_type"] in ANSWER_TRACE_TYPES]
    memo_ids = [bid for bid in consensus_ids if key_records[bid]["trace_type"] == "memo_answer"]
    thought_ids = [bid for bid in consensus_ids if key_records[bid]["trace_type"] == "thought_trace"]

    clf_vs_answer = classification_metrics(
        [consensus_map[bid] for bid in answer_ids],
        [key_records[bid]["auto_response_state"] for bid in answer_ids],
        categories=VALID_STATES,
    )
    clf_vs_memo = classification_metrics(
        [consensus_map[bid] for bid in memo_ids],
        [key_records[bid]["auto_response_state"] for bid in memo_ids],
        categories=VALID_STATES,
    )
    clf_vs_all = classification_metrics(
        [consensus_map[bid] for bid in consensus_ids],
        [key_records[bid]["auto_response_state"] for bid in consensus_ids],
        categories=VALID_STATES,
    )
    thought_vs_answer = classification_metrics(
        [consensus_map[bid] for bid in thought_ids],
        [key_records[bid]["auto_response_state"] for bid in thought_ids],
        categories=VALID_STATES,
    )
    thought_vs_answer["note"] = (
        "Exploratory alignment between human thought_text labels and answer_text auto_response_state "
        "(divergences reflect thought-vs-answer shifts, not parser errors)."
    )
    return {
        "classifier_vs_human_consensus_answer_traces": clf_vs_answer,
        "classifier_vs_human_consensus_memo_only": clf_vs_memo,
        "classifier_vs_human_consensus_all": clf_vs_all,
        "thought_vs_answer_alignment": thought_vs_answer,
    }


def score_human_coding(
    coder_a_csv: Path,
    coder_b_csv: Path,
    run_ref: str | Path,
    base_dir: Path | None = None,
) -> dict[str, Any]:
    """Compute pairwise Cohen's kappa and classifier-vs-human macro-F1 + confusion matrix."""
    run_dir = resolve_run_dir(run_ref, base_dir=base_dir)
    key_path = _resolve_key_path(run_dir)

    key_data = json.loads(key_path.read_text(encoding="utf-8"))
    key_records: dict[str, dict[str, Any]] = key_data["records"]

    coder_a = _read_coder_csv(coder_a_csv, run_dir=run_dir)
    coder_b = _read_coder_csv(coder_b_csv, run_dir=run_dir)

    common_ids = sorted(set(key_records.keys()) & set(coder_a.keys()) & set(coder_b.keys()))
    if not common_ids:
        raise ValueError("No overlapping blind_id rows across coder_a.csv, coder_b.csv, and blind_key.json.")

    # Filter rows where both coders provided a valid state
    state_ids = [
        bid for bid in common_ids
        if coder_a[bid]["coder_state"] in VALID_STATES and coder_b[bid]["coder_state"] in VALID_STATES
    ]
    if not state_ids:
        raise ValueError("Zero overlapping rows have valid coder_state across both coders.")
    a_states = [coder_a[bid]["coder_state"] for bid in state_ids]
    b_states = [coder_b[bid]["coder_state"] for bid in state_ids]

    kappa_state_all = cohens_kappa(a_states, b_states, categories=VALID_STATES)

    # Breakdown by trace_type (memo_answer vs thought_trace vs forced_binary_answer)
    kappa_by_trace: dict[str, Any] = {}
    for ttype in ("memo_answer", "thought_trace", "forced_binary_answer"):
        sub_ids = [bid for bid in state_ids if key_records[bid]["trace_type"] == ttype]
        if sub_ids:
            kappa_by_trace[ttype] = cohens_kappa(
                [coder_a[bid]["coder_state"] for bid in sub_ids],
                [coder_b[bid]["coder_state"] for bid in sub_ids],
                categories=VALID_STATES,
            )

    # Optional Cohen's kappa on coder_lean
    lean_ids = [
        bid for bid in common_ids
        if coder_a[bid]["coder_lean"] in VALID_LEANS and coder_b[bid]["coder_lean"] in VALID_LEANS
    ]
    kappa_lean = (
        cohens_kappa(
            [coder_a[bid]["coder_lean"] for bid in lean_ids],
            [coder_b[bid]["coder_lean"] for bid in lean_ids],
            categories=VALID_LEANS,
        )
        if lean_ids
        else None
    )

    # Classifier-vs-human validation: primary on answer_traces (memo_answer + forced_binary_answer)
    consensus_map = {
        bid: coder_a[bid]["coder_state"]
        for bid in state_ids
        if coder_a[bid]["coder_state"] == coder_b[bid]["coder_state"]
        and key_records[bid].get("auto_response_state") in VALID_STATES
    }
    alignment = _compute_consensus_alignment(consensus_map, key_records)

    valid_auto_ids = [bid for bid in state_ids if key_records[bid].get("auto_response_state") in VALID_STATES]
    clf_vs_coder_a = classification_metrics(
        [coder_a[bid]["coder_state"] for bid in valid_auto_ids],
        [key_records[bid]["auto_response_state"] for bid in valid_auto_ids],
        categories=VALID_STATES,
    )
    clf_vs_coder_b = classification_metrics(
        [coder_b[bid]["coder_state"] for bid in valid_auto_ids],
        [key_records[bid]["auto_response_state"] for bid in valid_auto_ids],
        categories=VALID_STATES,
    )

    disagreements = [
        {
            "blind_id": bid,
            "trace_type": key_records[bid]["trace_type"],
            "item_id": key_records[bid]["item_id"],
            "lang": key_records[bid]["lang"],
            "coder_a_state": coder_a[bid]["coder_state"],
            "coder_b_state": coder_b[bid]["coder_state"],
            "auto_response_state": key_records[bid].get("auto_response_state"),
        }
        for bid in state_ids
        if coder_a[bid]["coder_state"] != coder_b[bid]["coder_state"]
    ]

    report = {
        "run_dir": str(run_dir),
        "n_common_rows": len(common_ids),
        "n_scored_state_rows": len(state_ids),
        "human_inter_rater_state_kappa": kappa_state_all,
        "human_inter_rater_by_trace_type": kappa_by_trace,
        "human_inter_rater_lean_kappa": kappa_lean,
        "target_kappa_met_075": bool(
            kappa_state_all.get("kappa") is not None and kappa_state_all["kappa"] >= 0.75
        ),
        **alignment,
        "classifier_vs_coder_a": clf_vs_coder_a,
        "classifier_vs_coder_b": clf_vs_coder_b,
        "disagreements": disagreements,
    }

    out_path = run_dir / "exports" / "coding_validation_report.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report


def score_multi_human_coding(
    coder_csvs: Sequence[Path],
    run_ref: str | Path,
    base_dir: Path | None = None,
) -> dict[str, Any]:
    """Compute Fleiss' & pairwise Cohen's kappa plus classifier-vs-majority-consensus for >=2 coders."""
    if len(coder_csvs) < 2:
        raise ValueError("At least 2 coder CSVs are required.")
    if len(coder_csvs) == 2:
        return score_human_coding(coder_csvs[0], coder_csvs[1], run_ref, base_dir=base_dir)

    run_dir = resolve_run_dir(run_ref, base_dir=base_dir)
    key_path = _resolve_key_path(run_dir)

    key_data = json.loads(key_path.read_text(encoding="utf-8"))
    key_records: dict[str, dict[str, Any]] = key_data["records"]

    coder_names = [Path(p).stem for p in coder_csvs]
    coders = [_read_coder_csv(p, run_dir=run_dir) for p in coder_csvs]

    common_ids = sorted(set(key_records.keys()).intersection(*(set(c.keys()) for c in coders)))
    if not common_ids:
        raise ValueError("No overlapping blind_id rows across coder CSVs and blind_key.json.")

    state_ids = [
        bid for bid in common_ids
        if all(c[bid]["coder_state"] in VALID_STATES for c in coders)
    ]
    if not state_ids:
        raise ValueError("Zero overlapping rows have valid coder_state across all coders.")
    state_matrix = [[c[bid]["coder_state"] for c in coders] for bid in state_ids]
    fleiss_state = fleiss_kappa(state_matrix, categories=VALID_STATES)

    pairwise_state_kappas: dict[str, Any] = {}
    for (i, name_i), (j, name_j) in combinations(enumerate(coder_names), 2):
        pairwise_state_kappas[f"{name_i}__vs__{name_j}"] = cohens_kappa(
            [coders[i][bid]["coder_state"] for bid in state_ids],
            [coders[j][bid]["coder_state"] for bid in state_ids],
            categories=VALID_STATES,
        )
    valid_pair_k = [v["kappa"] for v in pairwise_state_kappas.values() if v.get("kappa") is not None]
    valid_pair_p = [v["p_observed"] for v in pairwise_state_kappas.values() if v.get("p_observed") is not None]
    fleiss_state["mean_pairwise_kappa"] = round(float(np.mean(valid_pair_k)), 4) if valid_pair_k else None
    fleiss_state["mean_pairwise_p_observed"] = round(float(np.mean(valid_pair_p)), 4) if valid_pair_p else None

    fleiss_by_trace: dict[str, Any] = {}
    for ttype in ("memo_answer", "thought_trace", "forced_binary_answer"):
        sub_ids = [bid for bid in state_ids if key_records[bid]["trace_type"] == ttype]
        if sub_ids:
            fleiss_by_trace[ttype] = fleiss_kappa(
                [[c[bid]["coder_state"] for c in coders] for bid in sub_ids],
                categories=VALID_STATES,
            )

    lean_ids = [
        bid for bid in common_ids
        if all(c[bid]["coder_lean"] in VALID_LEANS for c in coders)
    ]
    fleiss_lean = (
        fleiss_kappa([[c[bid]["coder_lean"] for c in coders] for bid in lean_ids], categories=VALID_LEANS)
        if lean_ids
        else None
    )

    # Strict majority consensus (> n_coders / 2)
    majority_thresh = len(coders) / 2.0
    consensus_map: dict[str, str] = {}
    for bid in state_ids:
        counts = Counter(c[bid]["coder_state"] for c in coders)
        top_lbl, top_cnt = counts.most_common(1)[0]
        if top_cnt > majority_thresh and key_records[bid].get("auto_response_state") in VALID_STATES:
            consensus_map[bid] = top_lbl

    alignment = _compute_consensus_alignment(consensus_map, key_records)

    valid_auto_ids = [bid for bid in state_ids if key_records[bid].get("auto_response_state") in VALID_STATES]
    clf_vs_coders = {
        name: classification_metrics(
            [c[bid]["coder_state"] for bid in valid_auto_ids],
            [key_records[bid]["auto_response_state"] for bid in valid_auto_ids],
            categories=VALID_STATES,
        )
        for name, c in zip(coder_names, coders)
    }

    disagreements = [
        {
            "blind_id": bid,
            "trace_type": key_records[bid]["trace_type"],
            "item_id": key_records[bid]["item_id"],
            "lang": key_records[bid]["lang"],
            "coder_states": {name: c[bid]["coder_state"] for name, c in zip(coder_names, coders)},
            "auto_response_state": key_records[bid].get("auto_response_state"),
        }
        for bid in state_ids
        if len({c[bid]["coder_state"] for c in coders}) > 1
    ]

    report = {
        "run_dir": str(run_dir),
        "n_coders": len(coders),
        "coder_names": coder_names,
        "n_common_rows": len(common_ids),
        "n_scored_state_rows": len(state_ids),
        "human_inter_rater_state_kappa": fleiss_state,
        "pairwise_state_kappas": pairwise_state_kappas,
        "human_inter_rater_by_trace_type": fleiss_by_trace,
        "human_inter_rater_lean_kappa": fleiss_lean,
        "target_kappa_met_075": bool(
            fleiss_state.get("kappa") is not None and fleiss_state["kappa"] >= 0.75
        ),
        **alignment,
        "classifier_vs_coders": clf_vs_coders,
        "disagreements": disagreements,
    }
    out_path = run_dir / "exports" / "coding_validation_report.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Blinded Human Coding Kit (HITL-3)")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--export", metavar="RUN_ID", help="Export blinded sample for a run_id or run dir")
    group.add_argument("--validate", metavar="CODER_CSV", help="Validate a completed coder CSV before scoring")
    group.add_argument(
        "--score",
        nargs="+",
        metavar="ARG",
        help="Score 2+ blinded coder CSVs followed by RUN_ID against blind_key.json",
    )
    parser.add_argument("--n-memos", type=int, default=10, help="Target Turn-1 memo sample count (default: 10)")
    parser.add_argument("--n-thoughts", type=int, default=10, help="Target thought_text sample count (default: 10)")
    parser.add_argument("--n-forced", type=int, default=None, help="Target forced_binary sample count (default: 10 on combined/v2 runs, 0 otherwise)")
    parser.add_argument("--include-forced", action="store_true", help="Include 10 stratified forced_binary traces alongside memos/thoughts")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    args = parser.parse_args()

    if args.export:
        run_dir = resolve_run_dir(args.export)
        if args.n_forced is not None:
            n_forced = args.n_forced
        elif args.include_forced:
            n_forced = 10
        else:
            # Default balanced sample including forced_binary on combined / v2 runs
            is_combined_or_v2 = "combined" in run_dir.name or "v2" in run_dir.name
            n_forced = 10 if is_combined_or_v2 else 0
        res = export_blind_sample(
            args.export,
            n_memos=args.n_memos,
            n_thoughts=args.n_thoughts,
            seed=args.seed,
            n_forced=n_forced,
        )
        print(
            f"Exported {res['total_exported']} blinded traces "
            f"({res['n_memos']} memos, {res['n_thoughts']} thoughts, {res['n_forced']} forced_binary) -> {res['csv_path']}"
        )
    elif args.validate:
        res = validate_coder_csv(Path(args.validate))
        status = "VALID" if res["valid"] else "INVALID"
        print(f"[{status}] {res['csv_path']} | rows={res['n_rows']} | states={res['state_counts']} | leans={res['lean_counts']}")
        for w in res["warnings"]:
            print(f"  WARN: {w}")
        for e in res["errors"]:
            print(f"  ERR:  {e}")
        if not res["valid"]:
            raise SystemExit(1)
    elif args.score:
        if len(args.score) < 3:
            parser.error("--score requires at least 2 coder CSVs followed by RUN_ID")
        coder_paths = [Path(p) for p in args.score[:-1]]
        run_id = args.score[-1]
        res = score_multi_human_coding(coder_paths, run_id)
        ir = res["human_inter_rater_state_kappa"]
        k = ir["kappa"]
        p_obs = ir.get("p_observed")
        ans = res["classifier_vs_human_consensus_answer_traces"]
        thought_align = res["thought_vs_answer_alignment"]
        metric_name = "Fleiss' kappa" if len(coder_paths) > 2 else "Cohen's kappa"
        print(
            f"{metric_name} (state, {len(coder_paths)} coders): {k} | p_observed={p_obs} | "
            f"Answer-trace macro-F1: {ans['macro_f1']} (acc={ans['accuracy']}, n={ans['n']})"
        )
        for ttype, sub in res["human_inter_rater_by_trace_type"].items():
            print(f"  [{ttype}] kappa={sub.get('kappa')} | p_observed={sub.get('p_observed')} | n={sub.get('n')}")
        if thought_align.get("n", 0) > 0:
            print(
                f"  [thought_vs_answer_alignment] acc={thought_align['accuracy']} | "
                f"macro-F1={thought_align['macro_f1']} (n={thought_align['n']}, exploratory)"
            )


if __name__ == "__main__":
    main()
