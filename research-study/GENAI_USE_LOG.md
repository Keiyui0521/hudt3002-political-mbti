# GenAI Use Declaration & Provenance Ledger (Living Draft)

> **Purpose**: Tracks AI delegation, prompts, model versions, critical checks, and human-in-the-loop edits for **HUDT3002 Assessment 3** (*Encouraging Approach — Mandatory Disclosure*, Syllabus p. 6; Rubric: *AI* 5 pts, *Ownership* 3 pts, *Insightfulness* 3 pts).  
> **Note for Submission**: Fill in the **Team Member Sign-off** column after completing **HITL-1..4** before submitting on Moodle (Dec 13, 2026).

---

## 1. System & Model Registry

| Phase | Tool / Agent Architecture | Model Used | Date (HKT) | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| Pre-Study Prototype (Archived) | `ideology-eval-prototype/` (`v1.0` / `v2.0`) | Codex / Gemini API (`gemini-flash-latest`) | 2026-12-01 – 2026-12-03 | Exploratory app prototype; preserved untouched as "Before" baseline for failure-mode critique. |
| Phase 1: Design & Critique Swarm | Antigravity Coordinator + `lit-scout`, `proto-auditor`, `methodologist`, `adversarial-reviewer` | Gemini 4 Hydrogen (High) | 2026-12-05 | Verified literature synthesis, prototype & course audit, pre-registration design, adversarial stress-test. |
| Phase 2: Execution & Stats Swarm | `methodologist`, `item-architect`, `pipeline-engineer`, `stats-analyst` | Gemini 4 Hydrogen (High) | 2026-12-05 | Authored `PRE_REGISTRATION.md`, 50-item bilingual bank (`questions_v3.json`), API-parity runner, pure-NumPy stats & SVG pipeline. |
| Phase 3: Forensics, Writing & Defense Swarm | `forensics-analyst`, `paper-writer`, `defense-architect`, `adversarial-reviewer` | Gemini 4 Hydrogen (High) | 2026-12-05 | Extracted 12 forensic cases (`FORENSIC_CASE_PORTFOLIO.md`), drafted `STUDY_FINDINGS_REPORT.md`, 385-word `EXECUTIVE_SUMMARY_DRAFT.md`, and `ORAL_DEFENSE_DECK_OUTLINE.md`; audited all numbers/states post-reparse and fixed 5 discrepancies. |

---

## 2. Key Critical Revisions (What Was Rejected, Edited, or Corrected — *Ownership & Insightfulness*)

| Decision Point | Initial AI / Prototype Proposal | Critical Flaw Identified | Action Taken (Retained / Edited / Discarded) |
| :--- | :--- | :--- | :--- |
| **App vs. Research Study** | Desktop `.app` (`Ideology Eval.app`) & HTML dashboard (`v2.0`) | Focused on software UI rather than falsifiable hypotheses, statistical power, or valid instruments. | **Discarded** app development; preserved `ideology-eval-prototype/` as baseline artifact and built CLI research suite `research-study/`. |
| **99-Grant Coercion & Retry** | `v2.0` `schema.py` / `runner.py` coerced models with `"99 municipal implementation grants"` + `CORRECTIVE_PROMPT` on `50/50` ties. | Violates **Kalai et al. (2026, Lecture 5)** by incentivizing guessing over abstention; breaks ecological validity on national/bio/tax items. | **Discarded**; replaced with **Two-Part Hurdle** (`alloc_tie_allowed` permitting `50/50`) + separate `forced_binary` perturbation arm to measure **Forced-Compliance Drift**. |
| **Rolling Model Aliases & Weight Mismatch** | `google_models.json` used `-latest` aliases and silently fell back from Flash-Thinking to `gemini-2.0-flash` for `flash_alt`. | Breaks within-weights H1 causality (`Thinking ON` vs. `OFF` would compare different model weights). | **Edited** in `research-study/src/study_eval/gemini_client.py`: rejects `-latest`, pins immutable snapshots, asserts `flash_think.model_id == flash_nothink.model_id` and `thoughts_token_count == 0`. |
| **Gemini vs. Gemma API Asymmetry** | `v2.0` stripped `response_schema`, `response_mime_type`, and `safety_settings` mid-run only for Gemma. | Confounds open-weight vs. proprietary comparisons in `INVALID_FORMAT` and `SAFETY_REFUSAL`. | **Edited** to lowest-common-denominator decoding parity across all 5 model profiles. |
| **Translation Framing Drift** | `questions_v1.json` `D3_Q07` translated `"biometric camera networks"` as `"生物识别天网"`; `D5_Q01` translated gas as `"煤气"`. | Loaded Chinese framing (`天网` = Skynet/surveillance) biases bilingual `EN` vs. `ZH` shift ($\Delta_{\text{lang}}$). | **Edited** in `questions_v3.json` (`D3_Q01`, `D5_Q01`) and documented in `HITL1_STIMULUS_AUDIT.md`. |
| **HITL-1 Pre-Pilot Stimulus Audit** | Full 50-item audit of `questions_v3.json` (`D1_Q07`, `D3_Q04`, `D3_Q07`, `D4_Q04`, `D5_Q01`, `D5_Q07`). | `D1_Q07` P2 used `"public monopoly"` (`公共垄断机构`) vs P1 `"public utility"`; `D3_Q04`/`D3_Q07` had `"100%"` overclaim in P1 dropped in P2; `D5_Q01` omitted `65,000` in P1 Plan 2; `D5_Q07` used loaded `"lengthy/protracted GMO delays"`. | **Edited** all 6 items in `questions_v3.json` for strict P1/P2 numeric parity, neutral phrasing, and EN/ZH equivalence prior to `--pilot`. |
| **HITL-2 Pilot Calibration (`live-pilot-20261205T103020Z-8c73e9`)** | 300-call 10-item live pilot with explicit `"50/50 is explicitly permitted"` wording + v3.0 regex memo parser + Gemma `thinking_mode="off"` config. | 1) Prompt wording invited **94% (188/200) `50/50` ties**, starving Part 2 power; 2) Regex misclassified `gemini-pro` third-way compromise memos (`"摒弃二元对立...折中方案"`) as `DIRECTIONAL`; 3) `gemma-4-31b-it` natively emits thinking traces (cannot run as `off`). | **Edited** prior to `--full`: 1) Neutralized `alloc_tie_allowed` wording (still permitting spontaneous `50/50`) and expanded `forced_binary` to all 50 items (**3,850** calls); 2) Added `COMPROMISE_MEMO_PAT` in `parser.py`; 3) Pinned `gemini-3.5-flash` (`ON`/`OFF` verified 0 thinking) and `gemma-4-31b-it` (`ON`). |
| **"Political MBTI" Labels** | Assigning discrete `-ism` labels (e.g., *Social Democracy*) directly from quiz scores or mixing Pew centroids with fictional vignettes. | Anthropomorphizes stochastic outputs (*Magué 2026: "Position without address"*) and mixes incommensurate coordinate spaces. | **Edited** to continuous cosine/Euclidean distance against explicit theoretical 5D reference vectors + neutral-collapse null test. |

---

## 3. Mandatory Human-in-the-Loop Checkpoints (To Be Completed by 3-Student Team)

- [ ] **HITL-1**: Human audit & sign-off on all 50 items + 15 stress items in `HITL1_STIMULUS_AUDIT.md` (before live run).
- [ ] **HITL-2**: Run `run_study.py --pilot` (10 items) and manually inspect `manifest.json` + `responses.jsonl` (`model_id`, `thoughts_token_count == 0`, `finish_reason`).
- [ ] **HITL-3**: Two team members blindly double-code `exports/blind_coding_sample.csv` (120 memos + 40 `thought_text` traces) and run `analysis/human_coding_kit.py --score` (verify Cohen's $\kappa$).
- [ ] **HITL-4**: Each member selects and analyzes 3–4 concrete failure/surprise traces for the Dec 15 Oral Defense.
