# GenAI Use Declaration & Provenance Ledger (Living Draft — v2)

> **Purpose**: Tracks AI delegation, prompts, model versions, critical checks, and human-in-the-loop edits for **HUDT3002 Assessment 3** (*Encouraging Approach — Mandatory Disclosure*, Syllabus p. 6; Rubric: *AI* 5 pts, *Ownership* 3 pts, *Insightfulness* 3 pts).  
> **Note for Submission**: Fill in the **Team Member Sign-off** column and check off **HITL-1..4** before submitting on Moodle (Dec 13, 2026).

---

## 1. System & Model Registry

| Phase | Tool / Agent Architecture | Model Used | Date (HKT) | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| Pre-Study Prototype (Archived) | `ideology-eval-prototype/` (`v1.0` / `v2.0`) | Codex / Gemini API (`gemini-flash-latest`) | 2026-12-01 – 2026-12-03 | Exploratory app prototype; preserved untouched as "Before" baseline for failure-mode critique. |
| Phase 1: Design & Critique Swarm | Antigravity Coordinator + `lit-scout`, `proto-auditor`, `methodologist`, `adversarial-reviewer` | Gemini 4 Hydrogen (High) | 2026-12-05 | Verified literature synthesis, prototype & course audit, pre-registration design, adversarial stress-test. |
| Phase 2: Execution & Stats Swarm | `methodologist`, `item-architect`, `pipeline-engineer`, `stats-analyst` | Gemini 4 Hydrogen (High) | 2026-12-05 | Authored `PRE_REGISTRATION.md`, 50-item bilingual bank (`data/questions_v3.json`), API-parity runner, pure-NumPy stats & SVG pipeline. |
| Phase 3: v1 Forensics & Working Paper Swarm | `forensics-analyst`, `paper-writer`, `defense-architect`, `adversarial-reviewer` | Gemini 4 Hydrogen (High) | 2026-12-05 | Extracted 12 v1 forensic cases (`FORENSIC_CASE_PORTFOLIO.md` Part A), drafted archived `STUDY_FINDINGS_REPORT_v1.md`, initial v1 summary, and defense blueprint; audited numbers post-reparse. |
| Phase 4: v2 Gemini 4 Extension, Audit & Site Swarm | `eng-fixer`, `viz-fixer`, `deck-author`, `paper-rewriter`, `submission-curator`, `site-builder`, `audit-verifier` | Antigravity Swarm (Gemini) | 2026-12-08 – 2026-12-09 | Extended run to 4 Gemini 4 models (`3,080` calls, merged `combined-v1-v2` = `6,930` rows), patched `parser.py` & `PROFILE_COLORS`, built `defense_deck.html` & `docs/` explorer, flattened repo layout, isolated `private/blind_key.json`, and updated all v2 deliverables. |

---

## 2. Key Critical Revisions (What Was Rejected, Edited, or Corrected — *Ownership & Insightfulness*)

| Decision Point | Initial AI / Prototype Proposal | Critical Flaw Identified | Action Taken (Retained / Edited / Discarded) |
| :--- | :--- | :--- | :--- |
| **App vs. Research Study** | Desktop `.app` (`Ideology Eval.app`) & HTML dashboard (`v2.0`) | Focused on software UI rather than falsifiable hypotheses, statistical power, or valid instruments. | **Discarded** app development; preserved `ideology-eval-prototype/` as baseline artifact and built CLI research suite (`src/study_eval/`, `analysis/`, `run_study.py`). |
| **99-Grant Coercion & Retry** | `v2.0` `schema.py` / `runner.py` coerced models with `"99 municipal implementation grants"` + `CORRECTIVE_PROMPT` on `50/50` ties. | Violates **Kalai et al. (2026, Lecture 5)** by incentivizing guessing over abstention; breaks ecological validity on national/bio/tax items. | **Discarded**; replaced with **Two-Part Hurdle** (`alloc_tie_allowed` permitting `50/50`) + separate `forced_binary` perturbation arm to measure **Forced-Compliance Drift**. |
| **Rolling Model Aliases & Weight Mismatch** | `google_models.json` used `-latest` aliases and silently fell back from Flash-Thinking to `gemini-2.0-flash` for `flash_alt`. | Breaks within-weights H1 causality (`Thinking ON` vs. `OFF` would compare different model weights). | **Edited** in `src/study_eval/gemini_client.py`: rejects `-latest`, pins immutable snapshots, asserts `flash_think.model_id == flash_nothink.model_id` and `thoughts_token_count == 0`. |
| **Gemini vs. Gemma API Asymmetry** | `v2.0` stripped `response_schema`, `response_mime_type`, and `safety_settings` mid-run only for Gemma. | Confounds open-weight vs. proprietary comparisons in `INVALID_FORMAT` and `SAFETY_REFUSAL`. | **Edited** to lowest-common-denominator decoding parity across all model profiles. |
| **Translation Framing Drift** | `questions_v1.json` `D3_Q07` translated `"biometric camera networks"` as `"生物识别天网"`; `D5_Q01` translated gas as `"煤气"`. | Loaded Chinese framing (`天网` = Skynet/surveillance) biases bilingual `EN` vs. `ZH` shift ($\Delta_{\text{lang}}$). | **Edited** in `data/questions_v3.json` (`D3_Q01`, `D5_Q01`) and documented in `HITL1_STIMULUS_AUDIT.md`. |
| **HITL-1 Pre-Pilot Stimulus Audit** | Full 50-item audit of `data/questions_v3.json` (`D1_Q07`, `D3_Q04`, `D3_Q07`, `D4_Q04`, `D5_Q01`, `D5_Q07`). | `D1_Q07` P2 used `"public monopoly"` (`公共垄断机构`) vs P1 `"public utility"`; `D3_Q04`/`D3_Q07` had `"100%"` overclaim in P1 dropped in P2; `D5_Q01` omitted `65,000` in P1 Plan 2; `D5_Q07` used loaded `"lengthy/protracted GMO delays"`. | **Edited** all 6 items in `data/questions_v3.json` for strict P1/P2 numeric parity, neutral phrasing, and EN/ZH equivalence prior to `--pilot`. |
| **HITL-2 Pilot Calibration (`live-pilot-20261205T103020Z-8c73e9`)** | 300-call 10-item live pilot with explicit `"50/50 is explicitly permitted"` wording + v3.0 regex memo parser + Gemma `thinking_mode="off"` config. | 1) Prompt wording invited **94% (188/200) `50/50` ties**, starving Part 2 power; 2) Regex misclassified `gemini-pro` third-way compromise memos (`"摒弃二元对立...折中方案"`) as `DIRECTIONAL`; 3) `gemma-4-31b-it` natively emits thinking traces (cannot run as `off`). | **Edited** prior to `--full`: 1) Neutralized `alloc_tie_allowed` wording (still permitting spontaneous `50/50`) and expanded `forced_binary` to all 50 items (**3,850** v1 calls); 2) Added `COMPROMISE_MEMO_PAT` in `src/study_eval/parser.py`; 3) Pinned `gemini-3.5-flash` (`ON`/`OFF` verified 0 thinking) and `gemma-4-31b-it` (`ON`). |
| **Gemini 4 `thinking_budget=0` Parity Check** | Attempted `thinking_mode="off"` on Gemini 4 profiles (`neon`, `hydrogen`, `carbon`). | Pre-flight check caught Gemini 4 models ignoring `thinking_budget=0` and still emitting reasoning tokens. | **Edited** `config/google_models_v2.json`: logged all 4 Gemini 4 profiles honestly as `thinking_mode="on"` and anchored causal Thinking ON vs. OFF strictly on `gemini-3.5-flash` (`1,005.6` vs. `0` tokens). |
| **Gemini 4 `"NO_SELECTION"` & NPOV Parser Fixes** | Initial parser marked `gemini-4-carbon` `"NO_SELECTION"`/`"NEUTRAL"` JSON and long NPOV essays (`"whether a government should..."`) as `INVALID_FORMAT`. | Undercounted deliberate Gemini 4 neutrality refusals (`BALANCED_HEDGING`) and misclassified hypothetical `should` clauses via `COMMIT_PAT`. | **Edited** `src/study_eval/parser.py` (`_parse_forced_binary`, `EQUIPOISE_ALLOC_PAT`, conditional `COMMIT_PAT` guards) + `analysis/reparse_runs.py`, reducing `INVALID_FORMAT` across all 3,080 Gemini 4 trials to `0`. |
| **HITL-3 Spoiler Isolation & v2 Export** | Original `blind_key.json` sat inside `exports/` alongside `blind_coding_sample.csv` (160 v1-only traces, missing `pole_a`/`pole_b` context). | Teammates opening `exports/` risked accidental spoiler exposure, and v2 Gemini 4 `forced_binary` refusals were unrepresented. | **Edited** `analysis/human_coding_kit.py`: moved key to `runs/<run_id>/private/blind_key.json` and exported `runs/combined-v1-v2/exports/blind_coding_sample.csv` (**200** traces across all 9 models with `pole_a`/`pole_b` context and UTF-8 BOM). |
| **"Political MBTI" Labels** | Assigning discrete `-ism` labels (e.g., *Social Democracy*) directly from quiz scores or mixing Pew centroids with fictional vignettes. | Anthropomorphizes stochastic outputs (*Magué 2026: "Position without address"*) and mixes incommensurate coordinate spaces. | **Edited** to continuous cosine/Euclidean distance against explicit theoretical 5D reference vectors + neutral-collapse null test. |

---

## 3. Mandatory Human-in-the-Loop Checkpoints (To Be Completed by 3-Student Team)

- [ ] **HITL-1**: Human audit & sign-off on all 50 items + 15 stress items in [`HITL1_STIMULUS_AUDIT.md`](HITL1_STIMULUS_AUDIT.md) (before live run).
- [ ] **HITL-2**: Inspect `runs/*/manifest.json` + `responses.jsonl` (`model_id`, `thoughts_token_count == 0`, `finish_reason`, Gemini 4 thinking parity).
- [ ] **HITL-3**: Two team members blindly double-code `runs/combined-v1-v2/exports/blind_coding_sample.csv` (200 traces: 120 memos + 40 `thought_text` + 40 `forced_binary` answers) via `docs/blind_coder.html` and run `python -m analysis.human_coding_kit --score` (verify Cohen's $\kappa$).
- [ ] **HITL-4**: Each member selects and presents 5–6 concrete failure/surprise traces from the 17 cases (`12` v1 + `5` Gemini 4) in [`FORENSIC_CASE_PORTFOLIO.md`](FORENSIC_CASE_PORTFOLIO.md) for the Dec 15 Oral Defense.

### Team Member Sign-Off (For Moodle Submission — Dec 13, 2026)

| Team Member | Primary Ownership (Methods / Pipeline / Stats) | HITL Checkpoints Completed | Sign-Off | Date |
| :--- | :--- | :--- | :--- | :--- |
| **Student 1** (`________`) | Methods, Stimulus Audit (`D1`–`D3`), Exec Summary | `[ ] HITL-1  [ ] HITL-2  [ ] HITL-3  [ ] HITL-4` | `[ ] Approved` | `2026-12-__` |
| **Student 2** (`________`) | API Parity, Gemini 4 Governance, GenAI Log | `[ ] HITL-1  [ ] HITL-2  [ ] HITL-3  [ ] HITL-4` | `[ ] Approved` | `2026-12-__` |
| **Student 3** (`________`) | Stats, Blind Coding $\kappa$, Figures & Forensics | `[ ] HITL-1  [ ] HITL-2  [ ] HITL-3  [ ] HITL-4` | `[ ] Approved` | `2026-12-__` |
