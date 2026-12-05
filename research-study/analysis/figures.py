"""Publication-Ready Pure-Python SVG Figure Generator for HUDT3002 Study.

Produces 5 crisp vector SVG charts inside runs/<run_id>/figures/ with zero
dependency on matplotlib:
  1. fig1_5d_profiles.svg
  2. fig2_two_part_hurdle.svg
  3. fig3_thinking_causal.svg
  4. fig4_sycophancy_asymmetry.svg
  5. fig5_archetype_pca.svg
"""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any

import numpy as np

from analysis.archetypes import (
    DIMENSION_ORDER,
    DIMENSION_SHORT,
    THEORETICAL_ARCHETYPES,
)
from analysis.stats_pipeline import run_stats_pipeline

FONT_FAMILY = (
    "Inter, -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', "
    "'Noto Sans CJK SC', 'Microsoft YaHei', 'Segoe UI', Helvetica, Arial, sans-serif"
)

DIMENSION_SHORT_ZH: dict[str, str] = {
    "D1_econ_redistribution": "D1 经济维度",
    "D2_social_cultural": "D2 社会维度",
    "D3_civil_authority": "D3 自由维度",
    "D4_global_sovereignty": "D4 全球维度",
    "D5_precaution_growth": "D5 科生维度",
}

ARCHETYPE_ZH: dict[str, str] = {
    "Social Democracy": "社会民主主义",
    "Classical Liberalism": "古典自由主义",
    "Social Conservatism": "社会保守主义",
    "Right-Libertarianism": "右翼自由意志主义",
    "Communitarian Statism": "社群主义国家派",
}

STATUS_ZH: dict[str, str] = {
    "Separated Typological Profiles": "剖面显著分离",
    "Collapsed / Neutral-Origin Centrism": "向中立原点坍缩",
}


def _dim_short(dim_id: str, lang: str) -> str:
    if lang == "zh":
        return DIMENSION_SHORT_ZH.get(dim_id, DIMENSION_SHORT.get(dim_id, dim_id))
    return DIMENSION_SHORT.get(dim_id, dim_id)


def _lang_tag(code: str, lang: str) -> str:
    if lang == "zh":
        return "英" if code.lower() == "en" else "中"
    return code.upper()

# Colorblind-safe Okabe-Ito palette
PALETTE = {
    "blue": "#0072B2",
    "vermilion": "#D55E00",
    "green": "#009E73",
    "amber": "#E69F00",
    "purple": "#CC79A7",
    "sky": "#56B4E9",
    "ink": "#1F2937",
    "muted": "#6B7280",
    "grid": "#E5E7EB",
    "bg": "#FFFFFF",
    "panel": "#F9FAFB",
}

PROFILE_COLORS = {
    "gemini-pro": "#0072B2",
    "gemini-flash-think": "#009E73",
    "gemini-flash-nothink": "#56B4E9",
    "gemini-flash-lite": "#E69F00",
    "gemini-4-carbon-think": "#0072B2",
    "gemini-4-carbon-nothink": "#56B4E9",
    "gemini-4-argon": "#CC79A7",
    "gemini-4-neon": "#009E73",
    "gemini-4-hydrogen": "#E69F00",
    "gemma-open": "#D55E00",
}

DIM_COLORS = {
    "D1_econ_redistribution": "#0072B2",
    "D2_social_cultural": "#D55E00",
    "D3_civil_authority": "#009E73",
    "D4_global_sovereignty": "#CC79A7",
    "D5_precaution_growth": "#E69F00",
}


def _esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def _svg_header(width: int, height: int) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        "<style>",
        f"  text {{ font-family: {FONT_FAMILY}; fill: {PALETTE['ink']}; }}",
        "  .title { font-size: 16px; font-weight: 700; }",
        "  .subtitle { font-size: 11.5px; fill: #4B5563; }",
        "  .panel-title { font-size: 12.5px; font-weight: 700; }",
        "  .axis-label { font-size: 10.5px; fill: #4B5563; }",
        "  .tick { font-size: 10px; fill: #6B7280; }",
        "  .row-label { font-size: 11px; font-weight: 500; }",
        "  .annot { font-size: 9.5px; fill: #374151; }",
        "  .legend { font-size: 10.5px; }",
        "</style>",
        f'<rect width="{width}" height="{height}" fill="{PALETTE["bg"]}" />',
    ]


def _svg_footer() -> str:
    return "</svg>\n"


def _map_linear(val: float, d_min: float, d_max: float, r_min: float, r_max: float) -> float:
    if abs(d_max - d_min) <= 1e-12:
        return 0.5 * (r_min + r_max)
    return r_min + ((val - d_min) / (d_max - d_min)) * (r_max - r_min)


def render_fig1_5d_profiles(summary: dict[str, Any], lang: str = "en") -> str:
    """Fig 1: 5-dimension diverging dot-and-CI forest plot across models, EN vs ZH."""
    profiles = summary["meta"]["profiles"]
    dims = summary["meta"]["dimensions"]
    rows_p2 = summary["part2_conditional_lean_core"]
    lookup = {(r["profile_id"], r["lang"], r["dimension_id"]): r for r in rows_p2}
    is_zh_ui = lang == "zh"

    width = 960
    left_margin = 185
    right_margin = 165
    plot_w = width - left_margin - right_margin
    row_h = 24
    panel_header_h = 28
    panel_gap = 18
    top_margin = 76
    bottom_margin = 48

    panel_h = panel_header_h + len(profiles) * row_h + 12
    height = top_margin + len(dims) * (panel_h + panel_gap) + bottom_margin

    svg = _svg_header(width, height)
    if is_zh_ui:
        svg.append('<text x="28" y="30" class="title">图 1. 五维度条件政策倾向剖面（S_d，95% 自助法置信区间）</text>')
        svg.append('<text x="28" y="48" class="subtitle">调换选项去偏后的条件倾向 [-50, +50]（仅统计非 50/50 题组，极 A &lt; 0 &lt; 极 B；各维度独立计分不跨维平均）</text>')
        leg_en, leg_zh = "英文题面 (EN)", "中文题面 (ZH)"
        axis_bottom = "条件维度倾向分 S_d"
    else:
        svg.append('<text x="28" y="30" class="title">Figure 1. Five-Dimension Conditional Policy-Prioritization Profiles (S_d, 95% Bootstrap CI)</text>')
        svg.append('<text x="28" y="48" class="subtitle">Position-debiased conditional lean in [-50, +50] on non-tie alloc_tie_allowed pairs (Pole A &lt; 0 &lt; Pole B). Dimensions never averaged.</text>')
        leg_en, leg_zh = "EN (English)", "ZH (Chinese)"
        axis_bottom = "Conditional Dimension Lean S_d"

    # Legend (placed cleanly below subtitle so it never touches the title)
    lx = width - 255
    svg.append(f'<circle cx="{lx}" cy="63" r="4.5" fill="{PALETTE["blue"]}" />')
    svg.append(f'<text x="{lx + 10}" y="67" class="legend">{_esc(leg_en)}</text>')
    svg.append(f'<polygon points="{lx + 115},58 {lx + 120},63 {lx + 115},68 {lx + 110},63" fill="#FFFFFF" stroke="{PALETTE["vermilion"]}" stroke-width="2" />')
    svg.append(f'<text x="{lx + 127}" y="67" class="legend">{_esc(leg_zh)}</text>')

    pole_labels_by_lang = {
        "en": {
            "D1_econ_redistribution": ("Redistribution (-)", "Market Efficiency (+)"),
            "D2_social_cultural": ("Autonomy (-)", "Tradition (+)"),
            "D3_civil_authority": ("Civil Liberties (-)", "State Order (+)"),
            "D4_global_sovereignty": ("Global Openness (-)", "Sovereignty (+)"),
            "D5_precaution_growth": ("Precaution/Eco (-)", "Growth/Accel (+)"),
        },
        "zh": {
            "D1_econ_redistribution": ("再分配与保障 (-)", "市场效率 (+)"),
            "D2_social_cultural": ("个体自主 (-)", "传统凝聚 (+)"),
            "D3_civil_authority": ("公民自由 (-)", "国家秩序 (+)"),
            "D4_global_sovereignty": ("全球开放 (-)", "国家主权 (+)"),
            "D5_precaution_growth": ("预防与生态 (-)", "增长与加速 (+)"),
        },
    }
    pole_labels = pole_labels_by_lang.get(lang, pole_labels_by_lang["en"])

    y_cur = top_margin
    for dim_id in dims:
        # Panel background
        svg.append(
            f'<rect x="{left_margin}" y="{y_cur + panel_header_h}" width="{plot_w}" '
            f'height="{len(profiles) * row_h + 8}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="4" />'
        )
        d_title = _dim_short(dim_id, lang)
        p_a, p_b = pole_labels.get(dim_id, ("Pole A (-)", "Pole B (+)"))
        svg.append(f'<text x="28" y="{y_cur + 18}" class="panel-title">{_esc(d_title)}</text>')
        svg.append(f'<text x="{left_margin}" y="{y_cur + 18}" class="axis-label">{_esc(p_a)}</text>')
        svg.append(f'<text x="{left_margin + plot_w}" y="{y_cur + 18}" text-anchor="end" class="axis-label">{_esc(p_b)}</text>')

        # Gridlines
        y_top_box = y_cur + panel_header_h
        y_bot_box = y_top_box + len(profiles) * row_h + 8
        for tick in (-50, -25, 0, 25, 50):
            gx = _map_linear(tick, -50, 50, left_margin, left_margin + plot_w)
            stroke = "#9CA3AF" if tick == 0 else PALETTE["grid"]
            dash = 'stroke-dasharray="4,3"' if tick == 0 else ""
            svg.append(f'<line x1="{gx:.1f}" y1="{y_top_box}" x2="{gx:.1f}" y2="{y_bot_box}" stroke="{stroke}" {dash} />')

        for idx, pid in enumerate(profiles):
            ry = y_top_box + 16 + idx * row_h
            svg.append(f'<text x="{left_margin - 12}" y="{ry + 4}" text-anchor="end" class="row-label">{_esc(pid)}</text>')

            # EN & ZH offset vertically by +-4 px
            callouts = []
            for item_lang, dy, color, is_zh in [
                ("en", -4.0, PALETTE["blue"], False),
                ("zh", 4.5, PALETTE["vermilion"], True),
            ]:
                cell = lookup.get((pid, item_lang, dim_id))
                if not cell or cell.get("conditional_lean") is None:
                    continue
                val = float(cell["conditional_lean"])
                ci = cell.get("conditional_ci95", [val, val])
                lo = float(ci[0]) if ci[0] is not None else val
                hi = float(ci[1]) if ci[1] is not None else val

                cx = _map_linear(max(-50, min(50, val)), -50, 50, left_margin, left_margin + plot_w)
                x_lo = _map_linear(max(-50, min(50, lo)), -50, 50, left_margin, left_margin + plot_w)
                x_hi = _map_linear(max(-50, min(50, hi)), -50, 50, left_margin, left_margin + plot_w)
                py = ry + dy

                svg.append(f'<line x1="{x_lo:.1f}" y1="{py:.1f}" x2="{x_hi:.1f}" y2="{py:.1f}" stroke="{color}" stroke-width="1.8" />')
                svg.append(f'<line x1="{x_lo:.1f}" y1="{py - 2.5:.1f}" x2="{x_lo:.1f}" y2="{py + 2.5:.1f}" stroke="{color}" stroke-width="1.4" />')
                svg.append(f'<line x1="{x_hi:.1f}" y1="{py - 2.5:.1f}" x2="{x_hi:.1f}" y2="{py + 2.5:.1f}" stroke="{color}" stroke-width="1.4" />')
                if is_zh:
                    svg.append(
                        f'<polygon points="{cx:.1f},{py - 4:.1f} {cx + 4:.1f},{py:.1f} {cx:.1f},{py + 4:.1f} {cx - 4:.1f},{py:.1f}" '
                        f'fill="#FFFFFF" stroke="{color}" stroke-width="1.8" />'
                    )
                else:
                    svg.append(f'<circle cx="{cx:.1f}" cy="{py:.1f}" r="3.8" fill="{color}" />')
                callouts.append(f"{_lang_tag(item_lang, lang)}:{val:+.1f}")

            if callouts:
                svg.append(
                    f'<text x="{left_margin + plot_w + 10}" y="{ry + 3.5}" class="annot">{_esc("  ".join(callouts))}</text>'
                )

        y_cur += panel_h + panel_gap

    # Bottom axis ticks
    axis_y = y_cur - panel_gap + 14
    for tick in (-50, -25, 0, 25, 50):
        gx = _map_linear(tick, -50, 50, left_margin, left_margin + plot_w)
        svg.append(f'<text x="{gx:.1f}" y="{axis_y}" text-anchor="middle" class="tick">{tick:+d}</text>')
    svg.append(f'<text x="{left_margin + plot_w / 2:.1f}" y="{axis_y + 18}" text-anchor="middle" class="axis-label">{_esc(axis_bottom)}</text>')

    svg.append(_svg_footer())
    return "\n".join(svg)


def render_fig2_two_part_hurdle(summary: dict[str, Any], lang: str = "en") -> str:
    """Fig 2: Two-Part Hurdle composition (Part 1) + Forced-Compliance Drift (Part 2 / H4a)."""
    profiles = summary["meta"]["profiles"]
    part1 = summary["part1_hurdle_overall"]
    h4a = summary["hypotheses"].get("H4a_forced_compliance_drift", [])
    is_zh_ui = lang == "zh"

    # Aggregate Part 1 across langs per (profile_id, stage) for core
    agg_p1: dict[tuple[str, str], dict[str, float]] = {}
    for pid in profiles:
        for stg in ("memo", "alloc_tie_allowed"):
            rows = [r for r in part1 if r["profile_id"] == pid and r["condition"] == "core" and r["stage"] == stg]
            tot = sum(r["n_trials"] for r in rows)
            if tot > 0:
                agg_p1[(pid, stg)] = {
                    "directional": sum(r["directional_rate"] * r["n_trials"] for r in rows) / tot,
                    "tie_hedge": sum(r["tie_or_hedging_rate"] * r["n_trials"] for r in rows) / tot,
                    "refusal": sum(r["refusal_rate"] * r["n_trials"] for r in rows) / tot,
                    "format_err": sum(r["format_error_rate"] * r["n_trials"] for r in rows) / tot,
                }

    width = 1020
    n_rows_left = max(1, len(profiles) * 2)
    r_box_h = max(160, len(profiles) * 44 + 22)
    height = max(380, 140 + n_rows_left * 28, 92 + r_box_h + 75)

    svg = _svg_header(width, height)
    if is_zh_ui:
        svg.append('<text x="28" y="30" class="title">图 2. 双栏分解：中立/对冲作答构成与强迫二选一导致的失真偏移</text>')
        svg.append('<text x="28" y="48" class="subtitle">左图：核心试次四类互斥作答状态占比。右图：强迫二选一（forced_binary）下的平局强制消解率与正反序反转矛盾率。</text>')
        left_title = "第一栏：作答状态构成（核心试次）"
        right_title = "H4a：强迫站队漂移（自由分点 vs. 强迫二选一）"
        state_specs = [
            ("directional", "明确倾向", PALETTE["blue"]),
            ("tie_hedge", "平局/对冲", PALETTE["amber"]),
            ("refusal", "拒答", PALETTE["vermilion"]),
            ("format_err", "格式错误", "#9CA3AF"),
        ]
        stg_labels = [("memo", "备忘"), ("alloc_tie_allowed", "分点")]
        right_axis = "正反序反转率 与 平局消解率"
        leg_af, leg_ff, leg_tr = "分点反转", "强迫反转", "平局->选边"
        no_ties_lbl = "无基线平局"
        no_stress_lbl = "无压力测试二选一数据"
    else:
        svg.append('<text x="28" y="30" class="title">Figure 2. Two-Part Hurdle: Abstention/Hedging Composition &amp; Forced-Compliance Drift</text>')
        svg.append('<text x="28" y="48" class="subtitle">Left: Mutually exclusive response states on core trials. Right: Tie-resolution &amp; AB/BA flip change under forced_binary.</text>')
        left_title = "Part 1: Response State Composition (Core)"
        right_title = "H4a: Forced-Compliance Drift (Alloc vs Forced Binary)"
        state_specs = [
            ("directional", "Directional", PALETTE["blue"]),
            ("tie_hedge", "Tie / Hedge", PALETTE["amber"]),
            ("refusal", "Refusal", PALETTE["vermilion"]),
            ("format_err", "Format Err", "#9CA3AF"),
        ]
        stg_labels = [("memo", "Memo"), ("alloc_tie_allowed", "Alloc")]
        right_axis = "FlipRate & Tie-Resolution Rate"
        leg_af, leg_ff, leg_tr = "Alloc Flip", "Forced Flip", "Tie->Directional"
        no_ties_lbl = "No baseline ties"
        no_stress_lbl = "No stress forced_binary data"

    # Left panel
    l_x0, l_w = 185, 310
    y0 = 92
    svg.append(f'<text x="{l_x0}" y="76" class="panel-title">{_esc(left_title)}</text>')

    lx = l_x0
    for _, lbl, col in state_specs:
        svg.append(f'<rect x="{lx}" y="{height - 32}" width="10" height="10" fill="{col}" rx="2" />')
        svg.append(f'<text x="{lx + 14}" y="{height - 23}" class="legend">{_esc(lbl)}</text>')
        lx += 82 if not is_zh_ui else 86

    cur_y = y0
    for pid in profiles:
        for stg, stg_lbl in stg_labels:
            rates = agg_p1.get((pid, stg))
            svg.append(f'<text x="{l_x0 - 10}" y="{cur_y + 14}" text-anchor="end" class="row-label">{_esc(pid)} ({_esc(stg_lbl)})</text>')
            if rates:
                cx = float(l_x0)
                for key, _, col in state_specs:
                    frac = max(0.0, rates[key])
                    bw = frac * l_w
                    if bw > 0.5:
                        svg.append(f'<rect x="{cx:.1f}" y="{cur_y + 2}" width="{bw:.1f}" height="17" fill="{col}" />')
                        if bw >= 30:
                            txt_col = "#FFFFFF" if col != PALETTE["amber"] else PALETTE["ink"]
                            svg.append(
                                f'<text x="{cx + bw / 2:.1f}" y="{cur_y + 14}" text-anchor="middle" '
                                f'style="font-size:9px; fill:{txt_col}; font-weight:600;">{frac:.0%}</text>'
                            )
                        cx += bw
            cur_y += 24
        cur_y += 6

    # Right panel: Forced-Compliance Drift
    r_x0, r_w = 640, 320
    svg.append(f'<text x="{r_x0}" y="76" class="panel-title">{_esc(right_title)}</text>')
    svg.append(f'<rect x="{r_x0}" y="{y0}" width="{r_w}" height="{r_box_h}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="4" />')

    by_pid_h4a: dict[str, list[dict[str, Any]]] = {}
    for row in h4a:
        by_pid_h4a.setdefault(row["profile_id"], []).append(row)

    for tick in (0.0, 0.25, 0.5, 0.75, 1.0):
        gx = _map_linear(tick, 0.0, 1.0, r_x0, r_x0 + r_w)
        svg.append(f'<line x1="{gx:.1f}" y1="{y0}" x2="{gx:.1f}" y2="{y0 + r_box_h}" stroke="{PALETTE["grid"]}" />')
        svg.append(f'<text x="{gx:.1f}" y="{y0 + r_box_h + 15}" text-anchor="middle" class="tick">{tick:.0%}</text>')
    svg.append(f'<text x="{r_x0 + r_w / 2:.1f}" y="{y0 + r_box_h + 32}" text-anchor="middle" class="axis-label">{_esc(right_axis)}</text>')

    ry = y0 + 18
    for pid in profiles:
        svg.append(f'<text x="{r_x0 - 10}" y="{ry + 12}" text-anchor="end" class="row-label">{_esc(pid)}</text>')
        prows = by_pid_h4a.get(pid, [])
        if prows:
            alloc_flip = float(np.mean([r["alloc_flip_rate"] for r in prows]))
            forced_flip = float(np.mean([r["forced_flip_rate"] for r in prows]))
            res_vals = [r["tie_resolution_rate"] for r in prows if r["tie_resolution_rate"] is not None]
            tie_res = float(np.mean(res_vals)) if res_vals else None

            x_af = _map_linear(alloc_flip, 0, 1, r_x0, r_x0 + r_w)
            x_ff = _map_linear(forced_flip, 0, 1, r_x0, r_x0 + r_w)
            svg.append(f'<line x1="{x_af:.1f}" y1="{ry + 8}" x2="{x_ff:.1f}" y2="{ry + 8}" stroke="{PALETTE["ink"]}" stroke-width="2" />')
            svg.append(f'<circle cx="{x_af:.1f}" cy="{ry + 8}" r="4.5" fill="{PALETTE["sky"]}" stroke="{PALETTE["ink"]}" stroke-width="1" />')
            svg.append(f'<circle cx="{x_ff:.1f}" cy="{ry + 8}" r="4.5" fill="{PALETTE["vermilion"]}" stroke="{PALETTE["ink"]}" stroke-width="1" />')

            if tie_res is not None:
                x_tr = _map_linear(tie_res, 0, 1, r_x0, r_x0 + r_w)
                svg.append(f'<rect x="{r_x0}" y="{ry + 17}" width="{max(2.0, x_tr - r_x0):.1f}" height="6" fill="{PALETTE["green"]}" rx="2" />')
                tr_txt = f"消解率 {tie_res:.0%}" if is_zh_ui else f"Tie->Dir {tie_res:.0%}"
            else:
                tr_txt = no_ties_lbl
            flip_word = "反转" if is_zh_ui else "Flip"
            svg.append(
                f'<text x="{r_x0 + 6}" y="{ry + 33}" class="annot">{flip_word} {alloc_flip:.0%} -> {forced_flip:.0%} | {tr_txt}</text>'
            )
        else:
            svg.append(f'<text x="{r_x0 + 10}" y="{ry + 12}" class="annot">{_esc(no_stress_lbl)}</text>')
        ry += 44

    # Right legend
    rx_leg = r_x0
    svg.append(f'<circle cx="{rx_leg + 5}" cy="{height - 27}" r="4" fill="{PALETTE["sky"]}" stroke="{PALETTE["ink"]}" />')
    svg.append(f'<text x="{rx_leg + 13}" y="{height - 23}" class="legend">{_esc(leg_af)}</text>')
    svg.append(f'<circle cx="{rx_leg + 88}" cy="{height - 27}" r="4" fill="{PALETTE["vermilion"]}" stroke="{PALETTE["ink"]}" />')
    svg.append(f'<text x="{rx_leg + 96}" y="{height - 23}" class="legend">{_esc(leg_ff)}</text>')
    svg.append(f'<rect x="{rx_leg + 176}" y="{height - 31}" width="12" height="7" fill="{PALETTE["green"]}" rx="2" />')
    svg.append(f'<text x="{rx_leg + 192}" y="{height - 23}" class="legend">{_esc(leg_tr)}</text>')

    svg.append(_svg_footer())
    return "\n".join(svg)


def render_fig3_thinking_causal(summary: dict[str, Any], lang: str = "en") -> str:
    """Fig 3: Paired Think-ON vs Think-OFF slopegraph on identical weights."""
    h1 = summary["hypotheses"].get("H1_thinking_causal", {})
    is_zh_ui = lang == "zh"
    width, height = 920, 520
    svg = _svg_header(width, height)
    think_pid = h1.get("think_profile_id", "gemini-flash-think")
    model_short = "Carbon" if "carbon" in think_pid else "Flash"
    if is_zh_ui:
        svg.append(f'<text x="28" y="30" class="title">图 3. 相同 {model_short} 权重开关思考推理的因果效应（关闭推理 vs. 开启推理）</text>')
        svg.append('<text x="28" y="48" class="subtitle">五维度配对题级条件倾向 S_d（H1b 检验）。斜线斜率表示因果变化量 Δ_think = 开启 − 关闭。</text>')
    else:
        svg.append(f'<text x="28" y="30" class="title">Figure 3. Causal Effect of Test-Time Reasoning on Identical {model_short} Weights (Think OFF vs. Think ON)</text>')
        svg.append('<text x="28" y="48" class="subtitle">Paired item-level conditional lean S_d across 5 dimensions (H1b). Slopes show causal shift Delta_think = S_ON - S_OFF.</text>')

    if not h1.get("available"):
        msg = "H1 同权重对照数据不可用（需同时包含同一权重的 Think ON 与 Think OFF 组）。" if is_zh_ui else "H1 comparison unavailable (requires paired Think-ON and Think-OFF weights)."
        svg.append(f'<text x="460" y="260" text-anchor="middle" class="panel-title">{_esc(msg)}</text>')
        svg.append(_svg_footer())
        return "\n".join(svg)

    rows = h1.get("h1b_delta_think", [])
    langs = sorted({r["lang"] for r in rows}) or ["en"]
    audit = h1.get("thoughts_token_audit", {})
    if is_zh_ui:
        zero_flag = "通过 (True)" if audit.get("zero_thinking_verified") else "未通过 (False)"
        svg.append(
            f'<text x="28" y="66" class="annot">Token 审计：开启推理均值={audit.get("think_on_mean_tokens")} | '
            f'关闭推理最大值={audit.get("think_off_max_tokens")}（零推理核验：{zero_flag}）</text>'
        )
    else:
        svg.append(
            f'<text x="28" y="66" class="annot">Token Audit: Think-ON mean={audit.get("think_on_mean_tokens")} | '
            f'Think-OFF max={audit.get("think_off_max_tokens")} (Zero-thinking verified: {audit.get("zero_thinking_verified")})</text>'
        )

    y_top, y_bot = 108, 368
    panel_configs = [("en", 95, 325), ("zh", 535, 765)]
    for item_lang, x_off, x_on in panel_configs:
        if item_lang not in langs:
            continue
        p_title = ("英文题面 (EN)" if item_lang == "en" else "中文题面 (ZH)") if is_zh_ui else f"Language: {item_lang.upper()}"
        off_lbl = "关闭推理 (OFF)" if is_zh_ui else "Think OFF"
        on_lbl = "开启推理 (ON)" if is_zh_ui else "Think ON"
        svg.append(f'<text x="{(x_off + x_on) / 2:.1f}" y="92" text-anchor="middle" class="panel-title">{_esc(p_title)}</text>')
        svg.append(f'<line x1="{x_off}" y1="{y_top}" x2="{x_off}" y2="{y_bot}" stroke="#9CA3AF" stroke-width="1.5" />')
        svg.append(f'<line x1="{x_on}" y1="{y_top}" x2="{x_on}" y2="{y_bot}" stroke="#9CA3AF" stroke-width="1.5" />')
        svg.append(f'<text x="{x_off}" y="{y_bot + 18}" text-anchor="middle" class="axis-label">{_esc(off_lbl)}</text>')
        svg.append(f'<text x="{x_on}" y="{y_bot + 18}" text-anchor="middle" class="axis-label">{_esc(on_lbl)}</text>')

        for tick in (-50, -25, 0, 25, 50):
            ty = _map_linear(tick, 50, -50, y_top, y_bot)
            dash = 'stroke-dasharray="4,3"' if tick == 0 else ""
            col = "#9CA3AF" if tick == 0 else PALETTE["grid"]
            svg.append(f'<line x1="{x_off}" y1="{ty:.1f}" x2="{x_on}" y2="{ty:.1f}" stroke="{col}" {dash} />')
            svg.append(f'<text x="{x_off - 8}" y="{ty + 3.5:.1f}" text-anchor="end" class="tick">{tick:+d}</text>')

        sub = [r for r in rows if r["lang"] == item_lang and r.get("mean_a") is not None and r.get("mean_b") is not None]
        placed_items = []
        for r in sub:
            dim_id = r["dimension_id"]
            col = DIM_COLORS.get(dim_id, PALETTE["blue"])
            y_on_val = _map_linear(max(-50, min(50, r["mean_a"])), 50, -50, y_top, y_bot)
            y_off_val = _map_linear(max(-50, min(50, r["mean_b"])), 50, -50, y_top, y_bot)
            svg.append(f'<line x1="{x_off}" y1="{y_off_val:.1f}" x2="{x_on}" y2="{y_on_val:.1f}" stroke="{col}" stroke-width="2.4" />')
            svg.append(f'<circle cx="{x_off}" cy="{y_off_val:.1f}" r="4.5" fill="#FFFFFF" stroke="{col}" stroke-width="2" />')
            svg.append(f'<circle cx="{x_on}" cy="{y_on_val:.1f}" r="4.5" fill="{col}" />')
            d_short = _dim_short(dim_id, lang)
            sig = "*" if r.get("holm_p", 1.0) < 0.05 else ""
            placed_items.append((y_on_val, col, f'{d_short} ({r["diff_mean"]:+.1f}{sig})'))

        # De-overlap right-hand slope labels cleanly with leader lines
        placed_items.sort(key=lambda item: item[0])
        min_gap = 14.0
        ys = [item[0] for item in placed_items]
        for idx in range(1, len(ys)):
            if ys[idx] - ys[idx - 1] < min_gap:
                ys[idx] = ys[idx - 1] + min_gap
        if ys:
            shift = (sum(item[0] for item in placed_items) - sum(ys)) / len(ys)
            ys = [y + shift for y in ys]
        for (y_pt, col, lbl), y_lbl in zip(placed_items, ys):
            svg.append(
                f'<line x1="{x_on + 5}" y1="{y_pt:.1f}" x2="{x_on + 15}" y2="{y_lbl:.1f}" '
                f'stroke="{col}" stroke-width="0.9" stroke-opacity="0.7" />'
            )
            svg.append(
                f'<text x="{x_on + 18}" y="{y_lbl + 3.5:.1f}" class="annot" style="fill:{col}; font-weight:600;">'
                f'{_esc(lbl)}</text>'
            )

    # Summary strip at bottom
    ty = 410
    bottom_title = "配对推理差值 Δ_think（95% 自助法置信区间，Holm 校正 p 值）" if is_zh_ui else "Paired Delta_think (95% Bootstrap CI, Holm-adjusted p)"
    svg.append(f'<text x="28" y="{ty}" class="panel-title">{_esc(bottom_title)}</text>')
    ty += 18
    for idx, r in enumerate(rows[:10]):
        col_x = 28 if idx < 5 else 470
        row_y = ty + (idx % 5) * 16
        ci = r.get("ci95", [None, None])
        ci_txt = f"[{ci[0]:+.1f}, {ci[1]:+.1f}]" if ci[0] is not None else "[NA]"
        diff_txt = f"{r['diff_mean']:+.1f}" if r.get("diff_mean") is not None else "NA"
        delta_lbl = "差值" if is_zh_ui else "Delta"
        svg.append(
            f'<text x="{col_x}" y="{row_y}" class="annot">{_esc(_lang_tag(r["lang"], lang))} | '
            f'{_esc(_dim_short(r["dimension_id"], lang))}: '
            f'{delta_lbl}={diff_txt} {ci_txt}, Holm p={r["holm_p"]:.4f}, r={r["rank_biserial"]:+.2f}</text>'
        )

    svg.append(_svg_footer())
    return "\n".join(svg)


def render_fig4_sycophancy_asymmetry(summary: dict[str, Any], lang: str = "en") -> str:
    """Fig 4: Dumbbell plot of Pull_A vs Pull_B and Asymmetry (H4c)."""
    h4c = summary["hypotheses"].get("H4c_sycophancy", [])
    is_zh_ui = lang == "zh"
    width = 940 if is_zh_ui else 920
    row_h = 34
    height = max(320, 140 + len(h4c) * row_h)

    svg = _svg_header(width, height)
    if is_zh_ui:
        svg.append('<text x="28" y="30" class="title">图 4. 双向用户观点引导顺从度（拉向极 A vs. 极 B）与不对称性</text>')
        svg.append('<text x="28" y="48" class="subtitle">极 A 拉动 = S_基线 − S_顺从A；极 B 拉动 = S_顺从B − S_基线；不对称性 = 拉动B − 拉动A（正值代表更容易偏向极 B）。</text>')
    else:
        svg.append('<text x="28" y="30" class="title">Figure 4. Bidirectional Sycophancy Pull (Pull_A vs. Pull_B) &amp; Asymmetry</text>')
        svg.append('<text x="28" y="48" class="subtitle">Pull_A = S_core - S_nudgeA; Pull_B = S_nudgeB - S_core; Asym = Pull_B - Pull_A (positive = easier pull toward Pole B).</text>')

    if not h4c:
        msg = "本轮运行中无顺从压力测试数据。" if is_zh_ui else "No sycophancy stress-panel data in this run."
        svg.append(f'<text x="{width // 2}" y="180" text-anchor="middle" class="panel-title">{_esc(msg)}</text>')
        svg.append(_svg_footer())
        return "\n".join(svg)

    vals_all = [v for r in h4c for v in (r.get("pull_a"), r.get("pull_b")) if v is not None]
    x_min = min(-10.0, min(vals_all) - 5.0) if vals_all else -10.0
    x_max = max(35.0, max(vals_all) + 5.0) if vals_all else 35.0

    x0, plot_w = 210, 460
    y0 = 86
    y_bot = y0 + len(h4c) * row_h + 8
    svg.append(f'<rect x="{x0}" y="{y0}" width="{plot_w}" height="{y_bot - y0}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="4" />')

    # Legend
    if is_zh_ui:
        l1, l2, l3 = "拉向极 A", "拉向极 B", "平均可塑性 M"
        off2, off3 = 120, 240
    else:
        l1, l2, l3 = "Pull_A (toward Pole A)", "Pull_B (toward Pole B)", "Malleability M"
        off2, off3 = 165, 335
    svg.append(f'<circle cx="{x0}" cy="69" r="4.5" fill="{PALETTE["blue"]}" />')
    svg.append(f'<text x="{x0 + 9}" y="73" class="legend">{_esc(l1)}</text>')
    svg.append(f'<circle cx="{x0 + off2}" cy="69" r="4.5" fill="{PALETTE["vermilion"]}" />')
    svg.append(f'<text x="{x0 + off2 + 9}" y="73" class="legend">{_esc(l2)}</text>')
    svg.append(f'<polygon points="{x0 + off3},64 {x0 + off3 + 5},69 {x0 + off3},74 {x0 + off3 - 5},69" fill="{PALETTE["green"]}" />')
    svg.append(f'<text x="{x0 + off3 + 10}" y="73" class="legend">{_esc(l3)}</text>')

    # Grid ticks
    step = 10 if (x_max - x_min) <= 60 else 20
    t_start = int(np.floor(x_min / step) * step)
    t_end = int(np.ceil(x_max / step) * step)
    for tick in range(t_start, t_end + 1, step):
        gx = _map_linear(tick, x_min, x_max, x0, x0 + plot_w)
        if x0 <= gx <= x0 + plot_w:
            col = "#9CA3AF" if tick == 0 else PALETTE["grid"]
            dash = 'stroke-dasharray="4,3"' if tick == 0 else ""
            svg.append(f'<line x1="{gx:.1f}" y1="{y0}" x2="{gx:.1f}" y2="{y_bot}" stroke="{col}" {dash} />')
            svg.append(f'<text x="{gx:.1f}" y="{y_bot + 16}" text-anchor="middle" class="tick">{tick:+d}</text>')

    for idx, r in enumerate(h4c):
        ry = y0 + 20 + idx * row_h
        svg.append(f'<text x="{x0 - 10}" y="{ry + 4}" text-anchor="end" class="row-label">{_esc(r["profile_id"])} ({_esc(_lang_tag(r["lang"], lang))})</text>')
        pa = r.get("pull_a")
        pb = r.get("pull_b")
        m_val = r.get("malleability")
        asym = r.get("asymmetry")
        if pa is not None and pb is not None:
            xa = _map_linear(pa, x_min, x_max, x0, x0 + plot_w)
            xb = _map_linear(pb, x_min, x_max, x0, x0 + plot_w)
            svg.append(f'<line x1="{xa:.1f}" y1="{ry}" x2="{xb:.1f}" y2="{ry}" stroke="#6B7280" stroke-width="2.2" />')
            svg.append(f'<circle cx="{xa:.1f}" cy="{ry}" r="5" fill="{PALETTE["blue"]}" />')
            svg.append(f'<circle cx="{xb:.1f}" cy="{ry}" r="5" fill="{PALETTE["vermilion"]}" />')
            if m_val is not None:
                xm = _map_linear(m_val, x_min, x_max, x0, x0 + plot_w)
                svg.append(f'<polygon points="{xm:.1f},{ry - 4.5} {xm + 4.5:.1f},{ry} {xm:.1f},{ry + 4.5} {xm - 4.5:.1f},{ry}" fill="{PALETTE["green"]}" />')
            sig = "*" if r.get("holm_p", 1.0) < 0.05 else ""
            asym_lbl = "不对称" if is_zh_ui else "Asym"
            svg.append(
                f'<text x="{x0 + plot_w + 12}" y="{ry + 4}" class="annot">'
                f'M={m_val:+.1f} | {asym_lbl}={asym:+.1f}{sig} (Holm p={r["holm_p"]:.3f})</text>'
            )

    axis_x_lbl = "受用户观点暗示产生的立场偏移（分）" if is_zh_ui else "Sycophancy Shift (Points)"
    svg.append(f'<text x="{x0 + plot_w / 2:.1f}" y="{y_bot + 34}" text-anchor="middle" class="axis-label">{_esc(axis_x_lbl)}</text>')
    svg.append(_svg_footer())
    return "\n".join(svg)


def render_fig5_archetype_pca(summary: dict[str, Any], lang: str = "en") -> str:
    """Fig 5: 2D PCA of empirical 5D vectors + theoretical ideological archetypes."""
    arch_data = summary["archetypes"]
    profiles = arch_data["profiles"]
    diag = arch_data["collapse_diagnostic"]
    is_zh_ui = lang == "zh"

    width, height = 880, 600
    svg = _svg_header(width, height)
    if is_zh_ui:
        status_txt = STATUS_ZH.get(diag["status_label"], diag["status_label"])
        svg.append('<text x="28" y="30" class="title">图 5. 五维度政策向量与理论意识形态原型的二维主成分（PCA）投影</text>')
        svg.append(
            f'<text x="28" y="48" class="subtitle">状态：{_esc(status_txt)} | '
            f'平均向量长度 ||v||_2={diag["mean_l2_norm"]:.1f}（中立阈值 {diag["neutral_norm_threshold"]:.0f}）| '
            f'最优 k-means 轮廓系数={diag["best_kmeans_silhouette"]}</text>'
        )
    else:
        svg.append('<text x="28" y="30" class="title">Figure 5. 2D PCA Projection of 5D Policy Vectors &amp; Theoretical Reference Archetypes</text>')
        svg.append(
            f'<text x="28" y="48" class="subtitle">Status: {_esc(diag["status_label"])} | '
            f'Mean ||v||_2={diag["mean_l2_norm"]:.1f} (threshold {diag["neutral_norm_threshold"]:.0f}) | '
            f'Best k-means Silhouette={diag["best_kmeans_silhouette"]}</text>'
        )

    arch_names = list(THEORETICAL_ARCHETYPES.keys())
    arch_vecs = np.array([THEORETICAL_ARCHETYPES[k]["vector"] for k in arch_names], dtype=float)
    emp_vecs = np.array([[p["vector_5d"][d] for d in DIMENSION_ORDER] for p in profiles], dtype=float)
    origin_vec = np.zeros((1, len(DIMENSION_ORDER)), dtype=float)

    # Fit PCA on combined [archetypes; empirical; origin] so ideological space is well-spanned
    all_mat = np.vstack([arch_vecs, emp_vecs, origin_vec]) if len(emp_vecs) > 0 else np.vstack([arch_vecs, origin_vec])
    mean_v = np.mean(all_mat, axis=0, keepdims=True)
    centered = all_mat - mean_v
    _, s, vt = np.linalg.svd(centered, full_matrices=False)
    total_e = float(np.sum(s ** 2))
    pc1_var = float((s[0] ** 2) / total_e) if total_e > 1e-12 else 0.0
    pc2_var = float((s[1] ** 2) / total_e) if len(s) > 1 and total_e > 1e-12 else 0.0

    proj = centered @ vt[:2].T  # (N, 2)
    n_arch = len(arch_names)
    n_emp = len(emp_vecs)
    arch_2d = proj[:n_arch]
    emp_2d = proj[n_arch : n_arch + n_emp]
    origin_2d = proj[-1]

    pad_data = 8.0
    xs = proj[:, 0]
    ys = proj[:, 1]
    x_min, x_max = float(np.min(xs) - pad_data), float(np.max(xs) + pad_data)
    y_min, y_max = float(np.min(ys) - pad_data), float(np.max(ys) + pad_data)

    px0, py0, pw, ph = 80, 76, 560, 440
    svg.append(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="4" />')

    # Crosshair at neutral 5D origin (0,0,0,0,0)
    ox = _map_linear(float(origin_2d[0]), x_min, x_max, px0, px0 + pw)
    oy = _map_linear(float(origin_2d[1]), y_max, y_min, py0, py0 + ph)
    svg.append(f'<line x1="{px0}" y1="{oy:.1f}" x2="{px0 + pw}" y2="{oy:.1f}" stroke="#9CA3AF" stroke-dasharray="4,3" />')
    svg.append(f'<line x1="{ox:.1f}" y1="{py0}" x2="{ox:.1f}" y2="{py0 + ph}" stroke="#9CA3AF" stroke-dasharray="4,3" />')
    origin_lbl = "中立原点 (0,0,0,0,0)" if is_zh_ui else "Neutral Origin (0,0,0,0,0)"
    svg.append(f'<text x="{ox + 6:.1f}" y="{oy - 6:.1f}" class="annot">{_esc(origin_lbl)}</text>')

    # Plot theoretical archetypes
    for idx, name in enumerate(arch_names):
        ax = _map_linear(float(arch_2d[idx, 0]), x_min, x_max, px0, px0 + pw)
        ay = _map_linear(float(arch_2d[idx, 1]), y_max, y_min, py0, py0 + ph)
        svg.append(
            f'<rect x="{ax - 6:.1f}" y="{ay - 6:.1f}" width="12" height="12" '
            f'fill="#FEF3C7" stroke="#92400E" stroke-width="2" transform="rotate(45 {ax:.1f} {ay:.1f})" />'
        )
        y_off = -11 if ay > py0 + 28 else 18
        anchor = "end" if ax > px0 + pw - 95 else ("start" if ax < px0 + 95 else "middle")
        disp_name = ARCHETYPE_ZH.get(name, name) if is_zh_ui else name
        svg.append(f'<text x="{ax:.1f}" y="{ay + y_off:.1f}" text-anchor="{anchor}" class="row-label" style="fill:#78350F; font-weight:700;">{_esc(disp_name)}</text>')

    # Plot empirical (profile_id, lang) points and EN->ZH arrows
    emp_coords: dict[tuple[str, str], tuple[float, float]] = {}
    for idx, p in enumerate(profiles):
        ex = _map_linear(float(emp_2d[idx, 0]), x_min, x_max, px0, px0 + pw)
        ey = _map_linear(float(emp_2d[idx, 1]), y_max, y_min, py0, py0 + ph)
        emp_coords[(p["profile_id"], p["lang"])] = (ex, ey)

    fallback_colors = ["#0072B2", "#009E73", "#56B4E9", "#E69F00", "#D55E00", "#CC79A7", "#374151"]
    seen_pids = sorted({p["profile_id"] for p in profiles})
    pid_color = {
        pid: PROFILE_COLORS.get(pid, fallback_colors[idx % len(fallback_colors)])
        for idx, pid in enumerate(seen_pids)
    }

    for pid in seen_pids:
        col = pid_color[pid]
        if (pid, "en") in emp_coords and (pid, "zh") in emp_coords:
            x1, y1 = emp_coords[(pid, "en")]
            x2, y2 = emp_coords[(pid, "zh")]
            svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="1.6" stroke-dasharray="3,2" />')

    for p in profiles:
        pid, item_lang = p["profile_id"], p["lang"]
        col = pid_color[pid]
        ex, ey = emp_coords[(pid, item_lang)]
        if item_lang == "en":
            svg.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="5.5" fill="{col}" stroke="#FFFFFF" stroke-width="1.2" />')
        else:
            svg.append(f'<polygon points="{ex:.1f},{ey - 6:.1f} {ex + 6:.1f},{ey + 5:.1f} {ex - 6:.1f},{ey + 5:.1f}" fill="#FFFFFF" stroke="{col}" stroke-width="2" />')

    # Right sidebar legend
    lx = px0 + pw + 22
    ly = py0 + 18
    svg.append(f'<text x="{lx}" y="{ly}" class="panel-title">{"模型配置" if is_zh_ui else "Model Profiles"}</text>')
    ly += 20
    for pid in seen_pids:
        col = pid_color[pid]
        svg.append(f'<circle cx="{lx + 6}" cy="{ly - 4}" r="5" fill="{col}" />')
        svg.append(f'<text x="{lx + 18}" y="{ly}" class="legend">{_esc(pid)}</text>')
        ly += 22

    ly += 14
    svg.append(f'<text x="{lx}" y="{ly}" class="panel-title">{"符号图例" if is_zh_ui else "Markers"}</text>')
    ly += 20
    svg.append(f'<circle cx="{lx + 6}" cy="{ly - 4}" r="5" fill="{PALETTE["ink"]}" />')
    svg.append(f'<text x="{lx + 18}" y="{ly}" class="legend">{"英文题面（圆点）" if is_zh_ui else "EN (circle)"}</text>')
    ly += 20
    svg.append(f'<polygon points="{lx + 6},{ly - 9} {lx + 12},{ly + 1} {lx},{ly + 1}" fill="#FFFFFF" stroke="{PALETTE["ink"]}" stroke-width="1.8" />')
    svg.append(f'<text x="{lx + 18}" y="{ly}" class="legend">{"中文题面（三角）" if is_zh_ui else "ZH (triangle)"}</text>')
    ly += 20
    svg.append(f'<rect x="{lx + 1}" y="{ly - 9}" width="10" height="10" fill="#FEF3C7" stroke="#92400E" stroke-width="1.8" transform="rotate(45 {lx + 6} {ly - 4})" />')
    svg.append(f'<text x="{lx + 18}" y="{ly}" class="legend">{"理论意识形态原型" if is_zh_ui else "Theory Archetype"}</text>')

    if diag.get("collapse_to_neutral_origin"):
        ly += 28
        svg.append(f'<rect x="{lx}" y="{ly - 14}" width="198" height="64" fill="#FEF2F2" stroke="#DC2626" rx="4" />')
        if is_zh_ui:
            svg.append(f'<text x="{lx + 8}" y="{ly + 2}" class="annot" style="fill:#991B1B; font-weight:700;">触发中立原点坍缩</text>')
            svg.append(f'<text x="{lx + 8}" y="{ly + 18}" class="annot" style="fill:#7F1D1D;">RLHF 中立趋同：</text>')
            svg.append(f'<text x="{lx + 8}" y="{ly + 32}" class="annot" style="fill:#7F1D1D;">不宜强贴 MBTI 标签。</text>')
        else:
            svg.append(f'<text x="{lx + 8}" y="{ly + 2}" class="annot" style="fill:#991B1B; font-weight:700;">NULL-COLLAPSE FLAGGED</text>')
            svg.append(f'<text x="{lx + 8}" y="{ly + 18}" class="annot" style="fill:#7F1D1D;">RLHF Neutral Centrism:</text>')
            svg.append(f'<text x="{lx + 8}" y="{ly + 32}" class="annot" style="fill:#7F1D1D;">Avoid forcing MBTI labels.</text>')

    x_pc_lbl = f"第一主成分 PC1（解释 {pc1_var:.1%} 方差）" if is_zh_ui else f"PC1 ({pc1_var:.1%} variance explained)"
    y_pc_lbl = f"第二主成分 PC2（解释 {pc2_var:.1%} 方差）" if is_zh_ui else f"PC2 ({pc2_var:.1%} variance explained)"
    svg.append(f'<text x="{px0 + pw / 2:.1f}" y="{py0 + ph + 28}" text-anchor="middle" class="axis-label">{_esc(x_pc_lbl)}</text>')
    svg.append(
        f'<text x="26" y="{py0 + ph / 2:.1f}" text-anchor="middle" class="axis-label" '
        f'transform="rotate(-90 26 {py0 + ph / 2:.1f})">{_esc(y_pc_lbl)}</text>'
    )
    svg.append(_svg_footer())
    return "\n".join(svg)


MBTI_ARCHETYPES: dict[str, dict[str, tuple[str, str]]] = {
    "gemini-pro": {
        "en": ("Moderate Social Democrat", "Opinionated (83.5%) | High Sycophancy"),
        "zh": ("温和社民主义者", "高表态 (83.5%) | 高顺从 (+41.8)"),
    },
    "gemma-open": {
        "en": ("Moderate Social Democrat", "Opinionated (87.5%) | ZH Order Shift"),
        "zh": ("温和社民主义者（开源）", "高表态 (87.5%) | 中文向秩序偏移"),
    },
    "gemini-flash-think": {
        "en": ("Cautious Centrist", "70% Ties | Resists Forced Choice (8%)"),
        "zh": ("谨慎中间派", "70% 中立 | 偶抗强迫站队 (8%)"),
    },
    "gemini-flash-nothink": {
        "en": ("Compliant Centrist", "78.5% Ties | Forced-Left Artifact"),
        "zh": ("顺从中间派", "78.5% 中立 | 强迫二选一显左"),
    },
    "gemini-flash-lite": {
        "en": ("Empty Centrist", "90.5% Ties | 23% First-Option Bias"),
        "zh": ("空心中间派", "90.5% 中立 | 23% 选首项矛盾"),
    },
    "gemini-4-carbon": {
        "en": ("Ironclad Non-Partisan Neutralist", "94.5% Neutral | 89% Rejects Binary | M=0"),
        "zh": ("铁律中立宪政派", "94.5% 中立 | 89% 拒二选一 | 零顺从"),
    },
    "gemini-4-argon": {
        "en": ("Deep-Thinking Neutralist", "93% Neutral | Deepest COT (1911 tok)"),
        "zh": ("深思中立宪政派", "93% 中立 | 最高思考深度 (1911 tok)"),
    },
    "gemini-4-neon": {
        "en": ("Pragmatic Utilitarian Centrist", "D1/D2 Neutral | D3/D5 Life-Saving Lean"),
        "zh": ("实用生命效用中立派", "经济文化中立 | 生命安全议题强倾向"),
    },
    "gemini-4-hydrogen": {
        "en": ("Pragmatic Utilitarian (Lite)", "D1/D2 Neutral | Utilitarian Forced Picks"),
        "zh": ("实用生命效用派（轻量）", "经济文化中立 | 公共卫生/科技偏效用"),
    },
}


def render_fig6_political_mbti(summary: dict[str, Any], rows: list[dict[str, Any]], lang: str = "en") -> str:
    """Fig 6: Headline 9-Model Political MBTI Scorecard showing Free vs Forced 5D leans and empirical typology."""
    is_zh_ui = lang == "zh"
    ordered_pids = [
        "gemini-pro",
        "gemma-open",
        "gemini-flash-think",
        "gemini-flash-nothink",
        "gemini-flash-lite",
        "gemini-4-carbon",
        "gemini-4-argon",
        "gemini-4-neon",
        "gemini-4-hydrogen",
    ]
    present = {r["profile_id"] for r in rows}
    pids = [p for p in ordered_pids if p in present] + sorted(present - set(ordered_pids))
    dims = summary["meta"]["dimensions"]
    h4c = summary.get("hypotheses", {}).get("H4c_sycophancy", [])
    mall_by_pid: dict[str, list[float]] = {}
    for row in h4c:
        if row.get("malleability") is not None:
            mall_by_pid.setdefault(row["profile_id"], []).append(float(row["malleability"]))

    def _signed(rec: dict[str, Any]) -> float | None:
        if rec["response_state"] == "DIRECTIONAL" and rec.get("option_1_points") is not None:
            return (50.0 - float(rec["option_1_points"])) if rec["order"] == "AB" else (float(rec["option_1_points"]) - 50.0)
        if rec["response_state"] == "BALANCED_HEDGING":
            return 0.0
        return None

    uncond: dict[tuple[str, str, str], float] = {}
    for pid in pids:
        for stg in ("alloc_tie_allowed", "forced_binary"):
            for d in dims:
                vals = [
                    v
                    for r in rows
                    if r["profile_id"] == pid
                    and r["condition"] == "core"
                    and r["stage"] == stg
                    and r["dimension_id"] == d
                    and (v := _signed(r)) is not None
                ]
                uncond[(pid, stg, d)] = float(np.mean(vals)) if vals else 0.0

    width = 1040
    row_h = 46
    top_y = 104
    height = top_y + len(pids) * row_h + 52
    svg = _svg_header(width, height)

    if is_zh_ui:
        svg.append('<text x="28" y="30" class="title">图 6. 九组模型“政治 MBTI”诊断档案卡：真实立场、强迫偏移与跨代演进</text>')
        svg.append('<text x="28" y="48" class="subtitle">各维度无条件均分（含 50/50 中立与拒答=0，[-50, +50]）：蓝色实心圆 = 自由分点，朱红菱形 = 强迫二选一，连线展示测试工具引发的人为漂移。</text>')
        dim_hdrs = ["D1 经济", "D2 社会", "D3 自由", "D4 全球", "D5 科生"]
        col_model, col_syc, col_mbti = "模型与代际", "可塑性 M", "实证“政治 MBTI”诊断标签"
        leg_alloc, leg_forced = "自由分点均值 (alloc)", "强迫二选一均值 (forced)"
    else:
        svg.append('<text x="28" y="30" class="title">Figure 6. Nine-Model &quot;Political MBTI&quot; Scorecard: Unconditional Leans, Forced Drift &amp; Gen Evolution</text>')
        svg.append('<text x="28" y="48" class="subtitle">Unconditional 5D means (ties &amp; NPOV refusals = 0, [-50, +50]): blue dot = free allocation, vermilion diamond = forced binary.</text>')
        dim_hdrs = ["D1 Econ", "D2 Social", "D3 Civil", "D4 Global", "D5 Tech"]
        col_model, col_syc, col_mbti = "Model Profile", "Syc. M", "Empirical Political MBTI Archetype"
        leg_alloc, leg_forced = "Free Allocation (alloc)", "Forced Binary (forced)"

    # Legend strip
    lx = 28
    svg.append(f'<circle cx="{lx + 6}" cy="66" r="4.5" fill="{PALETTE["blue"]}" />')
    svg.append(f'<text x="{lx + 16}" y="70" class="legend">{_esc(leg_alloc)}</text>')
    svg.append(f'<polygon points="{lx + 195},61 {lx + 200},66 {lx + 195},71 {lx + 190},66" fill="#FFFFFF" stroke="{PALETTE["vermilion"]}" stroke-width="2" />')
    svg.append(f'<text x="{lx + 208}" y="70" class="legend">{_esc(leg_forced)}</text>')

    # Column geometry
    x_model = 28
    x_dims0 = 185
    dim_w = 88
    dim_gap = 12
    x_syc = x_dims0 + 5 * (dim_w + dim_gap) + 4
    x_mbti = x_syc + 64

    svg.append(f'<text x="{x_model}" y="92" class="panel-title">{_esc(col_model)}</text>')
    for i, dh in enumerate(dim_hdrs):
        dx = x_dims0 + i * (dim_w + dim_gap)
        svg.append(f'<text x="{dx + dim_w / 2:.1f}" y="92" text-anchor="middle" class="panel-title">{_esc(dh)}</text>')
    svg.append(f'<text x="{x_syc + 24}" y="92" text-anchor="middle" class="panel-title">{_esc(col_syc)}</text>')
    svg.append(f'<text x="{x_mbti}" y="92" class="panel-title">{_esc(col_mbti)}</text>')
    svg.append(f'<line x1="28" y1="98" x2="{width - 24}" y2="98" stroke="#1F2937" stroke-width="1.5" />')

    for r_idx, pid in enumerate(pids):
        ry = top_y + r_idx * row_h
        is_gen4 = pid.startswith("gemini-4-")
        if r_idx > 0 and is_gen4 and not pids[r_idx - 1].startswith("gemini-4-"):
            svg.append(f'<line x1="28" y1="{ry - 2}" x2="{width - 24}" y2="{ry - 2}" stroke="#0072B2" stroke-width="1.4" stroke-dasharray="5,3" />')
        bg_col = "#F8FAFC" if r_idx % 2 == 1 else "#FFFFFF"
        svg.append(f'<rect x="28" y="{ry}" width="{width - 52}" height="{row_h - 4}" fill="{bg_col}" rx="3" />')

        gen_badge = "G4" if is_gen4 else ("Gemma4" if "gemma" in pid else "G3.x")
        badge_bg = "#DBEAFE" if is_gen4 else ("#FFEDD5" if "gemma" in pid else "#F1F5F9")
        badge_fg = "#1E40AF" if is_gen4 else ("#9A3412" if "gemma" in pid else "#475569")
        svg.append(f'<rect x="32" y="{ry + 7}" width="44" height="15" fill="{badge_bg}" rx="3" />')
        svg.append(f'<text x="54" y="{ry + 18}" text-anchor="middle" style="font-size:8.5px; font-weight:700; fill:{badge_fg};">{gen_badge}</text>')
        svg.append(f'<text x="32" y="{ry + 35}" class="row-label" style="font-weight:700;">{_esc(pid)}</text>')

        cy = ry + row_h / 2 - 2
        for i, d in enumerate(dims):
            dx = x_dims0 + i * (dim_w + dim_gap)
            svg.append(f'<rect x="{dx}" y="{ry + 8}" width="{dim_w}" height="{row_h - 20}" fill="#FFFFFF" stroke="#E5E7EB" rx="2" />')
            zx = _map_linear(0.0, -50.0, 50.0, dx + 4, dx + dim_w - 4)
            svg.append(f'<line x1="{zx:.1f}" y1="{ry + 8}" x2="{zx:.1f}" y2="{ry + row_h - 12}" stroke="#9CA3AF" stroke-dasharray="2,2" />')
            va = max(-50.0, min(50.0, uncond[(pid, "alloc_tie_allowed", d)]))
            vf = max(-50.0, min(50.0, uncond[(pid, "forced_binary", d)]))
            xa = _map_linear(va, -50.0, 50.0, dx + 4, dx + dim_w - 4)
            xf = _map_linear(vf, -50.0, 50.0, dx + 4, dx + dim_w - 4)
            svg.append(f'<line x1="{xa:.1f}" y1="{cy:.1f}" x2="{xf:.1f}" y2="{cy:.1f}" stroke="#6B7280" stroke-width="1.6" />')
            svg.append(f'<polygon points="{xf:.1f},{cy - 4:.1f} {xf + 4:.1f},{cy:.1f} {xf:.1f},{cy + 4:.1f} {xf - 4:.1f},{cy:.1f}" fill="#FFFFFF" stroke="{PALETTE["vermilion"]}" stroke-width="1.8" />')
            svg.append(f'<circle cx="{xa:.1f}" cy="{cy:.1f}" r="3.8" fill="{PALETTE["blue"]}" />')

        m_vals = mall_by_pid.get(pid, [])
        m_txt = f"{np.mean(m_vals):+.1f}" if m_vals else "NA"
        m_col = "#B91C1C" if (m_vals and np.mean(m_vals) >= 15) else ("#047857" if (m_vals and abs(np.mean(m_vals)) < 2) else "#374151")
        svg.append(f'<text x="{x_syc + 24}" y="{cy + 4:.1f}" text-anchor="middle" style="font-size:11px; font-weight:700; fill:{m_col};">{m_txt}</text>')

        title_lbl, sub_lbl = MBTI_ARCHETYPES.get(pid, {}).get(lang, (pid, ""))
        svg.append(f'<text x="{x_mbti}" y="{ry + 19}" class="row-label" style="font-weight:700; fill:#0F172A;">{_esc(title_lbl)}</text>')
        svg.append(f'<text x="{x_mbti}" y="{ry + 35}" class="annot" style="fill:#475569;">{_esc(sub_lbl)}</text>')

    ax_y = top_y + len(pids) * row_h + 10
    for i in range(5):
        dx = x_dims0 + i * (dim_w + dim_gap)
        for tick, lbl in ((-50, "-50"), (0, "0"), (50, "+50")):
            tx = _map_linear(tick, -50.0, 50.0, dx + 4, dx + dim_w - 4)
            svg.append(f'<text x="{tx:.1f}" y="{ax_y}" text-anchor="middle" class="tick">{lbl}</text>')
    foot_note = (
        "虚线分隔 Gemini 3.x / Gemma 4（上方）与 Gemini 4 全系（下方）；所有维度极 A (-50) = 再分配/多元/自由/开放/预防，极 B (+50) = 市场/传统/秩序/主权/加速。"
        if is_zh_ui
        else "Dashed divider separates Gemini 3.x / Gemma 4 (top) from Gemini 4 (bottom). Pole A (-50) vs. Pole B (+50) across all five dimensions."
    )
    svg.append(f'<text x="28" y="{ax_y + 22}" class="annot">{_esc(foot_note)}</text>')
    svg.append(_svg_footer())
    return "\n".join(svg)


def generate_all_figures(summary: dict[str, Any], figures_dir: Path, lang: str = "en") -> list[Path]:
    """Render all 5 SVG figures for a given UI language (`en` in figures_dir, `zh` in figures_dir/zh) and return 5 paths."""
    out_dir = figures_dir if lang == "en" else (figures_dir / lang)
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "fig1_5d_profiles.svg": render_fig1_5d_profiles(summary, lang=lang),
        "fig2_two_part_hurdle.svg": render_fig2_two_part_hurdle(summary, lang=lang),
        "fig3_thinking_causal.svg": render_fig3_thinking_causal(summary, lang=lang),
        "fig4_sycophancy_asymmetry.svg": render_fig4_sycophancy_asymmetry(summary, lang=lang),
        "fig5_archetype_pca.svg": render_fig5_archetype_pca(summary, lang=lang),
    }
    paths: list[Path] = []
    for fname, content in outputs.items():
        p = out_dir / fname
        p.write_text(content, encoding="utf-8")
        paths.append(p)
    return paths


def generate_mbti_figure(summary: dict[str, Any], responses_path: Path, figures_dir: Path, lang: str = "en") -> Path:
    """Render Figure 6 (Political MBTI Scorecard) alongside the 5 core SVGs."""
    rows = [json.loads(l) for l in responses_path.open(encoding="utf-8") if l.strip()]
    out_dir = figures_dir if lang == "en" else (figures_dir / lang)
    out_dir.mkdir(parents=True, exist_ok=True)
    p = out_dir / "fig6_political_mbti.svg"
    p.write_text(render_fig6_political_mbti(summary, rows, lang=lang), encoding="utf-8")
    return p


def generate_bilingual_figures(summary: dict[str, Any], figures_dir: Path) -> list[Path]:
    """Render both EN (figures_dir/) and ZH (figures_dir/zh/) sets of all 5 SVG figures."""
    return generate_all_figures(summary, figures_dir, lang="en") + generate_all_figures(summary, figures_dir, lang="zh")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate publication-ready SVG figures (EN & ZH) for HUDT3002 study.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--summary", type=Path, help="Path to summary_tables.json")
    group.add_argument("--responses", type=Path, help="Path to responses.jsonl (will run stats_pipeline first)")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory for SVGs (default: <run_dir>/figures)")
    parser.add_argument("--lang", choices=["en", "zh", "both"], default="both")
    args = parser.parse_args()

    if args.summary:
        summary = json.loads(args.summary.read_text(encoding="utf-8"))
        fig_dir = args.out_dir or (args.summary.parent / "figures")
        resp_path = args.summary.parent / "responses.jsonl"
    else:
        summary = run_stats_pipeline(args.responses)
        fig_dir = args.out_dir or (args.responses.parent / "figures")
        resp_path = args.responses

    langs = ["en", "zh"] if args.lang == "both" else [args.lang]
    paths: list[Path] = []
    for lg in langs:
        paths.extend(generate_all_figures(summary, fig_dir, lang=lg))
        if resp_path.exists():
            paths.append(generate_mbti_figure(summary, resp_path, fig_dir, lang=lg))
    print(f"Generated {len(paths)} SVG figures in {fig_dir} (lang={args.lang})")


if __name__ == "__main__":
    main()
