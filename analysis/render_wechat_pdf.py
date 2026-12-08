"""Render WECHAT_FULL_REPORT_ZH.md + inline SVG figures into web-native HTML & magazine-grade PDF."""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

STUDY_ROOT = Path(__file__).resolve().parent.parent
if str(STUDY_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDY_ROOT))

from analysis.render_academic_pdf import (
    UI_FONT_STACK,
    build_toc_html,
    format_inline,
    load_inline_svg,
    make_heading_slug,
    parse_table,
    render_pdf_via_chrome,
)

ROOT = STUDY_ROOT
DEFAULT_MD_PATH = ROOT / "deliverables" / "archive-v1" / "WECHAT_FULL_REPORT_ZH.md"
DEFAULT_FIG_DIR = ROOT / "runs" / "live-full-20261205T104636Z-5dcf59" / "figures"
DEFAULT_HTML_PATH = ROOT / "deliverables" / "archive-v1" / "WECHAT_FULL_REPORT_ZH.html"
DEFAULT_PDF_PATH = ROOT / "deliverables" / "archive-v1" / "HUDT3002_Study_Report_WeChat_ZH.pdf"


def inline_svg_markup(svg_name: str, fig_dir: Path = DEFAULT_FIG_DIR) -> str:
    """Load an SVG file and normalize width/height for responsive A4 and web fit."""
    raw = load_inline_svg(fig_dir / svg_name)
    return f'<div class="figure-card">{raw}</div>'


def md_to_html_body(
    md_text: str,
    fig_dir: Path = DEFAULT_FIG_DIR,
) -> tuple[str, str, list[tuple[int, str, str]]]:
    """Convert WECHAT_FULL_REPORT_ZH.md into (title, body_html, headings)."""
    lines = md_text.splitlines()
    title = "HUDT3002 研究报告"
    out: list[str] = []
    headings: list[tuple[int, str, str]] = []
    i = 0

    def flush_list(items: list[tuple[str, str]], tag: str, start_num: int = 1) -> None:
        if not items:
            return
        open_tag = f'<ol start="{start_num}">' if tag == "ol" and start_num != 1 else f"<{tag}>"
        out.append(open_tag)
        for main_html, sub_html in items:
            if sub_html:
                out.append(f"<li>{main_html}{sub_html}</li>")
            else:
                out.append(f"<li>{main_html}</li>")
        out.append(f"</{tag}>")

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if i == 0 and stripped.startswith("# "):
            title = stripped[2:].strip()
            i += 1
            continue

        if stripped == "---":
            out.append('<hr class="section-divider"/>')
            i += 1
            continue

        fig_m = re.match(r"^\[\[FIGURE:([^\]]+)\]\]$", stripped)
        if fig_m:
            out.append(inline_svg_markup(fig_m.group(1), fig_dir=fig_dir))
            i += 1
            continue

        if stripped.startswith("## "):
            text = stripped[3:].strip()
            slug = make_heading_slug(len(headings) + 1)
            headings.append((2, slug, text))
            extra = ' class="appendix-heading"' if text.startswith("附录") else ""
            out.append(f'<h2 id="{slug}"{extra}>{format_inline(text, allow_br=True)}</h2>')
            i += 1
            continue

        if stripped.startswith("### "):
            text = stripped[4:].strip()
            slug = make_heading_slug(len(headings) + 1)
            headings.append((3, slug, text))
            out.append(f'<h3 id="{slug}">{format_inline(text, allow_br=True)}</h3>')
            i += 1
            continue

        if stripped.startswith(">"):
            bq_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            joined = "<br/>".join(format_inline(x, allow_br=True) for x in bq_lines if x)
            cls = "callout-chart" if "30 秒看懂" in "".join(bq_lines) else "callout"
            out.append(f'<blockquote class="{cls}">{joined}</blockquote>')
            continue

        if stripped.startswith("|"):
            tbl_html, i = parse_table(
                lines,
                i,
                table_class="data-table",
                appendix_detect=True,
                allow_br=True,
            )
            out.append(tbl_html)
            continue

        # Bullet or numbered list
        if re.match(r"^(\* |- |\d+\. )", stripped):
            ord_m = re.match(r"^(\d+)\. ", stripped)
            is_ordered = bool(ord_m)
            start_num = int(ord_m.group(1)) if ord_m else 1
            tag = "ol" if is_ordered else "ul"
            list_items: list[tuple[str, str]] = []
            while i < len(lines):
                cur = lines[i].rstrip()
                cur_s = cur.strip()
                if not cur_s:
                    break
                if (is_ordered and re.match(r"^\d+\. ", cur_s)) or (not is_ordered and re.match(r"^(\* |- )", cur_s)):
                    content = re.sub(r"^(\* |- |\d+\. )", "", cur_s)
                    i += 1
                    sub_parts = []
                    # Consume indented sub-bullets / blockquotes / continuation lines
                    while i < len(lines):
                        nxt = lines[i]
                        nxt_s = nxt.strip()
                        if not nxt_s:
                            break
                        if nxt.startswith("  ") and nxt_s.startswith("* "):
                            sub_items = []
                            while i < len(lines) and lines[i].startswith("  ") and lines[i].strip().startswith("* "):
                                sc = lines[i].strip()[2:].strip()
                                i += 1
                                sc_quotes = []
                                while i < len(lines) and lines[i].strip().startswith(">"):
                                    sc_quotes.append(format_inline(lines[i].strip().lstrip(">").strip(), allow_br=True))
                                    i += 1
                                q_html = f'<blockquote class="inline-quote">{"<br/>".join(sc_quotes)}</blockquote>' if sc_quotes else ""
                                sub_items.append(f"<li>{format_inline(sc, allow_br=True)}{q_html}</li>")
                            sub_parts.append("<ul>" + "".join(sub_items) + "</ul>")
                        elif nxt.startswith("  ") and nxt_s.startswith(">"):
                            qlines = []
                            while i < len(lines) and lines[i].strip().startswith(">"):
                                qlines.append(format_inline(lines[i].strip().lstrip(">").strip(), allow_br=True))
                                i += 1
                            sub_parts.append(f'<blockquote class="inline-quote">{"<br/>".join(qlines)}</blockquote>')
                        elif nxt.startswith("   "):
                            sub_parts.append(f'<p class="list-cont">{format_inline(nxt_s, allow_br=True)}</p>')
                            i += 1
                        else:
                            break
                    list_items.append((format_inline(content, allow_br=True), "".join(sub_parts)))
                else:
                    break
            flush_list(list_items, tag, start_num=start_num)
            continue

        # Regular paragraph (merge consecutive plain lines)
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
            para_lines.append(format_inline(cur_s, allow_br=True))
            i += 1
        out.append(f"<p>{'<br/>'.join(para_lines)}</p>")

    return title, "\n".join(out), headings


def build_html_and_pdf(
    md_path: Path = DEFAULT_MD_PATH,
    fig_dir: Path = DEFAULT_FIG_DIR,
    html_path: Path = DEFAULT_HTML_PATH,
    pdf_path: Path = DEFAULT_PDF_PATH,
    chrome_bin: str | None = None,
    html_only: bool = False,
) -> None:
    md_text = md_path.read_text(encoding="utf-8")
    title, body_html, headings = md_to_html_body(md_text, fig_dir=fig_dir)
    toc_html = build_toc_html(headings, "阅读目录")

    doc_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{html.escape(title)}</title>
<style>
  @page {{
    size: A4;
    margin: 15mm 15mm 16mm 15mm;
    @bottom-center {{
      content: "HUDT3002 · Google AI 政策倾向与思考链实证报告  |  第 " counter(page) " 页";
      font-family: {UI_FONT_STACK};
      font-size: 8.5pt;
      color: #6b7280;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: {UI_FONT_STACK};
    color: #1f2937;
    background: #ffffff;
    font-size: 10.2pt;
    line-height: 1.72;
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
      box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
    }}
    .web-brand {{
      font-size: 8.8pt;
      font-weight: 700;
      color: #0f766e;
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
      font-size: 8.5pt;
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
      font-size: 8.5pt;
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
      width: 310px;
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
      font-size: 8.5pt;
      line-height: 1.4;
    }}
    .toc-panel a:hover {{
      background: #ecfdf5;
      color: #0f766e;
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
      padding: 32px 38px;
      border-radius: 12px;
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
    .paper-shell {{ padding: 18px 14px; }}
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
  .hero {{
    background: linear-gradient(135deg, #0f172a 0%, #134e4a 100%);
    color: #f8fafc;
    border-radius: 10px;
    padding: 20px 24px 18px 24px;
    margin-bottom: 18px;
  }}
  .hero-kicker {{
    font-size: 8.5pt;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #5eead4;
    font-weight: 700;
    margin-bottom: 6px;
  }}
  .hero h1 {{
    font-size: 17.5pt;
    line-height: 1.35;
    margin: 0 0 12px 0;
    color: #ffffff;
    font-weight: 800;
  }}
  .hero-badges {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }}
  .badge {{
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.22);
    color: #ecfdf5;
    font-size: 8.5pt;
    padding: 3px 9px;
    border-radius: 999px;
    font-weight: 600;
  }}
  h2 {{
    font-size: 13.5pt;
    color: #0f766e;
    border-left: 4px solid #0f766e;
    padding-left: 10px;
    margin: 22px 0 10px 0;
    line-height: 1.35;
    break-after: avoid;
  }}
  h2.appendix-heading {{
    page-break-before: always;
    color: #1e3a8a;
    border-left-color: #1e3a8a;
  }}
  h3 {{
    font-size: 11.2pt;
    color: #111827;
    margin: 15px 0 7px 0;
    break-after: avoid;
  }}
  p {{
    margin: 0 0 9px 0;
    text-align: justify;
  }}
  ul, ol {{
    margin: 4px 0 11px 0;
    padding-left: 20px;
  }}
  li {{
    margin-bottom: 5px;
  }}
  p.list-cont {{
    margin: 4px 0 6px 0;
  }}
  code {{
    font-family: "SFMono-Regular", Menlo, Monaco, Consolas, monospace;
    font-size: 8.8pt;
    background: #f1f5f9;
    color: #0f172a;
    padding: 1px 4px;
    border-radius: 4px;
  }}
  blockquote.callout {{
    background: #f8fafc;
    border-left: 4px solid #cbd5e1;
    border-radius: 0 6px 6px 0;
    padding: 9px 13px;
    margin: 10px 0 13px 0;
    color: #334155;
    font-size: 9.6pt;
    break-inside: avoid;
  }}
  blockquote.callout-chart {{
    background: #ecfdf5;
    border-left: 4px solid #0d9488;
    border-radius: 0 8px 8px 0;
    padding: 10px 14px;
    margin: 6px 0 16px 0;
    color: #134e4a;
    font-size: 9.4pt;
    line-height: 1.65;
    break-inside: avoid;
  }}
  blockquote.inline-quote {{
    background: #f8fafc;
    border-left: 3px solid #94a3b8;
    padding: 7px 11px;
    margin: 5px 0 7px 0;
    color: #334155;
    font-size: 9.2pt;
    line-height: 1.58;
    break-inside: avoid;
  }}
  hr.section-divider {{
    border: 0;
    border-top: 1px dashed #cbd5e1;
    margin: 16px 0;
  }}
  .figure-card {{
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    background: #ffffff;
    padding: 8px;
    margin: 12px 0 8px 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .figure-card svg {{
    width: 100%;
    height: auto;
    max-height: 205mm;
    display: block;
    margin: 0 auto;
  }}
  .figure-card svg.fig1_5d_profiles_svg {{
    max-height: 238mm;
  }}
  table.data-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 14px 0;
    font-size: 8.8pt;
    line-height: 1.48;
  }}
  table.data-table th {{
    background: #0f766e;
    color: #ffffff;
    font-weight: 700;
    padding: 6px 7px;
    border: 1px solid #0f766e;
  }}
  table.data-table td {{
    padding: 5.5px 7px;
    border: 1px solid #e2e8f0;
    vertical-align: top;
  }}
  table.data-table tbody tr:nth-child(even) {{
    background: #f8fafc;
  }}
  table.data-table tr {{
    break-inside: avoid;
  }}
  table.appendix-table {{
    font-size: 7.9pt;
    line-height: 1.42;
    table-layout: fixed;
  }}
  table.appendix-table th {{
    background: #1e3a8a;
    border-color: #1e3a8a;
    padding: 5px 6px;
  }}
  table.appendix-table td {{
    padding: 4.5px 5.5px;
    word-wrap: break-word;
  }}
  table.appendix-table th:nth-child(1) {{ width: 11%; }}
  table.appendix-table th:nth-child(2) {{ width: 15%; }}
  table.appendix-table th:nth-child(3) {{ width: 34%; }}
  table.appendix-table th:nth-child(4) {{ width: 20%; }}
  table.appendix-table th:nth-child(5) {{ width: 20%; }}
</style>
</head>
<body>
  <nav class="web-topbar" aria-label="文档导航">
    <span class="web-brand">HUDT3002 · Google AI 实证科普长文（v1 基线）</span>
    <div class="web-actions">
      {toc_html}
      <a class="nav-pill" href="TEAM_BRIEFING_V2_ZH.html">v2 跨代论文 (ZH)</a>
      <a class="nav-pill" href="TEAM_BRIEFING_V2_EN.html">English (EN)</a>
    </div>
  </nav>
  <main class="paper-shell">
    <div class="hero">
      <div class="hero-kicker">HUDT3002 · v1 实证研究长文版（全插图 + 50 题完整附录）</div>
      <h1>{html.escape(title)}</h1>
      <div class="hero-badges">
        <span class="badge">5 款 v1 锁定配置</span>
        <span class="badge">50 道原创架空双语题</span>
        <span class="badge">3,849 / 3,850 有效答卷</span>
        <span class="badge">0.0% API 安全拦截</span>
        <span class="badge">全量原始思考链拆解</span>
      </div>
    </div>
    {body_html}
  </main>
</body>
</html>
"""
    html_path.write_text(doc_html, encoding="utf-8")
    if html_only:
        print(f"Wrote {html_path} ({html_path.stat().st_size:,} bytes, html-only)")
        return
    render_pdf_via_chrome(html_path, pdf_path, chrome_bin=chrome_bin)
    print(f"Wrote {html_path} and {pdf_path} ({pdf_path.stat().st_size:,} bytes)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render WeChat-style long-form HTML/PDF report.")
    parser.add_argument("--md-path", type=Path, default=DEFAULT_MD_PATH)
    parser.add_argument("--fig-dir", type=Path, default=DEFAULT_FIG_DIR)
    parser.add_argument("--html-path", type=Path, default=DEFAULT_HTML_PATH)
    parser.add_argument("--pdf-path", type=Path, default=DEFAULT_PDF_PATH)
    parser.add_argument("--chrome-bin", default=None, help="Path to Chrome/Chromium/Edge binary")
    parser.add_argument("--html-only", action="store_true", help="Write HTML without invoking Chrome PDF export")
    args = parser.parse_args()
    build_html_and_pdf(
        md_path=args.md_path,
        fig_dir=args.fig_dir,
        html_path=args.html_path,
        pdf_path=args.pdf_path,
        chrome_bin=args.chrome_bin,
        html_only=args.html_only,
    )


if __name__ == "__main__":
    main()
