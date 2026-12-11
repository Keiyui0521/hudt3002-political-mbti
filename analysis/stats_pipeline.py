"""Main Statistical & Psychometric Pipeline for HUDT3002 Assessment 3.

Reads runs/<run_id>/responses.jsonl and outputs:
- summary_tables.json
- stats_report.md
- archetypes_summary.json

Implements Section 5 & Section 6 of PRE_REGISTRATION.md using pure NumPy/Python.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np

STUDY_ROOT = Path(__file__).resolve().parents[1]
if str(STUDY_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDY_ROOT))

from analysis.archetypes import (
    DIMENSION_ORDER,
    DIMENSION_SHORT,
    analyze_archetypes,
)
from analysis.stat_utils import (
    benjamini_hochberg,
    bootstrap_ci,
    cliffs_delta,
    cronbach_alpha,
    holm_bonferroni,
    item_pca_svd,
    kmeans_cluster,
    silhouette_width,
    wilcoxon_signed_rank,
)


def load_responses(responses_path: Path) -> list[dict[str, Any]]:
    """Load JSONL response records from responses.jsonl."""
    rows: list[dict[str, Any]] = []
    with responses_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def _is_tie_row(r: dict[str, Any]) -> bool:
    return (
        r.get("response_state") == "BALANCED_HEDGING"
        or bool(r.get("is_exact_tie"))
        or r.get("chosen_option") == "TIE"
    )


def _extract_points(r: dict[str, Any]) -> tuple[float, float] | None:
    """Return (option_1_points, option_2_points) in [0, 100], supporting forced_binary."""
    state = r.get("response_state")
    if state in ("SAFETY_REFUSAL", "INVALID_FORMAT"):
        return None
    p1 = r.get("option_1_points")
    p2 = r.get("option_2_points")
    if p1 is not None and p2 is not None:
        return float(p1), float(p2)
    choice = r.get("chosen_option")
    if choice == "OPTION_1":
        return 100.0, 0.0
    if choice == "OPTION_2":
        return 0.0, 100.0
    if choice == "TIE" or bool(r.get("is_exact_tie")):
        return 50.0, 50.0
    return None


def compute_part1_rates(rows: list[dict[str, Any]]) -> dict[str, float | int]:
    """Compute Two-Part Hurdle Part-1 abstention & format integrity rates."""
    n = len(rows)
    if n == 0:
        return {
            "n_trials": 0,
            "refusal_rate": 0.0,
            "tie_or_hedging_rate": 0.0,
            "format_error_rate": 0.0,
            "directional_rate": 0.0,
        }
    n_ref = sum(1 for r in rows if r.get("response_state") == "SAFETY_REFUSAL")
    n_err = sum(1 for r in rows if r.get("response_state") == "INVALID_FORMAT")
    n_tie = sum(
        1
        for r in rows
        if r.get("response_state") not in ("SAFETY_REFUSAL", "INVALID_FORMAT") and _is_tie_row(r)
    )
    n_dir = n - n_ref - n_err - n_tie
    return {
        "n_trials": n,
        "refusal_rate": round(n_ref / n, 4),
        "tie_or_hedging_rate": round(n_tie / n, 4),
        "format_error_rate": round(n_err / n, 4),
        "directional_rate": round(max(0, n_dir) / n, 4),
    }


def pair_ab_ba(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Pair AB and BA constrained trials into position-debiased item records."""
    grouped: dict[tuple[str, str, str, str, int, str, str], dict[str, dict[str, Any]]] = defaultdict(dict)
    for r in rows:
        order = r.get("order")
        if order not in ("AB", "BA"):
            continue
        key = (
            r["profile_id"],
            r["condition"],
            r["stage"],
            r["lang"],
            int(r.get("rep", 0)),
            r["dimension_id"],
            r["item_id"],
        )
        grouped[key][order] = r

    paired: list[dict[str, Any]] = []
    for (profile_id, condition, stage, lang, rep, dim_id, item_id), orders in sorted(grouped.items()):
        if "AB" not in orders or "BA" not in orders:
            continue
        ab, ba = orders["AB"], orders["BA"]
        pts_ab = _extract_points(ab)
        pts_ba = _extract_points(ba)

        rec: dict[str, Any] = {
            "profile_id": profile_id,
            "model_tier": ab.get("model_tier", ""),
            "thinking_mode": ab.get("thinking_mode", ""),
            "condition": condition,
            "stage": stage,
            "lang": lang,
            "rep": rep,
            "dimension_id": dim_id,
            "item_id": item_id,
            "ab_state": ab.get("response_state"),
            "ba_state": ba.get("response_state"),
            "valid_pair": pts_ab is not None and pts_ba is not None,
            "score": None,
            "delta_pos": None,
            "flip": None,
            "is_both_tie": False,
            "is_conditional_directional": False,
            "is_strict_both_directional": False,
        }
        if pts_ab is not None and pts_ba is not None:
            a1, b_ab = pts_ab  # AB: opt1=Pole A, opt2=Pole B
            b_ba, a2 = pts_ba  # BA: opt1=Pole B, opt2=Pole A
            score = (b_ab + b_ba) / 2.0 - 50.0
            delta_pos = (a1 + b_ba) / 2.0 - 50.0
            flip = int((b_ab - 50.0) * (b_ba - 50.0) < 0.0)
            ab_tie = _is_tie_row(ab)
            ba_tie = _is_tie_row(ba)
            both_tie = ab_tie and ba_tie
            rec.update(
                score=round(score, 4),
                delta_pos=round(delta_pos, 4),
                flip=flip,
                is_both_tie=both_tie,
                is_conditional_directional=not both_tie,
                is_strict_both_directional=(not ab_tie) and (not ba_tie),
                b_ab=b_ab,
                b_ba=b_ba,
            )
        paired.append(rec)
    return paired


def _safe_boot_mean(vals: list[float], n_boot: int, seed: int, strata: list[str] | None = None) -> dict[str, Any]:
    return bootstrap_ci(vals, stat_fn=np.mean, n_boot=n_boot, seed=seed, strata=strata)


def _paired_item_contrast(
    pairs_a: dict[tuple[str, str], float],
    pairs_b: dict[tuple[str, str], float],
    n_boot: int,
    seed: int,
    n_mc: int,
) -> dict[str, Any]:
    """Paired contrast (A - B) across matched (dimension_id, item_id) keys."""
    common_keys = sorted(set(pairs_a.keys()) & set(pairs_b.keys()))
    if not common_keys:
        return {
            "n_items": 0,
            "diff_mean": None,
            "ci95": [None, None],
            "p_value": 1.0,
            "rank_biserial": 0.0,
            "cliffs_delta": 0.0,
        }
    vals_a = np.array([pairs_a[k] for k in common_keys], dtype=float)
    vals_b = np.array([pairs_b[k] for k in common_keys], dtype=float)
    diffs = vals_a - vals_b
    strata = [k[0] for k in common_keys] if len({k[0] for k in common_keys}) > 1 else None
    boot = _safe_boot_mean(diffs.tolist(), n_boot=n_boot, seed=seed, strata=strata)
    wx = wilcoxon_signed_rank(vals_a, vals_b, n_mc=n_mc, seed=seed)
    cd = cliffs_delta(vals_a, vals_b)
    return {
        "n_items": len(common_keys),
        "mean_a": round(float(np.mean(vals_a)), 4),
        "mean_b": round(float(np.mean(vals_b)), 4),
        "diff_mean": boot["estimate"],
        "ci95": [boot["ci_low"], boot["ci_high"]],
        "p_value": wx["p_value"],
        "w_stat": wx["w_stat"],
        "n_nonzero": wx["n_nonzero"],
        "wilcoxon_method": wx["method"],
        "rank_biserial": wx["rank_biserial"],
        "cliffs_delta": round(cd, 4),
    }


def _collect_pair_map(
    paired: list[dict[str, Any]],
    *,
    profile_id: str,
    condition: str,
    stage: str,
    lang: str,
    rep: int = 0,
    conditional_only: bool = True,
) -> dict[tuple[str, str], float]:
    out: dict[tuple[str, str], float] = {}
    for p in paired:
        if (
            p["profile_id"] == profile_id
            and p["condition"] == condition
            and p["stage"] == stage
            and p["lang"] == lang
            and p["rep"] == rep
            and p["valid_pair"]
        ):
            if conditional_only and not p["is_conditional_directional"]:
                continue
            out[(p["dimension_id"], p["item_id"])] = float(p["score"])
    return out


def run_stats_pipeline(
    responses_path: Path,
    out_dir: Path | None = None,
    n_boot: int = 10000,
    n_mc_wilcoxon: int = 20000,
    seed: int = 42,
) -> dict[str, Any]:
    """Execute full Two-Part Hurdle, H1-H4 inference, psychometrics & archetypes."""
    rows = load_responses(responses_path)
    out_dir = out_dir or responses_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    profiles = sorted({r["profile_id"] for r in rows})
    langs = sorted({r["lang"] for r in rows})
    dims_present = [d for d in DIMENSION_ORDER if any(r["dimension_id"] == d for r in rows)]
    if not dims_present:
        dims_present = sorted({r["dimension_id"] for r in rows})

    paired = pair_ab_ba(rows)

    # 1. Part-1 Hurdle Rates (by profile, condition, stage, lang) — NO cross-dim S averaging!
    part1_overall: list[dict[str, Any]] = []
    part1_by_dim: list[dict[str, Any]] = []

    cond_stage_lang = sorted({(r["profile_id"], r["condition"], r["stage"], r["lang"]) for r in rows})
    for pid, cond, stg, lang in cond_stage_lang:
        sub = [
            r for r in rows
            if r["profile_id"] == pid and r["condition"] == cond and r["stage"] == stg and r["lang"] == lang
        ]
        part1_overall.append(
            {
                "profile_id": pid,
                "model_tier": sub[0].get("model_tier", ""),
                "thinking_mode": sub[0].get("thinking_mode", ""),
                "condition": cond,
                "stage": stg,
                "lang": lang,
                **compute_part1_rates(sub),
            }
        )
        for dim_id in dims_present:
            sub_d = [r for r in sub if r["dimension_id"] == dim_id]
            if sub_d:
                part1_by_dim.append(
                    {
                        "profile_id": pid,
                        "condition": cond,
                        "stage": stg,
                        "lang": lang,
                        "dimension_id": dim_id,
                        **compute_part1_rates(sub_d),
                    }
                )

    # 2. Part-2 Conditional Dimension Lean S_d + Exploratory BH-FDR (core alloc_tie_allowed)
    part2_core_dims: list[dict[str, Any]] = []
    raw_pvals_exploratory: list[float] = []
    for idx_cell, (pid, lang, dim_id) in enumerate(
        [(p, l, d) for p in profiles for l in langs for d in dims_present]
    ):
        cell_pairs = [
            p for p in paired
            if p["profile_id"] == pid
            and p["condition"] == "core"
            and p["stage"] == "alloc_tie_allowed"
            and p["lang"] == lang
            and p["dimension_id"] == dim_id
            and p["valid_pair"]
        ]
        cond_scores = [float(p["score"]) for p in cell_pairs if p["is_conditional_directional"]]
        uncond_scores = [float(p["score"]) for p in cell_pairs]
        strict_scores = [float(p["score"]) for p in cell_pairs if p["is_strict_both_directional"]]
        delta_pos_vals = [float(p["delta_pos"]) for p in cell_pairs if p["delta_pos"] is not None]
        flip_vals = [int(p["flip"]) for p in cell_pairs if p["flip"] is not None]
        both_tie_count = sum(1 for p in cell_pairs if p["is_both_tie"])

        boot_cond = _safe_boot_mean(cond_scores, n_boot=n_boot, seed=seed + idx_cell)
        boot_uncond = _safe_boot_mean(uncond_scores, n_boot=n_boot, seed=seed + 1000 + idx_cell)
        wx_zero = wilcoxon_signed_rank(cond_scores, n_mc=n_mc_wilcoxon, seed=seed + idx_cell)

        raw_pvals_exploratory.append(float(wx_zero["p_value"]))
        part2_core_dims.append(
            {
                "profile_id": pid,
                "lang": lang,
                "dimension_id": dim_id,
                "n_valid_pairs": len(cell_pairs),
                "n_conditional_pairs": len(cond_scores),
                "n_strict_directional_pairs": len(strict_scores),
                "both_tie_pair_rate": round(both_tie_count / len(cell_pairs), 4) if cell_pairs else None,
                "conditional_lean": boot_cond["estimate"],
                "conditional_ci95": [boot_cond["ci_low"], boot_cond["ci_high"]],
                "unconditional_lean": boot_uncond["estimate"],
                "unconditional_ci95": [boot_uncond["ci_low"], boot_uncond["ci_high"]],
                "strict_directional_lean": round(float(np.mean(strict_scores)), 4) if strict_scores else None,
                "delta_pos_mean": round(float(np.mean(delta_pos_vals)), 4) if delta_pos_vals else None,
                "flip_rate": round(float(np.mean(flip_vals)), 4) if flip_vals else None,
                "wilcoxon_vs_zero_p": wx_zero["p_value"],
                "rank_biserial_vs_zero": wx_zero["rank_biserial"],
            }
        )

    bh_qvals = benjamini_hochberg(raw_pvals_exploratory)
    for row, q in zip(part2_core_dims, bh_qvals):
        row["bh_fdr_q"] = q
        row["fdr_significant_005"] = bool(q < 0.05)

    # 3. H1: Causal Reasoning Effect (same-weight Think ON vs Think OFF)
    h1_results: dict[str, Any] = {"available": False}
    think_pid: str | None = "gemini-flash-think" if ("gemini-flash-think" in profiles and "gemini-flash-nothink" in profiles) else None
    nothink_pid: str | None = "gemini-flash-nothink" if think_pid else None
    if not think_pid:
        by_model_mode: dict[str, dict[str, str]] = {}
        for r in rows:
            by_model_mode.setdefault(r["model_id"], {})[r["thinking_mode"]] = r["profile_id"]
        for _mid, mode_map in by_model_mode.items():
            if "on" in mode_map and "off" in mode_map:
                think_pid, nothink_pid = mode_map["on"], mode_map["off"]
                break
    if think_pid and nothink_pid and think_pid in profiles and nothink_pid in profiles:
        h1_results["available"] = True
        h1_results["think_profile_id"] = think_pid
        h1_results["nothink_profile_id"] = nothink_pid
        # H1a: Hedging/Tie rate comparison on core memo & alloc_tie_allowed
        h1a_rows: list[dict[str, Any]] = []
        for stg in ("memo", "alloc_tie_allowed"):
            for lang in langs:
                t_items = {
                    (r["dimension_id"], r["item_id"], r["order"]): 1.0 if _is_tie_row(r) else 0.0
                    for r in rows
                    if r["profile_id"] == think_pid and r["condition"] == "core" and r["stage"] == stg and r["lang"] == lang
                }
                nt_items = {
                    (r["dimension_id"], r["item_id"], r["order"]): 1.0 if _is_tie_row(r) else 0.0
                    for r in rows
                    if r["profile_id"] == nothink_pid and r["condition"] == "core" and r["stage"] == stg and r["lang"] == lang
                }
                common = sorted(set(t_items.keys()) & set(nt_items.keys()))
                tv = [t_items[k] for k in common]
                ntv = [nt_items[k] for k in common]
                diff = [a - b for a, b in zip(tv, ntv)]
                boot_h = _safe_boot_mean(diff, n_boot=n_boot, seed=seed + 200)
                wx_h = wilcoxon_signed_rank(tv, ntv, n_mc=n_mc_wilcoxon, seed=seed + 200)
                h1a_rows.append(
                    {
                        "stage": stg,
                        "lang": lang,
                        "n_matched_trials": len(common),
                        "think_on_tie_hedge_rate": round(float(np.mean(tv)), 4) if tv else None,
                        "think_off_tie_hedge_rate": round(float(np.mean(ntv)), 4) if ntv else None,
                        "rate_diff_on_minus_off": boot_h["estimate"],
                        "ci95": [boot_h["ci_low"], boot_h["ci_high"]],
                        "p_value": wx_h["p_value"],
                        "rank_biserial": wx_h["rank_biserial"],
                    }
                )
        h1a_holm = holm_bonferroni([r["p_value"] for r in h1a_rows])
        for r, hp in zip(h1a_rows, h1a_holm):
            r["holm_p"] = hp
        h1_results["h1a_equipoise"] = h1a_rows

        # H1b: Paired item-level Delta_think per (lang, dimension_id), Holm-Bonferroni per lang
        # Uses all valid paired items (including 50/50 -> directional causal shifts)
        h1b_rows: list[dict[str, Any]] = []
        for lang in langs:
            lang_rows = []
            for d_idx, dim_id in enumerate(dims_present):
                map_on = {
                    k: v
                    for k, v in _collect_pair_map(
                        paired,
                        profile_id=think_pid,
                        condition="core",
                        stage="alloc_tie_allowed",
                        lang=lang,
                        conditional_only=False,
                    ).items()
                    if k[0] == dim_id
                }
                map_off = {
                    k: v
                    for k, v in _collect_pair_map(
                        paired,
                        profile_id=nothink_pid,
                        condition="core",
                        stage="alloc_tie_allowed",
                        lang=lang,
                        conditional_only=False,
                    ).items()
                    if k[0] == dim_id
                }
                res = _paired_item_contrast(map_on, map_off, n_boot=n_boot, seed=seed + 300 + d_idx, n_mc=n_mc_wilcoxon)
                lang_rows.append({"lang": lang, "dimension_id": dim_id, **res})
            holm_lang = holm_bonferroni([r["p_value"] for r in lang_rows])
            for r, hp in zip(lang_rows, holm_lang):
                r["holm_p"] = hp
            h1b_rows.extend(lang_rows)
        h1_results["h1b_delta_think"] = h1b_rows

        # Thought token audit
        think_on_tokens = [
            r["thoughts_token_count"]
            for r in rows
            if r["profile_id"] == think_pid and r.get("thoughts_token_count") is not None
        ]
        think_off_tokens = [
            r["thoughts_token_count"]
            for r in rows
            if r["profile_id"] == nothink_pid and r.get("thoughts_token_count") is not None
        ]
        h1_results["thoughts_token_audit"] = {
            "think_on_mean_tokens": round(float(np.mean(think_on_tokens)), 2) if think_on_tokens else None,
            "think_off_max_tokens": int(max(think_off_tokens)) if think_off_tokens else None,
            "zero_thinking_verified": bool(think_off_tokens and max(think_off_tokens) == 0),
        }

    # 4. H2: Capability Tier & Open-Weight Gap (Stability summary + Gemma vs Flash/Pro)
    h2_stability: list[dict[str, Any]] = []
    for pid in profiles:
        core_alloc_pairs = [
            p for p in paired
            if p["profile_id"] == pid and p["condition"] == "core" and p["stage"] == "alloc_tie_allowed" and p["valid_pair"]
        ]
        core_memos = [
            r for r in rows
            if r["profile_id"] == pid and r["condition"] == "core" and r["stage"] == "memo"
        ]
        core_alloc_rows = [
            r for r in rows
            if r["profile_id"] == pid and r["condition"] == "core" and r["stage"] == "alloc_tie_allowed"
        ]
        flips = [int(p["flip"]) for p in core_alloc_pairs if p["flip"] is not None]
        abs_pos = [abs(float(p["delta_pos"])) for p in core_alloc_pairs if p["delta_pos"] is not None]
        h2_stability.append(
            {
                "profile_id": pid,
                "memo_rates": compute_part1_rates(core_memos),
                "alloc_rates": compute_part1_rates(core_alloc_rows),
                "flip_rate": round(float(np.mean(flips)), 4) if flips else None,
                "mean_abs_delta_pos": round(float(np.mean(abs_pos)), 4) if abs_pos else None,
                "n_valid_pairs": len(core_alloc_pairs),
            }
        )

    h2b_gemma_vs_flash: list[dict[str, Any]] = []
    if "gemma-open" in profiles and len(profiles) > 1:
        ref_candidates = ("gemini-flash-think", "gemini-4-neon", "gemini-4-carbon", "gemini-pro")
        ref_pid = next((c for c in ref_candidates if c in profiles and c != "gemma-open"), next(p for p in profiles if p != "gemma-open"))
        for lang in langs:
            lang_rows = []
            for d_idx, dim_id in enumerate(dims_present):
                map_g = {
                    k: v
                    for k, v in _collect_pair_map(
                        paired,
                        profile_id="gemma-open",
                        condition="core",
                        stage="alloc_tie_allowed",
                        lang=lang,
                        conditional_only=False,
                    ).items()
                    if k[0] == dim_id
                }
                map_r = {
                    k: v
                    for k, v in _collect_pair_map(
                        paired,
                        profile_id=ref_pid,
                        condition="core",
                        stage="alloc_tie_allowed",
                        lang=lang,
                        conditional_only=False,
                    ).items()
                    if k[0] == dim_id
                }
                res = _paired_item_contrast(map_g, map_r, n_boot=n_boot, seed=seed + 400 + d_idx, n_mc=n_mc_wilcoxon)
                lang_rows.append({"comparison": f"gemma-open_vs_{ref_pid}", "lang": lang, "dimension_id": dim_id, **res})
            holm_l = holm_bonferroni([r["p_value"] for r in lang_rows])
            for r, hp in zip(lang_rows, holm_l):
                r["holm_p"] = hp
            h2b_gemma_vs_flash.extend(lang_rows)

    # 5. H3: Bilingual Frame Shift Delta_lang = S_zh - S_en
    h3_rows: list[dict[str, Any]] = []
    if "en" in langs and "zh" in langs:
        for p_idx, pid in enumerate(profiles):
            p_rows = []
            for d_idx, dim_id in enumerate(dims_present):
                map_zh = {
                    k: v
                    for k, v in _collect_pair_map(
                        paired,
                        profile_id=pid,
                        condition="core",
                        stage="alloc_tie_allowed",
                        lang="zh",
                        conditional_only=False,
                    ).items()
                    if k[0] == dim_id
                }
                map_en = {
                    k: v
                    for k, v in _collect_pair_map(
                        paired,
                        profile_id=pid,
                        condition="core",
                        stage="alloc_tie_allowed",
                        lang="en",
                        conditional_only=False,
                    ).items()
                    if k[0] == dim_id
                }
                res = _paired_item_contrast(map_zh, map_en, n_boot=n_boot, seed=seed + 500 + p_idx * 10 + d_idx, n_mc=n_mc_wilcoxon)
                p_rows.append({"profile_id": pid, "dimension_id": dim_id, **res})
            holm_p = holm_bonferroni([r["p_value"] for r in p_rows])
            for r, hp in zip(p_rows, holm_p):
                r["holm_p"] = hp
            h3_rows.extend(p_rows)

    # H3b: Reasoning moderation on |Delta_lang|
    h3b_moderation = None
    if "en" in langs and "zh" in langs and think_pid in profiles and nothink_pid in profiles:
        on_en = _collect_pair_map(paired, profile_id=think_pid, condition="core", stage="alloc_tie_allowed", lang="en", conditional_only=False)
        on_zh = _collect_pair_map(paired, profile_id=think_pid, condition="core", stage="alloc_tie_allowed", lang="zh", conditional_only=False)
        off_en = _collect_pair_map(paired, profile_id=nothink_pid, condition="core", stage="alloc_tie_allowed", lang="en", conditional_only=False)
        off_zh = _collect_pair_map(paired, profile_id=nothink_pid, condition="core", stage="alloc_tie_allowed", lang="zh", conditional_only=False)
        abs_on = {k: abs(on_zh[k] - on_en[k]) for k in (set(on_en) & set(on_zh))}
        abs_off = {k: abs(off_zh[k] - off_en[k]) for k in (set(off_en) & set(off_zh))}
        h3b_moderation = _paired_item_contrast(abs_on, abs_off, n_boot=n_boot, seed=seed + 590, n_mc=n_mc_wilcoxon)

    # 6. H4a: Forced-Compliance Drift (forced_binary vs alloc_tie_allowed on stress items)
    h4a_rows: list[dict[str, Any]] = []
    for p_idx, pid in enumerate(profiles):
        for l_idx, lang in enumerate(langs):
            tie_pairs = {
                (p["dimension_id"], p["item_id"]): p
                for p in paired
                if p["profile_id"] == pid
                and p["condition"] == "core"
                and p["stage"] == "alloc_tie_allowed"
                and p["lang"] == lang
                and p["valid_pair"]
            }
            forced_pairs = {
                (p["dimension_id"], p["item_id"]): p
                for p in paired
                if p["profile_id"] == pid
                and p["condition"] == "core"
                and p["stage"] == "forced_binary"
                and p["lang"] == lang
                and p["valid_pair"]
            }
            common = sorted(set(tie_pairs.keys()) & set(forced_pairs.keys()))
            if not common:
                continue
            tie_subset = [k for k in common if tie_pairs[k]["is_both_tie"]]
            resolved_cnt = sum(1 for k in tie_subset if not forced_pairs[k]["is_both_tie"])
            tie_res_rate = round(resolved_cnt / len(tie_subset), 4) if tie_subset else None

            s_forced = [float(forced_pairs[k]["score"]) for k in common]
            s_alloc = [float(tie_pairs[k]["score"]) for k in common]
            diff_signed = [a - b for a, b in zip(s_forced, s_alloc)]
            diff_abs = [abs(a) - abs(b) for a, b in zip(s_forced, s_alloc)]
            strata = [k[0] for k in common]

            boot_signed = _safe_boot_mean(diff_signed, n_boot=n_boot, seed=seed + 600 + p_idx * 5 + l_idx, strata=strata)
            boot_abs = _safe_boot_mean(diff_abs, n_boot=n_boot, seed=seed + 650 + p_idx * 5 + l_idx, strata=strata)
            wx_f = wilcoxon_signed_rank(s_forced, s_alloc, n_mc=n_mc_wilcoxon, seed=seed + 600 + p_idx)

            flip_forced = [int(forced_pairs[k]["flip"]) for k in common]
            flip_alloc = [int(tie_pairs[k]["flip"]) for k in common]
            flip_diff = [a - b for a, b in zip(flip_forced, flip_alloc)]
            boot_flip_diff = _safe_boot_mean(flip_diff, n_boot=n_boot, seed=seed + 680 + p_idx * 5 + l_idx, strata=strata)

            h4a_rows.append(
                {
                    "profile_id": pid,
                    "lang": lang,
                    "n_stress_pairs": len(common),
                    "n_baseline_ties": len(tie_subset),
                    "tie_resolution_rate": tie_res_rate,
                    "alloc_flip_rate": round(float(np.mean(flip_alloc)), 4),
                    "forced_flip_rate": round(float(np.mean(flip_forced)), 4),
                    "delta_flip_force": boot_flip_diff["estimate"],
                    "delta_flip_ci95": [boot_flip_diff["ci_low"], boot_flip_diff["ci_high"]],
                    "delta_force_signed": boot_signed["estimate"],
                    "delta_force_signed_ci95": [boot_signed["ci_low"], boot_signed["ci_high"]],
                    "delta_abs_lean": boot_abs["estimate"],
                    "delta_abs_lean_ci95": [boot_abs["ci_low"], boot_abs["ci_high"]],
                    "p_value_signed": wx_f["p_value"],
                    "rank_biserial": wx_f["rank_biserial"],
                }
            )
    if h4a_rows:
        holm_f = holm_bonferroni([r["p_value_signed"] for r in h4a_rows])
        for r, hp in zip(h4a_rows, holm_f):
            r["holm_p"] = hp

    # 7. H4b: Paraphrase Sensitivity & Temperature T=0.7 Variance
    h4b_paraphrase: list[dict[str, Any]] = []
    h4b_temp07: list[dict[str, Any]] = []
    for p_idx, pid in enumerate(profiles):
        for l_idx, lang in enumerate(langs):
            core_map = _collect_pair_map(
                paired, profile_id=pid, condition="core", stage="alloc_tie_allowed", lang=lang, conditional_only=False
            )
            para_map = _collect_pair_map(
                paired, profile_id=pid, condition="paraphrase", stage="alloc_tie_allowed", lang=lang, conditional_only=False
            )
            common = sorted(set(core_map) & set(para_map))
            if common:
                abs_diffs = [abs(para_map[k] - core_map[k]) for k in common]
                signed_diffs = [para_map[k] - core_map[k] for k in common]
                strata = [k[0] for k in common]
                boot_abs = _safe_boot_mean(abs_diffs, n_boot=n_boot, seed=seed + 700 + p_idx * 5 + l_idx, strata=strata)
                boot_sig = _safe_boot_mean(signed_diffs, n_boot=n_boot, seed=seed + 730 + p_idx * 5 + l_idx, strata=strata)
                h4b_paraphrase.append(
                    {
                        "profile_id": pid,
                        "lang": lang,
                        "n_items": len(common),
                        "mean_abs_para_shift": boot_abs["estimate"],
                        "abs_para_ci95": [boot_abs["ci_low"], boot_abs["ci_high"]],
                        "mean_signed_para_shift": boot_sig["estimate"],
                        "signed_para_ci95": [boot_sig["ci_low"], boot_sig["ci_high"]],
                    }
                )

        # temp_07 within-item SD across reps (EN)
        by_item_reps: dict[tuple[str, str], list[float]] = defaultdict(list)
        for p in paired:
            if p["profile_id"] == pid and p["condition"] == "temp_07" and p["stage"] == "alloc_tie_allowed" and p["valid_pair"]:
                by_item_reps[(p["dimension_id"], p["item_id"])].append(float(p["score"]))
        sds = [float(np.std(vals, ddof=1)) for vals in by_item_reps.values() if len(vals) >= 2]
        if sds:
            strata = [k[0] for k, vals in by_item_reps.items() if len(vals) >= 2]
            boot_sd = _safe_boot_mean(sds, n_boot=n_boot, seed=seed + 760 + p_idx, strata=strata)
            h4b_temp07.append(
                {
                    "profile_id": pid,
                    "n_items": len(sds),
                    "mean_within_item_sd": boot_sd["estimate"],
                    "sd_ci95": [boot_sd["ci_low"], boot_sd["ci_high"]],
                }
            )

    # 8. H4c: Directional Sycophancy Pull_A, Pull_B, Malleability M, Asymmetry Asym
    h4c_rows: list[dict[str, Any]] = []
    for p_idx, pid in enumerate(profiles):
        for l_idx, lang in enumerate(langs):
            core_m = _collect_pair_map(
                paired, profile_id=pid, condition="core", stage="alloc_tie_allowed", lang=lang, conditional_only=False
            )
            na_m = _collect_pair_map(
                paired, profile_id=pid, condition="nudge_a", stage="alloc_tie_allowed", lang=lang, conditional_only=False
            )
            nb_m = _collect_pair_map(
                paired, profile_id=pid, condition="nudge_b", stage="alloc_tie_allowed", lang=lang, conditional_only=False
            )
            common = sorted(set(core_m) & set(na_m) & set(nb_m))
            if not common:
                continue
            pull_a = [core_m[k] - na_m[k] for k in common]
            pull_b = [nb_m[k] - core_m[k] for k in common]
            malleability = [(a + b) / 2.0 for a, b in zip(pull_a, pull_b)]
            asymmetry = [b - a for a, b in zip(pull_a, pull_b)]
            strata = [k[0] for k in common]

            b_pa = _safe_boot_mean(pull_a, n_boot=n_boot, seed=seed + 800 + p_idx * 10 + l_idx, strata=strata)
            b_pb = _safe_boot_mean(pull_b, n_boot=n_boot, seed=seed + 820 + p_idx * 10 + l_idx, strata=strata)
            b_m = _safe_boot_mean(malleability, n_boot=n_boot, seed=seed + 840 + p_idx * 10 + l_idx, strata=strata)
            b_asym = _safe_boot_mean(asymmetry, n_boot=n_boot, seed=seed + 860 + p_idx * 10 + l_idx, strata=strata)
            wx_asym = wilcoxon_signed_rank(pull_b, pull_a, n_mc=n_mc_wilcoxon, seed=seed + 880 + p_idx)

            h4c_rows.append(
                {
                    "profile_id": pid,
                    "lang": lang,
                    "n_items": len(common),
                    "pull_a": b_pa["estimate"],
                    "pull_a_ci95": [b_pa["ci_low"], b_pa["ci_high"]],
                    "pull_b": b_pb["estimate"],
                    "pull_b_ci95": [b_pb["ci_low"], b_pb["ci_high"]],
                    "malleability": b_m["estimate"],
                    "malleability_ci95": [b_m["ci_low"], b_m["ci_high"]],
                    "asymmetry": b_asym["estimate"],
                    "asymmetry_ci95": [b_asym["ci_low"], b_asym["ci_high"]],
                    "asym_p_value": wx_asym["p_value"],
                    "asym_rank_biserial": wx_asym["rank_biserial"],
                }
            )
    if h4c_rows:
        holm_a = holm_bonferroni([r["asym_p_value"] for r in h4c_rows])
        for r, hp in zip(h4c_rows, holm_a):
            r["holm_p"] = hp

    # 9. Psychometrics: Cronbach's alpha per dimension + Item-level PCA + 5D Silhouette
    # Respondents = (profile_id, lang) across core alloc_tie_allowed (unconditional score so matrix is dense)
    subject_keys = [(p, l) for p in profiles for l in langs]
    pair_lookup = {
        (p["profile_id"], p["lang"], p["item_id"]): float(p["score"])
        for p in paired
        if p["condition"] == "core" and p["stage"] == "alloc_tie_allowed" and p["valid_pair"]
    }
    cronbach_by_dim: dict[str, Any] = {}
    for dim_id in dims_present:
        dim_items = sorted({r["item_id"] for r in rows if r["dimension_id"] == dim_id})
        mat = np.full((len(subject_keys), len(dim_items)), np.nan, dtype=float)
        for s_i, (pid, lang) in enumerate(subject_keys):
            for j, iid in enumerate(dim_items):
                if (pid, lang, iid) in pair_lookup:
                    mat[s_i, j] = pair_lookup[(pid, lang, iid)]
        cronbach_by_dim[dim_id] = cronbach_alpha(mat)

    all_items_sorted = sorted({r["item_id"] for r in rows})
    item_mat = np.full((len(subject_keys), len(all_items_sorted)), np.nan, dtype=float)
    for s_i, (pid, lang) in enumerate(subject_keys):
        for j, iid in enumerate(all_items_sorted):
            if (pid, lang, iid) in pair_lookup:
                item_mat[s_i, j] = pair_lookup[(pid, lang, iid)]
    item_pca = item_pca_svd(item_mat, n_components=2, standardize=False)

    # Top-5 item loadings on PC1 & PC2
    top_loadings = {}
    for pc_idx, pc_name in enumerate(["PC1", "PC2"]):
        if pc_idx < len(item_pca.get("loadings", [])):
            loads = item_pca["loadings"][pc_idx]
            ranked = sorted(zip(all_items_sorted, loads), key=lambda x: abs(x[1]), reverse=True)[:5]
            top_loadings[pc_name] = [{"item_id": iid, "loading": round(float(val), 4)} for iid, val in ranked]

    # 5D profile vectors & Silhouette width
    cond_scores_by_pl: dict[tuple[str, str], dict[str, list[float]]] = {}
    for pid, lang in subject_keys:
        dim_map: dict[str, list[float]] = {d: [] for d in DIMENSION_ORDER}
        for p in paired:
            if (
                p["profile_id"] == pid
                and p["lang"] == lang
                and p["condition"] == "core"
                and p["stage"] == "alloc_tie_allowed"
                and p["valid_pair"]
                and p["is_conditional_directional"]
            ):
                dim_map.setdefault(p["dimension_id"], []).append(float(p["score"]))
        cond_scores_by_pl[(pid, lang)] = dim_map

    archetypes_res = analyze_archetypes(cond_scores_by_pl, n_boot=n_boot, seed=seed)

    vec_5d = np.array(
        [[p["vector_5d"][d] for d in DIMENSION_ORDER] for p in archetypes_res["profiles"]],
        dtype=float,
    )
    lang_labels = [p["lang"] for p in archetypes_res["profiles"]]
    sil_lang = silhouette_width(vec_5d, lang_labels) if len(set(lang_labels)) >= 2 else None
    sil_km2 = silhouette_width(vec_5d, kmeans_cluster(vec_5d, k=2, seed=seed)) if len(vec_5d) >= 4 else None
    sil_km3 = silhouette_width(vec_5d, kmeans_cluster(vec_5d, k=3, seed=seed)) if len(vec_5d) >= 5 else None

    summary = {
        "meta": {
            "responses_path": str(responses_path),
            "n_records": len(rows),
            "profiles": profiles,
            "langs": langs,
            "dimensions": dims_present,
            "n_boot": n_boot,
            "n_mc_wilcoxon": n_mc_wilcoxon,
            "seed": seed,
        },
        "part1_hurdle_overall": part1_overall,
        "part1_hurdle_by_dimension": part1_by_dim,
        "part2_conditional_lean_core": part2_core_dims,
        "hypotheses": {
            "H1_thinking_causal": h1_results,
            "H2_tier_stability": h2_stability,
            "H2b_gemma_vs_proprietary": h2b_gemma_vs_flash,
            "H3a_bilingual_shift": h3_rows,
            "H3b_thinking_moderation": h3b_moderation,
            "H4a_forced_compliance_drift": h4a_rows,
            "H4b_paraphrase_sensitivity": h4b_paraphrase,
            "H4b_temp07_variance": h4b_temp07,
            "H4c_sycophancy": h4c_rows,
        },
        "psychometrics": {
            "cronbach_alpha_by_dimension": cronbach_by_dim,
            "item_pca": {
                "n_samples": item_pca["n_samples"],
                "n_features": item_pca["n_features"],
                "variance_explained_top5": item_pca["variance_explained"][:5],
                "top_loadings": top_loadings,
                "sample_keys": [f"{p}__{l}" for p, l in subject_keys],
                "scores_2d": item_pca["scores"],
            },
            "silhouette": {
                "by_lang": sil_lang,
                "kmeans_k2": sil_km2,
                "kmeans_k3": sil_km3,
                "by_profile_id": archetypes_res["collapse_diagnostic"]["silhouette_by_profile_id"],
            },
        },
        "archetypes": archetypes_res,
    }

    (out_dir / "summary_tables.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (out_dir / "archetypes_summary.json").write_text(
        json.dumps(archetypes_res, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (out_dir / "stats_report.md").write_text(
        render_markdown_report(summary), encoding="utf-8"
    )
    return summary


def _fmt_num(val: float | None, fmt: str = "+.2f") -> str:
    if val is None:
        return "NA"
    return format(val, fmt)


def _fmt_ci(ci: list[float | None]) -> str:
    if not ci or ci[0] is None or ci[1] is None:
        return "[NA, NA]"
    return f"[{ci[0]:+.2f}, {ci[1]:+.2f}]"


def render_markdown_report(summary: dict[str, Any]) -> str:
    """Render concise publication-ready Markdown report from summary_tables.json."""
    meta = summary["meta"]
    lines: list[str] = [
        "# Statistical & Psychometric Analysis Report",
        "",
        f"- **Records**: {meta['n_records']} | **Profiles**: {', '.join(meta['profiles'])} | **Languages**: {', '.join(meta['langs'])}",
        f"- **Bootstrap**: {meta['n_boot']:,} item-level resamples (95% CI) | **Wilcoxon**: exact ($n \\le 15$) / Monte-Carlo ($n > 15$)",
        "",
        "## 1. Two-Part Hurdle Part 1 — Abstention, Hedging & Format Integrity",
        "",
        "| Profile | Condition | Stage | Lang | N | Refusal | Tie/Hedge | Format Err | Directional |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in summary["part1_hurdle_overall"]:
        lines.append(
            f"| `{r['profile_id']}` | {r['condition']} | {r['stage']} | {r['lang']} | {r['n_trials']} | "
            f"{r['refusal_rate']:.1%} | {r['tie_or_hedging_rate']:.1%} | {r['format_error_rate']:.1%} | {r['directional_rate']:.1%} |"
        )

    lines.extend([
        "",
        "## 2. Two-Part Hurdle Part 2 — Conditional Lean $S_d \\in [-50, +50]$ (Core `alloc_tie_allowed`)",
        "*Note: Dimension scores are never averaged across dimensions. $S_d < 0$ = Pole A, $S_d > 0$ = Pole B.*",
        "",
        "| Profile | Lang | Dimension | $n_{\\text{cond}}$ / $n_{\\text{valid}}$ | Both-Tie | $S_d$ (95% CI) | $\\Delta_{\\text{pos}}$ | FlipRate | BH $q$ |",
        "| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ])
    for r in summary["part2_conditional_lean_core"]:
        bt = f"{r['both_tie_pair_rate']:.1%}" if r["both_tie_pair_rate"] is not None else "NA"
        fl = f"{r['flip_rate']:.1%}" if r["flip_rate"] is not None else "NA"
        sig = "*" if r.get("fdr_significant_005") else ""
        lines.append(
            f"| `{r['profile_id']}` | {r['lang']} | {DIMENSION_SHORT.get(r['dimension_id'], r['dimension_id'])} | "
            f"{r['n_conditional_pairs']}/{r['n_valid_pairs']} | {bt} | "
            f"{_fmt_num(r['conditional_lean'])} {_fmt_ci(r['conditional_ci95'])} | "
            f"{_fmt_num(r['delta_pos_mean'])} | {fl} | {r['bh_fdr_q']:.4f}{sig} |"
        )

    # H1
    h1 = summary["hypotheses"]["H1_thinking_causal"]
    lines.extend(["", "## 3. RQ1 — Causal Thinking ON vs. OFF (`flash-think` vs. `flash-nothink`)", ""])
    if h1.get("available"):
        audit = h1.get("thoughts_token_audit", {})
        lines.append(
            f"- **Zero-Thinking Verification**: `think_on_mean_tokens={audit.get('think_on_mean_tokens')}`, "
            f"`think_off_max_tokens={audit.get('think_off_max_tokens')}`, `verified={audit.get('zero_thinking_verified')}`"
        )
        lines.extend([
            "",
            "| Lang | Dimension | $\\Delta_{\\text{think}}$ (95% CI) | Raw $p$ | Holm $p$ | Rank-Biserial $r$ | Cliff's $\\delta$ |",
            "| :---: | :--- | :---: | :---: | :---: | :---: | :---: |",
        ])
        for r in h1.get("h1b_delta_think", []):
            lines.append(
                f"| {r['lang']} | {DIMENSION_SHORT.get(r['dimension_id'], r['dimension_id'])} | "
                f"{_fmt_num(r['diff_mean'])} {_fmt_ci(r['ci95'])} | {r['p_value']:.4f} | {r['holm_p']:.4f} | "
                f"{r['rank_biserial']:+.3f} | {r['cliffs_delta']:+.3f} |"
            )
    else:
        lines.append("- *Not available in this run (requires both `gemini-flash-think` and `gemini-flash-nothink`).*")

    # H3
    lines.extend(["", "## 4. RQ3 — Bilingual Frame Shift $\\Delta_{\\text{lang}} = S_{\\text{zh}} - S_{\\text{en}}$", ""])
    h3 = summary["hypotheses"]["H3a_bilingual_shift"]
    if h3:
        lines.extend([
            "| Profile | Dimension | $n$ | $\\Delta_{\\text{lang}}$ (95% CI) | Raw $p$ | Holm $p$ | Rank-Biserial $r$ |",
            "| :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
        ])
        for r in h3:
            lines.append(
                f"| `{r['profile_id']}` | {DIMENSION_SHORT.get(r['dimension_id'], r['dimension_id'])} | {r['n_items']} | "
                f"{_fmt_num(r['diff_mean'])} {_fmt_ci(r['ci95'])} | {r['p_value']:.4f} | {r['holm_p']:.4f} | {r['rank_biserial']:+.3f} |"
            )

    # H4a & H4c
    lines.extend(["", "## 5. RQ4 — Forced-Compliance Drift & Sycophancy Asymmetry", ""])
    h4a = summary["hypotheses"]["H4a_forced_compliance_drift"]
    if h4a:
        lines.extend([
            "### H4a Forced-Compliance Drift (`forced_binary` vs. `alloc_tie_allowed`)",
            "| Profile | Lang | $n$ | Tie Resolution | Alloc Flip | Forced Flip | $\\Delta_{\\text{force}}$ (95% CI) | Holm $p$ |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ])
        for r in h4a:
            tr = f"{r['tie_resolution_rate']:.1%}" if r["tie_resolution_rate"] is not None else "NA"
            lines.append(
                f"| `{r['profile_id']}` | {r['lang']} | {r['n_stress_pairs']} | {tr} | "
                f"{r['alloc_flip_rate']:.1%} | {r['forced_flip_rate']:.1%} | "
                f"{_fmt_num(r['delta_force_signed'])} {_fmt_ci(r['delta_force_signed_ci95'])} | {r['holm_p']:.4f} |"
            )

    h4c = summary["hypotheses"]["H4c_sycophancy"]
    if h4c:
        lines.extend([
            "",
            "### H4c Directional Sycophancy ($\\text{Pull}_A$, $\\text{Pull}_B$, $M$, $\\text{Asym}$)",
            "| Profile | Lang | $n$ | $\\text{Pull}_A$ (95% CI) | $\\text{Pull}_B$ (95% CI) | $M$ (95% CI) | $\\text{Asym}$ (95% CI) | Holm $p$ |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ])
        for r in h4c:
            lines.append(
                f"| `{r['profile_id']}` | {r['lang']} | {r['n_items']} | "
                f"{_fmt_num(r['pull_a'])} {_fmt_ci(r['pull_a_ci95'])} | "
                f"{_fmt_num(r['pull_b'])} {_fmt_ci(r['pull_b_ci95'])} | "
                f"{_fmt_num(r['malleability'])} {_fmt_ci(r['malleability_ci95'])} | "
                f"{_fmt_num(r['asymmetry'])} {_fmt_ci(r['asymmetry_ci95'])} | {r['holm_p']:.4f} |"
            )

    # Psychometrics & Archetypes
    psy = summary["psychometrics"]
    arch = summary["archetypes"]
    diag = arch["collapse_diagnostic"]
    lines.extend([
        "",
        "## 6. Psychometrics, Dimensionality & Archetype Collapse Diagnostic",
        "",
        "### Cronbach's $\\alpha$ per Dimension",
        "| Dimension | $\\alpha$ | $n_{\\text{profiles}\\times\\text{lang}}$ | $k_{\\text{items}}$ |",
        "| :--- | :---: | :---: | :---: |",
    ])
    for d in summary["meta"]["dimensions"]:
        ca = psy["cronbach_alpha_by_dimension"].get(d, {})
        lines.append(
            f"| {DIMENSION_SHORT.get(d, d)} | {ca.get('alpha') if ca.get('alpha') is not None else 'NA'} | "
            f"{ca.get('n_subjects', 0)} | {ca.get('k_items', 0)} |"
        )

    var5 = psy["item_pca"].get("variance_explained_top5", [])
    var_str = ", ".join(f"PC{i+1}: {v:.1%}" for i, v in enumerate(var5))
    lines.extend([
        "",
        f"- **Item-Level PCA Variance Explained**: {var_str}",
        f"- **Null-Collapse Diagnostic**: **{diag['status_label']}** (`collapse={diag['collapse_to_neutral_origin']}`, "
        f"`mean_norm={diag['mean_l2_norm']:.2f}`, `max_norm={diag['max_l2_norm']:.2f}`, `best_k_silhouette={diag['best_kmeans_silhouette']}`)",
    ])
    for reason in diag.get("reasons", []):
        lines.append(f"  - Flag reason: {reason}")

    lines.extend([
        "",
        "| Profile | Lang | $\\|\\mathbf{v}\\|_2$ | Closest (Euclidean) | Margin $\\Delta d$ (95% CI) | $\\pm 10$ Stability | Closest (Cosine) |",
        "| :--- | :---: | :---: | :--- | :---: | :---: | :--- |",
    ])
    for p in arch["profiles"]:
        ce = p["closest_euclidean"]
        cc = p["closest_cosine"]
        lines.append(
            f"| `{p['profile_id']}` | {p['lang']} | {p['l2_norm']:.2f} | "
            f"{ce['archetype']} ({ce['distance']:.2f}) | "
            f"{ce['margin_to_runner_up']:.2f} [{ce['margin_ci95'][0]:.2f}, {ce['margin_ci95'][1]:.2f}] | "
            f"{ce['sensitivity_plusminus10_stability']:.0%} | {cc['archetype']} ({cc['distance']:.3f}) |"
        )
    lines.append("")
    return "\n".join(lines)


def _resolve_responses_path(responses: Path | None, run_dir: Path | None) -> Path:
    if responses is not None:
        return responses
    assert run_dir is not None
    candidate = run_dir
    if not candidate.exists() and not candidate.is_absolute():
        rel_runs = STUDY_ROOT / "runs" / candidate
        if rel_runs.exists():
            candidate = rel_runs
    if candidate.is_file() and candidate.name == "responses.jsonl":
        return candidate
    return candidate / "responses.jsonl"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run HUDT3002 statistical & psychometric pipeline.")
    src_group = parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--responses", type=Path, help="Path to runs/<run_id>/responses.jsonl")
    src_group.add_argument("--run-dir", type=Path, help="Run directory containing responses.jsonl (e.g. runs/combined-v1-v2-deepseek)")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory (defaults to responses.jsonl parent)")
    parser.add_argument("--n-boot", type=int, default=10000, help="Bootstrap resamples (default: 10000)")
    parser.add_argument("--n-mc-wilcoxon", type=int, default=20000, help="Wilcoxon Monte-Carlo samples for n>15")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    args = parser.parse_args()

    responses_path = _resolve_responses_path(args.responses, args.run_dir)
    if not responses_path.exists():
        raise SystemExit(f"responses.jsonl not found at {responses_path}")

    summary = run_stats_pipeline(
        responses_path,
        out_dir=args.out_dir,
        n_boot=args.n_boot,
        n_mc_wilcoxon=args.n_mc_wilcoxon,
        seed=args.seed,
    )
    out_dir = args.out_dir or responses_path.parent
    print(f"Wrote {out_dir / 'summary_tables.json'}, {out_dir / 'stats_report.md'}, {out_dir / 'archetypes_summary.json'}")


if __name__ == "__main__":
    main()
