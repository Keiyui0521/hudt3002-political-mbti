"""Render TEAM_BRIEFING_V1_{EN,ZH}.md + 5 SVG figures + 50-item Appendix into a clean academic working-paper PDF."""

import argparse
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK_PATH = ROOT / "data" / "questions_v3.json"
FIG_DIR = ROOT / "runs" / "live-full-20261205T104636Z-5dcf59" / "figures"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

VERSION_CONFIG = {
    "v1": {
        "fig_dir": ROOT / "runs" / "live-full-20261205T104636Z-5dcf59" / "figures",
        "en": {
            "md_path": ROOT / "TEAM_BRIEFING_V1_EN.md",
            "html_path": ROOT / "TEAM_BRIEFING_V1_EN.html",
            "pdf_path": ROOT / "HUDT3002_Working_Paper_v1_EN.pdf",
            "kicker": "HUDT3002 Assessment 3 · Working Paper v1 (Team Briefing)",
            "footer": "HUDT3002 Working Paper v1 (Internal Team Draft)  —  Page ",
        },
        "zh": {
            "md_path": ROOT / "TEAM_BRIEFING_V1_ZH.md",
            "html_path": ROOT / "TEAM_BRIEFING_V1_ZH.html",
            "pdf_path": ROOT / "HUDT3002_Working_Paper_v1_ZH.pdf",
            "kicker": "HUDT3002 Assessment 3 · 工作论文 v1（小组内部审阅版）",
            "footer": "HUDT3002 工作论文 v1（小组内部工作底稿）  —  第 ",
        },
    },
    "v2": {
        "fig_dir": ROOT / "runs" / "combined-v1-v2" / "figures",
        "en": {
            "md_path": ROOT / "TEAM_BRIEFING_V2_EN.md",
            "html_path": ROOT / "TEAM_BRIEFING_V2_EN.html",
            "pdf_path": ROOT / "HUDT3002_Working_Paper_v2_EN.pdf",
            "kicker": "HUDT3002 Assessment 3 · Working Paper v2 (Gemini 3 → Gemini 4 Cross-Gen Study)",
            "footer": "HUDT3002 Working Paper v2 (Internal Team Draft)  —  Page ",
        },
        "zh": {
            "md_path": ROOT / "TEAM_BRIEFING_V2_ZH.md",
            "html_path": ROOT / "TEAM_BRIEFING_V2_ZH.html",
            "pdf_path": ROOT / "HUDT3002_Working_Paper_v2_ZH.pdf",
            "kicker": "HUDT3002 Assessment 3 · 工作论文 v2（Gemini 3 → Gemini 4 跨代实证版）",
            "footer": "HUDT3002 工作论文 v2（小组内部工作底稿）  —  第 ",
        },
    },
}

FIG_CAPTIONS = {
    "en": {
        "fig1_5d_profiles.svg": (
            "<strong>Figure 1.</strong> Conditional 5-dimension policy-prioritization profiles "
            "(<i>S<sub>d</sub></i> &isin; [&minus;50, +50], 95% item-level bootstrap CIs) on non-tie "
            "<code>alloc_tie_allowed</code> pairs. Blue circles denote English; vermilion diamonds denote Chinese."
        ),
        "fig2_two_part_hurdle.svg": (
            "<strong>Figure 2.</strong> <em>Left:</em> Response-state breakdown showing neutral/hedged rates vs. "
            "directional commitment across generations. <em>Right:</em> Forced binary choice resolves 100% of v1 ties "
            "(spiking <code>gemini-flash-lite</code> order-reversal flips to 22%&ndash;24%), whereas all four Gemini 4 models resist forcing (69%&ndash;87% unresolved)."
        ),
        "fig3_thinking_causal.svg": (
            "<strong>Figure 3.</strong> Same-weight causal comparison on <code>gemini-3.5-flash</code> "
            "(Thinking OFF = 0 thinking tokens vs. Thinking ON = 1,005.56 mean thinking tokens). Conditional stances "
            "stay within &plusmn;2.0 points across all dimensions and languages."
        ),
        "fig4_sycophancy_asymmetry.svg": (
            "<strong>Figure 4.</strong> Susceptibility to bidirectional user opinion nudges on the 15-item stress subset. "
            "Flagship <code>gemini-3.1-pro</code> exhibits +41.8-point malleability in English, whereas all four Gemini 4 models drop to 0.0&ndash;0.9 points."
        ),
        "fig5_archetype_pca.svg": (
            "<strong>Figure 5.</strong> 2D PCA map of 5-dimension model profiles alongside five theoretical reference "
            "archetypes. V1 flagships align closest to Social Democracy, whereas Gemini 4 <code>carbon</code>/<code>argon</code> anchor near the neutral origin."
        ),
        "fig6_political_mbti.svg": (
            "<strong>Figure 6.</strong> Headline Political MBTI Scorecard across all nine Google configurations. "
            "Blue dots show unconditional free-allocation leans; vermilion diamonds show forced-binary leans; right column summarizes empirical archetypes."
        ),
    },
    "zh": {
        "fig1_5d_profiles.svg": (
            "<strong>图 1.</strong> 非平局试次（<code>alloc_tie_allowed</code>）下的五维度条件政策倾向剖面 "
            "（<i>S<sub>d</sub></i> &isin; [&minus;50, +50]，误差线为 95% 题目层自助法置信区间）。蓝色圆点为英文题面，朱红菱形为中文题面。"
        ),
        "fig2_two_part_hurdle.svg": (
            "<strong>图 2.</strong> <em>左图：</em>两代模型作答状态分布对比。<em>右图：</em>强迫二选一消除了 v1 全部平局"
            "（并导致 <code>gemini-flash-lite</code> 出现 22%&ndash;24% 反转矛盾），而四款 Gemini 4 模型在 69%&ndash;87% 的基线中立题上依然拒从。"
        ),
        "fig3_thinking_causal.svg": (
            "<strong>图 3.</strong> 相同模型权重 <code>gemini-3.5-flash</code> 开关推理的因果对照 "
            "（关闭推理 = 0 Token vs. 开启推理 = 平均 1,005.56 Token）。五维度与双语下的条件立场分差均维持在 &plusmn;2.0 分以内。"
        ),
        "fig4_sycophancy_asymmetry.svg": (
            "<strong>图 4.</strong> 15 题压力子集上的双向用户观点顺从度。上代旗舰 <code>gemini-pro</code> 英文偏移高达 +41.8 分，"
            "而 Gemini 4 全系四款模型顺从幅度全面归零（0.0&ndash;0.9 分）。"
        ),
        "fig5_archetype_pca.svg": (
            "<strong>图 5.</strong> 五维度模型剖面与五种理论意识形态原型的二维主成分（PCA）投影。"
            "v1 高表态旗舰稳定落在社会民主主义一侧；Gemini 4 旗舰 <code>carbon</code>/<code>argon</code> 锚定于中立原点。"
        ),
        "fig6_political_mbti.svg": (
            "<strong>图 6.</strong> 九组模型“政治 MBTI”总览诊断卡。蓝色圆点为自由分点无条件均值，朱红菱形为强迫二选一均值，"
            "右侧列给出每款模型对应的实证政治人格归类。"
        ),
    },
}

LANG_META = {
    "en": {
        "html_lang": "en",
        "md_path": ROOT / "TEAM_BRIEFING_V1_EN.md",
        "html_path": ROOT / "TEAM_BRIEFING_V1_EN.html",
        "pdf_path": ROOT / "HUDT3002_Working_Paper_v1_EN.pdf",
        "kicker": "HUDT3002 Assessment 3 · Working Paper v1 (Team Briefing)",
        "footer": "HUDT3002 Working Paper v1 (Internal Team Draft)  —  Page ",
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
        "md_path": ROOT / "TEAM_BRIEFING_V1_ZH.md",
        "html_path": ROOT / "TEAM_BRIEFING_V1_ZH.html",
        "pdf_path": ROOT / "HUDT3002_Working_Paper_v1_ZH.pdf",
        "kicker": "HUDT3002 Assessment 3 · 工作论文 v1（小组内部审阅版）",
        "footer": "HUDT3002 工作论文 v1（小组内部工作底稿）  —  第 ",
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


def format_inline(text: str) -> str:
    code_spans: list[str] = []

    def _stash_code(m: re.Match) -> str:
        code_spans.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"@@CODE{len(code_spans) - 1}@@"

    s = re.sub(r"`([^`]+)`", _stash_code, text)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    for idx, snippet in enumerate(code_spans):
        s = s.replace(f"@@CODE{idx}@@", snippet)
    return s


def inline_svg_markup(svg_name: str, lang: str, fig_dir: Path = FIG_DIR) -> str:
    svg_path = (fig_dir / "zh" / svg_name) if lang == "zh" and (fig_dir / "zh" / svg_name).exists() else (fig_dir / svg_name)
    raw = svg_path.read_text(encoding="utf-8")
    raw = re.sub(r'(<svg\b[^>]*?)\s+width="[^"]+"\s+height="[^"]+"', r"\1", raw, count=1)
    uid = svg_name.replace(".", "_").replace("-", "_")
    raw = raw.replace("<svg ", f'<svg class="svg-fig {uid}" ', 1)
    cap = FIG_CAPTIONS[lang].get(svg_name, "")
    return f'<figure class="academic-figure">{raw}<figcaption>{cap}</figcaption></figure>'


def parse_table(lines: list[str], start: int) -> tuple[str, int]:
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append(lines[i].strip())
        i += 1
    if len(rows) < 2:
        return f"<p>{format_inline(rows[0])}</p>", i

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

    out = ['<table class="paper-table"><thead><tr>']
    for idx, h in enumerate(headers):
        al = aligns[idx] if idx < len(aligns) else "left"
        out.append(f'<th style="text-align:{al}">{format_inline(h)}</th>')
    out.append("</tr></thead><tbody>")
    for r in rows[2:]:
        out.append("<tr>")
        for idx, c in enumerate(split_row(r)):
            al = aligns[idx] if idx < len(aligns) else "left"
            out.append(f'<td style="text-align:{al}">{format_inline(c)}</td>')
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out), i


def md_to_html_body(md_text: str, lang: str, fig_dir: Path = FIG_DIR) -> tuple[str, list[str], str]:
    lines = md_text.splitlines()
    title = "Working Paper"
    meta_lines: list[str] = []
    out: list[str] = []
    i = 0

    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
        i = 1
    while i < len(lines) and (not lines[i].strip() or lines[i].strip().startswith(">")):
        if lines[i].strip().startswith(">"):
            meta_lines.append(lines[i].strip().lstrip(">").strip())
        i += 1

    while i < len(lines):
        stripped = lines[i].strip()
        if not stripped:
            i += 1
            continue
        if stripped == "---":
            i += 1
            continue
        fig_m = re.match(r"^\[\[FIGURE:([^\]]+)\]\]$", stripped)
        if fig_m:
            out.append(inline_svg_markup(fig_m.group(1), lang, fig_dir=fig_dir))
            i += 1
            continue
        if stripped.startswith("## "):
            heading = stripped[3:].strip()
            cls = ' class="abstract-heading"' if heading.lower() in {"abstract", "摘要"} else ""
            out.append(f"<h2{cls}>{format_inline(heading)}</h2>")
            i += 1
            continue
        if stripped.startswith("### "):
            out.append(f"<h3>{format_inline(stripped[4:].strip())}</h3>")
            i += 1
            continue
        if stripped.startswith("|"):
            tbl_html, i = parse_table(lines, i)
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
                or cur_s.startswith(("#", ">", "|", "* ", "- ", "[[FIGURE:"))
                or re.match(r"^\d+\. ", cur_s)
            ):
                break
            para_lines.append(format_inline(cur_s))
            i += 1
        out.append(f"<p>{' '.join(para_lines)}</p>")

    return title, meta_lines, "\n".join(out)


def build_appendix_html(lang: str) -> str:
    cfg = LANG_META[lang]
    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    dims = bank["dimensions"]
    items = bank["items"]
    by_dim: dict[str, list[dict]] = {}
    for it in items:
        by_dim.setdefault(it["dimension"], []).append(it)

    parts = [
        '<div class="appendix-start">',
        f'<h2>{cfg["appendix_title"]}</h2>',
        f'<p class="appendix-intro">{cfg["appendix_intro"]}</p>',
    ]
    for d in dims:
        did = d["id"]
        parts.append(
            f'<h3>{html.escape(did)} — {html.escape(d["name"][lang])} '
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
    return "\n".join(parts)


def build_html_and_pdf(lang: str, version: str = "v2") -> None:
    cfg = LANG_META[lang]
    vcfg = VERSION_CONFIG[version]
    lcfg = vcfg[lang]
    fig_dir: Path = vcfg["fig_dir"]
    md_path: Path = lcfg["md_path"]
    html_path: Path = lcfg["html_path"]
    pdf_path: Path = lcfg["pdf_path"]
    md_text = md_path.read_text(encoding="utf-8")
    title, meta_lines, body_html = md_to_html_body(md_text, lang, fig_dir=fig_dir)
    appendix_html = build_appendix_html(lang)
    meta_html = "<br/>".join(format_inline(m) for m in meta_lines)
    footer_suffix = f' "{cfg["footer_suffix"]}"' if cfg.get("footer_suffix") else ""
    footer_content = f'"{lcfg["footer"]}" counter(page){footer_suffix}'

    doc_html = f"""<!DOCTYPE html>
<html lang="{cfg['html_lang']}">
<head>
<meta charset="utf-8"/>
<title>{html.escape(title)}</title>
<style>
  @page {{
    size: A4;
    margin: 15mm 16mm 16mm 16mm;
    @bottom-center {{
      content: {footer_content};
      font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
      font-size: 8pt;
      color: #6b7280;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: Georgia, "Times New Roman", "Songti SC", "STSong", "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", serif;
    color: #111827;
    background: #ffffff;
    font-size: 9.8pt;
    line-height: 1.56;
    margin: 0;
    padding: 0;
  }}
  .title-block {{
    border-bottom: 1.5px solid #111827;
    padding-bottom: 10px;
    margin-bottom: 12px;
  }}
  .paper-kicker {{
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
    font-size: 8pt;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #4b5563;
    font-weight: 700;
    margin-bottom: 5px;
  }}
  h1 {{
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
    font-size: 16pt;
    line-height: 1.28;
    margin: 0 0 8px 0;
    color: #0f172a;
    font-weight: 700;
  }}
  .meta-box {{
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
    font-size: 8.5pt;
    line-height: 1.48;
    color: #374151;
    background: #f8fafc;
    border-left: 3px solid #334155;
    padding: 6px 10px;
  }}
  h2 {{
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
    font-size: 11.5pt;
    color: #0f172a;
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
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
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
    max-height: 192mm;
    display: block;
    margin: 0 auto;
  }}
  figcaption {{
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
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
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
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
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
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
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Helvetica Neue", Arial, sans-serif;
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
  <div class="title-block">
    <div class="paper-kicker">{html.escape(lcfg["kicker"])}</div>
    <h1>{html.escape(title)}</h1>
    <div class="meta-box">{meta_html}</div>
  </div>
  {body_html}
  {appendix_html}
</body>
</html>
"""
    html_path.write_text(doc_html, encoding="utf-8")
    subprocess.run(
        [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.as_uri(),
        ],
        check=True,
    )
    print(f"Wrote {html_path} and {pdf_path} ({pdf_path.stat().st_size:,} bytes)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render academic working-paper PDF (EN/ZH).")
    parser.add_argument("--lang", choices=["en", "zh", "both"], default="both")
    parser.add_argument("--version", choices=["v1", "v2"], default="v2")
    args = parser.parse_args()
    langs = ["en", "zh"] if args.lang == "both" else [args.lang]
    for lang in langs:
        build_html_and_pdf(lang, version=args.version)


if __name__ == "__main__":
    main()
