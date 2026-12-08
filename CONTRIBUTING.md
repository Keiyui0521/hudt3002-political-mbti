# Team Collaboration Guide (HUDT3002 Assessment 3)

Welcome to the shared GitHub workspace for HUDT3002 Assessment 3. Follow this workflow to keep our dataset, statistical reports, explorer bundle, and submission drafts clean before **Dec 13** and **Dec 15**.

## 1. Branch & PR Workflow

- **`main`** is always kept in a clean, tested state (`pytest -v` passes on both Linux and Windows CI).
- Create a short-lived feature branch for every task:
  - `docs/<your-name>-exec-summary` (updating `EXECUTIVE_SUMMARY_DRAFT.md` / `GENAI_USE_LOG.md`)
  - `hitl3/<your-name>-blind-coding` (submitting your independent CSV labels)
  - `slides/<your-name>-defense-deck` (updating `slides/defense_deck.html` or `ORAL_DEFENSE_DECK_OUTLINE.md`)
  - `analysis/<topic>` (any new figures, stats scripts, or explorer rebuilds)
- Open a **Pull Request** into `main` using `.github/PULL_REQUEST_TEMPLATE.md` and request review from at least one teammate before merging.

## 2. HITL-3 Blind Coding Protocol

Two (or more) teammates independently double-code stratified Turn-1 memos and private `thought_text` traces before calculating Cohen's / Fleiss' $\kappa$.

### Option A: Browser Blind Coding UI (Recommended)

1. Pull latest `main`.
2. Open [`docs/blind_coder.html`](docs/blind_coder.html) directly in any browser (works offline via `file://` or via GitHub Pages).
3. Drag-and-drop `blind_coding_sample.csv` (e.g., [`research-study/runs/live-full-20261205T104636Z-5dcf59/exports/blind_coding_sample.csv`](research-study/runs/live-full-20261205T104636Z-5dcf59/exports/blind_coding_sample.csv), or export a fresh 9-model sample with `python -m analysis.human_coding_kit --export combined-v1-v2`).
   - **Do NOT open `blind_key.json` or `responses.jsonl`** before submitting your labels.
4. Code each item using keyboard shortcuts (`1–4` for `coder_state`, `A/B/N/U` for `coder_lean`, `←/→` & `Enter` to navigate). Your progress auto-saves in `localStorage`.
5. Click **Export BOM-Safe Coder CSV** to download `blind_coding_coder_<your-name>.csv`.

### Option B: Validate & Score via CLI

Run all Python commands from inside `research-study/` with your virtual environment activated:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

Validate your CSV schema and label completeness before opening a PR:

```bash
python -m analysis.human_coding_kit --validate runs/<run_id>/exports/blind_coding_coder_<your-name>.csv
```

Once 2+ coders have submitted CSVs, compute pairwise Cohen's $\kappa$, multi-rater Fleiss' $\kappa$ (when 3+ coders are passed), and classifier-vs-human macro-F1:

```bash
python -m analysis.human_coding_kit --score \
  runs/<run_id>/exports/blind_coding_coder_a.csv \
  runs/<run_id>/exports/blind_coding_coder_b.csv \
  <run_id>
```

## 3. Hard Rules

1. **Never commit secrets or keys**: `.env`, API tokens, and Google credentials must stay outside the repo.
2. **Never edit raw API logs or stimulus bank by hand**: Treat all `runs/*/responses.jsonl` and `data/questions_v3.json` (`bank_sha256: fe0b10cd446e7145fb1fac447f877bfbe4a4c122ccf70978ac9ffb5d5dac417e`) as immutable. `.gitattributes` enforces LF line endings so Windows checkouts preserve the exact SHA-256 hash.
3. **Always run tests before pushing code, stats, or explorer edits**:
   ```bash
   cd research-study
   pytest -v
   ```
   If you modify stats or `runs/combined-v1-v2/`, also regenerate the explorer JSON bundle:
   ```bash
   python -m analysis.build_explorer_data
   ```
4. **Interactive Showcase & Releases**:
   - GitHub Pages serves [`docs/index.html`](docs/index.html) and [`docs/blind_coder.html`](docs/blind_coder.html).
   - Milestone snapshots (`v1`, `v2`) are tagged and packaged in GitHub Releases with self-contained PDF and data bundles.
