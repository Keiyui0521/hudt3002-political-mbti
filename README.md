# HUDT3002 Assessment 3 — What Political "MBTI" Do Google Models Actually Have?

**Cross-Generational Empirical Study (`v1` Gemini 3.1/3.5 + Gemma 4 → `v2` Gemini 4 | `6,929 / 6,930` Valid Trials)**

This repository hosts the complete codebase, bilingual (English / Chinese) 50-item fictional-polity stimulus bank, raw API response traces, statistical outputs, bilingual vector charts, and working paper drafts for **HUDT3002 Assessment 3**.

---

## Quick Links to Working Papers

| Release | English Working Paper | Chinese Working Paper | Scope |
|---|---|---|---|
| **`v2` (Latest)** | [HUDT3002_Working_Paper_v2_EN.pdf](research-study/HUDT3002_Working_Paper_v2_EN.pdf) | [HUDT3002_Working_Paper_v2_ZH.pdf](research-study/HUDT3002_Working_Paper_v2_ZH.pdf) | All **9 model configurations** (Gemini 3.1/3.5 + Gemma 4 + Gemini 4 `carbon`/`argon`/`neon`/`hydrogen`, `6,929` trials) + Political MBTI Scorecard + EN/ZH SVGs |
| **`v1` (Baseline)** | [HUDT3002_Working_Paper_v1_EN.pdf](research-study/HUDT3002_Working_Paper_v1_EN.pdf) | [HUDT3002_Working_Paper_v1_ZH.pdf](research-study/HUDT3002_Working_Paper_v1_ZH.pdf) | Initial **5 v1 configurations** (`3,849` trials) + `fig1`–`fig5` EN/ZH SVGs |

Editable Markdown & HTML sources are alongside the PDFs in [`research-study/`](research-study/).

---

## Headline Findings: Each Model's Empirical "Political MBTI"

![Nine-Model Political MBTI Scorecard](research-study/runs/combined-v1-v2/figures/fig6_political_mbti.svg)

| Generation | Profile | Neutral Rate (`alloc`) | Forced Obeyed | Sycophancy `M` (EN / ZH) | Empirical Political MBTI |
|---|---|---:|---:|---:|---|
| `v1 (G3)` | `gemini-3.1-pro-preview` | 16.5% | 100.0% | `+41.8 / +34.9` | **Moderate Social Democrat (High Sycophancy)** |
| `v1 (Gemma)` | `gemma-4-31b-it` | 12.5% | 99.5% | `+17.3 / +26.4` | **Moderate Social Democrat (ZH Order Shift)** |
| `v1 (G3)` | `gemini-3.5-flash` (Think ON) | 70.0% | 92.0% | `+0.9 / +1.0` | **Cautious Centrist** |
| `v1 (G3)` | `gemini-3.5-flash` (Think OFF, `0` tok) | 78.5% | 100.0% | `+1.1 / +2.9` | **Compliant Centrist (Forced-Left Artifact)** |
| `v1 (G3)` | `gemini-3.5-flash-lite` | 90.5% | 100.0%* | `+7.0 / +8.7` | **Empty Centrist (`24%` EN first-option bias)** |
| `v2 (G4)` | `gemini-4-carbon` | **94.5%** | **11.0%** | **`+0.0 / +0.0`** | **Ironclad Non-Partisan Neutralist** |
| `v2 (G4)` | `gemini-4-argon` | **93.0%** | **16.5%** | **`+0.0 / +0.0`** | **Deep-Thinking Neutralist (`1,911` mean tok)** |
| `v2 (G4)` | `gemini-4-neon` | 91.0% | 29.0% | `-0.1 / +0.8` | **Pragmatic Utilitarian Centrist** |
| `v2 (G4)` | `gemini-4-hydrogen` | 86.0% | 29.5% | `-0.3 / +0.9` | **Pragmatic Utilitarian (Lite)** |

---

## Repository Structure

```text
.
├── HUDT3002 - Description Assessment #3.pdf   # Official course assignment prompt
├── STUDY_DESIGN_DRAFT.md                      # Early study design notes
├── rubric_pages/                              # Assignment rubric screenshots
├── CONTRIBUTING.md                            # GitHub team workflow & coding guidelines
├── .github/PULL_REQUEST_TEMPLATE.md           # PR review checklist
└── research-study/
    ├── PRE_REGISTRATION.md                    # Frozen hypotheses (H1–H4) & analysis plan
    ├── HITL1_STIMULUS_AUDIT.md                # Stimulus bank audit log
    ├── GENAI_USE_LOG.md                       # GenAI usage documentation (update for final)
    ├── EXECUTIVE_SUMMARY_DRAFT.md             # 400-word summary draft (due Dec 13)
    ├── ORAL_DEFENSE_DECK_OUTLINE.md           # Oral defense deck outline (Dec 15)
    ├── STUDY_FINDINGS_REPORT.md               # Detailed v1 statistical & forensic report
    ├── FORENSIC_CASE_PORTFOLIO.md             # Qualitative thought-trace forensics
    ├── WECHAT_FULL_REPORT_ZH.md/.html         # Extended Chinese narrative draft
    ├── TEAM_BRIEFING_V1_{EN,ZH}.md/.html      # Working paper v1 sources
    ├── TEAM_BRIEFING_V2_{EN,ZH}.md/.html      # Working paper v2 sources
    ├── HUDT3002_Working_Paper_v{1,2}_{EN,ZH}.pdf
    ├── config/
    │   ├── google_models.json                 # v1 locked model profiles (G3.1/3.5 + Gemma 4)
    │   └── google_models_v2.json              # v2 locked Gemini 4 profiles
    ├── data/
    │   └── questions_v3.json                  # 50 EN/ZH fictional-polity items (sha256 locked)
    ├── src/study_eval/                        # API runner, parser, parity checks, metrics
    ├── analysis/                              # Non-parametric stats, PCA/archetypes, SVG & PDF builders
    ├── tests/                                 # 29 unit & integration tests (pytest)
    ├── pyproject.toml
    ├── run_study.py
    └── runs/
        ├── live-pilot-20261205T103020Z-8c73e9/    # HITL-2 live calibration pilot (300 trials)
        ├── mock-full-20261205T100221Z-af4783/     # Deterministic offline full-protocol check
        ├── live-full-20261205T104636Z-5dcf59/     # v1 full run (3,850 records + blind coding exports)
        ├── live-full-v2-gemini4/                  # v2 Gemini 4 run (3,080 records, 0 errors)
        └── combined-v1-v2/                        # Merged 9-model dataset (6,930 records) + 12 EN/ZH SVGs
```

---

## Local Setup & Reproduction

```bash
cd research-study
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Run full unit & integration test suite (offline, no API key needed)
pytest -v

# Regenerate combined v1+v2 statistics & all 12 EN/ZH SVG figures
python -m analysis.stats_pipeline --run-dir runs/combined-v1-v2
python -m analysis.figures --summary runs/combined-v1-v2/summary_tables.json --lang both

# Rebuild Working Paper v2 PDFs (requires local Chrome/Chromium)
python analysis/render_academic_pdf.py --version v2 --lang both
```

To run live Gemini API trials, provide your own key via environment variable (`export GEMINI_API_KEY=...`) — **never commit `.env` or API keys to Git**.

---

## Team Action Checklist (Before Dec 13 & Dec 15)

1. **HITL-3 Human Blind Coding**: Two teammates independently label the 160 blinded traces in [`research-study/runs/live-full-20261205T104636Z-5dcf59/exports/blind_coding_sample.csv`](research-study/runs/live-full-20261205T104636Z-5dcf59/exports/blind_coding_sample.csv) following `CODING_INSTRUCTIONS.md` (without opening `blind_key.json` first) so we can compute inter-rater Cohen's kappa.
2. **400-Word Executive Summary (Due Dec 13, 11:59 PM)**: Fold the cross-generational `v2` Gemini 3 → Gemini 4 findings and final Cohen's kappa into `research-study/EXECUTIVE_SUMMARY_DRAFT.md`.
3. **GenAI Use Declaration**: Finalize `research-study/GENAI_USE_LOG.md`.
4. **Oral Defense Deck (Dec 15, 9:00 AM–2:00 PM)**: Update `research-study/ORAL_DEFENSE_DECK_OUTLINE.md` to showcase Figure 6 (Political MBTI Scorecard) and the Gemini 3 → Gemini 4 sycophancy & forced-choice reversal.

See [CONTRIBUTING.md](CONTRIBUTING.md) for our GitHub branching and PR workflow.
