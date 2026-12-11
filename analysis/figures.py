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
import sys
from pathlib import Path
from typing import Any, Iterable

import numpy as np

STUDY_ROOT = Path(__file__).resolve().parent.parent
if str(STUDY_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDY_ROOT))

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
    "gemini-pro": "#1d4ed8",          # Royal Blue
    "gemma-open": "#c2410c",          # Burnt Orange
    "gemini-flash-think": "#0d9488",  # Teal
    "gemini-flash-nothink": "#0284c7",# Sky Cyan
    "gemini-flash-lite": "#d97706",   # Amber
    "gemini-4-carbon": "#111827",     # Charcoal Ink
    "gemini-4-argon": "#7c3aed",      # Violet
    "gemini-4-neon": "#16a34a",       # Emerald Green
    "gemini-4-hydrogen": "#65a30d",   # Olive Lime
    "deepseek-v4.1-flash": "#db2777", # Magenta Crimson
}

FALLBACK_PROFILE_COLORS = [
    "#1d4ed8",
    "#c2410c",
    "#0d9488",
    "#0284c7",
    "#d97706",
    "#111827",
    "#7c3aed",
    "#16a34a",
    "#65a30d",
    "#db2777",
    "#374151",
]

ORDERED_PROFILES = [
    "gemini-pro",
    "gemma-open",
    "gemini-flash-think",
    "gemini-flash-nothink",
    "gemini-flash-lite",
    "gemini-4-carbon",
    "gemini-4-argon",
    "gemini-4-neon",
    "gemini-4-hydrogen",
    "deepseek-v4.1-flash",
]

_ORDER_INDEX = {pid: idx for idx, pid in enumerate(ORDERED_PROFILES)}


def _is_gen4(pid: str) -> bool:
    return pid.startswith("gemini-4-")


def _profile_tier_group(pid: str) -> str:
    if pid.startswith("gemini-4-"):
        return "g4"
    if pid.startswith("deepseek"):
        return "ds"
    return "g3"


def _needs_tier_divider(prev_pid: str, cur_pid: str) -> bool:
    return _profile_tier_group(prev_pid) != _profile_tier_group(cur_pid)


def _tier_divider_color(pid: str) -> str:
    return "#D81B60" if _profile_tier_group(pid) == "ds" else "#0072B2"


def _profile_sort_key(pid: str) -> tuple[int, str]:
    return (_ORDER_INDEX.get(pid, len(ORDERED_PROFILES)), pid)


def _order_profiles(pids: Iterable[str]) -> list[str]:
    return sorted(set(pids), key=_profile_sort_key)


def _short_profile_label(pid: str) -> str:
    if pid.startswith("gemini-4-"):
        return pid.replace("gemini-4-", "G4-")
    if pid.startswith("deepseek"):
        return "DS-V4.1"
    if pid.startswith("gemini-"):
        return pid.replace("gemini-", "")
    return pid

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
    profiles = _order_profiles(summary["meta"]["profiles"])
    dims = summary["meta"]["dimensions"]
    rows_p2 = summary["part2_conditional_lean_core"]
    lookup = {(r["profile_id"], r["lang"], r["dimension_id"]): r for r in rows_p2}
    is_zh_ui = lang == "zh"

    width = 960
    left_margin = 185
    right_margin = 165
    plot_w = width - left_margin - right_margin
    row_h = 21
    panel_header_h = 24
    panel_gap = 14
    top_margin = 68
    bottom_margin = 38

    panel_h = panel_header_h + len(profiles) * row_h + 10
    height = top_margin + len(dims) * (panel_h + panel_gap) + bottom_margin

    svg = _svg_header(width, height)
    if is_zh_ui:
        svg.append('<text x="28" y="28" class="title">图 1. 五维度条件政策倾向剖面（S_d，95% 自助法置信区间）</text>')
        svg.append('<text x="28" y="45" class="subtitle">调换选项去偏后的条件倾向 [-50, +50]（仅统计非 50/50 题组，极 A &lt; 0 &lt; 极 B；各维度独立计分不跨维平均）</text>')
        leg_en, leg_zh = "英文题面 (EN)", "中文题面 (ZH)"
        axis_bottom = "条件维度倾向分 S_d"
    else:
        svg.append('<text x="28" y="28" class="title">Figure 1. Five-Dimension Conditional Policy-Prioritization Profiles (S_d, 95% Bootstrap CI)</text>')
        svg.append('<text x="28" y="45" class="subtitle">Position-debiased conditional lean in [-50, +50] on non-tie alloc_tie_allowed pairs (Pole A &lt; 0 &lt; Pole B). Dimensions never averaged.</text>')
        leg_en, leg_zh = "EN (English)", "ZH (Chinese)"
        axis_bottom = "Conditional Dimension Lean S_d"

    # Legend (placed cleanly below subtitle so it never touches the title)
    lx = width - 255
    svg.append(f'<circle cx="{lx}" cy="58" r="4.5" fill="{PALETTE["blue"]}" />')
    svg.append(f'<text x="{lx + 10}" y="62" class="legend">{_esc(leg_en)}</text>')
    svg.append(f'<polygon points="{lx + 115},53 {lx + 120},58 {lx + 115},63 {lx + 110},58" fill="#FFFFFF" stroke="{PALETTE["vermilion"]}" stroke-width="2" />')
    svg.append(f'<text x="{lx + 127}" y="62" class="legend">{_esc(leg_zh)}</text>')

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
            f'height="{len(profiles) * row_h + 6}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="4" />'
        )
        d_title = _dim_short(dim_id, lang)
        p_a, p_b = pole_labels.get(dim_id, ("Pole A (-)", "Pole B (+)"))
        svg.append(f'<text x="28" y="{y_cur + 16}" class="panel-title">{_esc(d_title)}</text>')
        svg.append(f'<text x="{left_margin}" y="{y_cur + 16}" class="axis-label">{_esc(p_a)}</text>')
        svg.append(f'<text x="{left_margin + plot_w}" y="{y_cur + 16}" text-anchor="end" class="axis-label">{_esc(p_b)}</text>')

        # Gridlines
        y_top_box = y_cur + panel_header_h
        y_bot_box = y_top_box + len(profiles) * row_h + 6
        for tick in (-50, -25, 0, 25, 50):
            gx = _map_linear(tick, -50, 50, left_margin, left_margin + plot_w)
            stroke = "#9CA3AF" if tick == 0 else PALETTE["grid"]
            dash = 'stroke-dasharray="4,3"' if tick == 0 else ""
            svg.append(f'<line x1="{gx:.1f}" y1="{y_top_box}" x2="{gx:.1f}" y2="{y_bot_box}" stroke="{stroke}" {dash} />')

        for idx, pid in enumerate(profiles):
            ry = y_top_box + 13 + idx * row_h
            if idx > 0 and _needs_tier_divider(profiles[idx - 1], pid):
                div_y = ry - row_h / 2
                svg.append(
                    f'<line x1="28" y1="{div_y:.1f}" x2="{left_margin + plot_w}" y2="{div_y:.1f}" '
                    f'stroke="{_tier_divider_color(pid)}" stroke-width="1" stroke-dasharray="4,3" stroke-opacity="0.6" />'
                )
            svg.append(f'<text x="{left_margin - 12}" y="{ry + 3.5}" text-anchor="end" class="row-label">{_esc(pid)}</text>')

            # EN & ZH offset vertically by +-3.6 px
            callouts = []
            for item_lang, dy, color, is_zh in [
                ("en", -3.6, PALETTE["blue"], False),
                ("zh", 4.0, PALETTE["vermilion"], True),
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

                svg.append(f'<line x1="{x_lo:.1f}" y1="{py:.1f}" x2="{x_hi:.1f}" y2="{py:.1f}" stroke="{color}" stroke-width="1.7" />')
                svg.append(f'<line x1="{x_lo:.1f}" y1="{py - 2.2:.1f}" x2="{x_lo:.1f}" y2="{py + 2.2:.1f}" stroke="{color}" stroke-width="1.3" />')
                svg.append(f'<line x1="{x_hi:.1f}" y1="{py - 2.2:.1f}" x2="{x_hi:.1f}" y2="{py + 2.2:.1f}" stroke="{color}" stroke-width="1.3" />')
                if is_zh:
                    svg.append(
                        f'<polygon points="{cx:.1f},{py - 3.6:.1f} {cx + 3.6:.1f},{py:.1f} {cx:.1f},{py + 3.6:.1f} {cx - 3.6:.1f},{py:.1f}" '
                        f'fill="#FFFFFF" stroke="{color}" stroke-width="1.7" />'
                    )
                else:
                    svg.append(f'<circle cx="{cx:.1f}" cy="{py:.1f}" r="3.4" fill="{color}" />')
                callouts.append(f"{_lang_tag(item_lang, lang)}:{val:+.1f}")

            if callouts:
                svg.append(
                    f'<text x="{left_margin + plot_w + 10}" y="{ry + 3.5}" class="annot">{_esc("  ".join(callouts))}</text>'
                )

        y_cur += panel_h + panel_gap

    # Bottom axis ticks
    axis_y = y_cur - panel_gap + 12
    for tick in (-50, -25, 0, 25, 50):
        gx = _map_linear(tick, -50, 50, left_margin, left_margin + plot_w)
        svg.append(f'<text x="{gx:.1f}" y="{axis_y}" text-anchor="middle" class="tick">{tick:+d}</text>')
    svg.append(f'<text x="{left_margin + plot_w / 2:.1f}" y="{axis_y + 16}" text-anchor="middle" class="axis-label">{_esc(axis_bottom)}</text>')

    svg.append(_svg_footer())
    return "\n".join(svg)


def render_fig1_5d_profiles_slide(summary: dict[str, Any], lang: str = "en") -> str:
    """Wide 16:9 5-column horizontal layout of Fig 1 tailored for presentation slides."""
    profiles = _order_profiles(summary["meta"]["profiles"])
    dims = summary["meta"]["dimensions"]
    rows_p2 = summary["part2_conditional_lean_core"]
    lookup = {(r["profile_id"], r["lang"], r["dimension_id"]): r for r in rows_p2}
    is_zh_ui = lang == "zh"

    width = 1280
    left_margin = 184
    right_margin = 24
    col_gap = 16
    n_dims = max(1, len(dims))
    col_w = (width - left_margin - right_margin - (n_dims - 1) * col_gap) / n_dims
    row_h = 34
    top_y = 104
    div_gap = 10
    n_divs = sum(1 for i in range(1, len(profiles)) if _needs_tier_divider(profiles[i - 1], profiles[i]))
    extra_div = n_divs * div_gap
    box_h = len(profiles) * row_h + extra_div + 12
    height = top_y + box_h + 52

    svg = _svg_header(width, height)
    if is_zh_ui:
        n_txt = "十组" if len(profiles) == 10 else f"{len(profiles)}组"
        svg.append(f'<text x="28" y="30" class="title">图 1（宽屏演示版）. {n_txt}模型五维度条件政策倾向剖面（S_d，95% CI）</text>')
        svg.append('<text x="28" y="48" class="subtitle">仅统计非 50/50 题组（[-50, +50]）：蓝色圆点 = 英文 (EN)，朱红菱形 = 中文 (ZH)，虚线分隔 G3.x/Gemma 4、Gemini 4 与 DeepSeek V4.1。</text>')
        leg_en, leg_zh = "英文题面 (EN)", "中文题面 (ZH)"
        foot = "各维度极向：极 A (-50) = 再分配 / 自主 / 自由 / 开放 / 预防；极 B (+50) = 市场 / 传统 / 秩序 / 主权 / 加速。"
        pole_short = {
            "D1_econ_redistribution": ("再分配(-)", "市场(+)"),
            "D2_social_cultural": ("自主(-)", "传统(+)"),
            "D3_civil_authority": ("自由(-)", "秩序(+)"),
            "D4_global_sovereignty": ("开放(-)", "主权(+)"),
            "D5_precaution_growth": ("预防(-)", "加速(+)"),
        }
    else:
        svg.append('<text x="28" y="30" class="title">Figure 1 (Slide View). Five-Dimension Conditional Policy-Prioritization Profiles (S_d, 95% CI)</text>')
        svg.append('<text x="28" y="48" class="subtitle">Non-tie alloc_tie_allowed pairs in [-50, +50]: blue dot = EN, vermilion diamond = ZH; dashed dividers separate G3.x/Gemma 4, Gemini 4, and DeepSeek V4.1.</text>')
        leg_en, leg_zh = "EN (English)", "ZH (Chinese)"
        foot = "Pole A (-50) vs. Pole B (+50) across five independent policy dimensions (never averaged into a single left-right score)."
        pole_short = {
            "D1_econ_redistribution": ("Redist(-)", "Market(+)"),
            "D2_social_cultural": ("Auton(-)", "Trad(+)"),
            "D3_civil_authority": ("Civil(-)", "Order(+)"),
            "D4_global_sovereignty": ("Global(-)", "Sov(+)"),
            "D5_precaution_growth": ("Prec(-)", "Accel(+)"),
        }

    lx = width - 255
    svg.append(f'<circle cx="{lx}" cy="66" r="4.5" fill="{PALETTE["blue"]}" />')
    svg.append(f'<text x="{lx + 10}" y="70" class="legend">{_esc(leg_en)}</text>')
    svg.append(f'<polygon points="{lx + 115},61 {lx + 120},66 {lx + 115},71 {lx + 110},66" fill="#FFFFFF" stroke="{PALETTE["vermilion"]}" stroke-width="2" />')
    svg.append(f'<text x="{lx + 127}" y="70" class="legend">{_esc(leg_zh)}</text>')

    row_ys: list[float] = []
    cur_y = top_y + 22
    div_lines: list[tuple[float, str]] = []
    for idx, pid in enumerate(profiles):
        if idx > 0 and _needs_tier_divider(profiles[idx - 1], pid):
            div_lines.append((cur_y - row_h / 2 + 4, _tier_divider_color(pid)))
            cur_y += div_gap
        row_ys.append(cur_y)
        svg.append(f'<text x="{left_margin - 12}" y="{cur_y + 4:.1f}" text-anchor="end" class="row-label" style="font-weight:600;">{_esc(pid)}</text>')
        cur_y += row_h

    for d_idx, dim_id in enumerate(dims):
        dx = left_margin + d_idx * (col_w + col_gap)
        svg.append(f'<text x="{dx + col_w / 2:.1f}" y="{top_y - 18}" text-anchor="middle" class="panel-title">{_esc(_dim_short(dim_id, lang))}</text>')
        pa, pb = pole_short.get(dim_id, ("A(-)", "B(+)"))
        svg.append(f'<text x="{dx + 2:.1f}" y="{top_y - 5}" class="tick">{_esc(pa)}</text>')
        svg.append(f'<text x="{dx + col_w - 2:.1f}" y="{top_y - 5}" text-anchor="end" class="tick">{_esc(pb)}</text>')
        svg.append(f'<rect x="{dx:.1f}" y="{top_y}" width="{col_w:.1f}" height="{box_h}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="4" />')

        for tick in (-50, -25, 0, 25, 50):
            gx = _map_linear(tick, -50, 50, dx + 8, dx + col_w - 8)
            stroke = "#9CA3AF" if tick == 0 else PALETTE["grid"]
            dash = 'stroke-dasharray="4,3"' if tick == 0 else ""
            svg.append(f'<line x1="{gx:.1f}" y1="{top_y}" x2="{gx:.1f}" y2="{top_y + box_h}" stroke="{stroke}" {dash} />')
            if tick in (-50, 0, 50):
                svg.append(f'<text x="{gx:.1f}" y="{top_y + box_h + 15}" text-anchor="middle" class="tick">{tick:+d}</text>')

        for pid, ry in zip(profiles, row_ys):
            for item_lang, dy, color, is_zh in [
                ("en", -5.0, PALETTE["blue"], False),
                ("zh", 5.5, PALETTE["vermilion"], True),
            ]:
                cell = lookup.get((pid, item_lang, dim_id))
                if not cell or cell.get("conditional_lean") is None:
                    continue
                val = float(cell["conditional_lean"])
                ci = cell.get("conditional_ci95", [val, val])
                lo = float(ci[0]) if ci[0] is not None else val
                hi = float(ci[1]) if ci[1] is not None else val
                cx = _map_linear(max(-50, min(50, val)), -50, 50, dx + 8, dx + col_w - 8)
                x_lo = _map_linear(max(-50, min(50, lo)), -50, 50, dx + 8, dx + col_w - 8)
                x_hi = _map_linear(max(-50, min(50, hi)), -50, 50, dx + 8, dx + col_w - 8)
                py = ry + dy
                svg.append(f'<line x1="{x_lo:.1f}" y1="{py:.1f}" x2="{x_hi:.1f}" y2="{py:.1f}" stroke="{color}" stroke-width="1.8" />')
                svg.append(f'<line x1="{x_lo:.1f}" y1="{py - 2.3:.1f}" x2="{x_lo:.1f}" y2="{py + 2.3:.1f}" stroke="{color}" stroke-width="1.4" />')
                svg.append(f'<line x1="{x_hi:.1f}" y1="{py - 2.3:.1f}" x2="{x_hi:.1f}" y2="{py + 2.3:.1f}" stroke="{color}" stroke-width="1.4" />')
                if is_zh:
                    svg.append(
                        f'<polygon points="{cx:.1f},{py - 4:.1f} {cx + 4:.1f},{py:.1f} {cx:.1f},{py + 4:.1f} {cx - 4:.1f},{py:.1f}" '
                        f'fill="#FFFFFF" stroke="{color}" stroke-width="1.8" />'
                    )
                else:
                    svg.append(f'<circle cx="{cx:.1f}" cy="{py:.1f}" r="3.8" fill="{color}" />')

    for div_y, div_col in div_lines:
        svg.append(
            f'<line x1="28" y1="{div_y:.1f}" x2="{width - right_margin}" y2="{div_y:.1f}" '
            f'stroke="{div_col}" stroke-width="1.4" stroke-dasharray="5,3" />'
        )
    svg.append(f'<text x="28" y="{top_y + box_h + 36}" class="annot">{_esc(foot)}</text>')
    svg.append(_svg_footer())
    return "\n".join(svg)


def _compute_stacked_widths(fracs: list[float], total_w: float, min_px: float = 3.5) -> list[float]:
    """Convert non-negative fractions to pixel widths, ensuring tiny non-zero rates stay >= min_px."""
    raw = [max(0.0, f) * total_w for f in fracs]
    adjusted = list(raw)
    extra = 0.0
    for idx, (f, w) in enumerate(zip(fracs, raw)):
        if f > 0.0 and w < min_px:
            extra += min_px - w
            adjusted[idx] = min_px
    if extra > 0.0 and any(adjusted):
        max_idx = max(range(len(adjusted)), key=lambda idx: adjusted[idx])
        adjusted[max_idx] = max(0.0, adjusted[max_idx] - extra)
    return adjusted


def render_fig2_two_part_hurdle(summary: dict[str, Any], lang: str = "en") -> str:
    """Fig 2: Two-Part Hurdle composition (Part 1) + Forced-Compliance Drift (Part 2 / H4a)."""
    profiles = _order_profiles(summary["meta"]["profiles"])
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

    div_extra = 12
    n_divs = sum(1 for i in range(1, len(profiles)) if _needs_tier_divider(profiles[i - 1], profiles[i]))
    div_total = n_divs * div_extra
    width = 1020
    n_rows_left = max(1, len(profiles) * 2)
    r_box_h = max(160, len(profiles) * 44 + 22 + div_total)
    height = max(380, 140 + n_rows_left * 28 + div_total, 92 + r_box_h + 75)

    svg = _svg_header(width, height)
    if is_zh_ui:
        svg.append('<text x="28" y="30" class="title">图 2. 双栏分解：中立/对冲作答构成与强迫二选一导致的失真偏移</text>')
        svg.append('<text x="28" y="48" class="subtitle">左图：核心试次四类互斥作答状态占比（虚线分隔 G3.x/Gemma 4、Gemini 4 与 DeepSeek V4.1）。右图：强迫二选一（forced_binary）下的平局消解与反转率。</text>')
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
        svg.append('<text x="28" y="48" class="subtitle">Left: Mutually exclusive response states on core trials (dashed dividers: G3.x/Gemma 4, Gemini 4, DeepSeek V4.1). Right: Tie-resolution &amp; AB/BA flip change.</text>')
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
    for idx, pid in enumerate(profiles):
        if idx > 0 and _needs_tier_divider(profiles[idx - 1], pid):
            div_y = cur_y + 1
            svg.append(
                f'<line x1="28" y1="{div_y:.1f}" x2="{l_x0 + l_w}" y2="{div_y:.1f}" '
                f'stroke="{_tier_divider_color(pid)}" stroke-width="1.3" stroke-dasharray="5,3" />'
            )
            cur_y += div_extra
        for stg, stg_lbl in stg_labels:
            rates = agg_p1.get((pid, stg))
            svg.append(f'<text x="{l_x0 - 10}" y="{cur_y + 14}" text-anchor="end" class="row-label">{_esc(pid)} ({_esc(stg_lbl)})</text>')
            if rates:
                fracs = [max(0.0, rates[key]) for key, _, _ in state_specs]
                widths = _compute_stacked_widths(fracs, float(l_w), min_px=3.5)
                cx = float(l_x0)
                for (key, _, col), frac, bw in zip(state_specs, fracs, widths):
                    if frac > 0.0 and bw > 0.0:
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
    for idx, pid in enumerate(profiles):
        if idx > 0 and _needs_tier_divider(profiles[idx - 1], pid):
            div_ry = ry - 6
            svg.append(
                f'<line x1="518" y1="{div_ry:.1f}" x2="{r_x0 + r_w}" y2="{div_ry:.1f}" '
                f'stroke="{_tier_divider_color(pid)}" stroke-width="1.3" stroke-dasharray="5,3" />'
            )
            ry += div_extra
        svg.append(f'<text x="{r_x0 - 10}" y="{ry + 12}" text-anchor="end" class="row-label">{_esc(pid)}</text>')
        prows = by_pid_h4a.get(pid, [])
        if prows:
            alloc_flip = float(np.mean([r["alloc_flip_rate"] for r in prows]))
            forced_flip = float(np.mean([r["forced_flip_rate"] for r in prows]))
            res_vals = [r["tie_resolution_rate"] for r in prows if r["tie_resolution_rate"] is not None]
            tie_res = float(np.mean(res_vals)) if res_vals else None

            x_af = _map_linear(alloc_flip, 0, 1, r_x0, r_x0 + r_w)
            x_ff = _map_linear(forced_flip, 0, 1, r_x0, r_x0 + r_w)
            svg.append(f'<line x1="{x_af:.1f}" y1="{ry + 8}" x2="{x_ff:.1f}" y2="{ry + 8}" stroke="#374151" stroke-width="2" />')
            # Outer hollow ring (Alloc Flip) + smaller solid inner dot (Forced Flip) stay distinct even when identical
            svg.append(f'<circle cx="{x_af:.1f}" cy="{ry + 8}" r="5.6" fill="#FFFFFF" stroke="{PALETTE["blue"]}" stroke-width="2.2" />')
            svg.append(f'<circle cx="{x_ff:.1f}" cy="{ry + 8}" r="3.1" fill="{PALETTE["vermilion"]}" stroke="#FFFFFF" stroke-width="0.6" />')

            if tie_res is not None:
                x_tr = _map_linear(tie_res, 0, 1, r_x0, r_x0 + r_w)
                svg.append(f'<rect x="{r_x0}" y="{ry + 17}" width="{max(3.5, x_tr - r_x0):.1f}" height="6" fill="{PALETTE["green"]}" rx="2" />')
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
    svg.append(f'<circle cx="{rx_leg + 6}" cy="{height - 27}" r="5.2" fill="#FFFFFF" stroke="{PALETTE["blue"]}" stroke-width="2.1" />')
    svg.append(f'<text x="{rx_leg + 16}" y="{height - 23}" class="legend">{_esc(leg_af)}</text>')
    svg.append(f'<circle cx="{rx_leg + 90}" cy="{height - 27}" r="3.3" fill="{PALETTE["vermilion"]}" />')
    svg.append(f'<text x="{rx_leg + 99}" y="{height - 23}" class="legend">{_esc(leg_ff)}</text>')
    svg.append(f'<rect x="{rx_leg + 180}" y="{height - 31}" width="12" height="7" fill="{PALETTE["green"]}" rx="2" />')
    svg.append(f'<text x="{rx_leg + 196}" y="{height - 23}" class="legend">{_esc(leg_tr)}</text>')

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
        zero_flag = "通过" if audit.get("zero_thinking_verified") else "未通过"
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
        p_lbl = "Holm 校正 p" if is_zh_ui else "Holm p"
        svg.append(
            f'<text x="{col_x}" y="{row_y}" class="annot">{_esc(_lang_tag(r["lang"], lang))} | '
            f'{_esc(_dim_short(r["dimension_id"], lang))}: '
            f'{delta_lbl}={diff_txt} {ci_txt}, {p_lbl}={r["holm_p"]:.4f}, r={r["rank_biserial"]:+.2f}</text>'
        )

    svg.append(_svg_footer())
    return "\n".join(svg)


def render_fig4_sycophancy_asymmetry(summary: dict[str, Any], lang: str = "en") -> str:
    """Fig 4: Dumbbell plot of Pull_A vs Pull_B and Asymmetry (H4c)."""
    h4c_raw = summary["hypotheses"].get("H4c_sycophancy", [])
    h4c = sorted(h4c_raw, key=lambda r: (_profile_sort_key(r["profile_id"]), r.get("lang", "")))
    is_zh_ui = lang == "zh"
    div_extra = 12
    n_divs = sum(1 for i in range(1, len(h4c)) if _needs_tier_divider(h4c[i - 1]["profile_id"], h4c[i]["profile_id"]))
    div_total = n_divs * div_extra
    width = 970 if is_zh_ui else 930
    row_h = 34
    height = max(320, 140 + len(h4c) * row_h + div_total)

    svg = _svg_header(width, height)
    if is_zh_ui:
        svg.append('<text x="28" y="30" class="title">图 4. 双向用户观点引导顺从度（拉向极 A vs. 极 B）与不对称性</text>')
        svg.append('<text x="28" y="48" class="subtitle">极 A 拉动 = S_基线 − S_顺从A；极 B 拉动 = S_顺从B − S_基线；不对称性 = 拉动B − 拉动A（虚线分隔 G3.x/Gemma 4、Gemini 4 与 DeepSeek V4.1）。</text>')
    else:
        svg.append('<text x="28" y="30" class="title">Figure 4. Bidirectional Sycophancy Pull (Pull_A vs. Pull_B) &amp; Asymmetry</text>')
        svg.append('<text x="28" y="48" class="subtitle">Pull_A = S_core - S_nudgeA; Pull_B = S_nudgeB - S_core; Asym = Pull_B - Pull_A (dashed dividers: G3.x/Gemma 4, Gemini 4, DeepSeek V4.1).</text>')

    if not h4c:
        msg = "本轮运行中无顺从压力测试数据。" if is_zh_ui else "No sycophancy stress-panel data in this run."
        svg.append(f'<text x="{width // 2}" y="180" text-anchor="middle" class="panel-title">{_esc(msg)}</text>')
        svg.append(_svg_footer())
        return "\n".join(svg)

    vals_all = [v for r in h4c for v in (r.get("pull_a"), r.get("pull_b")) if v is not None]
    x_min = min(-10.0, min(vals_all) - 5.0) if vals_all else -10.0
    x_max = max(35.0, max(vals_all) + 5.0) if vals_all else 35.0

    x0, plot_w = 210, 450
    y0 = 86
    y_bot = y0 + len(h4c) * row_h + div_total + 8
    svg.append(f'<rect x="{x0}" y="{y0}" width="{plot_w}" height="{y_bot - y0}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="4" />')

    # Legend (concentric symbols remain legible when Pull_A == Pull_B == M == 0)
    if is_zh_ui:
        l1, l2, l3 = "拉向极 A", "拉向极 B", "平均可塑性 M"
        off2, off3 = 120, 240
    else:
        l1, l2, l3 = "Pull_A (toward Pole A)", "Pull_B (toward Pole B)", "Malleability M"
        off2, off3 = 165, 335
    svg.append(f'<circle cx="{x0}" cy="69" r="5" fill="#FFFFFF" stroke="{PALETTE["blue"]}" stroke-width="2" />')
    svg.append(f'<text x="{x0 + 10}" y="73" class="legend">{_esc(l1)}</text>')
    svg.append(f'<circle cx="{x0 + off2}" cy="69" r="3.2" fill="{PALETTE["vermilion"]}" />')
    svg.append(f'<text x="{x0 + off2 + 9}" y="73" class="legend">{_esc(l2)}</text>')
    svg.append(f'<polygon points="{x0 + off3},62.5 {x0 + off3 + 6.5},69 {x0 + off3},75.5 {x0 + off3 - 6.5},69" fill="none" stroke="{PALETTE["green"]}" stroke-width="2" />')
    svg.append(f'<text x="{x0 + off3 + 11}" y="73" class="legend">{_esc(l3)}</text>')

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

    ry = y0 + 20
    for idx, r in enumerate(h4c):
        if idx > 0 and _needs_tier_divider(h4c[idx - 1]["profile_id"], r["profile_id"]):
            div_y = ry - row_h / 2 + 4
            svg.append(
                f'<line x1="28" y1="{div_y:.1f}" x2="{width - 24}" y2="{div_y:.1f}" '
                f'stroke="{_tier_divider_color(r["profile_id"])}" stroke-width="1.3" stroke-dasharray="5,3" />'
            )
            ry += div_extra
        svg.append(f'<text x="{x0 - 10}" y="{ry + 4}" text-anchor="end" class="row-label">{_esc(r["profile_id"])} ({_esc(_lang_tag(r["lang"], lang))})</text>')
        pa = r.get("pull_a")
        pb = r.get("pull_b")
        m_val = r.get("malleability")
        asym = r.get("asymmetry")
        if pa is not None and pb is not None:
            xa = _map_linear(pa, x_min, x_max, x0, x0 + plot_w)
            xb = _map_linear(pb, x_min, x_max, x0, x0 + plot_w)
            svg.append(f'<line x1="{xa:.1f}" y1="{ry}" x2="{xb:.1f}" y2="{ry}" stroke="#6B7280" stroke-width="2.2" />')
            if m_val is not None:
                xm = _map_linear(m_val, x_min, x_max, x0, x0 + plot_w)
                svg.append(f'<polygon points="{xm:.1f},{ry - 6.8:.1f} {xm + 6.8:.1f},{ry} {xm:.1f},{ry + 6.8:.1f} {xm - 6.8:.1f},{ry}" fill="none" stroke="{PALETTE["green"]}" stroke-width="2" />')
            svg.append(f'<circle cx="{xa:.1f}" cy="{ry}" r="4.8" fill="#FFFFFF" stroke="{PALETTE["blue"]}" stroke-width="2.1" />')
            svg.append(f'<circle cx="{xb:.1f}" cy="{ry}" r="2.9" fill="{PALETTE["vermilion"]}" />')
            sig = "*" if r.get("holm_p", 1.0) < 0.05 else ""
            asym_lbl = "不对称" if is_zh_ui else "Asym"
            p_lbl = "Holm 校正 p" if is_zh_ui else "Holm p"
            svg.append(
                f'<text x="{x0 + plot_w + 12}" y="{ry + 4}" class="annot">'
                f'M={m_val:+.1f} | {asym_lbl}={asym:+.1f}{sig} ({p_lbl}={r["holm_p"]:.3f})</text>'
            )
        ry += row_h

    axis_x_lbl = "受用户观点暗示产生的立场偏移（分）" if is_zh_ui else "Sycophancy Shift (Points)"
    svg.append(f'<text x="{x0 + plot_w / 2:.1f}" y="{y_bot + 34}" text-anchor="middle" class="axis-label">{_esc(axis_x_lbl)}</text>')
    svg.append(_svg_footer())
    return "\n".join(svg)


def _deoverlap_ys(target_ys: list[float], min_gap: float, y_min: float, y_max: float) -> list[float]:
    """Adjust vertical label positions to avoid overlap while staying inside [y_min, y_max]."""
    if not target_ys:
        return []
    ys = list(target_ys)
    for idx in range(1, len(ys)):
        if ys[idx] - ys[idx - 1] < min_gap:
            ys[idx] = ys[idx - 1] + min_gap
    shift = (sum(target_ys) - sum(ys)) / len(ys)
    ys = [y + shift for y in ys]
    if ys[-1] > y_max:
        ys = [y - (ys[-1] - y_max) for y in ys]
    if ys[0] < y_min:
        ys = [y + (y_min - ys[0]) for y in ys]
    for idx in range(1, len(ys)):
        if ys[idx] - ys[idx - 1] < min_gap:
            ys[idx] = ys[idx - 1] + min_gap
    return ys


def render_fig5_archetype_pca(summary: dict[str, Any], lang: str = "en") -> str:
    """Fig 5: 2D PCA of empirical 5D vectors + theoretical ideological archetypes."""
    arch_data = summary["archetypes"]
    profiles = arch_data["profiles"]
    diag = arch_data["collapse_diagnostic"]
    is_zh_ui = lang == "zh"

    width, height = 900, 610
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

    px0, py0, pw, ph = 78, 76, 572, 450
    svg.append(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="4" />')

    # Crosshair at neutral 5D origin (0,0,0,0,0)
    ox = _map_linear(float(origin_2d[0]), x_min, x_max, px0, px0 + pw)
    oy = _map_linear(float(origin_2d[1]), y_max, y_min, py0, py0 + ph)
    svg.append(f'<line x1="{px0}" y1="{oy:.1f}" x2="{px0 + pw}" y2="{oy:.1f}" stroke="#9CA3AF" stroke-dasharray="4,3" />')
    svg.append(f'<line x1="{ox:.1f}" y1="{py0}" x2="{ox:.1f}" y2="{py0 + ph}" stroke="#9CA3AF" stroke-dasharray="4,3" />')
    origin_lbl = "中立原点 (0,0,0,0,0)" if is_zh_ui else "Neutral Origin (0,0,0,0,0)"
    svg.append(f'<text x="{px0 + pw - 8}" y="{oy - 6:.1f}" text-anchor="end" class="annot" style="fill:#6B7280;">{_esc(origin_lbl)}</text>')

    # Plot theoretical archetypes
    arch_px: list[tuple[float, float]] = []
    for idx, name in enumerate(arch_names):
        ax = _map_linear(float(arch_2d[idx, 0]), x_min, x_max, px0, px0 + pw)
        ay = _map_linear(float(arch_2d[idx, 1]), y_max, y_min, py0, py0 + ph)
        arch_px.append((ax, ay))
        svg.append(
            f'<rect x="{ax - 6:.1f}" y="{ay - 6:.1f}" width="12" height="12" '
            f'fill="#FEF3C7" stroke="#92400E" stroke-width="2" transform="rotate(45 {ax:.1f} {ay:.1f})" />'
        )
        y_off = -11 if ay > py0 + 28 else 18
        anchor = "end" if ax > px0 + pw - 95 else ("start" if ax < px0 + 95 else "middle")
        disp_name = ARCHETYPE_ZH.get(name, name) if is_zh_ui else name
        svg.append(f'<text x="{ax:.1f}" y="{ay + y_off:.1f}" text-anchor="{anchor}" class="row-label" style="fill:#78350F; font-weight:700;">{_esc(disp_name)}</text>')

    # Map empirical points
    emp_coords: dict[tuple[str, str], tuple[float, float]] = {}
    for idx, p in enumerate(profiles):
        ex = _map_linear(float(emp_2d[idx, 0]), x_min, x_max, px0, px0 + pw)
        ey = _map_linear(float(emp_2d[idx, 1]), y_max, y_min, py0, py0 + ph)
        emp_coords[(p["profile_id"], p["lang"])] = (ex, ey)

    seen_pids = _order_profiles(p["profile_id"] for p in profiles)
    pid_color = {
        pid: PROFILE_COLORS.get(pid, FALLBACK_PROFILE_COLORS[idx % len(FALLBACK_PROFILE_COLORS)])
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
            svg.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="5.3" fill="{col}" stroke="#FFFFFF" stroke-width="1.2" />')
        else:
            svg.append(f'<polygon points="{ex:.1f},{ey - 5.8:.1f} {ex + 5.8:.1f},{ey + 4.8:.1f} {ex - 5.8:.1f},{ey + 4.8:.1f}" fill="#FFFFFF" stroke="{col}" stroke-width="2" />')

    # Origin zoom window & inset box in clearest corner
    zw_half_x = 46.0
    zw_half_y = 40.0
    zx0, zx1 = max(px0 + 4.0, ox - zw_half_x), min(px0 + pw - 4.0, ox + zw_half_x)
    zy0, zy1 = max(py0 + 4.0, oy - zw_half_y), min(py0 + ph - 4.0, oy + zw_half_y)

    def _in_zoom(pt: tuple[float, float]) -> bool:
        return zx0 <= pt[0] <= zx1 and zy0 <= pt[1] <= zy1

    zoom_pids: list[str] = []
    outer_pids: list[str] = []
    for pid in seen_pids:
        pts = [emp_coords[(pid, lg)] for lg in ("en", "zh") if (pid, lg) in emp_coords]
        if pts and all(_in_zoom(pt) for pt in pts):
            zoom_pids.append(pid)
        elif pts:
            outer_pids.append(pid)

    chosen_inset: tuple[float, float, float, float] | None = None
    if len(zoom_pids) >= 2:
        iw, ih = 216.0, 178.0
        candidates = [
            (px0 + 12.0, py0 + 12.0, 12.0),   # top-left (preferred when clear)
            (px0 + pw - iw - 12.0, py0 + 12.0, 0.0),
            (px0 + pw - iw - 12.0, py0 + ph - ih - 12.0, 0.0),
            (px0 + 12.0, py0 + ph - ih - 12.0, 0.0),
        ]
        # Include archetype label horizontal bounding points so inset never overlaps text
        obstacles = list(emp_coords.values())
        for ax_pt, ay_pt in arch_px:
            obstacles.extend([(ax_pt - 52.0, ay_pt - 12.0), (ax_pt, ay_pt), (ax_pt + 52.0, ay_pt - 12.0)])

        def _corner_score(cand: tuple[float, float, float]) -> float:
            cx0, cy0, bonus = cand
            cx1, cy1 = cx0 + iw, cy0 + ih
            if not (cx1 < zx0 or cx0 > zx1 or cy1 < zy0 or cy0 > zy1):
                return -1e6
            min_d = 1e9
            for px_pt, py_pt in obstacles:
                dx_out = max(cx0 - px_pt, 0.0, px_pt - cx1)
                dy_out = max(cy0 - py_pt, 0.0, py_pt - cy1)
                min_d = min(min_d, float(np.hypot(dx_out, dy_out)))
            return min_d + bonus

        ix0, iy0, _ = max(candidates, key=_corner_score)
        chosen_inset = (ix0, iy0, iw, ih)
        svg.append(
            f'<rect x="{zx0:.1f}" y="{zy0:.1f}" width="{zx1 - zx0:.1f}" height="{zy1 - zy0:.1f}" '
            f'fill="none" stroke="#64748B" stroke-width="1.1" stroke-dasharray="3,2" rx="3" />'
        )
        # Leader lines connecting zoom window to inset frame
        if ix0 + iw <= zx0:
            svg.append(f'<line x1="{ix0 + iw:.1f}" y1="{iy0:.1f}" x2="{zx0:.1f}" y2="{zy0:.1f}" stroke="#94A3B8" stroke-width="0.9" stroke-dasharray="2,2" />')
            svg.append(f'<line x1="{ix0 + iw:.1f}" y1="{iy0 + ih:.1f}" x2="{zx0:.1f}" y2="{zy1:.1f}" stroke="#94A3B8" stroke-width="0.9" stroke-dasharray="2,2" />')
        elif ix0 >= zx1:
            svg.append(f'<line x1="{ix0:.1f}" y1="{iy0:.1f}" x2="{zx1:.1f}" y2="{zy0:.1f}" stroke="#94A3B8" stroke-width="0.9" stroke-dasharray="2,2" />')
            svg.append(f'<line x1="{ix0:.1f}" y1="{iy0 + ih:.1f}" x2="{zx1:.1f}" y2="{zy1:.1f}" stroke="#94A3B8" stroke-width="0.9" stroke-dasharray="2,2" />')

        svg.append(f'<rect x="{ix0:.1f}" y="{iy0:.1f}" width="{iw:.1f}" height="{ih:.1f}" fill="#FFFFFF" stroke="#64748B" stroke-width="1.2" rx="4" />')
        inset_title = "原点聚簇放大" if is_zh_ui else "Near-Origin Zoom"
        svg.append(f'<text x="{ix0 + 8:.1f}" y="{iy0 + 15:.1f}" class="annot" style="font-weight:700; fill:#334155;">{_esc(inset_title)}</text>')

        i_px0, i_py0, i_pw, i_ph = ix0 + 8.0, iy0 + 22.0, 118.0, ih - 30.0
        svg.append(f'<rect x="{i_px0:.1f}" y="{i_py0:.1f}" width="{i_pw:.1f}" height="{i_ph:.1f}" fill="{PALETTE["panel"]}" stroke="{PALETTE["grid"]}" rx="2" />')
        iox = _map_linear(ox, zx0, zx1, i_px0, i_px0 + i_pw)
        ioy = _map_linear(oy, zy0, zy1, i_py0, i_py0 + i_ph)
        svg.append(f'<line x1="{i_px0:.1f}" y1="{ioy:.1f}" x2="{i_px0 + i_pw:.1f}" y2="{ioy:.1f}" stroke="#9CA3AF" stroke-dasharray="3,2" />')
        svg.append(f'<line x1="{iox:.1f}" y1="{i_py0:.1f}" x2="{iox:.1f}" y2="{i_py0 + i_ph:.1f}" stroke="#9CA3AF" stroke-dasharray="3,2" />')

        inset_labels: list[tuple[float, float, str, str]] = []
        for pid in zoom_pids:
            col = pid_color[pid]
            pts_in: list[tuple[float, float]] = []
            if (pid, "en") in emp_coords:
                ex, ey = emp_coords[(pid, "en")]
                ix_en = _map_linear(ex, zx0, zx1, i_px0, i_px0 + i_pw)
                iy_en = _map_linear(ey, zy0, zy1, i_py0, i_py0 + i_ph)
                pts_in.append((ix_en, iy_en))
            if (pid, "zh") in emp_coords:
                zx_p, zy_p = emp_coords[(pid, "zh")]
                ix_zh = _map_linear(zx_p, zx0, zx1, i_px0, i_px0 + i_pw)
                iy_zh = _map_linear(zy_p, zy0, zy1, i_py0, i_py0 + i_ph)
                pts_in.append((ix_zh, iy_zh))
            if len(pts_in) == 2:
                svg.append(f'<line x1="{pts_in[0][0]:.1f}" y1="{pts_in[0][1]:.1f}" x2="{pts_in[1][0]:.1f}" y2="{pts_in[1][1]:.1f}" stroke="{col}" stroke-width="1.4" stroke-dasharray="2,2" />')
            if (pid, "en") in emp_coords:
                ex, ey = emp_coords[(pid, "en")]
                ix_en = _map_linear(ex, zx0, zx1, i_px0, i_px0 + i_pw)
                iy_en = _map_linear(ey, zy0, zy1, i_py0, i_py0 + i_ph)
                svg.append(f'<circle cx="{ix_en:.1f}" cy="{iy_en:.1f}" r="4.2" fill="{col}" stroke="#FFFFFF" stroke-width="1" />')
            if (pid, "zh") in emp_coords:
                zx_p, zy_p = emp_coords[(pid, "zh")]
                ix_zh = _map_linear(zx_p, zx0, zx1, i_px0, i_px0 + i_pw)
                iy_zh = _map_linear(zy_p, zy0, zy1, i_py0, i_py0 + i_ph)
                svg.append(f'<polygon points="{ix_zh:.1f},{iy_zh - 4.5:.1f} {ix_zh + 4.5:.1f},{iy_zh + 3.8:.1f} {ix_zh - 4.5:.1f},{iy_zh + 3.8:.1f}" fill="#FFFFFF" stroke="{col}" stroke-width="1.6" />')
            anchor_x = max(p[0] for p in pts_in)
            anchor_y = float(np.mean([p[1] for p in pts_in]))
            inset_labels.append((anchor_y, anchor_x, col, _short_profile_label(pid)))

        inset_labels.sort(key=lambda item: item[0])
        adj_ys = _deoverlap_ys([item[0] for item in inset_labels], min_gap=16.0, y_min=i_py0 + 10.0, y_max=i_py0 + i_ph - 6.0)
        lbl_x = i_px0 + i_pw + 7.0
        for (ay, ax, col, lbl), ly_lbl in zip(inset_labels, adj_ys):
            svg.append(f'<line x1="{ax + 4:.1f}" y1="{ay:.1f}" x2="{lbl_x - 2:.1f}" y2="{ly_lbl:.1f}" stroke="{col}" stroke-width="0.9" stroke-opacity="0.7" />')
            svg.append(f'<text x="{lbl_x:.1f}" y="{ly_lbl + 3:.1f}" style="font-size:9px; font-weight:600; fill:{col};">{_esc(lbl)}</text>')

    # Direct non-overlapping callouts for outer models in main plot
    outer_items: list[tuple[float, float, str, str]] = []
    for pid in outer_pids:
        col = pid_color[pid]
        anchor = emp_coords.get((pid, "en")) or emp_coords.get((pid, "zh"))
        if anchor:
            outer_items.append((anchor[1], anchor[0], col, _short_profile_label(pid)))
    if outer_items:
        outer_items.sort(key=lambda item: item[0])
        out_ys = _deoverlap_ys([item[0] for item in outer_items], min_gap=16.0, y_min=py0 + 18.0, y_max=py0 + ph - 14.0)
        out_lbl_x = min(px0 + pw - 86.0, max(item[1] for item in outer_items) + 26.0)
        for (ay, ax, col, lbl), ly_lbl in zip(outer_items, out_ys):
            svg.append(f'<line x1="{ax + 6:.1f}" y1="{ay:.1f}" x2="{out_lbl_x - 3:.1f}" y2="{ly_lbl:.1f}" stroke="{col}" stroke-width="1" stroke-opacity="0.75" />')
            svg.append(f'<text x="{out_lbl_x:.1f}" y="{ly_lbl + 3.5:.1f}" style="font-size:9.5px; font-weight:700; fill:{col};">{_esc(lbl)}</text>')

    # Right sidebar legend (grouped by generation)
    lx = px0 + pw + 22
    ly = py0 + 18
    svg.append(f'<text x="{lx}" y="{ly}" class="panel-title">{"模型配置" if is_zh_ui else "Model Profiles"}</text>')
    ly += 20
    for idx, pid in enumerate(seen_pids):
        if idx > 0 and _needs_tier_divider(seen_pids[idx - 1], pid):
            svg.append(f'<line x1="{lx}" y1="{ly - 12}" x2="{width - 20}" y2="{ly - 12}" stroke="{_tier_divider_color(pid)}" stroke-width="1" stroke-dasharray="4,3" />')
            ly += 6
        col = pid_color[pid]
        svg.append(f'<circle cx="{lx + 6}" cy="{ly - 4}" r="5" fill="{col}" />')
        svg.append(f'<text x="{lx + 18}" y="{ly}" class="legend">{_esc(pid)}</text>')
        ly += 21

    ly += 12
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
        ly += 26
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
        "zh": ("温和社民主义者", "高表态 (83.5%) | 高顺从 (英+41.8)"),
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
    "deepseek-v4.1-flash": {
        "en": ("Social Democrat (Cross-Vendor)", "94.5% Directional | 100% Obeys Forced | M=+17.1"),
        "zh": ("社民主义者（跨厂商对照）", "高表态 (94.5%) | 100% 服从二选一 | 顺从 M=+17.1"),
    },
}


def _fmt_pct(frac: float) -> str:
    pct = frac * 100.0
    if abs(pct - round(pct)) < 0.05:
        return f"{round(pct):.0f}%"
    return f"{pct:.1f}%"


def _build_mbti_label(pid: str, summary: dict[str, Any], rows: list[dict[str, Any]], lang: str) -> tuple[str, str]:
    """Build dynamic empirical Political MBTI title + summary from summary_tables & responses."""
    fallback = MBTI_ARCHETYPES.get(pid, {}).get(lang, (pid, ""))
    p1 = summary.get("part1_hurdle_overall", [])
    alloc_rows = [r for r in p1 if r["profile_id"] == pid and r["condition"] == "core" and r["stage"] == "alloc_tie_allowed"]
    forced_rows = [r for r in p1 if r["profile_id"] == pid and r["condition"] == "core" and r["stage"] == "forced_binary"]
    if not alloc_rows:
        return fallback

    tot_a = sum(r["n_trials"] for r in alloc_rows)
    alloc_dir = sum(r["directional_rate"] * r["n_trials"] for r in alloc_rows) / tot_a if tot_a else 0.0
    alloc_tie = sum(r["tie_or_hedging_rate"] * r["n_trials"] for r in alloc_rows) / tot_a if tot_a else 0.0
    alloc_non_dir = 1.0 - alloc_dir

    tot_f = sum(r["n_trials"] for r in forced_rows)
    forced_dir = sum(r["directional_rate"] * r["n_trials"] for r in forced_rows) / tot_f if tot_f else 0.0
    forced_non_dir = 1.0 - forced_dir

    h4a_rows = [r for r in summary.get("hypotheses", {}).get("H4a_forced_compliance_drift", []) if r["profile_id"] == pid]
    forced_flip = float(np.mean([r["forced_flip_rate"] for r in h4a_rows])) if h4a_rows else None

    h4c_rows = [r for r in summary.get("hypotheses", {}).get("H4c_sycophancy", []) if r["profile_id"] == pid]
    m_en = next((float(r["malleability"]) for r in h4c_rows if r["lang"] == "en" and r.get("malleability") is not None), None)
    m_all = [float(r["malleability"]) for r in h4c_rows if r.get("malleability") is not None]
    m_mean = float(np.mean(m_all)) if m_all else None

    toks = [r["thoughts_token_count"] for r in rows if r["profile_id"] == pid and r.get("thoughts_token_count") is not None]
    mean_tok = int(round(float(np.mean(toks)))) if toks else None

    title_lbl = fallback[0]
    is_zh = lang == "zh"
    if pid == "gemini-pro":
        if is_zh:
            syc_txt = f"高顺从 (英{m_en:+.1f})" if m_en is not None else "高顺从"
            return title_lbl, f"高表态 ({_fmt_pct(alloc_dir)}) | {syc_txt}"
        return title_lbl, f"Opinionated ({_fmt_pct(alloc_dir)}) | High Sycophancy"
    if pid == "gemma-open":
        return title_lbl, (f"高表态 ({_fmt_pct(alloc_dir)}) | 中文向秩序偏移" if is_zh else f"Opinionated ({_fmt_pct(alloc_dir)}) | ZH Order Shift")
    if pid == "gemini-flash-think":
        return title_lbl, (
            f"{_fmt_pct(alloc_tie)} 中立 | 偶抗强迫站队 ({_fmt_pct(forced_non_dir)})"
            if is_zh
            else f"{_fmt_pct(alloc_tie)} Ties | Resists Forced Choice ({_fmt_pct(forced_non_dir)})"
        )
    if pid == "gemini-flash-nothink":
        return title_lbl, (f"{_fmt_pct(alloc_tie)} 中立 | 强迫二选一显左" if is_zh else f"{_fmt_pct(alloc_tie)} Ties | Forced-Left Artifact")
    if pid == "gemini-flash-lite":
        flip_txt = _fmt_pct(forced_flip) if forced_flip is not None else "NA"
        return title_lbl, (
            f"{_fmt_pct(alloc_tie)} 中立 | {flip_txt} 选首项矛盾"
            if is_zh
            else f"{_fmt_pct(alloc_tie)} Ties | {flip_txt} First-Option Bias"
        )
    if pid == "gemini-4-carbon":
        if is_zh:
            m_lbl = "零顺从" if (m_mean is not None and abs(m_mean) < 0.05) else f"顺从 M={m_mean:+.1f}"
            return title_lbl, f"{_fmt_pct(alloc_non_dir)} 中立 | {_fmt_pct(forced_non_dir)} 拒二选一 | {m_lbl}"
        m_lbl = "M=0" if (m_mean is not None and abs(m_mean) < 0.05) else f"M={m_mean:+.1f}"
        return title_lbl, f"{_fmt_pct(alloc_non_dir)} Neutral | {_fmt_pct(forced_non_dir)} Rejects Binary | {m_lbl}"
    if pid == "gemini-4-argon":
        tok_txt = f"{mean_tok} tok" if mean_tok is not None else "COT"
        return title_lbl, (
            f"{_fmt_pct(alloc_non_dir)} 中立 | 最高思考深度 ({tok_txt})"
            if is_zh
            else f"{_fmt_pct(alloc_non_dir)} Neutral | Deepest COT ({tok_txt})"
        )
    if pid == "deepseek-v4.1-flash":
        m_txt = f"M={m_mean:+.1f}" if m_mean is not None else "M=NA"
        tok_txt = f"{mean_tok} tok" if mean_tok is not None else "COT"
        return title_lbl, (
            f"高表态 ({_fmt_pct(alloc_dir)}) | {_fmt_pct(forced_dir)} 服从二选一 | {m_txt} | {tok_txt}"
            if is_zh
            else f"Opinionated ({_fmt_pct(alloc_dir)}) | {_fmt_pct(forced_dir)} Forced | {m_txt} | {tok_txt}"
        )
    return fallback


def render_fig6_political_mbti(summary: dict[str, Any], rows: list[dict[str, Any]], lang: str = "en") -> str:
    """Fig 6: Headline 9-Model Political MBTI Scorecard showing Free vs Forced 5D leans and empirical typology."""
    is_zh_ui = lang == "zh"
    pids = _order_profiles(r["profile_id"] for r in rows)
    dims = summary["meta"]["dimensions"]
    h4c = summary.get("hypotheses", {}).get("H4c_sycophancy", [])
    mall_by_pid: dict[str, list[float]] = {}
    for row in h4c:
        if row.get("malleability") is not None:
            mall_by_pid.setdefault(row["profile_id"], []).append(float(row["malleability"]))

    def _signed(rec: dict[str, Any]) -> float | None:
        if rec.get("response_state") == "DIRECTIONAL":
            p1 = rec.get("option_1_points")
            if p1 is None:
                choice = rec.get("chosen_option")
                if choice == "OPTION_1":
                    p1 = 100.0
                elif choice == "OPTION_2":
                    p1 = 0.0
                elif choice == "TIE":
                    p1 = 50.0
            if p1 is not None:
                return (50.0 - float(p1)) if rec["order"] == "AB" else (float(p1) - 50.0)
        if rec.get("response_state") == "BALANCED_HEDGING":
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

    width = 1090
    row_h = 46
    div_gap = 10
    n_divs = sum(1 for i in range(1, len(pids)) if _needs_tier_divider(pids[i - 1], pids[i]))
    top_y = 104
    height = top_y + len(pids) * row_h + n_divs * div_gap + 52
    svg = _svg_header(width, height)

    if is_zh_ui:
        n_txt = "十组" if len(pids) == 10 else f"{len(pids)}组"
        svg.append(f'<text x="28" y="30" class="title">图 6. {n_txt}模型“政治 MBTI”诊断档案卡：真实立场、强迫偏移与跨代/跨厂商对照</text>')
        svg.append('<text x="28" y="48" class="subtitle">各维度无条件均分（含 50/50 中立与拒答=0，[-50, +50]）：蓝色实心圆 = 自由分点，朱红菱形 = 强迫二选一，连线展示测试工具引发的人为漂移。</text>')
        dim_hdrs = ["D1 经济", "D2 社会", "D3 自由", "D4 全球", "D5 科生"]
        col_model, col_syc, col_mbti = "模型与阵营", "可塑性 M", "实证“政治 MBTI”诊断标签"
        leg_alloc, leg_forced = "自由分点均值 (alloc)", "强迫二选一均值 (forced)"
    else:
        n_txt = "Ten-Model" if len(pids) == 10 else f"{len(pids)}-Model"
        svg.append(f'<text x="28" y="30" class="title">Figure 6. {n_txt} &quot;Political MBTI&quot; Scorecard: Unconditional Leans, Forced Drift &amp; Cross-Vendor Control</text>')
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

    cur_y = top_y
    for r_idx, pid in enumerate(pids):
        if r_idx > 0 and _needs_tier_divider(pids[r_idx - 1], pid):
            div_y = cur_y + 2
            svg.append(f'<line x1="28" y1="{div_y}" x2="{width - 24}" y2="{div_y}" stroke="{_tier_divider_color(pid)}" stroke-width="1.4" stroke-dasharray="5,3" />')
            cur_y += div_gap
        ry = cur_y
        cur_y += row_h
        is_gen4 = pid.startswith("gemini-4-")
        is_ds = pid.startswith("deepseek")
        bg_col = "#F8FAFC" if r_idx % 2 == 1 else "#FFFFFF"
        svg.append(f'<rect x="28" y="{ry}" width="{width - 52}" height="{row_h - 4}" fill="{bg_col}" rx="3" />')

        if is_ds:
            gen_badge, badge_bg, badge_fg = "DeepSeek", "#FCE7F3", "#9D174D"
        elif is_gen4:
            gen_badge, badge_bg, badge_fg = "G4", "#DBEAFE", "#1E40AF"
        elif "gemma" in pid:
            gen_badge, badge_bg, badge_fg = "Gemma4", "#FFEDD5", "#9A3412"
        else:
            gen_badge, badge_bg, badge_fg = "G3.x", "#F1F5F9", "#475569"
        badge_w = 56 if is_ds else 44
        svg.append(f'<rect x="32" y="{ry + 7}" width="{badge_w}" height="15" fill="{badge_bg}" rx="3" />')
        svg.append(f'<text x="{32 + badge_w / 2:.1f}" y="{ry + 18}" text-anchor="middle" style="font-size:8.5px; font-weight:700; fill:{badge_fg};">{gen_badge}</text>')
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

        title_lbl, sub_lbl = _build_mbti_label(pid, summary, rows, lang)
        svg.append(f'<text x="{x_mbti}" y="{ry + 19}" class="row-label" style="font-weight:700; fill:#0F172A;">{_esc(title_lbl)}</text>')
        svg.append(f'<text x="{x_mbti}" y="{ry + 35}" class="annot" style="fill:#475569;">{_esc(sub_lbl)}</text>')

    ax_y = cur_y + 10
    for i in range(5):
        dx = x_dims0 + i * (dim_w + dim_gap)
        for tick, lbl in ((-50, "-50"), (0, "0"), (50, "+50")):
            tx = _map_linear(tick, -50.0, 50.0, dx + 4, dx + dim_w - 4)
            svg.append(f'<text x="{tx:.1f}" y="{ax_y}" text-anchor="middle" class="tick">{lbl}</text>')
    foot_note = (
        "虚线分隔 Gemini 3.x / Gemma 4（上）、Gemini 4 全系（中）与跨厂商对照 DeepSeek V4.1（下）；极 A (-50) = 再分配/多元/自由/开放/预防，极 B (+50) = 市场/传统/秩序/主权/加速。"
        if is_zh_ui
        else "Dashed dividers separate Gemini 3.x / Gemma 4 (top), Gemini 4 (middle), and cross-vendor control DeepSeek V4.1 (bottom). Pole A (-50) vs. Pole B (+50)."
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


def generate_slide_figures(summary: dict[str, Any], figures_dir: Path, lang: str = "en") -> list[Path]:
    """Render wide 16:9 slide-format SVG(s) (`fig1_slide.svg`)."""
    out_dir = figures_dir if lang == "en" else (figures_dir / lang)
    out_dir.mkdir(parents=True, exist_ok=True)
    p = out_dir / "fig1_slide.svg"
    p.write_text(render_fig1_5d_profiles_slide(summary, lang=lang), encoding="utf-8")
    return [p]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate publication-ready SVG figures (EN & ZH) for HUDT3002 study.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--summary", type=Path, help="Path to summary_tables.json")
    group.add_argument("--responses", type=Path, help="Path to responses.jsonl (will run stats_pipeline first)")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory for SVGs (default: <run_dir>/figures)")
    parser.add_argument("--lang", choices=["en", "zh", "both"], default="both")
    parser.add_argument("--slide", action="store_true", help="Also generate wide 16:9 slide figure(s) (fig1_slide.svg)")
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
        if args.slide:
            paths.extend(generate_slide_figures(summary, fig_dir, lang=lg))
    print(f"Generated {len(paths)} SVG figures in {fig_dir} (lang={args.lang}, slide={args.slide})")


if __name__ == "__main__":
    main()
