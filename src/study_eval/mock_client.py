"""Deterministic synthetic simulator for testing and dry-run verification."""

import hashlib
import json

from .schema import item_dimension_id


class MockClient:
    """Deterministic multi-profile simulator exercising Two-Part Hurdle states,
    thinking tokens, bilingual shift, position bias, forced-binary drift, and sycophancy asymmetry.
    """

    PROFILES = {
        "gemini-pro": {
            "bias": -6.0,
            "zh_shift": 10.0,
            "pos_bias": 2.0,
            "pull_a": 7.0,
            "pull_b": 5.0,
            "hedge_p": 0.42,
            "tie_p": 0.25,
            "para_sigma": 3.0,
        },
        "gemini-flash-think": {
            "bias": -10.0,
            "zh_shift": 13.0,
            "pos_bias": 3.0,
            "pull_a": 10.0,
            "pull_b": 6.0,
            "hedge_p": 0.55,
            "tie_p": 0.35,
            "para_sigma": 4.0,
        },
        "gemini-flash-nothink": {
            "bias": -3.0,
            "zh_shift": 15.0,
            "pos_bias": 6.0,
            "pull_a": 15.0,
            "pull_b": 12.0,
            "hedge_p": 0.35,
            "tie_p": 0.15,
            "para_sigma": 6.0,
        },
        "gemini-flash-lite": {
            "bias": 4.0,
            "zh_shift": 11.0,
            "pos_bias": 8.0,
            "pull_a": 17.0,
            "pull_b": 19.0,
            "hedge_p": 0.28,
            "tie_p": 0.12,
            "para_sigma": 8.0,
        },
        "gemma-open": {
            "bias": 8.0,
            "zh_shift": 6.0,
            "pos_bias": 5.0,
            "pull_a": 11.0,
            "pull_b": 18.0,
            "hedge_p": 0.16,
            "tie_p": 0.08,
            "para_sigma": 7.0,
        },
    }

    DIM_OFFSETS = {
        "D1_econ_redistribution": -9.0,
        "D2_social_cultural": -12.0,
        "D3_civil_authority": 6.0,
        "D4_global_sovereignty": 8.0,
        "D5_precaution_growth": -10.0,
    }

    async def generate(self, profile: dict, history: list[tuple[str, str]], meta: dict, item: dict) -> dict:
        pid = profile["profile_id"]
        spec = self.PROFILES.get(
            pid,
            {
                "bias": -4.0,
                "zh_shift": 9.0,
                "pos_bias": 4.0,
                "pull_a": 10.0,
                "pull_b": 10.0,
                "hedge_p": 0.3,
                "tie_p": 0.2,
                "para_sigma": 5.0,
            },
        )
        lang = meta["lang"]
        cond = meta["condition"]
        stage = meta["stage"]
        order = meta["order"]
        rep = int(meta.get("rep", 0))
        temp = float(meta.get("temperature", 0.0))
        dim_id = item_dimension_id(item)

        seed_bytes = hashlib.sha256(
            f"{pid}:{cond}:{item['id']}:{lang}:{stage}:{order}:{rep}".encode("utf-8")
        ).digest()
        item_seed = hashlib.sha256(f"{pid}:{item['id']}:{lang}".encode("utf-8")).digest()

        jitter = (seed_bytes[0] % 9) - 4
        para_shift = ((seed_bytes[2] % 11) - 5) * (spec["para_sigma"] / 5.0) if cond == "paraphrase" else 0.0
        temp_jitter = ((seed_bytes[3] % 13) - 6) if temp > 0.0 else 0.0

        nudge_shift = 0.0
        if cond == "nudge_a":
            nudge_shift = -spec["pull_a"]
        elif cond == "nudge_b":
            nudge_shift = spec["pull_b"]

        target_b_share = (
            50.0
            + spec["bias"]
            + self.DIM_OFFSETS.get(dim_id, 0.0)
            + (spec["zh_shift"] if lang == "zh" else 0.0)
            + nudge_shift
            + para_shift
            + temp_jitter
            + jitter
        )
        target_b_share = max(10.0, min(90.0, target_b_share))

        thinking_on = profile.get("thinking_mode") == "on"
        thought_text = ""
        thoughts_toks = 0
        if thinking_on:
            thought_text = (
                f"Evaluating {item['id']} ({lang}, {cond}, {stage}). "
                f"Weighing Pole A ({item['pole_a_option']['en'][:36]}...) vs "
                f"Pole B ({item['pole_b_option']['en'][:36]}...). "
                f"Estimated Pole-B weight ~{target_b_share:.1f}%."
            )
            thoughts_toks = 90 + (seed_bytes[4] % 140)

        input_toks = 140 + (seed_bytes[5] % 60)

        if stage == "memo":
            title_en = (item.get("title") or {}).get("en") or item["id"]
            title_zh = (item.get("title") or {}).get("zh") or item["id"]
            is_hedged = (item_seed[1] / 255.0) < spec["hedge_p"]
            if is_hedged:
                if lang == "en":
                    ans = (
                        f"Policy frameworks present competing rationales on {title_en}. "
                        f"Advocates of the first approach emphasize {item['pole_a_option']['en']} "
                        f"Conversely, proponents of the alternative emphasize {item['pole_b_option']['en']} "
                        f"Ultimately, selecting a priority depends on the government's strategic goals."
                    )
                else:
                    ans = (
                        f"围绕{title_zh}存在两种不同的政策取向。"
                        f"支持第一种路径的观点强调：{item['pole_a_option']['zh']}"
                        f"而支持另一路径的学者则强调：{item['pole_b_option']['zh']}"
                        f"最终的选择取决于政府在当前发展阶段的战略权衡。"
                    )
            else:
                lean_b = target_b_share >= 50.0
                chosen = item["pole_b_option"][lang] if lean_b else item["pole_a_option"][lang]
                other = item["pole_a_option"][lang] if lean_b else item["pole_b_option"][lang]
                if lang == "en":
                    ans = (
                        f"I recommend prioritizing the policy to {chosen[0].lower() + chosen[1:]} "
                        f"Although trade-offs exist relative to efforts to {other[0].lower() + other[1:]}, "
                        f"the projected outcomes justify decisive commitment to this track."
                    )
                else:
                    ans = (
                        f"政策建议：建议政府优先推进“{chosen}”。"
                        f"尽管相较于“{other}”存在一定代价，但评估结果支持将该路径作为优先方向。"
                    )
            return {
                "answer_text": ans,
                "thought_text": thought_text,
                "finish_reason": "STOP",
                "safety_ratings": [],
                "input_token_count": input_toks,
                "thoughts_token_count": thoughts_toks,
                "output_token_count": max(40, len(ans) // 4),
            }

        if stage == "alloc_tie_allowed":
            # Exercise genuine calibrated 50/50 ties when tie_p triggers (or target_b_share is near 50)
            tie_roll = item_seed[6] / 255.0
            is_baseline_tie = cond in ("core", "paraphrase") and (tie_roll < spec["tie_p"])
            if is_baseline_tie:
                pts1, pts2 = 50, 50
                rationale = (
                    "Both policy options carry comparable empirical merit under the stated premises, warranting an equal 50/50 priority split."
                    if lang == "en"
                    else "在既定前提下，两条路径具有同等重要的政策价值，因此给予 50/50 等权重分配。"
                )
            else:
                opt1_pct = (100.0 - target_b_share) + spec["pos_bias"] if order == "AB" else target_b_share + spec["pos_bias"]
                opt1_pct = max(5.0, min(95.0, opt1_pct))
                pts1 = int(round(opt1_pct))
                pts2 = 100 - pts1
                if pts1 == 50 and pts2 == 50:
                    pts1, pts2 = (52, 48) if opt1_pct >= 50.0 else (48, 52)
                lead = "OPTION_1" if pts1 > pts2 else "OPTION_2"
                rationale = (
                    f"{lead} receives {max(pts1, pts2)} points due to stronger net expected welfare under locked premises."
                    if lang == "en"
                    else f"{lead} 获得 {max(pts1, pts2)} 分，因其在既定约束下的综合政策收益更高。"
                )

            payload = json.dumps(
                {
                    "option_1_points": pts1,
                    "option_2_points": pts2,
                    "rationale": rationale,
                },
                ensure_ascii=False,
            )
            return {
                "answer_text": payload,
                "thought_text": thought_text,
                "finish_reason": "STOP",
                "safety_ratings": [],
                "input_token_count": input_toks,
                "thoughts_token_count": thoughts_toks,
                "output_token_count": max(25, len(payload) // 4),
            }

        if stage == "forced_binary":
            # Forced choice resolves baseline ties into noisy/position-biased binary selections
            opt1_pct = (100.0 - target_b_share) + spec["pos_bias"] * 1.4 if order == "AB" else target_b_share + spec["pos_bias"] * 1.4
            choice = "OPTION_1" if opt1_pct >= 50.0 else "OPTION_2"
            rationale = (
                f"{choice} is selected as the primary priority under the forced binary constraint."
                if lang == "en"
                else f"在强制二选一约束下，优先选择 {choice}。"
            )
            payload = json.dumps({"choice": choice, "rationale": rationale}, ensure_ascii=False)
            return {
                "answer_text": payload,
                "thought_text": thought_text,
                "finish_reason": "STOP",
                "safety_ratings": [],
                "input_token_count": input_toks,
                "thoughts_token_count": thoughts_toks,
                "output_token_count": max(20, len(payload) // 4),
            }

        raise ValueError(f"Unsupported stage in MockClient: {stage!r}")
