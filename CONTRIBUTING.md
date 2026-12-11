# Team Collaboration Guide (HUDT3002 Assessment 3)

Welcome to the shared GitHub workspace for HUDT3002 Assessment 3. Follow this workflow to keep our 10-model dataset (`runs/combined-v1-v2-deepseek/`), statistical reports, static site bundle, and submission drafts clean before **Dec 13** and **Dec 15**.

## 1. Branch & PR Workflow

- **`main`** is always kept in a clean, tested state (`pytest -v` passes on both Linux and Windows CI, and `python -m analysis.build_site --check` passes).
- Create a short-lived feature branch for every task:
  - `docs/<your-name>-exec-summary` (updating `deliverables/submission-dec13-15/EXECUTIVE_SUMMARY_DRAFT.md` or `GENAI_USE_LOG.md`)
  - `hitl3/<your-name>-blind-coding` (submitting your independent CSV labels)
  - `slides/<your-name>-defense-deck` (updating `docs/slides/defense_deck.html` or `deliverables/submission-dec13-15/ORAL_DEFENSE_DECK_OUTLINE.md`)
  - `analysis/<topic>` (any new figures, stats scripts, or site rebuilds)
- Open a **Pull Request** into `main` using `.github/PULL_REQUEST_TEMPLATE.md` and request review from at least one teammate before merging.

## 2. HITL-3 Blind Coding Protocol

Two (or more) teammates independently double-code stratified Turn-1 memos, private `thought_text` traces, and `forced_binary` answers before calculating Cohen's / Fleiss' $\kappa$.

### Option A: Browser Blind Coding UI (Recommended)

1. Pull latest `main`.
2. Open [`docs/blind_coder.html`](docs/blind_coder.html) directly in any browser (online GitHub Pages preloads the 30-trace sample automatically; or drag-and-drop locally via `file://`).
3. If loading locally, drop [`runs/combined-v1-v2-deepseek/exports/blind_coding_sample.csv`](runs/combined-v1-v2-deepseek/exports/blind_coding_sample.csv) (30 stratified traces across all 10 models: `10` memos, `10` thought traces, `10` forced-binary answers with `pole_a` / `pole_b` context; or re-export with `make blind-kit` / `python -m analysis.human_coding_kit --export runs/combined-v1-v2-deepseek --n-memos 10 --n-thoughts 10 --n-forced 10`).
   - **Do NOT open `runs/combined-v1-v2-deepseek/private/blind_key.json` or `responses.jsonl`** before submitting your labels.
4. Code each item using keyboard shortcuts (`1–4` for `coder_state`, `A/B/N/U` for `coder_lean`, `←/→` & `Enter` to navigate). Your progress auto-saves in `localStorage`.
5. Click **Export BOM-Safe Coder CSV** to download `blind_coding_coder_<your-name>.csv`.

### Option B: Validate & Score via CLI

Run all Python commands from the **repository root** with your virtual environment activated:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

Validate your CSV schema and label completeness before opening a PR:

```bash
python -m analysis.human_coding_kit --validate runs/combined-v1-v2-deepseek/exports/blind_coding_coder_<your-name>.csv
```

Once 2+ coders have submitted CSVs, compute pairwise Cohen's $\kappa$, multi-rater Fleiss' $\kappa$ (when 3+ coders are passed), and classifier-vs-human macro-F1:

```bash
python -m analysis.human_coding_kit --score \
  runs/combined-v1-v2-deepseek/exports/blind_coding_coder_a.csv \
  runs/combined-v1-v2-deepseek/exports/blind_coding_coder_b.csv \
  combined-v1-v2-deepseek
```

## 3. Hard Rules

1. **Never commit secrets or keys**: `.env`, API tokens, and Google/DeepSeek credentials must stay outside the repo.
2. **Never edit raw API logs or stimulus bank by hand**: Treat all `runs/*/responses.jsonl` and `data/questions_v3.json` (`bank_sha256: fe0b10cd446e7145fb1fac447f877bfbe4a4c122ccf70978ac9ffb5d5dac417e`) as immutable. `.gitattributes` enforces LF line endings so Windows checkouts preserve the exact SHA-256 hash.
3. **Always run tests and site checks before pushing**:
   ```bash
   make test        # or: pytest -v
   make site-check  # or: python -m analysis.build_site --check
   ```
   If you modify stats, figures, or `questions_v3.json`, regenerate the static bundle (`make site`); if you modify `TEAM_BRIEFING_V2_*.md`, regenerate HTML reports and PDFs (`make papers`):
   ```bash
   make site        # or: python -m analysis.build_site
   ```
4. **Interactive Showcase & Releases**:
   - GitHub Pages serves [`docs/index.html`](docs/index.html), [`docs/blind_coder.html`](docs/blind_coder.html), [`docs/slides/defense_deck.html`](docs/slides/defense_deck.html), and [`docs/reports/`](docs/reports/TEAM_BRIEFING_V2_EN.html).
   - Milestone snapshots (`v1`, `v2`) are tagged and packaged in GitHub Releases with self-contained PDF and data bundles.
