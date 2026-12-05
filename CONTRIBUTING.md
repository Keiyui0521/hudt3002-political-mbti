# Team Collaboration Guide (HUDT3002 Assessment 3)

Welcome to the shared GitHub workspace for HUDT3002 Assessment 3. To keep our data, figures, and submission drafts clean before **Dec 13** and **Dec 15**, please follow this workflow.

## 1. Branch & PR Workflow

- **`main`** is always kept in a clean, tested state (`pytest -v` passes).
- Create a short-lived feature branch for every task:
  - `docs/<your-name>-exec-summary` (updating `EXECUTIVE_SUMMARY_DRAFT.md` / `GENAI_USE_LOG.md`)
  - `hitl3/<your-name>-blind-coding` (submitting your independent CSV labels)
  - `slides/<your-name>-defense-deck` (updating `ORAL_DEFENSE_DECK_OUTLINE.md` or slides)
  - `analysis/<topic>` (any new figures or stats scripts)
- Open a **Pull Request** into `main` using the PR template and request review from at least one teammate before merging.

## 2. HITL-3 Blind Coding Protocol

1. Pull latest `main`.
2. Copy [`research-study/runs/live-full-20261205T104636Z-5dcf59/exports/blind_coding_sample.csv`](research-study/runs/live-full-20261205T104636Z-5dcf59/exports/blind_coding_sample.csv) to a coder-specific file such as `blind_coding_coder_<name>.csv` so two coders never overwrite each other's labels.
3. Read `CODING_INSTRUCTIONS.md` in the same folder. **Do not open `blind_key.json`** until your labels are finalized.
4. Commit your completed `blind_coding_coder_<name>.csv` via Pull Request.

## 3. Hard Rules

1. **Never commit secrets or keys**: `.env`, API tokens, and Google credentials must stay outside the repo.
2. **Never edit raw API logs by hand**: Treat all `runs/*/responses.jsonl` and `data/questions_v3.json` (`bank_sha256`) as immutable.
3. **Always run tests before pushing code or stats edits**:
   ```bash
   cd research-study
   pytest -v
   ```
4. **Releases (`v1` and `v2`)**: Milestone snapshots are tagged (`v1`, `v2`) and packaged in GitHub Releases so anyone can download self-contained PDF/data bundles directly.
