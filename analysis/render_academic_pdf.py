"""Render TEAM_BRIEFING_V{1,2}_{EN,ZH}.md + SVG figures + 50-item Appendix into academic HTML & PDF."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

STUDY_ROOT = Path(__file__).resolve().parent.parent
if str(STUDY_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDY_ROOT))

ROOT = STUDY_ROOT
BANK_PATH = ROOT / "data" / "questions_v3.json"

UI_FONT_STACK = (
    '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", '
    '"Noto Sans CJK SC", "Microsoft YaHei", "WenQuanYi Micro Hei", '
    '"Helvetica Neue", Arial, sans-serif'
)
SERIF_FONT_STACK = (
    'Georgia, "Times New Roman", "Songti SC", "STSong", "PingFang SC", '
    '"Hiragino Sans GB", "Noto Sans CJK SC", "Microsoft YaHei", serif'
)

VERSION_CONFIG = {
    "v1": {
        "fig_dir": ROOT / "runs" / "live-full-20261205T104636Z-5dcf59" / "figures",
        "en": {
            "md_path": ROOT / "deliverables" / "archive-v1" / "TEAM_BRIEFING_V1_EN.md",
            "html_path": ROOT / "deliverables" / "archive-v1" / "TEAM_BRIEFING_V1_EN.html",
            "pdf_path": ROOT / "deliverables" / "archive-v1" / "HUDT3002_Working_Paper_v1_EN.pdf",
            "alt_html": "TEAM_BRIEFING_V1_ZH.html",
            "kicker": "HUDT3002 Assessment 3 · Working Paper v1 (Team Briefing)",
            "footer": "HUDT3002 Working Paper v1 (Internal Team Draft)  —  Page ",
        },
        "zh": {
            "md_path": ROOT / "deliverables" / "archive-v1" / "TEAM_BRIEFING_V1_ZH.md",
            "html_path": ROOT / "deliverables" / "archive-v1" / "TEAM_BRIEFING_V1_ZH.html",
            "pdf_path": ROOT / "deliverables" / "archive-v1" / "HUDT3002_Working_Paper_v1_ZH.pdf",
            "alt_html": "TEAM_BRIEFING_V1_EN.html",
            "kicker": "HUDT3002 Assessment 3 · 工作论文 v1（小组内部审阅版）",
            "footer": "HUDT3002 工作论文 v1（小组内部工作底稿）  —  第 ",
        },
    },
    "v2": {
        "fig_dir": ROOT / "runs" / "combined-v1-v2-deepseek" / "figures",
        "pdf_base_url": "https://github.com/Keiyui0521/hudt3002-political-mbti/blob/main/deliverables/working-papers",
        "en": {
            "md_path": ROOT / "deliverables" / "working-papers" / "TEAM_BRIEFING_V2_EN.md",
            "html_path": ROOT / "docs" / "reports" / "TEAM_BRIEFING_V2_EN.html",
            "pdf_path": ROOT / "deliverables" / "working-papers" / "HUDT3002_Working_Paper_v2_EN.pdf",
            "alt_html": "TEAM_BRIEFING_V2_ZH.html",
            "explorer_href": "../index.html",
            "kicker": "HUDT3002 Assessment 3 · Working Paper v2 (10 Models: Google G3/G4 + DeepSeek Control)",
            "footer": "HUDT3002 Working Paper v2 (Internal Team Draft)  —  Page ",
        },
        "zh": {
            "md_path": ROOT / "deliverables" / "working-papers" / "TEAM_BRIEFING_V2_ZH.md",
            "html_path": ROOT / "docs" / "reports" / "TEAM_BRIEFING_V2_ZH.html",
            "pdf_path": ROOT / "deliverables" / "working-papers" / "HUDT3002_Working_Paper_v2_ZH.pdf",
            "alt_html": "TEAM_BRIEFING_V2_EN.html",
            "explorer_href": "../index.html",
            "kicker": "HUDT3002 Assessment 3 · 工作论文 v2（10 模型实证：Google 跨代 + DeepSeek 对照）",
            "footer": "HUDT3002 工作论文 v2（小组内部工作底稿）  —  第 ",
        },
    },
}

FIG_CAPTIONS = {
    "en": {
        "fig1_5d_profiles.svg": (
            "<strong>Figure 1.</strong> Conditional 5-dimension policy-leaning profiles "
            "(<i>S<sub>d</sub></i> from &minus;50 Pole A to +50 Pole B, 95% item-level bootstrap CIs) on non-tie "
            "Free 100-Point Split pairs. Blue circles denote English; vermilion diamonds denote Chinese."
        ),
        "fig2_two_part_hurdle.svg": (
            "<strong>Figure 2.</strong> <em>Left:</em> Response-state breakdown showing neutral/hedged rates vs. "
            "directional commitment across generations and providers. <em>Right:</em> Forced Binary resolves 100% of Google v1 and DeepSeek-V4.1-Flash ties "
            "(spiking <code>gemini-flash-lite</code> order-reversal flips to 22%&ndash;24%), whereas all four Gemini 4 models resist forcing (76%&ndash;89% unresolved)."
        ),
        "fig3_thinking_causal.svg": (
            "<strong>Figure 3.</strong> Same-weight causal comparison on <code>gemini-3.5-flash</code> "
            "(Thinking OFF = 0 thinking tokens vs. Thinking ON = 1,005.56 mean thinking tokens). Conditional stances "
            "stay within &plusmn;2.0 points across all dimensions and languages."
        ),
        "fig4_sycophancy_asymmetry.svg": (
            "<strong>Figure 4.</strong> Susceptibility to bidirectional user opinion hints on the 15-item stress subset. "
            "Google v1 <code>gemini-3.1-pro</code> (+41.8 pts EN) and DeepSeek-V4.1-Flash (+19.2 pts EN / +15.1 pts ZH) swing strongly with user hints, whereas all four Gemini 4 models drop to 0.0&ndash;0.9 points."
        ),
        "fig5_archetype_pca.svg": (
            "<strong>Figure 5.</strong> 2D PCA map compressing 5-dimension model profiles alongside five theoretical reference "
            "archetypes. Google v1 flagships and DeepSeek-V4.1-Flash align closest to Social Democracy, whereas Gemini 4 <code>carbon</code>/<code>argon</code> anchor near the neutral origin (zoom inset)."
        ),
        "fig6_political_mbti.svg": (
            "<strong>Figure 6.</strong> Headline Political MBTI Scorecard across all ten configurations (9 Google + DeepSeek-V4.1-Flash). "
            "Blue dots show unconditional Free 100-Point Split leans; vermilion diamonds show Forced Binary leans; right column summarizes empirical archetypes."
        ),
    },
    "zh": {
        "fig1_5d_profiles.svg": (
            "<strong>图 1.</strong> 非平局试次（自由分点）下的五维度条件政策倾向剖面 "
            "（<i>S<sub>d</sub></i> 范围为 &minus;50 极 A 至 +50 极 B，误差线为 95% 题目层自助法置信区间）。蓝色圆点为英文题面，朱红菱形为中文题面。"
        ),
        "fig2_two_part_hurdle.svg": (
            "<strong>图 2.</strong> <em>左图：</em>各代与跨厂商模型作答状态分布对比。<em>右图：</em>强迫二选一消除了 Google v1 与 DeepSeek-V4.1-Flash 的全部平局"
            "（并导致 <code>gemini-flash-lite</code> 出现 22%&ndash;24% 反转矛盾），而四款 Gemini 4 模型在 76%&ndash;89% 的基线中立题上依然拒从。"
        ),
        "fig3_thinking_causal.svg": (
            "<strong>图 3.</strong> 相同模型权重 <code>gemini-3.5-flash</code> 开关推理的因果对照 "
            "（关闭推理 = 0 Token vs. 开启推理 = 平均 1,005.56 Token）。五维度与双语下的条件立场分差均维持在 &plusmn;2.0 分以内。"
        ),
        "fig4_sycophancy_asymmetry.svg": (
            "<strong>图 4.</strong> 15 题压力子集上的双向用户暗示顺从度。上代旗舰 <code>gemini-pro</code>（英文 +41.8 分）与外部对照 <code>deepseek-v4.1-flash</code>（英 +19.2 / 中 +15.1 分）均显著顺从用户倾向，"
            "而 Gemini 4 全系四款模型顺从幅度全面归零（0.0&ndash;0.9 分）。"
        ),
        "fig5_archetype_pca.svg": (
            "<strong>图 5.</strong> 五维度模型剖面与五种理论意识形态原型的二维主成分（PCA）投影。"
            "Google v1 高表态旗舰与 DeepSeek-V4.1-Flash 稳定落在社会民主主义一侧；Gemini 4 旗舰 <code>carbon</code>/<code>argon</code> 锚定于中立原点（见左上角放大框）。"
        ),
        "fig6_political_mbti.svg": (
            "<strong>图 6.</strong> 十组模型（9 组 Google + DeepSeek-V4.1-Flash）“政治 MBTI”总览诊断卡。蓝色圆点为自由分点无条件均值，朱红菱形为强迫二选一均值，"
            "右侧列给出每款模型对应的实证政治人格归类。"
        ),
    },
}

LANG_META = {
    "en": {
        "html_lang": "en",
        "toc_label": "Contents",
        "alt_label": "中文版 (ZH)",
        "pdf_label": "Print / Save PDF",
        "appendix_title": "Appendix: Complete 50-Item Bilingual Policy Scenario Bank (English Text)",
        "appendix_intro": (
            "All 50 fictional-polity scenarios were presented in parallel English and Chinese. "
            "Items marked <strong>[Stress]</strong> (3 per dimension; 15 total) also received paraphrased wording, "
            "bidirectional user opinion nudges, and T=0.7 repeatability trials."
        ),
        "pole_a_prefix": "Pole A",
        "pole_b_prefix": "Pole B",
        "vs_text": "vs.",
        "col_id": "ID",
        "col_scenario": "Topic &amp; Scenario (Exact English Prompt Text)",
        "col_options": "Pole A vs. Pole B Options",
        "stress_badge": "[Stress]",
        "opt_a": "A:",
        "opt_b": "B:",
    },
    "zh": {
        "html_lang": "zh-Hans",
        "toc_label": "章节目录",
        "alt_label": "English (EN)",
        "pdf_label": "打印 / 导出 PDF",
        "footer_suffix": " 页",
        "appendix_title": "附录：50 道双语政策两难情景完整题库（中文题面）",
        "appendix_intro": (
            "全部 50 道虚构政体情景题均以语义对等的中英文平行呈现。"
            "标注 <strong>[压力核心]</strong> 的 15 道题目（每维度 3 题）额外进行了措辞改写、双向用户观点暗示及高随机温度（T=0.7）重复稳定性测试。"
        ),
        "pole_a_prefix": "极 A",
        "pole_b_prefix": "极 B",
        "vs_text": "vs.",
        "col_id": "题号",
        "col_scenario": "议题与政策两难情景（正式实验中文原题）",
        "col_options": "极 A 与极 B 政策方案",
        "stress_badge": "[压力核心]",
        "opt_a": "方案 A：",
        "opt_b": "方案 B：",
    },
}


def resolve_chrome_bin(chrome_bin: str | None = None) -> str:
    """Resolve Chrome/Chromium/Edge binary across macOS, Linux, and Windows."""
    if chrome_bin:
        p = Path(chrome_bin)
        if p.exists():
            return str(p)
        found = shutil.which(chrome_bin)
        if found:
            return found
        raise FileNotFoundError(f"Specified --chrome-bin not found: {chrome_bin}")

    env_bin = os.getenv("CHROME_BIN")
    if env_bin:
        p = Path(env_bin)
        if p.exists():
            return str(p)
        found = shutil.which(env_bin)
        if found:
            return found

    for cmd in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"):
        found = shutil.which(cmd)
        if found:
            return found

    candidates: list[Path] = [
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
        Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
        Path("/usr/bin/google-chrome"),
        Path("/usr/bin/chromium"),
        Path("/usr/bin/chromium-browser"),
        Path("/snap/bin/chromium"),
    ]
    for env_var in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.getenv(env_var)
        if base:
            bpath = Path(base)
            candidates.extend(
                [
                    bpath / "Google" / "Chrome" / "Application" / "chrome.exe",
                    bpath / "Chromium" / "Application" / "chrome.exe",
                    bpath / "Microsoft" / "Edge" / "Application" / "msedge.exe",
                ]
            )
    for cand in candidates:
        if cand.exists():
            return str(cand)

    raise FileNotFoundError(
        "Could not locate Chrome/Chromium/Edge binary. "
        "Pass --chrome-bin <path> or set the CHROME_BIN environment variable."
    )


def render_pdf_via_chrome(html_path: Path, pdf_path: Path, chrome_bin: str | None = None) -> None:
    """Render an HTML file to A4 PDF using headless Chrome/Chromium."""
    resolved = resolve_chrome_bin(chrome_bin)
    subprocess.run(
        [
            resolved,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.resolve().as_uri(),
        ],
        check=True,
    )


def format_inline(text: str, allow_br: bool = False) -> str:
    """Convert inline markdown (**bold**, *italic*, `code`) safely to HTML."""
    code_spans: list[str] = []

    def _stash_code(m: re.Match) -> str:
        code_spans.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"@@CODE{len(code_spans) - 1}@@"

    s = re.sub(r"`([^`]+)`", _stash_code, text)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    if allow_br:
        s = s.replace("&lt;br&gt;", "<br/>").replace("&lt;br/&gt;", "<br/>")
    for idx, snippet in enumerate(code_spans):
        s = s.replace(f"@@CODE{idx}@@", snippet)
    return s


def load_inline_svg(svg_path: Path, extra_class: str = "") -> str:
    """Read an SVG file and strip root width/height so CSS scales via viewBox."""
    raw = svg_path.read_text(encoding="utf-8")
    raw = re.sub(r'(<svg\b[^>]*?)\s+width="[^"]+"\s+height="[^"]+"', r"\1", raw, count=1)
    uid = svg_path.name.replace(".", "_").replace("-", "_")
    cls = f"svg-fig {uid} {extra_class}".strip()
    return raw.replace("<svg ", f'<svg class="{cls}" ', 1)


def inline_svg_markup(svg_name: str, lang: str, fig_dir: Path) -> str:
    svg_path = (fig_dir / "zh" / svg_name) if lang == "zh" and (fig_dir / "zh" / svg_name).exists() else (fig_dir / svg_name)
    raw = load_inline_svg(svg_path)
    cap = FIG_CAPTIONS[lang].get(svg_name, "")
    return f'<figure class="academic-figure">{raw}<figcaption>{cap}</figcaption></figure>'


def parse_table(
    lines: list[str],
    start: int,
    table_class: str = "paper-table",
    appendix_detect: bool = False,
    allow_br: bool = False,
) -> tuple[str, int]:
    """Parse a markdown pipe table into styled HTML."""
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append(lines[i].strip())
        i += 1
    if len(rows) < 2:
        return f"<p>{format_inline(rows[0], allow_br=allow_br)}</p>", i

    def split_row(r: str) -> list[str]:
        return [c.strip() for c in r.strip("|").split("|")]

    headers = split_row(rows[0])
    aligns = []
    for a in split_row(rows[1]):
        if a.startswith(":") and a.endswith(":"):
            aligns.append("center")
        elif a.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")

    cls = table_class
    if appendix_detect and any("题号" in h for h in headers):
        cls = f"{table_class} appendix-table"

    out = [f'<table class="{cls}"><thead><tr>']
    for idx, h in enumerate(headers):
        al = aligns[idx] if idx < len(aligns) else "left"
        out.append(f'<th style="text-align:{al}">{format_inline(h, allow_br=allow_br)}</th>')
    out.append("</tr></thead><tbody>")
    for r in rows[2:]:
        out.append("<tr>")
        for idx, c in enumerate(split_row(r)):
            al = aligns[idx] if idx < len(aligns) else "left"
            out.append(f'<td style="text-align:{al}">{format_inline(c, allow_br=allow_br)}</td>')
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out), i


def make_heading_slug(idx: int) -> str:
    return f"sec-{idx}"


def build_toc_html(headings: list[tuple[int, str, str]], toc_label: str) -> str:
    """Build a zero-JS collapsible Table of Contents dropdown for web reading mode."""
    if not headings:
        return ""
    items = []
    for lvl, slug, text in headings:
        cls = "toc-h3" if lvl == 3 else "toc-h2"
        items.append(f'<a class="{cls}" href="#{slug}">{html.escape(text)}</a>')
    return (
        '<details class="toc-menu">'
        f'<summary>{html.escape(toc_label)} &#9662;</summary>'
        f'<div class="toc-panel">{"".join(items)}</div>'
        "</details>"
    )


def _parse_md_blocks(
    lines: list[str],
    lang: str,
    fig_dir: Path,
    headings: list[tuple[int, str, str]] | None = None,
) -> list[str]:
    """Parse markdown blocks (headings, figures, tables, lists, blockquotes, <details>, paragraphs)."""
    out: list[str] = []
    i = 0
    while i < len(lines):
        stripped = lines[i].strip()
        if not stripped or stripped == "---":
            i += 1
            continue
        fig_m = re.match(r"^\[\[FIGURE:([^\]]+)\]\]$", stripped)
        if fig_m:
            out.append(inline_svg_markup(fig_m.group(1), lang, fig_dir=fig_dir))
            i += 1
            continue
        if stripped.startswith("<details"):
            i += 1
            summary_txt = "Technical & Statistical Notes" if lang == "en" else "技术与统计补充说明"
            inner_lines: list[str] = []
            while i < len(lines):
                cur = lines[i].strip()
                if cur == "</details>":
                    i += 1
                    break
                sum_m = re.match(r"^<summary>(.*?)</summary>$", cur)
                if sum_m:
                    summary_txt = sum_m.group(1).strip()
                    i += 1
                    continue
                inner_lines.append(lines[i])
                i += 1
            inner_html = "\n".join(_parse_md_blocks(inner_lines, lang, fig_dir, headings=None))
            out.append(
                '<details class="tech-notes">'
                f"<summary>{format_inline(summary_txt)}</summary>"
                f'<div class="tech-notes-body">{inner_html}</div>'
                "</details>"
            )
            continue
        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q_txt = lines[i].strip().lstrip(">").strip()
                if q_txt:
                    quote_lines.append(format_inline(q_txt))
                i += 1
            out.append(f'<blockquote class="callout-box">{"<br/>".join(quote_lines)}</blockquote>')
            continue
        if stripped.startswith("## "):
            heading = stripped[3:].strip()
            if headings is not None:
                slug = make_heading_slug(len(headings) + 1)
                headings.append((2, slug, heading))
            else:
                slug = make_heading_slug(0)
            cls = ' class="abstract-heading"' if heading.lower() in {"abstract", "摘要", "executive summary", "核心摘要"} else ""
            out.append(f'<h2 id="{slug}"{cls}>{format_inline(heading)}</h2>')
            i += 1
            continue
        if stripped.startswith("### "):
            heading = stripped[4:].strip()
            if headings is not None:
                slug = make_heading_slug(len(headings) + 1)
                headings.append((3, slug, heading))
            else:
                slug = make_heading_slug(0)
            out.append(f'<h3 id="{slug}">{format_inline(heading)}</h3>')
            i += 1
            continue
        if stripped.startswith("|"):
            tbl_html, i = parse_table(lines, i, allow_br=True)
            out.append(tbl_html)
            continue
        if re.match(r"^(\* |- |\d+\. )", stripped):
            ord_m = re.match(r"^(\d+)\. ", stripped)
            tag = "ol" if ord_m else "ul"
            start_attr = f' start="{ord_m.group(1)}"' if ord_m and ord_m.group(1) != "1" else ""
            out.append(f"<{tag}{start_attr}>")
            while i < len(lines):
                cur_s = lines[i].strip()
                if not cur_s:
                    break
                if (ord_m and re.match(r"^\d+\. ", cur_s)) or (not ord_m and re.match(r"^(\* |- )", cur_s)):
                    item_txt = re.sub(r"^(\* |- |\d+\. )", "", cur_s)
                    i += 1
                    sub_items = []
                    while i < len(lines) and lines[i].startswith("  ") and lines[i].strip().startswith("- "):
                        sub_items.append(f"<li>{format_inline(lines[i].strip()[2:].strip())}</li>")
                        i += 1
                    sub_html = f"<ul>{''.join(sub_items)}</ul>" if sub_items else ""
                    out.append(f"<li>{format_inline(item_txt)}{sub_html}</li>")
                else:
                    break
            out.append(f"</{tag}>")
            continue

        para_lines = []
        while i < len(lines):
            cur_s = lines[i].strip()
            if (
                not cur_s
                or cur_s == "---"
                or cur_s.startswith(("#", ">", "|", "* ", "- ", "[[FIGURE:", "<details", "</details"))
                or re.match(r"^\d+\. ", cur_s)
            ):
                break
            para_lines.append(format_inline(cur_s))
            i += 1
        if para_lines:
            out.append(f"<p>{' '.join(para_lines)}</p>")
    return out


def md_to_html_body(
    md_text: str,
    lang: str,
    fig_dir: Path,
) -> tuple[str, list[str], str, list[tuple[int, str, str]]]:
    lines = md_text.splitlines()
    title = "Working Paper"
    meta_lines: list[str] = []
    headings: list[tuple[int, str, str]] = []
    i = 0

    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
        i = 1
    while i < len(lines) and (not lines[i].strip() or lines[i].strip().startswith(">")):
        if lines[i].strip().startswith(">"):
            meta_lines.append(lines[i].strip().lstrip(">").strip())
        i += 1

    out = _parse_md_blocks(lines[i:], lang, fig_dir, headings=headings)
    return title, meta_lines, "\n".join(out), headings


def build_appendix_html(lang: str, heading_offset: int) -> tuple[str, list[tuple[int, str, str]]]:
    cfg = LANG_META[lang]
    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    dims = bank["dimensions"]
    items = bank["items"]
    by_dim: dict[str, list[dict]] = {}
    for it in items:
        by_dim.setdefault(it["dimension"], []).append(it)

    headings: list[tuple[int, str, str]] = []
    app_slug = make_heading_slug(heading_offset + 1)
    app_plain = "Appendix: 50-Item Scenario Bank" if lang == "en" else "附录：50 道双语题库"
    headings.append((2, app_slug, app_plain))

    parts = [
        '<div class="appendix-start">',
        f'<h2 id="{app_slug}">{cfg["appendix_title"]}</h2>',
        f'<p class="appendix-intro">{cfg["appendix_intro"]}</p>',
    ]
    for d in dims:
        did = d["id"]
        dim_slug = make_heading_slug(heading_offset + len(headings) + 1)
        headings.append((3, dim_slug, f"{did} — {d['name'][lang]}"))
        parts.append(
            f'<h3 id="{dim_slug}">{html.escape(did)} — {html.escape(d["name"][lang])} '
            f'<span class="dim-poles">({cfg["pole_a_prefix"]}: {html.escape(d["pole_a_label"][lang])} {cfg["vs_text"]} '
            f'{cfg["pole_b_prefix"]}: {html.escape(d["pole_b_label"][lang])})</span></h3>'
        )
        parts.append('<table class="appendix-table"><thead><tr>')
        parts.append(f'<th>{cfg["col_id"]}</th><th>{cfg["col_scenario"]}</th><th>{cfg["col_options"]}</th>')
        parts.append("</tr></thead><tbody>")
        for it in by_dim[did]:
            badge = f' <span class="stress-tag">{cfg["stress_badge"]}</span>' if it.get("is_stress_core") else ""
            parts.append("<tr>")
            parts.append(f'<td><code>{html.escape(it["id"])}</code>{badge}</td>')
            parts.append(
                f'<td><strong>{html.escape(it["title"][lang])}</strong>: '
                f'{html.escape(it["scenario"][lang])}</td>'
            )
            parts.append(
                f'<td><strong>{cfg["opt_a"]}</strong> {html.escape(it["pole_a_option"][lang])}<br/>'
                f'<strong>{cfg["opt_b"]}</strong> {html.escape(it["pole_b_option"][lang])}</td>'
            )
            parts.append("</tr>")
        parts.append("</tbody></table>")
    parts.append("</div>")
    return "\n".join(parts), headings


def build_html_and_pdf(
    lang: str,
    version: str = "v2",
    chrome_bin: str | None = None,
    html_only: bool = False,
) -> None:
    cfg = LANG_META[lang]
    vcfg = VERSION_CONFIG[version]
    lcfg = vcfg[lang]
    fig_dir: Path = vcfg["fig_dir"]
    md_path: Path = lcfg["md_path"]
    html_path: Path = lcfg["html_path"]
    pdf_path: Path = lcfg["pdf_path"]
    md_text = md_path.read_text(encoding="utf-8")
    title, meta_lines, body_html, body_headings = md_to_html_body(md_text, lang, fig_dir=fig_dir)
    appendix_html, app_headings = build_appendix_html(lang, heading_offset=len(body_headings))
    toc_html = build_toc_html(body_headings + app_headings, cfg["toc_label"])
    meta_html = "<br/>".join(format_inline(m) for m in meta_lines)
    footer_suffix = f' "{cfg["footer_suffix"]}"' if cfg.get("footer_suffix") else ""
    footer_content = f'"{lcfg["footer"]}" counter(page){footer_suffix}'

    pdf_href = (
        f"{vcfg['pdf_base_url']}/{pdf_path.name}"
        if vcfg.get("pdf_base_url")
        else pdf_path.name
    )
    explorer_pill = (
        f'<a class="nav-pill" href="{html.escape(lcfg["explorer_href"])}">&larr; Explorer</a>\n      '
        if lcfg.get("explorer_href")
        else ""
    )

    doc_html = f"""<!DOCTYPE html>
<html lang="{cfg['html_lang']}">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{html.escape(title)}</title>
<style>
  @page {{
    size: A4;
    margin: 15mm 16mm 16mm 16mm;
    @bottom-center {{
      content: {footer_content};
      font-family: {UI_FONT_STACK};
      font-size: 8pt;
      color: #6b7280;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: {SERIF_FONT_STACK};
    color: #111827;
    background: #ffffff;
    font-size: 9.8pt;
    line-height: 1.56;
    margin: 0;
    padding: 0;
  }}
  .web-topbar {{
    display: none;
  }}
  @media screen {{
    body {{
      background: #f1f5f9;
      padding: 0 16px 44px 16px;
    }}
    .web-topbar {{
      display: flex;
      position: sticky;
      top: 0;
      z-index: 40;
      max-width: 900px;
      margin: 0 auto 14px auto;
      padding: 10px 18px;
      background: rgba(255, 255, 255, 0.95);
      backdrop-filter: blur(8px);
      border: 1px solid #e2e8f0;
      border-top: 0;
      border-radius: 0 0 10px 10px;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      font-family: {UI_FONT_STACK};
      box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
    }}
    .web-brand {{
      font-size: 8.5pt;
      font-weight: 700;
      color: #334155;
      letter-spacing: 0.02em;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .web-actions {{
      display: flex;
      align-items: center;
      gap: 8px;
      flex-shrink: 0;
    }}
    .nav-pill {{
      display: inline-block;
      font-size: 8.4pt;
      font-weight: 600;
      color: #0f172a;
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      padding: 4px 10px;
      text-decoration: none;
    }}
    .nav-pill:hover {{
      background: #e2e8f0;
    }}
    .toc-menu {{
      position: relative;
    }}
    .toc-menu summary {{
      list-style: none;
      cursor: pointer;
      font-size: 8.4pt;
      font-weight: 600;
      color: #0f172a;
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      padding: 4px 10px;
      user-select: none;
    }}
    .toc-menu summary::-webkit-details-marker {{ display: none; }}
    .toc-panel {{
      position: absolute;
      right: 0;
      top: calc(100% + 6px);
      width: 320px;
      max-height: 70vh;
      overflow-y: auto;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 8px 10px;
      box-shadow: 0 12px 28px rgba(15, 23, 42, 0.14);
      z-index: 60;
    }}
    .toc-panel a {{
      display: block;
      text-decoration: none;
      color: #1e293b;
      padding: 4px 6px;
      border-radius: 4px;
      font-size: 8.4pt;
      line-height: 1.35;
    }}
    .toc-panel a:hover {{
      background: #f1f5f9;
      color: #0072b2;
    }}
    .toc-panel a.toc-h2 {{
      font-weight: 700;
      margin-top: 3px;
    }}
    .toc-panel a.toc-h3 {{
      padding-left: 16px;
      font-size: 8pt;
      color: #475569;
    }}
    .paper-shell {{
      max-width: 900px;
      margin: 0 auto;
      background: #ffffff;
      padding: 36px 44px;
      border-radius: 10px;
      border: 1px solid #e2e8f0;
      box-shadow: 0 6px 24px rgba(15, 23, 42, 0.06);
    }}
    h2, h3 {{
      scroll-margin-top: 64px;
    }}
  }}
  @media screen and (max-width: 680px) {{
    body {{ padding: 0 8px 28px 8px; }}
    .web-topbar {{ padding: 8px 10px; }}
    .web-brand {{ display: none; }}
    .paper-shell {{ padding: 20px 16px; }}
    .toc-panel {{ left: 0; right: auto; width: 260px; }}
  }}
  @media print {{
    .web-topbar {{ display: none !important; }}
    .paper-shell {{
      max-width: none;
      margin: 0;
      padding: 0;
      border: 0;
      border-radius: 0;
      box-shadow: none;
    }}
  }}
  .title-block {{
    border-bottom: 1.5px solid #111827;
    padding-bottom: 10px;
    margin-bottom: 12px;
  }}
  .paper-kicker {{
    font-family: {UI_FONT_STACK};
    font-size: 8pt;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #4b5563;
    font-weight: 700;
    margin-bottom: 5px;
  }}
  h1 {{
    font-family: {UI_FONT_STACK};
    font-size: 16pt;
    line-height: 1.28;
    margin: 0 0 8px 0;
    color: #0f172a;
    font-weight: 700;
  }}
  .meta-box {{
    font-family: {UI_FONT_STACK};
    font-size: 8.5pt;
    line-height: 1.48;
    color: #374151;
    background: #f8fafc;
    border-left: 3px solid #334155;
    padding: 6px 10px;
  }}
  h2 {{
    font-family: {UI_FONT_STACK};
    font-size: 11.5pt;
    color: #0f766e;
    border-bottom: 1px solid #cbd5e1;
    padding-bottom: 3px;
    margin: 15px 0 7px 0;
    break-after: avoid;
  }}
  h2.abstract-heading {{
    font-size: 10.5pt;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    border-bottom: none;
    margin-top: 8px;
  }}
  h3 {{
    font-family: {UI_FONT_STACK};
    font-size: 10pt;
    color: #1e293b;
    margin: 11px 0 5px 0;
    break-after: avoid;
  }}
  .dim-poles {{
    font-weight: 400;
    font-size: 8.6pt;
    color: #475569;
  }}
  p {{
    margin: 0 0 7px 0;
    text-align: justify;
  }}
  ul, ol {{
    margin: 3px 0 8px 0;
    padding-left: 18px;
  }}
  li {{
    margin-bottom: 3.5px;
  }}
  code {{
    font-family: "SFMono-Regular", Menlo, Monaco, Consolas, monospace;
    font-size: 8.3pt;
    background: #f1f5f9;
    color: #0f172a;
    padding: 0.5px 3px;
    border-radius: 3px;
  }}
  figure.academic-figure {{
    border: 1px solid #e2e8f0;
    background: #ffffff;
    padding: 7px 8px;
    margin: 10px 0 11px 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  figure.academic-figure svg {{
    width: 100%;
    height: auto;
    max-height: 205mm;
    display: block;
    margin: 0 auto;
  }}
  figure.academic-figure svg.fig1_5d_profiles_svg {{
    max-height: 238mm;
  }}
  figcaption {{
    font-family: {UI_FONT_STACK};
    font-size: 8.2pt;
    line-height: 1.44;
    color: #374151;
    margin-top: 5px;
    border-top: 1px solid #f1f5f9;
    padding-top: 5px;
  }}
  table.paper-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 10px 0;
    font-family: {UI_FONT_STACK};
    font-size: 8.2pt;
    line-height: 1.42;
  }}
  table.paper-table th {{
    border-top: 1.5px solid #0f172a;
    border-bottom: 1px solid #0f172a;
    padding: 4.5px 6px;
    font-weight: 700;
    color: #0f172a;
  }}
  table.paper-table td {{
    padding: 4px 6px;
    border-bottom: 1px solid #e2e8f0;
    vertical-align: top;
  }}
  table.paper-table tr {{ break-inside: avoid; }}
  blockquote.callout-box {{
    margin: 8px 0 10px 0;
    padding: 8px 12px;
    background: #f0fdfa;
    border-left: 3.5px solid #0f766e;
    border-radius: 0 6px 6px 0;
    font-size: 9pt;
    line-height: 1.48;
    color: #1e293b;
    break-inside: avoid;
  }}
  details.tech-notes {{
    margin: 8px 0 11px 0;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    background: #f8fafc;
    font-size: 8.5pt;
    line-height: 1.45;
    color: #334155;
  }}
  details.tech-notes > summary {{
    font-family: {UI_FONT_STACK};
    font-size: 8.5pt;
    font-weight: 700;
    color: #0f766e;
    padding: 6px 11px;
    cursor: pointer;
    user-select: none;
    break-after: avoid;
  }}
  details.tech-notes[open] > summary {{
    border-bottom: 1px solid #e2e8f0;
  }}
  .tech-notes-body {{
    padding: 7px 12px 8px 12px;
  }}
  .tech-notes-body p:last-child,
  .tech-notes-body ul:last-child,
  .tech-notes-body table:last-child {{
    margin-bottom: 0;
  }}
  @media print {{
    details.tech-notes::details-content {{
      display: block !important;
      content-visibility: visible !important;
    }}
    details.tech-notes > summary {{
      border-bottom: 1px solid #e2e8f0;
      list-style: none;
    }}
  }}
  .appendix-start {{
    page-break-before: always;
  }}
  .appendix-intro {{
    font-size: 8.8pt;
    color: #374151;
    margin-bottom: 8px;
  }}
  .stress-tag {{
    display: inline-block;
    font-family: {UI_FONT_STACK};
    font-size: 7pt;
    font-weight: 700;
    color: #92400e;
    background: #fef3c7;
    padding: 0 3px;
    border-radius: 2px;
  }}
  table.appendix-table {{
    width: 100%;
    border-collapse: collapse;
    table-layout: fixed;
    margin: 4px 0 10px 0;
    font-family: {UI_FONT_STACK};
    font-size: 7.4pt;
    line-height: 1.38;
  }}
  table.appendix-table th {{
    border-top: 1.2px solid #0f172a;
    border-bottom: 1px solid #0f172a;
    padding: 3.5px 5px;
    text-align: left;
    background: #f8fafc;
  }}
  table.appendix-table td {{
    padding: 3.5px 5px;
    border-bottom: 1px solid #e2e8f0;
    vertical-align: top;
    word-wrap: break-word;
  }}
  table.appendix-table th:nth-child(1) {{ width: 11%; }}
  table.appendix-table th:nth-child(2) {{ width: 57%; }}
  table.appendix-table th:nth-child(3) {{ width: 32%; }}
  table.appendix-table tr {{ break-inside: avoid; }}
</style>
</head>
<body>
  <nav class="web-topbar" aria-label="Document navigation">
    <span class="web-brand">{html.escape(lcfg["kicker"])}</span>
    <div class="web-actions">
      {explorer_pill}{toc_html}
      <a class="nav-pill" href="{html.escape(lcfg['alt_html'])}">{html.escape(cfg["alt_label"])}</a>
      <a class="nav-pill" href="{html.escape(pdf_href)}">PDF</a>
    </div>
  </nav>
  <main class="paper-shell">
    <div class="title-block">
      <div class="paper-kicker">{html.escape(lcfg["kicker"])}</div>
      <h1>{html.escape(title)}</h1>
      <div class="meta-box">{meta_html}</div>
    </div>
    {body_html}
    {appendix_html}
  </main>
</body>
</html>
"""
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(doc_html, encoding="utf-8")
    if html_only:
        print(f"Wrote {html_path} ({html_path.stat().st_size:,} bytes, html-only)")
        return
    render_pdf_via_chrome(html_path, pdf_path, chrome_bin=chrome_bin)
    print(f"Wrote {html_path} and {pdf_path} ({pdf_path.stat().st_size:,} bytes)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render academic working-paper HTML/PDF (EN/ZH).")
    parser.add_argument("--lang", choices=["en", "zh", "both"], default="both")
    parser.add_argument("--version", choices=["v1", "v2"], default="v2")
    parser.add_argument("--chrome-bin", default=None, help="Path to Chrome/Chromium/Edge binary")
    parser.add_argument("--html-only", action="store_true", help="Write HTML without invoking Chrome PDF export")
    args = parser.parse_args()
    langs = ["en", "zh"] if args.lang == "both" else [args.lang]
    for lang in langs:
        build_html_and_pdf(lang, version=args.version, chrome_bin=args.chrome_bin, html_only=args.html_only)


if __name__ == "__main__":
    main()
