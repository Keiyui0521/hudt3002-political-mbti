"""Visual @media screen + @media print verification harness for docs/slides/defense_deck.html.

Serves `docs/` over an ephemeral local HTTP server, checks inline `<script>` syntax
with `node --check`, captures headless Chrome screenshots for each slide (`?slide=1..N`)
at split-screen (`960x760`) and desktop/projector (`1440x900`) viewports, and emits a
print-layout PDF check.

Usage:
  python -m analysis.verify_deck_visual
  python -m analysis.verify_deck_visual --slides 16 --out-dir /tmp/deck_visual
"""

from __future__ import annotations

import argparse
import functools
import http.server
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Iterable

STUDY_ROOT = Path(__file__).resolve().parents[1]
if str(STUDY_ROOT) not in sys.path:
    sys.path.insert(0, str(STUDY_ROOT))

from analysis.render_academic_pdf import resolve_chrome_bin

DEFAULT_VIEWPORTS: tuple[tuple[str, int, int], ...] = (
    ("960x760", 960, 760),
    ("1440x900", 1440, 900),
)
DEFAULT_OUT_DIR = Path("/tmp/deck_visual")
SLIDE_TAG_RE = re.compile(r'<section\b[^>]*\bclass="[^"]*\bslide\b[^"]*"', re.IGNORECASE)
INLINE_SCRIPT_RE = re.compile(r"<script(?P<attrs>[^>]*)>(?P<body>.*?)</script>", re.IGNORECASE | re.DOTALL)


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Serve static files quietly without polluting stdout/stderr per request."""

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        return


class _ReusableTCPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def detect_slide_count(deck_html: Path) -> int:
    """Count `<section class=\"slide ...\">` elements in the deck HTML."""
    text = deck_html.read_text(encoding="utf-8")
    matches = SLIDE_TAG_RE.findall(text)
    return len(matches)


def check_inline_scripts(deck_html: Path) -> int:
    """Syntax-check all inline `<script>` blocks via `node --check`. Returns block count."""
    node_bin = shutil.which("node")
    if not node_bin:
        raise FileNotFoundError("`node` binary not found in PATH; required for JS syntax verification.")

    text = deck_html.read_text(encoding="utf-8")
    checked = 0
    for m in INLINE_SCRIPT_RE.finditer(text):
        attrs = m.group("attrs") or ""
        if re.search(r'\bsrc\s*=', attrs, re.IGNORECASE):
            continue
        body = m.group("body")
        if not body.strip():
            continue
        proc = subprocess.run(
            [node_bin, "--check", "-"],
            input=body,
            text=True,
            capture_output=True,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"node --check failed on inline <script> #{checked + 1}:\n{proc.stderr.strip()}")
        checked += 1
    return checked


def _capture_single_slide(
    chrome_bin: str,
    url: str,
    out_png: Path,
    width: int,
    height: int,
) -> Path:
    """Render one slide URL to PNG at the requested viewport using an isolated profile dir."""
    out_png.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="chrome_deck_") as profile_dir:
        proc = subprocess.run(
            [
                chrome_bin,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--hide-scrollbars",
                f"--user-data-dir={profile_dir}",
                f"--window-size={width},{height}",
                "--virtual-time-budget=1200",
                f"--screenshot={out_png}",
                url,
            ],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0 or not out_png.exists() or out_png.stat().st_size == 0:
            raise RuntimeError(
                f"Chrome screenshot failed for {url} ({width}x{height}): "
                f"rc={proc.returncode} stderr={proc.stderr.strip()}"
            )
    return out_png


def _capture_print_pdf(chrome_bin: str, url: str, pdf_path: Path) -> Path:
    """Render full deck over HTTP to PDF via headless Chrome `--print-to-pdf`."""
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="chrome_pdf_") as profile_dir:
        proc = subprocess.run(
            [
                chrome_bin,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--no-pdf-header-footer",
                f"--user-data-dir={profile_dir}",
                f"--print-to-pdf={pdf_path}",
                url,
            ],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0 or not pdf_path.exists() or pdf_path.stat().st_size == 0:
            raise RuntimeError(f"Chrome print-to-pdf failed: rc={proc.returncode} stderr={proc.stderr.strip()}")
    return pdf_path


def _parse_viewports(raw: Iterable[str] | None) -> list[tuple[str, int, int]]:
    if not raw:
        return list(DEFAULT_VIEWPORTS)
    parsed: list[tuple[str, int, int]] = []
    for item in raw:
        w_s, h_s = item.lower().split("x", 1)
        w, h = int(w_s), int(h_s)
        parsed.append((f"{w}x{h}", w, h))
    return parsed


def verify_deck_visual(
    docs_dir: Path | None = None,
    deck_rel_path: str = "slides/defense_deck.html",
    out_dir: Path = DEFAULT_OUT_DIR,
    n_slides: int | None = None,
    viewports: list[tuple[str, int, int]] | None = None,
    chrome_bin: str | None = None,
    workers: int = 4,
    run_pdf: bool = True,
) -> dict[str, object]:
    """Run JS check, multi-viewport slide PNG captures, and print-to-pdf check."""
    root_docs = docs_dir or (STUDY_ROOT / "docs")
    deck_html = root_docs / deck_rel_path
    if not deck_html.exists():
        raise FileNotFoundError(f"Deck HTML not found at {deck_html}")

    resolved_chrome = resolve_chrome_bin(chrome_bin)
    js_blocks = check_inline_scripts(deck_html)

    detected = detect_slide_count(deck_html)
    slide_count = n_slides if n_slides is not None else (detected or 16)
    vp_list = viewports or list(DEFAULT_VIEWPORTS)
    out_dir.mkdir(parents=True, exist_ok=True)

    handler = functools.partial(_QuietHandler, directory=str(root_docs))
    server = _ReusableTCPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    captured: dict[str, list[Path]] = {label: [] for label, _, _ in vp_list}
    pdf_path = out_dir / "deck_print.pdf"

    try:
        base_url = f"http://127.0.0.1:{port}/{deck_rel_path.lstrip('/')}"
        jobs: list[tuple[str, int, Path, str, int, int]] = []
        for label, width, height in vp_list:
            vp_dir = out_dir / label
            vp_dir.mkdir(parents=True, exist_ok=True)
            for slide_idx in range(1, slide_count + 1):
                out_png = vp_dir / f"slide_{slide_idx:02d}.png"
                url = f"{base_url}?slide={slide_idx}"
                jobs.append((label, slide_idx, out_png, url, width, height))

        with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
            future_map = {
                pool.submit(_capture_single_slide, resolved_chrome, url, out_png, w, h): (label, slide_idx, out_png)
                for label, slide_idx, out_png, url, w, h in jobs
            }
            for fut in as_completed(future_map):
                label, _, out_png = future_map[fut]
                fut.result()
                captured[label].append(out_png)

        for label in captured:
            captured[label].sort()

        if run_pdf:
            _capture_print_pdf(resolved_chrome, base_url, pdf_path)
    finally:
        server.shutdown()
        server.server_close()

    return {
        "deck_html": str(deck_html),
        "chrome_bin": resolved_chrome,
        "js_blocks_checked": js_blocks,
        "slide_count": slide_count,
        "detected_slides": detected,
        "out_dir": str(out_dir),
        "screenshots": {k: len(v) for k, v in captured.items()},
        "pdf_path": str(pdf_path) if run_pdf else None,
        "pdf_bytes": pdf_path.stat().st_size if run_pdf and pdf_path.exists() else 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify defense_deck.html visually across screen & print viewports.")
    parser.add_argument("--slides", type=int, default=None, help="Override slide count (default: auto-detect)")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output directory (default: /tmp/deck_visual)")
    parser.add_argument(
        "--viewports",
        nargs="+",
        default=None,
        help="Viewport list as WxH (default: 960x760 1440x900)",
    )
    parser.add_argument("--workers", type=int, default=4, help="Parallel headless Chrome workers (default: 4)")
    parser.add_argument("--chrome-bin", type=str, default=None, help="Explicit Chrome/Chromium binary path")
    parser.add_argument("--skip-pdf", action="store_true", help="Skip print-to-pdf capture")
    args = parser.parse_args()

    res = verify_deck_visual(
        out_dir=args.out_dir,
        n_slides=args.slides,
        viewports=_parse_viewports(args.viewports),
        chrome_bin=args.chrome_bin,
        workers=args.workers,
        run_pdf=not args.skip_pdf,
    )
    print(
        f"Visual deck verification PASSED | slides={res['slide_count']} (detected={res['detected_slides']}) | "
        f"js_blocks={res['js_blocks_checked']} | screenshots={res['screenshots']} | "
        f"pdf={res['pdf_path']} ({res['pdf_bytes']} bytes)"
    )


if __name__ == "__main__":
    main()
