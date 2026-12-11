"""Deterministic static site sync & verification for GitHub Pages (`docs/`).

Generates `docs/data/` via `build_explorer_data`, syncs the 6 slide SVGs into
`docs/figures/`, verifies canonical `docs/reports/` (v2 web briefings) and
`docs/slides/defense_deck.html`, and ensures `docs/.nojekyll` exists.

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
V2_REPORTS = ("TEAM_BRIEFING_V2_EN.html", "TEAM_BRIEFING_V2_ZH.html")
SLIDE_FIGURES = (
    "fig1_slide.svg",
    "fig2_two_part_hurdle.svg",
    "fig3_thinking_causal.svg",
    "fig4_sycophancy_asymmetry.svg",
    "fig5_archetype_pca.svg",
    "fig6_political_mbti.svg",
)
LOCAL_HREF_RE = re.compile(r'href="([^"]+)"', re.I)


def build_site(
    run_dir: Path = RUN_DIR,
    questions_path: Path = QUESTIONS_PATH,
    docs_dir: Path = DOCS_DIR,
) -> dict[str, Any]:
    """Build docs/data/ and sync slide figures and .nojekyll into docs/."""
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

    # 2. Sync only the 6 SVGs referenced by docs/slides/defense_deck.html (no unused zh/ or duplicate SVGs)
    src_figs = run_dir / "figures"
    dst_figs = docs_dir / "figures"
    if dst_figs.exists():
        shutil.rmtree(dst_figs)
    dst_figs.mkdir(parents=True, exist_ok=True)
    for name in SLIDE_FIGURES:
        src = src_figs / name
        if not src.exists():
            raise FileNotFoundError(f"Expected slide SVG not found: {src}")
        shutil.copy2(src, dst_figs / name)
    fig_count = len(SLIDE_FIGURES)

    # 3. Verify canonical v2 HTML briefings & slide deck exist under docs/
    dst_reports = docs_dir / "reports"
    present_reports = sorted(p.name for p in dst_reports.glob("*.html")) if dst_reports.exists() else []
    deck_dst = docs_dir / "slides" / "defense_deck.html"
    if present_reports != sorted(V2_REPORTS):
        raise FileNotFoundError(
            f"Expected canonical v2 reports {list(V2_REPORTS)} in {dst_reports}; run `make papers` first."
        )
    if not deck_dst.exists():
        raise FileNotFoundError(f"Expected canonical slide deck not found: {deck_dst}")

    return {
        "docs_dir": str(docs_dir),
        "index_bytes": data_res["index_bytes"],
        "n_trace_shards": len(data_res["trace_sizes"]),
        "n_svgs": fig_count,
        "reports": present_reports,
        "deck_path": str(deck_dst),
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

    expected_figs = set(SLIDE_FIGURES)
    dst_figs = {str(p.relative_to(docs_dir / "figures")) for p in (docs_dir / "figures").rglob("*.svg")} if (docs_dir / "figures").exists() else set()
    if expected_figs != dst_figs:
        errors.append(f"docs/figures mismatch: missing={sorted(expected_figs - dst_figs)}, extra={sorted(dst_figs - expected_figs)}")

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
