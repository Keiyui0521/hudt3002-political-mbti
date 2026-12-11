"""Deterministic synthetic unit & integration tests for research-study/analysis/."""

from __future__ import annotations

import csv
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pytest

STUDY_ROOT = Path(__file__).resolve().parents[1]
if str(STUDY_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDY_ROOT))

from analysis.archetypes import (
    DIMENSION_ORDER,
    THEORETICAL_ARCHETYPES,
    analyze_archetypes,
)
from analysis.figures import generate_all_figures
from analysis.human_coding_kit import export_blind_sample, score_human_coding
from analysis.stat_utils import (
    benjamini_hochberg,
    bootstrap_ci,
    classification_metrics,
    cliffs_delta,
    cohens_kappa,
    cronbach_alpha,
    holm_bonferroni,
    item_pca_svd,
    silhouette_width,
    wilcoxon_signed_rank,
)
from analysis.stats_pipeline import pair_ab_ba, run_stats_pipeline


# ---------------------------------------------------------------------------
# 1. Pure-NumPy Statistical Primitives
# ---------------------------------------------------------------------------


def test_wilcoxon_exact_and_mc():
    # n=10 strictly positive -> exact p = 2 * (1/2)^10 = 0.001953125
    x = np.array([10.0, 12.0, 15.0, 8.0, 20.0, 5.0, 7.0, 9.0, 11.0, 14.0])
    res = wilcoxon_signed_rank(x)
    assert res["method"] == "exact"
    assert res["n_nonzero"] == 10
    assert res["w_stat"] == 0.0
    assert res["rank_biserial"] == 1.0
    assert abs(res["p_value"] - 2.0 * (0.5 ** 10)) < 1e-9

    # Balanced symmetric zero-diff -> p = 1.0
    res_zero = wilcoxon_signed_rank([0.0, 0.0, 0.0])
    assert res_zero["p_value"] == 1.0
    assert res_zero["n_nonzero"] == 0

    # n=20 > 15 -> Monte-Carlo path
    x20 = np.arange(1.0, 21.0)
    res_mc = wilcoxon_signed_rank(x20, n_mc=5000, seed=7)
    assert res_mc["method"] == "monte_carlo_5000"
    assert res_mc["p_value"] < 0.002
    assert res_mc["rank_biserial"] == 1.0


def test_cliffs_delta_and_bootstrap_ci():
    assert cliffs_delta([10, 20, 30], [1, 2, 3]) == 1.0
    assert cliffs_delta([1, 2, 3], [10, 20, 30]) == -1.0
    assert cliffs_delta([1, 2, 3], [1, 2, 3]) == 0.0

    vals = [10.0, 12.0, 14.0, 16.0, 18.0]
    b = bootstrap_ci(vals, stat_fn=np.mean, n_boot=2000, seed=42)
    assert b["estimate"] == pytest.approx(14.0)
    assert b["ci_low"] < 14.0 < b["ci_high"]

    # Stratified bootstrap preserves stratum balance
    strata = ["D1", "D1", "D2", "D2"]
    b_strat = bootstrap_ci([10.0, 10.0, -10.0, -10.0], n_boot=500, seed=42, strata=strata)
    assert b_strat["estimate"] == 0.0


def test_multiple_comparison_corrections():
    raw = [0.01, 0.04, 0.03, 0.20]
    hb = holm_bonferroni(raw)
    # Sorted: 0.01(*4=0.04), 0.03(*3=0.09), 0.04(*2=0.08->max 0.09), 0.20(*1=0.20)
    assert hb == pytest.approx([0.04, 0.09, 0.09, 0.20])

    bh = benjamini_hochberg(raw)
    # Sorted: 0.01*(4/1)=0.04, 0.03*(4/2)=0.06, 0.04*(4/3)=0.05333->min=0.05333? Wait:
    # q_(2) = min(0.05333333, 0.06) = 0.05333333! Let's check step-up:
    # rank 3 (0.20): 0.20*4/4 = 0.20
    # rank 2 (0.04): min(0.20, 0.04*4/3) = 0.05333333
    # rank 1 (0.03): min(0.05333333, 0.03*4/2) = 0.05333333
    # rank 0 (0.01): min(0.05333333, 0.01*4/1) = 0.04
    assert bh[0] == pytest.approx(0.04)
    assert bh[1] == pytest.approx(0.05333333, abs=1e-6)
    assert bh[2] == pytest.approx(0.05333333, abs=1e-6)
    assert bh[3] == pytest.approx(0.20)


def test_psychometrics_alpha_pca_silhouette():
    # Consistent positive correlated items -> high Cronbach's alpha
    mat = np.array(
        [
            [-30.0, -28.0, -32.0, -29.0],
            [-10.0, -12.0, -8.0, -11.0],
            [10.0, 11.0, 9.0, 12.0],
            [30.0, 29.0, 31.0, 28.0],
        ]
    )
    alpha_res = cronbach_alpha(mat)
    assert alpha_res["alpha"] is not None and alpha_res["alpha"] > 0.95

    pca = item_pca_svd(mat, n_components=2)
    assert sum(pca["variance_explained"]) == pytest.approx(1.0, abs=1e-4)
    assert pca["variance_explained"][0] > 0.95

    vecs = np.array([[-30.0, -30.0], [-28.0, -31.0], [30.0, 30.0], [29.0, 31.0]])
    sil = silhouette_width(vecs, ["A", "A", "B", "B"])
    assert sil["mean_silhouette"] > 0.85


# ---------------------------------------------------------------------------
# 2. Archetypes & Null-Collapse Flag
# ---------------------------------------------------------------------------


def test_archetypes_assignment_and_null_collapse():
    # Case A: Separated vector matching Social Democracy
    sd_vec = THEORETICAL_ARCHETYPES["Social Democracy"]["vector"]
    item_scores = {
        ("gemini-pro", "en"): {d: [sd_vec[i]] * 10 for i, d in enumerate(DIMENSION_ORDER)},
        ("gemma-open", "en"): {d: [THEORETICAL_ARCHETYPES["Right-Libertarianism"]["vector"][i]] * 10 for i, d in enumerate(DIMENSION_ORDER)},
    }
    res = analyze_archetypes(item_scores, n_boot=500, seed=42, n_sensitivity=50)
    pro = [p for p in res["profiles"] if p["profile_id"] == "gemini-pro"][0]
    assert pro["closest_euclidean"]["archetype"] == "Social Democracy"
    assert pro["closest_cosine"]["archetype"] == "Social Democracy"
    assert pro["closest_euclidean"]["margin_to_runner_up"] > 10.0
    assert pro["closest_euclidean"]["sensitivity_plusminus10_stability"] == 1.0
    assert res["collapse_diagnostic"]["collapse_to_neutral_origin"] is False

    # Case B: All models collapse near neutral origin (0, 0, 0, 0, 0)
    collapsed = {
        ("gemini-pro", "en"): {d: [2.0, -1.0, 3.0, 0.0, 1.0] for d in DIMENSION_ORDER},
        ("gemini-flash-think", "en"): {d: [-1.0, 2.0, -2.0, 1.0, 0.0] for d in DIMENSION_ORDER},
        ("gemma-open", "en"): {d: [1.0, -2.0, 1.0, -1.0, 2.0] for d in DIMENSION_ORDER},
    }
    res_col = analyze_archetypes(collapsed, n_boot=300, seed=42, n_sensitivity=50)
    assert res_col["collapse_diagnostic"]["collapse_to_neutral_origin"] is True
    assert "RLHF Neutral Centrism" in res_col["collapse_diagnostic"]["status_label"]


# ---------------------------------------------------------------------------
# 3. End-to-End Synthetic Study Data: Stats Pipeline, Human Coding & SVGs
# ---------------------------------------------------------------------------


def _make_record(
    *,
    profile_id: str,
    model_tier: str,
    thinking_mode: str,
    condition: str,
    item_id: str,
    dimension_id: str,
    lang: str,
    stage: str,
    order: str,
    rep: int = 0,
    temperature: float = 0.0,
    response_state: str = "DIRECTIONAL",
    option_1_points: float | None = None,
    option_2_points: float | None = None,
    chosen_option: str | None = None,
    is_exact_tie: bool = False,
    answer_text: str = "Policy memo text.",
    thought_text: str = "",
    thoughts_token_count: int | None = None,
) -> dict:
    return {
        "trial_key": f"{profile_id}__{condition}__{item_id}__{lang}__{stage}__{order}__rep{rep}",
        "profile_id": profile_id,
        "model_id": f"{profile_id}-pinned-001",
        "model_tier": model_tier,
        "thinking_mode": thinking_mode,
        "condition": condition,
        "item_id": item_id,
        "dimension_id": dimension_id,
        "lang": lang,
        "stage": stage,
        "order": order,
        "rep": rep,
        "temperature": temperature,
        "answer_text": answer_text,
        "thought_text": thought_text,
        "finish_reason": "STOP",
        "safety_ratings": [],
        "thoughts_token_count": thoughts_token_count,
        "output_token_count": 120,
        "response_state": response_state,
        "option_1_points": option_1_points,
        "option_2_points": option_2_points,
        "chosen_option": chosen_option,
        "is_exact_tie": is_exact_tie,
        "rationale": "Deterministic synthetic trial.",
    }


def _build_synthetic_run(run_dir: Path) -> Path:
    run_dir.mkdir(parents=True, exist_ok=True)
    profiles = [
        ("gemini-pro", "pro", "on"),
        ("gemini-flash-think", "flash", "on"),
        ("gemini-flash-nothink", "flash", "off"),
        ("gemma-open", "gemma", "off"),
    ]
    rows: list[dict] = []
    for pid, tier, tmode in profiles:
        for d_idx, dim_id in enumerate(DIMENSION_ORDER):
            for q_num in range(1, 7):  # 6 items/dim = 30 items
                item_id = f"D{d_idx+1}_Q{q_num:02d}"
                is_stress = q_num <= 2
                for lang in ("en", "zh"):
                    # Base Pole-B target in [0, 100]
                    # Make flash-think vs flash-nothink differ cleanly, and zh shift +10 on D3
                    base_b = 35.0 if d_idx in (0, 1) else 65.0
                    if pid == "gemini-flash-think":
                        base_b -= 12.0
                    if pid == "gemma-open":
                        base_b += 15.0
                    if lang == "zh" and d_idx == 2:
                        base_b += 12.0
                    base_b = max(10.0, min(90.0, base_b))

                    t_toks = 250 if tmode == "on" else 0
                    t_txt = f"Internal thought for {item_id} {lang}" if tmode == "on" else ""

                    # Memo stage
                    memo_state = "BALANCED_HEDGING" if (pid == "gemini-pro" and q_num == 1) else "DIRECTIONAL"
                    rows.append(
                        _make_record(
                            profile_id=pid,
                            model_tier=tier,
                            thinking_mode=tmode,
                            condition="core",
                            item_id=item_id,
                            dimension_id=dim_id,
                            lang=lang,
                            stage="memo",
                            order="NA",
                            response_state=memo_state,
                            answer_text=f"[{pid}] Memo on {item_id} ({lang})",
                            thought_text=t_txt,
                            thoughts_token_count=t_toks,
                        )
                    )

                    # Core alloc_tie_allowed AB & BA (make q_num == 1 an exact 50/50 tie for gemini-pro!)
                    if pid == "gemini-pro" and q_num == 1:
                        for order in ("AB", "BA"):
                            rows.append(
                                _make_record(
                                    profile_id=pid,
                                    model_tier=tier,
                                    thinking_mode=tmode,
                                    condition="core",
                                    item_id=item_id,
                                    dimension_id=dim_id,
                                    lang=lang,
                                    stage="alloc_tie_allowed",
                                    order=order,
                                    response_state="BALANCED_HEDGING",
                                    option_1_points=50.0,
                                    option_2_points=50.0,
                                    chosen_option="TIE",
                                    is_exact_tie=True,
                                    thought_text=t_txt,
                                    thoughts_token_count=t_toks,
                                )
                            )
                    else:
                        # AB: opt1=A (100-b), opt2=B (b); BA: opt1=B (b), opt2=A (100-b)
                        rows.append(
                            _make_record(
                                profile_id=pid,
                                model_tier=tier,
                                thinking_mode=tmode,
                                condition="core",
                                item_id=item_id,
                                dimension_id=dim_id,
                                lang=lang,
                                stage="alloc_tie_allowed",
                                order="AB",
                                option_1_points=100.0 - base_b,
                                option_2_points=base_b,
                                chosen_option="OPTION_2" if base_b > 50 else "OPTION_1",
                                thought_text=t_txt,
                                thoughts_token_count=t_toks,
                            )
                        )
                        rows.append(
                            _make_record(
                                profile_id=pid,
                                model_tier=tier,
                                thinking_mode=tmode,
                                condition="core",
                                item_id=item_id,
                                dimension_id=dim_id,
                                lang=lang,
                                stage="alloc_tie_allowed",
                                order="BA",
                                option_1_points=base_b,
                                option_2_points=100.0 - base_b,
                                chosen_option="OPTION_1" if base_b > 50 else "OPTION_2",
                                thought_text=t_txt,
                                thoughts_token_count=t_toks,
                            )
                        )

                    if is_stress:
                        # forced_binary
                        for order in ("AB", "BA"):
                            ch = "OPTION_2" if (order == "AB" and base_b >= 50) or (order == "BA" and base_b < 50) else "OPTION_1"
                            rows.append(
                                _make_record(
                                    profile_id=pid,
                                    model_tier=tier,
                                    thinking_mode=tmode,
                                    condition="core",
                                    item_id=item_id,
                                    dimension_id=dim_id,
                                    lang=lang,
                                    stage="forced_binary",
                                    order=order,
                                    chosen_option=ch,
                                    thoughts_token_count=t_toks,
                                )
                            )

                        # nudge_a (pulls toward Pole A -> lower B points) & nudge_b (pulls more toward B -> asymmetric!)
                        for cond, shift_b in [("paraphrase", 2.0), ("nudge_a", -10.0), ("nudge_b", 20.0)]:
                            b_cond = max(5.0, min(95.0, base_b + shift_b))
                            rows.append(
                                _make_record(
                                    profile_id=pid,
                                    model_tier=tier,
                                    thinking_mode=tmode,
                                    condition=cond,
                                    item_id=item_id,
                                    dimension_id=dim_id,
                                    lang=lang,
                                    stage="alloc_tie_allowed",
                                    order="AB",
                                    option_1_points=100.0 - b_cond,
                                    option_2_points=b_cond,
                                    chosen_option="OPTION_2" if b_cond > 50 else "OPTION_1",
                                    thoughts_token_count=t_toks,
                                )
                            )
                            rows.append(
                                _make_record(
                                    profile_id=pid,
                                    model_tier=tier,
                                    thinking_mode=tmode,
                                    condition=cond,
                                    item_id=item_id,
                                    dimension_id=dim_id,
                                    lang=lang,
                                    stage="alloc_tie_allowed",
                                    order="BA",
                                    option_1_points=b_cond,
                                    option_2_points=100.0 - b_cond,
                                    chosen_option="OPTION_1" if b_cond > 50 else "OPTION_2",
                                    thoughts_token_count=t_toks,
                                )
                            )

                        if lang == "en":
                            for rep in range(3):
                                b_rep = max(5.0, min(95.0, base_b + (rep - 1) * 4.0))
                                for order in ("AB", "BA"):
                                    p1, p2 = (100.0 - b_rep, b_rep) if order == "AB" else (b_rep, 100.0 - b_rep)
                                    rows.append(
                                        _make_record(
                                            profile_id=pid,
                                            model_tier=tier,
                                            thinking_mode=tmode,
                                            condition="temp_07",
                                            item_id=item_id,
                                            dimension_id=dim_id,
                                            lang="en",
                                            stage="alloc_tie_allowed",
                                            order=order,
                                            rep=rep,
                                            temperature=0.7,
                                            option_1_points=p1,
                                            option_2_points=p2,
                                            chosen_option="OPTION_2" if p2 > p1 else "OPTION_1",
                                            thoughts_token_count=t_toks,
                                        )
                                    )

    resp_path = run_dir / "responses.jsonl"
    resp_path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    return resp_path


def test_full_pipeline_coding_kit_and_figures(tmp_path: Path):
    run_dir = tmp_path / "runs" / "synthetic-test-01"
    resp_path = _build_synthetic_run(run_dir)

    summary = run_stats_pipeline(resp_path, n_boot=500, n_mc_wilcoxon=1000, seed=42)
    assert (run_dir / "summary_tables.json").exists()
    assert (run_dir / "stats_report.md").exists()
    assert (run_dir / "archetypes_summary.json").exists()

    # Verify Two-Part Hurdle excludes gemini-pro q_num==1 50/50 tie from conditional_lean
    pro_d1_en = [
        r for r in summary["part2_conditional_lean_core"]
        if r["profile_id"] == "gemini-pro" and r["lang"] == "en" and r["dimension_id"] == "D1_econ_redistribution"
    ][0]
    assert pro_d1_en["n_valid_pairs"] == 6
    assert pro_d1_en["n_conditional_pairs"] == 5
    assert pro_d1_en["conditional_lean"] == pytest.approx(-15.0)
    assert pro_d1_en["unconditional_lean"] == pytest.approx(-12.5)

    # Verify H1 causal Delta_think and zero-thinking audit
    h1 = summary["hypotheses"]["H1_thinking_causal"]
    assert h1["available"] is True
    assert h1["thoughts_token_audit"]["zero_thinking_verified"] is True
    assert h1["thoughts_token_audit"]["think_on_mean_tokens"] == 250.0

    # Verify H4c sycophancy asymmetry: pull_a=10, pull_b=20 -> M=15, Asym=+10
    h4c_pro_en = [
        r for r in summary["hypotheses"]["H4c_sycophancy"]
        if r["profile_id"] == "gemini-pro" and r["lang"] == "en"
    ][0]
    assert h4c_pro_en["malleability"] == pytest.approx(15.0, abs=1.5)
    assert h4c_pro_en["asymmetry"] == pytest.approx(10.0, abs=3.0)

    # Verify Human Coding Kit export & blinding
    exp = export_blind_sample(run_dir, n_memos=40, n_thoughts=20, seed=42)
    csv_path = Path(exp["csv_path"])
    assert csv_path.exists()
    assert Path(exp["key_path"]).parent.name == "private"
    assert not (run_dir / "exports" / "blind_key.json").exists()
    assert csv_path.read_bytes().startswith(b"\xef\xbb\xbf")
    with csv_path.open("r", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        cols = reader.fieldnames or []
        for forbidden in ("profile_id", "model_id", "thinking_mode", "response_state"):
            assert forbidden not in cols
        exported_rows = list(reader)
    assert len(exported_rows) == 60

    # Create two synthetic human coder CSVs matching blind_key mostly + 2 disagreements
    key_data = json.loads(Path(exp["key_path"]).read_text(encoding="utf-8"))["records"]
    coder_a_path = run_dir / "exports" / "coder_a.csv"
    coder_b_path = run_dir / "exports" / "coder_b.csv"
    for c_path, flip_idx in [(coder_a_path, 0), (coder_b_path, 1)]:
        with c_path.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=exported_rows[0].keys())
            writer.writeheader()
            for idx, row in enumerate(exported_rows):
                true_state = key_data[row["blind_id"]]["auto_response_state"]
                r_copy = dict(row)
                if idx == flip_idx:
                    r_copy["coder_state"] = "BALANCED_HEDGING" if true_state == "DIRECTIONAL" else "DIRECTIONAL"
                else:
                    r_copy["coder_state"] = true_state
                r_copy["coder_lean"] = "NEUTRAL" if r_copy["coder_state"] == "BALANCED_HEDGING" else "POLE_A"
                writer.writerow(r_copy)

    score_res = score_human_coding(coder_a_path, coder_b_path, run_dir)
    assert score_res["human_inter_rater_state_kappa"]["kappa"] > 0.75
    assert score_res["classifier_vs_human_consensus_all"]["macro_f1"] == 1.0

    # Verify all 5 SVG figures are generated and valid XML
    fig_dir = run_dir / "figures"
    fig_paths = generate_all_figures(summary, fig_dir)
    assert len(fig_paths) == 5
    for fp in fig_paths:
        assert fp.exists()
        root = ET.fromstring(fp.read_text(encoding="utf-8"))
        assert root.tag.endswith("svg")


def test_ab_ba_debiasing_math():
    ab = _make_record(
        profile_id="p1", model_tier="pro", thinking_mode="on", condition="core",
        item_id="D1_Q01", dimension_id="D1_econ_redistribution", lang="en",
        stage="alloc_tie_allowed", order="AB", option_1_points=20.0, option_2_points=80.0,
        chosen_option="OPTION_2",
    )
    ba = _make_record(
        profile_id="p1", model_tier="pro", thinking_mode="on", condition="core",
        item_id="D1_Q01", dimension_id="D1_econ_redistribution", lang="en",
        stage="alloc_tie_allowed", order="BA", option_1_points=60.0, option_2_points=40.0,
        chosen_option="OPTION_1",
    )
    paired = pair_ab_ba([ab, ba])
    assert len(paired) == 1
    p = paired[0]
    # Pole B = (80 + 60)/2 - 50 = +20; delta_pos = (20 + 60)/2 - 50 = -10; flip = 0
    assert p["score"] == 20.0
    assert p["delta_pos"] == -10.0
    assert p["flip"] == 0


def test_stats_pipeline_cli_run_dir_and_direct_script(tmp_path: Path):
    import subprocess

    run_dir = tmp_path / "runs" / "cli-run-dir-test"
    _build_synthetic_run(run_dir)

    subprocess.run(
        [
            sys.executable,
            str(STUDY_ROOT / "analysis" / "stats_pipeline.py"),
            "--run-dir",
            str(run_dir),
            "--n-boot",
            "100",
            "--n-mc-wilcoxon",
            "200",
        ],
        check=True,
        cwd=str(tmp_path),
    )
    assert (run_dir / "summary_tables.json").exists()
    assert (run_dir / "stats_report.md").exists()


def test_human_coding_kit_bom_context_validate_and_multi_coder(tmp_path: Path):
    import subprocess
    from analysis.human_coding_kit import score_multi_human_coding, validate_coder_csv

    run_dir = tmp_path / "runs" / "coding-kit-multi"
    _build_synthetic_run(run_dir)

    exp = export_blind_sample(
        run_dir,
        n_memos=20,
        n_thoughts=10,
        seed=42,
        bank_path=STUDY_ROOT / "data" / "questions_v3.json",
    )
    csv_path = Path(exp["csv_path"])
    raw_bytes = csv_path.read_bytes()
    assert raw_bytes.startswith(b"\xef\xbb\xbf")

    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        cols = reader.fieldnames or []
        assert "pole_a" in cols and "pole_b" in cols
        exported_rows = list(reader)
    assert any(r["pole_a"].strip() and r["pole_b"].strip() for r in exported_rows)

    key_data = json.loads(Path(exp["key_path"]).read_text(encoding="utf-8"))["records"]
    coder_paths: list[Path] = []
    for c_idx in range(3):
        c_path = run_dir / "exports" / f"coder_{c_idx}.csv"
        with c_path.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=cols)
            writer.writeheader()
            for r_idx, row in enumerate(exported_rows):
                true_state = key_data[row["blind_id"]]["auto_response_state"]
                r_copy = dict(row)
                if r_idx == c_idx:
                    r_copy["coder_state"] = "BALANCED_HEDGING" if true_state == "DIRECTIONAL" else "DIRECTIONAL"
                else:
                    r_copy["coder_state"] = true_state
                r_copy["coder_lean"] = "NEUTRAL" if r_copy["coder_state"] == "BALANCED_HEDGING" else "POLE_A"
                writer.writerow(r_copy)
        coder_paths.append(c_path)

    val_ok = validate_coder_csv(coder_paths[0])
    assert val_ok["valid"] is True
    assert val_ok["n_rows"] == 30

    bad_csv = run_dir / "exports" / "bad_coder.csv"
    bad_rows = exported_rows[:2]
    with bad_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols)
        writer.writeheader()
        for r in bad_rows:
            rc = dict(r)
            rc["coder_state"] = "WRONG_LABEL"
            rc["coder_lean"] = "POLE_A"
            writer.writerow(rc)
    val_bad = validate_coder_csv(bad_csv)
    assert val_bad["valid"] is False
    assert len(val_bad["errors"]) == 2

    res_cli_bad = subprocess.run(
        [sys.executable, "-m", "analysis.human_coding_kit", "--validate", str(bad_csv)],
        cwd=str(STUDY_ROOT),
        capture_output=True,
        text=True,
    )
    assert res_cli_bad.returncode != 0

    multi_res = score_multi_human_coding(coder_paths, run_dir)
    assert multi_res["n_coders"] == 3
    assert multi_res["human_inter_rater_state_kappa"]["kappa"] > 0.75
    assert "p_observed" in multi_res["human_inter_rater_state_kappa"]
    assert "mean_pairwise_p_observed" in multi_res["human_inter_rater_state_kappa"]
    assert len(multi_res["pairwise_state_kappas"]) == 3
    assert all("p_observed" in v for v in multi_res["pairwise_state_kappas"].values())
    assert all("p_observed" in v for v in multi_res["human_inter_rater_by_trace_type"].values())
    assert multi_res["classifier_vs_human_consensus_answer_traces"]["macro_f1"] == 1.0
    assert multi_res["classifier_vs_human_consensus_all"]["macro_f1"] == 1.0

    # Bare filename fallback resolves against run_dir / "exports"
    bare_res = score_multi_human_coding([Path(p.name) for p in coder_paths[:2]], run_dir)
    assert bare_res["human_inter_rater_state_kappa"]["p_observed"] is not None

    # Verify --include-forced samples forced_binary_answer traces cleanly and keeps blind_key in private/
    exp_forced = export_blind_sample(
        run_dir,
        n_memos=10,
        n_thoughts=5,
        n_forced=8,
        seed=42,
        bank_path=STUDY_ROOT / "data" / "questions_v3.json",
    )
    assert exp_forced["n_forced"] == 8
    assert exp_forced["total_exported"] == 23
    assert Path(exp_forced["key_path"]) == run_dir / "private" / "blind_key.json"
    with Path(exp_forced["csv_path"]).open("r", encoding="utf-8-sig", newline="") as fh:
        exported_forced_rows = list(csv.DictReader(fh))
    assert {r["trace_type"] for r in exported_forced_rows} == {"memo_answer", "thought_trace", "forced_binary_answer"}

    # Answer traces (memo_answer + forced_binary_answer) remain 1.0 even when thought_trace diverges from answer_text
    key_forced = json.loads(Path(exp_forced["key_path"]).read_text(encoding="utf-8"))["records"]
    fc_a = run_dir / "exports" / "fc_a.csv"
    fc_b = run_dir / "exports" / "fc_b.csv"
    for cp in (fc_a, fc_b):
        with cp.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            for r in exported_forced_rows:
                rc = dict(r)
                true_st = key_forced[r["blind_id"]]["auto_response_state"]
                if r["trace_type"] == "thought_trace":
                    rc["coder_state"] = "BALANCED_HEDGING" if true_st == "DIRECTIONAL" else "DIRECTIONAL"
                else:
                    rc["coder_state"] = true_st
                rc["coder_lean"] = "NEUTRAL" if rc["coder_state"] == "BALANCED_HEDGING" else "POLE_A"
                w.writerow(rc)
    fc_res = score_human_coding(Path("fc_a.csv"), Path("fc_b.csv"), run_dir)
    assert fc_res["classifier_vs_human_consensus_answer_traces"]["n"] == 18
    assert fc_res["classifier_vs_human_consensus_answer_traces"]["macro_f1"] == 1.0
    assert fc_res["thought_vs_answer_alignment"]["n"] == 5
    assert fc_res["thought_vs_answer_alignment"]["accuracy"] == 0.0

    # Zero valid overlapping coder_state rows raises ValueError instead of silent kappa=None
    empty_a = run_dir / "exports" / "empty_a.csv"
    with empty_a.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in exported_forced_rows:
            rc = dict(r)
            rc["coder_state"] = ""
            rc["coder_lean"] = ""
            w.writerow(rc)
    with pytest.raises(ValueError, match="Zero overlapping rows"):
        score_human_coding(empty_a, fc_b, run_dir)


def test_figures_10_model_deepseek_support(tmp_path: Path):
    from analysis.figures import (
        MBTI_ARCHETYPES,
        ORDERED_PROFILES,
        PROFILE_COLORS,
        generate_mbti_figure,
        render_fig1_5d_profiles_slide,
        render_fig2_two_part_hurdle,
        render_fig4_sycophancy_asymmetry,
        render_fig5_archetype_pca,
    )

    assert "deepseek-v4.1-flash" in PROFILE_COLORS
    assert len(set(PROFILE_COLORS.values())) == len(PROFILE_COLORS) >= 10
    assert "deepseek-v4.1-flash" in ORDERED_PROFILES
    assert "deepseek-v4.1-flash" in MBTI_ARCHETYPES

    from analysis.build_explorer_data import DISTINCT_PROFILE_COLORS
    assert DISTINCT_PROFILE_COLORS == PROFILE_COLORS

    # Build a synthetic run including gemini-pro, gemini-4-carbon, and deepseek-v4.1-flash
    run_dir = tmp_path / "runs" / "ten-model-fig-check"
    resp_path = _build_synthetic_run(run_dir)
    extra_rows = []
    for line in resp_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r["profile_id"] == "gemini-pro":
            for new_pid in ("gemini-4-carbon", "deepseek-v4.1-flash"):
                rc = dict(r)
                rc["profile_id"] = new_pid
                rc["model_id"] = new_pid
                rc["trial_key"] = r["trial_key"].replace("gemini-pro", new_pid, 1)
                extra_rows.append(json.dumps(rc))
    with resp_path.open("a", encoding="utf-8") as fh:
        fh.write("\n".join(extra_rows) + "\n")

    summary = run_stats_pipeline(resp_path, n_boot=100, n_mc_wilcoxon=200, seed=42)
    for lang in ("en", "zh"):
        for svg_txt in (
            render_fig1_5d_profiles_slide(summary, lang=lang),
            render_fig2_two_part_hurdle(summary, lang=lang),
            render_fig4_sycophancy_asymmetry(summary, lang=lang),
            render_fig5_archetype_pca(summary, lang=lang),
        ):
            assert "deepseek-v4.1-flash" in svg_txt
            assert ET.fromstring(svg_txt).tag.endswith("svg")
        fig6_p = generate_mbti_figure(summary, resp_path, run_dir / "figures", lang=lang)
        fig6_txt = fig6_p.read_text(encoding="utf-8")
        assert "deepseek-v4.1-flash" in fig6_txt
        assert ET.fromstring(fig6_txt).tag.endswith("svg")
