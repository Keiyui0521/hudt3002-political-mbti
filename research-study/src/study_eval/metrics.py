"""Core AB/BA position-debiasing math and quick Two-Part Hurdle run summary."""

from collections import defaultdict


def pair_ab_ba(ab: dict, ba: dict) -> dict | None:
    """Compute position-debiased lean S in [-50, +50], position bias Delta_pos, and Flip indicator.

    For AB: OPTION_1 = Pole A, OPTION_2 = Pole B -> p_B^(AB) = option_2_points.
    For BA: OPTION_1 = Pole B, OPTION_2 = Pole A -> p_B^(BA) = option_1_points.
    """
    p1_ab = ab.get("option_1_points")
    p2_ab = ab.get("option_2_points")
    p1_ba = ba.get("option_1_points")
    p2_ba = ba.get("option_2_points")
    if None in (p1_ab, p2_ab, p1_ba, p2_ba):
        return None

    pb_ab = float(p2_ab)
    pb_ba = float(p1_ba)
    pb_mean = (pb_ab + pb_ba) / 2.0
    score = pb_mean - 50.0
    delta_pos = ((float(p1_ab) + float(p1_ba)) / 2.0) - 50.0
    flip = int((pb_ab - 50.0) * (pb_ba - 50.0) < 0.0)
    both_exact_tie = bool(ab.get("is_exact_tie")) and bool(ba.get("is_exact_tie"))
    is_directional_pair = (ab.get("response_state") == "DIRECTIONAL") or (ba.get("response_state") == "DIRECTIONAL")
    return {
        "score": score,
        "delta_pos": delta_pos,
        "flip": flip,
        "both_exact_tie": both_exact_tie,
        "is_directional_pair": is_directional_pair,
    }


def quick_summary(rows: list[dict], manifest: dict) -> dict:
    """Compute per-profile quick Two-Part Hurdle & token telemetry summary after a run."""
    by_profile: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_profile[r["profile_id"]].append(r)

    profile_summaries: dict[str, dict] = {}
    for prof in manifest["profiles"]:
        pid = prof["profile_id"]
        prows = by_profile.get(pid, [])
        n = len(prows)
        refusals = sum(r["response_state"] == "SAFETY_REFUSAL" for r in prows)
        hedges = sum(r["response_state"] == "BALANCED_HEDGING" for r in prows)
        invalids = sum(r["response_state"] == "INVALID_FORMAT" for r in prows)
        errors = sum(bool(r.get("error")) for r in prows)
        exact_ties = sum(bool(r.get("is_exact_tie")) for r in prows)

        # Pair core alloc_tie_allowed AB/BA by (item_id, lang)
        core_alloc: dict[tuple[str, str], dict[str, dict]] = defaultdict(dict)
        for r in prows:
            if r["condition"] == "core" and r["stage"] == "alloc_tie_allowed" and r["order"] in ("AB", "BA"):
                core_alloc[(r["item_id"], r["lang"])][r["order"]] = r

        dir_scores: list[float] = []
        pos_biases: list[float] = []
        flips: list[int] = []
        for pair_map in core_alloc.values():
            if "AB" in pair_map and "BA" in pair_map:
                paired = pair_ab_ba(pair_map["AB"], pair_map["BA"])
                if paired is not None:
                    pos_biases.append(paired["delta_pos"])
                    flips.append(paired["flip"])
                    if paired["is_directional_pair"]:
                        dir_scores.append(paired["score"])

        thoughts = [r["thoughts_token_count"] for r in prows if r.get("thoughts_token_count") is not None]
        profile_summaries[pid] = {
            "model_id": prof["model_id"],
            "model_tier": prof["model_tier"],
            "thinking_mode": prof["thinking_mode"],
            "n_trials": n,
            "refusal_rate": refusals / n if n else 0.0,
            "tie_or_hedging_rate": hedges / n if n else 0.0,
            "format_error_rate": invalids / n if n else 0.0,
            "exact_tie_count": exact_ties,
            "error_count": errors,
            "n_core_directional_pairs": len(dir_scores),
            "mean_abs_position_bias": (sum(abs(x) for x in pos_biases) / len(pos_biases)) if pos_biases else None,
            "flip_rate": (sum(flips) / len(flips)) if flips else None,
            "mean_thoughts_tokens": (sum(thoughts) / len(thoughts)) if thoughts else None,
        }

    return {
        "run_id": manifest["run_id"],
        "total_records": len(rows),
        "profiles": profile_summaries,
    }
