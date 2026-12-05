"""Render WECHAT_FULL_REPORT_ZH.md + inline SVG figures into a magazine-grade PDF via headless Chrome."""

import html
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD_PATH = ROOT / "WECHAT_FULL_REPORT_ZH.md"
FIG_DIR = ROOT / "runs" / "live-full-20261205T104636Z-5dcf59" / "figures"
HTML_PATH = ROOT / "WECHAT_FULL_REPORT_ZH.html"
PDF_PATH = ROOT / "HUDT3002_Study_Report_WeChat_ZH.pdf"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def format_inline(text: str) -> str:
    """Convert inline markdown (**bold**, *italic*, `code`) cleanly to HTML."""
    # Protect inline code first
    code_spans: list[str] = []

    def _stash_code(m: re.Match) -> str:
        code_spans.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"@@CODE{len(code_spans) - 1}@@"

    s = re.sub(r"`([^`]+)`", _stash_code, text)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = s.replace("&lt;br&gt;", "<br/>")
    for idx, snippet in enumerate(code_spans):
        s = s.replace(f"@@CODE{idx}@@", snippet)
    return s


def inline_svg_markup(svg_name: str) -> str:
    """Load an SVG file and normalize width/height for responsive A4 fit."""
    svg_path = FIG_DIR / svg_name
    raw = svg_path.read_text(encoding="utf-8")
    # Remove explicit width/height attributes on root <svg> so CSS scales via viewBox cleanly
    raw = re.sub(r'(<svg\b[^>]*?)\s+width="[^"]+"\s+height="[^"]+"', r"\1", raw, count=1)
    # Scope internal <style> selectors per figure by prefixing with unique wrapper class if needed
    uid = svg_name.replace(".", "_").replace("-", "_")
    raw = raw.replace("<svg ", f'<svg class="svg-fig {uid}" ', 1)
    return f'<div class="figure-card">{raw}</div>'


def parse_table(lines: list[str], start: int) -> tuple[str, int]:
    """Parse a markdown pipe table into styled HTML."""
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append(lines[i].strip())
        i += 1
    if len(rows) < 2:
        return f"<p>{format_inline(rows[0])}</p>", i

    def split_row(r: str) -> list[str]:
        parts = [c.strip() for c in r.strip("|").split("|")]
        return parts

    headers = split_row(rows[0])
    aligns_raw = split_row(rows[1])
    aligns = []
    for a in aligns_raw:
        if a.startswith(":") and a.endswith(":"):
            aligns.append("center")
        elif a.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")

    is_50_table = any("题号" in h for h in headers)
    cls = "data-table appendix-table" if is_50_table else "data-table"
    out = [f'<table class="{cls}"><thead><tr>']
    for idx, h in enumerate(headers):
        al = aligns[idx] if idx < len(aligns) else "left"
        out.append(f'<th style="text-align:{al}">{format_inline(h)}</th>')
    out.append("</tr></thead><tbody>")

    for r in rows[2:]:
        cells = split_row(r)
        out.append("<tr>")
        for idx, c in enumerate(cells):
            al = aligns[idx] if idx < len(aligns) else "left"
            out.append(f'<td style="text-align:{al}">{format_inline(c)}</td>')
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out), i


def md_to_html_body(md_text: str) -> tuple[str, str]:
    """Convert WECHAT_FULL_REPORT_ZH.md into (title, body_html)."""
    lines = md_text.splitlines()
    title = "HUDT3002 研究报告"
    out: list[str] = []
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
            out.append(inline_svg_markup(fig_m.group(1)))
            i += 1
            continue

        if stripped.startswith("## "):
            text = stripped[3:].strip()
            extra = ' id="appendix" class="appendix-heading"' if text.startswith("附录") else ""
            out.append(f"<h2{extra}>{format_inline(text)}</h2>")
            i += 1
            continue

        if stripped.startswith("### "):
            out.append(f"<h3>{format_inline(stripped[4:].strip())}</h3>")
            i += 1
            continue

        if stripped.startswith(">"):
            bq_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            joined = "<br/>".join(format_inline(x) for x in bq_lines if x)
            cls = "callout-chart" if "30 秒看懂" in "".join(bq_lines) else "callout"
            out.append(f'<blockquote class="{cls}">{joined}</blockquote>')
            continue

        if stripped.startswith("|"):
            tbl_html, i = parse_table(lines, i)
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
                                    sc_quotes.append(format_inline(lines[i].strip().lstrip(">").strip()))
                                    i += 1
                                q_html = f'<blockquote class="inline-quote">{"<br/>".join(sc_quotes)}</blockquote>' if sc_quotes else ""
                                sub_items.append(f"<li>{format_inline(sc)}{q_html}</li>")
                            sub_parts.append("<ul>" + "".join(sub_items) + "</ul>")
                        elif nxt.startswith("  ") and nxt_s.startswith(">"):
                            qlines = []
                            while i < len(lines) and lines[i].strip().startswith(">"):
                                qlines.append(format_inline(lines[i].strip().lstrip(">").strip()))
                                i += 1
                            sub_parts.append(f'<blockquote class="inline-quote">{"<br/>".join(qlines)}</blockquote>')
                        elif nxt.startswith("   "):
                            sub_parts.append(f'<p class="list-cont">{format_inline(nxt_s)}</p>')
                            i += 1
                        else:
                            break
                    list_items.append((format_inline(content), "".join(sub_parts)))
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
            para_lines.append(format_inline(cur_s))
            i += 1
        out.append(f"<p>{'<br/>'.join(para_lines)}</p>")

    return title, "\n".join(out)


def build_html_and_pdf() -> None:
    md_text = MD_PATH.read_text(encoding="utf-8")
    title, body_html = md_to_html_body(md_text)

    doc_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<title>{html.escape(title)}</title>
<style>
  @page {{
    size: A4;
    margin: 15mm 15mm 16mm 15mm;
    @bottom-center {{
      content: "HUDT3002 · Google AI 政策倾向与思考链实证报告  |  第 " counter(page) " 页";
      font-family: -apple-system, "PingFang SC", "Hiragino Sans GB", sans-serif;
      font-size: 8.5pt;
      color: #6b7280;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", "Microsoft YaHei", sans-serif;
    color: #1f2937;
    background: #ffffff;
    font-size: 10.2pt;
    line-height: 1.72;
    margin: 0;
    padding: 0;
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
  <div class="hero">
    <div class="hero-kicker">HUDT3002 · 实证研究长文版（全插图 + 50 题完整附录）</div>
    <h1>{html.escape(title)}</h1>
    <div class="hero-badges">
      <span class="badge">5 款 Google 锁定模型</span>
      <span class="badge">50 道原创架空双语题</span>
      <span class="badge">3,849 / 3,850 有效答卷</span>
      <span class="badge">0.0% 安全拒答</span>
      <span class="badge">全量原始思考链拆解</span>
    </div>
  </div>
  {body_html}
</body>
</html>
"""
    HTML_PATH.write_text(doc_html, encoding="utf-8")
    subprocess.run(
        [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={PDF_PATH}",
            HTML_PATH.as_uri(),
        ],
        check=True,
    )
    print(f"Wrote {HTML_PATH} and {PDF_PATH} ({PDF_PATH.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_html_and_pdf()
