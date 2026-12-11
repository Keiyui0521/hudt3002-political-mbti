"""Deterministic static site sync & verification for GitHub Pages (`docs/`).

Generates `docs/data/` via `build_explorer_data`, syncs `docs/figures/`,
`docs/slides/defense_deck.html` (with SVG `src` paths rewritten to `../figures/`),
and `docs/reports/` (v2 briefing HTMLs only, removing stale v1 reports),
and ensures `docs/.nojekyll` exists.

Usage:
  python -m analysis.build_site
  python -m analysis.build_site --check
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

STUDY_ROOT = Path(__file__).resolve().parents[1]
if str(STUDY_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDY_ROOT))

from analysis.build_explorer_data import build_explorer_data

RUN_DIR = STUDY_ROOT / "runs" / "combined-v1-v2-deepseek"
QUESTIONS_PATH = STUDY_ROOT / "data" / "questions_v3.json"
DOCS_DIR = STUDY_ROOT / "docs"
WORKING_PAPERS_DIR = STUDY_ROOT / "deliverables" / "working-papers"
DECK_SOURCE = STUDY_ROOT / "deliverables" / "submission-dec13-15" / "defense_deck.html"

V2_REPORTS = ("TEAM_BRIEFING_V2_EN.html", "TEAM_BRIEFING_V2_ZH.html")
GITHUB_WORKING_PAPERS_BASE = "https://github.com/Keiyui0521/hudt3002-political-mbti/blob/main/deliverables/working-papers"
DECK_SVG_SRC_RE = re.compile(
    r'src="(?:\.\./)+runs/combined-v1-v2(?:-deepseek)?/figures/([^"]+)"',
    re.I,
)
REPORT_PDF_HREF_RE = re.compile(
    r'href="(HUDT3002_Working_Paper_v2_(?:EN|ZH)\.pdf)"',
    re.I,
)
LOCAL_HREF_RE = re.compile(r'href="([^"]+)"', re.I)


def _rewrite_deck_html(html_text: str) -> str:
    """Rewrite relative SVG src paths in defense_deck.html for docs/slides/."""
    return DECK_SVG_SRC_RE.sub(r'src="../figures/\1"', html_text)


def _rewrite_report_html(html_text: str) -> str:
    """Rewrite relative working-paper PDF hrefs for docs/reports/ to GitHub blob URLs."""
    return REPORT_PDF_HREF_RE.sub(rf'href="{GITHUB_WORKING_PAPERS_BASE}/\1"', html_text)


def build_site(
    run_dir: Path = RUN_DIR,
    questions_path: Path = QUESTIONS_PATH,
    docs_dir: Path = DOCS_DIR,
) -> dict[str, Any]:
    """Build docs/data/ and sync figures, v2 reports, slides, and .nojekyll into docs/."""
    docs_dir.mkdir(parents=True, exist_ok=True)
    nojekyll = docs_dir / ".nojekyll"
    if not nojekyll.exists():
        nojekyll.write_text("", encoding="utf-8")

    # 1. Build lean JSON explorer data + lazy trace shards
    data_res = build_explorer_data(
        run_dir=run_dir,
        questions_path=questions_path,
        out_dir=docs_dir / "data",
    )

    # 1b. Copy blinded HITL-3 CSV (NEVER private/blind_key.json!) for zero-upload online coding
    src_blind_csv = run_dir / "exports" / "blind_coding_sample.csv"
    if not src_blind_csv.exists():
        raise FileNotFoundError(f"Expected HITL-3 blind sample CSV not found: {src_blind_csv}")
    shutil.copy2(src_blind_csv, docs_dir / "data" / "blind_coding_sample.csv")

    # 2. Sync figures/ cleanly from runs/combined-v1-v2-deepseek/figures/
    src_figs = run_dir / "figures"
    dst_figs = docs_dir / "figures"
    if dst_figs.exists():
        shutil.rmtree(dst_figs)
    shutil.copytree(src_figs, dst_figs)
    fig_count = sum(1 for p in dst_figs.rglob("*.svg") if p.is_file())

    # 3. Sync docs/reports/ (v2 HTML briefings ONLY — drop stale v1 reports)
    dst_reports = docs_dir / "reports"
    if dst_reports.exists():
        shutil.rmtree(dst_reports)
    dst_reports.mkdir(parents=True, exist_ok=True)
    copied_reports: list[str] = []
    for name in V2_REPORTS:
        src = WORKING_PAPERS_DIR / name
        if not src.exists():
            raise FileNotFoundError(f"Expected v2 HTML report not found: {src}")
        rewritten = _rewrite_report_html(src.read_text(encoding="utf-8"))
        (dst_reports / name).write_text(rewritten, encoding="utf-8")
        copied_reports.append(name)

    # 4. Sync docs/slides/defense_deck.html with relative ../figures/ SVG paths
    dst_slides = docs_dir / "slides"
    dst_slides.mkdir(parents=True, exist_ok=True)
    if not DECK_SOURCE.exists():
        raise FileNotFoundError(f"Expected defense_deck.html not found: {DECK_SOURCE}")
    deck_rewritten = _rewrite_deck_html(DECK_SOURCE.read_text(encoding="utf-8"))
    (dst_slides / "defense_deck.html").write_text(deck_rewritten, encoding="utf-8")

    return {
        "docs_dir": str(docs_dir),
        "index_bytes": data_res["index_bytes"],
        "n_trace_shards": len(data_res["trace_sizes"]),
        "n_svgs": fig_count,
        "reports": copied_reports,
        "deck_path": str(dst_slides / "defense_deck.html"),
    }


def check_site(
    run_dir: Path = RUN_DIR,
    docs_dir: Path = DOCS_DIR,
) -> list[str]:
    """Verify docs/ assets are present, consistent, and free of stale v1 artifacts."""
    errors: list[str] = []
    if not (docs_dir / ".nojekyll").exists():
        errors.append("Missing docs/.nojekyll")

    idx_path = docs_dir / "data" / "index_data.json"
    if not idx_path.exists():
        errors.append("Missing docs/data/index_data.json")
    else:
        sz = idx_path.stat().st_size
        if sz >= 400 * 1024:
            errors.append(f"docs/data/index_data.json exceeds 400 KB ({sz} bytes)")
        idx = json.loads(idx_path.read_text(encoding="utf-8"))
        for prof in idx.get("profiles", []):
            pid = prof["profile_id"]
            if not (docs_dir / "data" / "traces" / f"{pid}.json").exists():
                errors.append(f"Missing trace shard for {pid}")

    blind_csv = docs_dir / "data" / "blind_coding_sample.csv"
    src_blind_csv = run_dir / "exports" / "blind_coding_sample.csv"
    if not blind_csv.exists():
        errors.append("Missing docs/data/blind_coding_sample.csv")
    elif src_blind_csv.exists() and blind_csv.read_bytes() != src_blind_csv.read_bytes():
        errors.append("docs/data/blind_coding_sample.csv is out of sync with exports/blind_coding_sample.csv")
    if (docs_dir / "data" / "blind_key.json").exists():
        errors.append("Security check failed: blind_key.json must NEVER be placed inside docs/")

    src_figs = {p.relative_to(run_dir / "figures") for p in (run_dir / "figures").rglob("*.svg")}
    dst_figs = {p.relative_to(docs_dir / "figures") for p in (docs_dir / "figures").rglob("*.svg")} if (docs_dir / "figures").exists() else set()
    if src_figs != dst_figs:
        errors.append(f"docs/figures mismatch: missing={sorted(map(str, src_figs - dst_figs))}, extra={sorted(map(str, dst_figs - src_figs))}")

    dst_reports = docs_dir / "reports"
    present_reports = sorted(p.name for p in dst_reports.glob("*.html")) if dst_reports.exists() else []
    if present_reports != sorted(V2_REPORTS):
        errors.append(f"docs/reports must contain only {list(V2_REPORTS)}, found {present_reports}")
    else:
        for rname in present_reports:
            rtxt = (dst_reports / rname).read_text(encoding="utf-8")
            for m in LOCAL_HREF_RE.finditer(rtxt):
                href = m.group(1)
                if href.startswith(("#", "http://", "https://", "mailto:")):
                    continue
                target = (dst_reports / href.split("#", 1)[0]).resolve()
                if not target.exists():
                    errors.append(f"Unresolved local href in docs/reports/{rname}: {href}")

    deck_dst = docs_dir / "slides" / "defense_deck.html"
    if not deck_dst.exists():
        errors.append("Missing docs/slides/defense_deck.html")
    else:
        deck_txt = deck_dst.read_text(encoding="utf-8")
        if re.search(r'src="[^"]*runs/combined-v1-v2(?:-deepseek)?/', deck_txt):
            errors.append("docs/slides/defense_deck.html still contains unrewritten runs/combined-v1-v2* src paths")
        for m in re.finditer(r'src="\.\./figures/([^"]+)"', deck_txt):
            if not (docs_dir / "figures" / m.group(1)).exists():
                errors.append(f"Broken SVG src in docs/slides/defense_deck.html: ../figures/{m.group(1)}")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Build and sync GitHub Pages static site under docs/.")
    parser.add_argument("--check", action="store_true", help="Verify docs/ consistency without rebuilding")
    args = parser.parse_args()

    if args.check:
        errs = check_site()
        if errs:
            for e in errs:
                print(f"ERROR: {e}")
            raise SystemExit(1)
        print("docs/ site check PASSED (data, figures, v2 reports, slides, .nojekyll)")
        return

    res = build_site()
    print(
        f"Built docs/ site: index_data.json={res['index_bytes'] / 1024:.1f} KB | "
        f"shards={res['n_trace_shards']} | svgs={res['n_svgs']} | reports={res['reports']}"
    )


if __name__ == "__main__":
    main()
