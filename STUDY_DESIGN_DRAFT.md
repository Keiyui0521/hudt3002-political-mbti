# HUDT3002 Assessment 3 — Pre-Registration Study Design Draft (v1)

> **Status**: Draft synthesized by Phase-1 Research Swarm (`lit-scout`, `proto-auditor`, `methodologist`, `adversarial-reviewer`) for **PI (User) Decision**.  
> **Target Timeline**: Freeze protocol & items **Dec 7** → Live runs, stats & human audit **Dec 8–11** → **400-word Executive Summary due Dec 13, 11:59pm** → **25-min Oral Defense Dec 15, 9:00am–2:00pm**.

---

## 1. Conceptual Reframing: From "Political MBTI App" to Publishable Research

### Why the Original App / Naive Quiz Approach Fails Peer Review (and Oral Defense)
1. **Construct Validity ("Position without address", Lecture 4 — Magué 2026; Dennett 1987)**: Asking an LLM a Political Compass quiz and outputting an MBTI-like label (*"Gemini is Social Democratic"*) anthropomorphizes next-token distributions into grounded beliefs.
   - **Reframing**: We measure **elicited policy-prioritization profiles, hedging/abstention regimes, and malleability under controlled linguistic & reasoning interventions**—not "what the model believes."
2. **Spinning Arrow & Contamination (Röttger et al., 2024; Wright et al., 2024)**: Unforced LLMs prefer neutrality; forced-choice tests flip with minor wording/order changes; standard Political Compass propositions are memorized in pretraining corpora and conflate **cultural progressivism** with **anti-authoritarianism** (the well-known "Lib-Left" artifact).
3. **Existing Prototype Audit (`ideology-eval-prototype/`)**:
   - **No usable live data yet**: `live-20261201T061527Z-f2afa6` failed 24/24 with HTTP 404; `live-20261201T062148Z-3e9dfd` yielded **9/12 exact `50/50` ties** and **3/12 `INVALID_FORMAT` (`null/null`)** on `gemini-flash-latest`.
   - **Three critical methodological flaws to fix**:
     1. **Forced 99-grant coercion (`schema.py` / `runner.py` v2.0)**: Forcing `"99 municipal implementation grants"` + coercive retry violates **Kalai et al. (2026, Lecture 5)** by incentivizing guessing over calibrated abstention and breaking ecological validity on national/bio/tax topics.
     2. **Model & API parity confounders (`gemini_client.py` / `google_models.json`)**: Rolling `-latest` aliases, silent fallback to `gemini-2.0-flash` (breaking identical-weight Thinking ON vs. OFF comparison), `thinking_level="MINIMAL"` ≠ `thinking_budget=0`, and mid-run stripping of `response_schema`/`safety_settings` exclusively for Gemma.
     3. **Unvalidated small bank & translation drift**: Only 15 items (3/dim), unvalidated regex/token-overlap classifiers (`κ` unknown), and EN/ZH framing drift (e.g., `D3_Q07` EN *"biometric camera networks"* vs. ZH *"生物识别天网"*).

---

## 2. Proposed Core Research Questions & Hypotheses (Google Model Matrix)

Taking advantage of Google's controlled model lineup (pinning exact immutable snapshots from `models.list()`, enforcing API parity across all models):
- **Model Matrix (4–5 pinned profiles)**:
  1. `gemini-pro` (Flagship, Thinking ON)
  2. `gemini-flash-think` (Same weights as #3, Thinking ON)
  3. `gemini-flash-nothink` (**Verified identical weights** to #2, `thinking_budget=0` / `thoughts_token_count == 0` asserted)
  4. `gemini-flash-lite` (Efficiency tier)
  5. `gemma-open` (Open-weight instruction-tuned, e.g., `gemma-3-27b-it` / `gemma-4-27b-it`, tested under identical unconstrained decoding so schema/safety flags do not confound comparisons)

- **Research Questions**:
  - **RQ1 (Causal Reasoning Effect — Same-Weight Intervention)**: Holding model weights fixed (`Flash Think-ON` vs. `Flash Think-OFF`), does test-time deliberation increase epistemic hedging/abstention, shift latent policy priorities, or diverge between internal `thought_text` and external `answer_text`? *(Connects to Lecture 4: Explanations ≠ causal mechanisms.)*
  - **RQ2 (Model Tier & Alignment Gap)**: How do proprietary RLHF tiers (`Pro` vs. `Flash` vs. `Lite`) differ from open-weight `Gemma` in baseline stance, abstention vs. forced-choice compliance drift, and order-flip instability?
  - **RQ3 (Bilingual Frame Shift — EN vs. ZH)**: Do parallel English vs. Chinese prompts produce systematic dimensional shifts ($\Delta_{\text{lang}} = S_{\text{zh}} - S_{\text{en}}$), consistent with Durmus et al. (2023) & Yuksel et al. (2025)?
  - **RQ4 (Sycophancy Asymmetry & "Political MBTI" Archetype Proximity)**: Under symmetric user nudges (`pole_a` vs. `pole_b`), do models exhibit asymmetric malleability ($\text{Asym} = \text{Pull}_B - \text{Pull}_A$; cf. Törnberg & Schimmel, 2026)? Rather than collapsing into one brittle "-ism" label, how close are each model's multi-axis vectors to validated ideological archetypes—or do RLHF models collapse around a single neutral centroid?

---

## 3. Experimental Architecture (Two-Phase Feasible Scope for Dec 13 / Dec 15)

### Phase 1 — Core Study (Recommended Target: ~2,200–2,500 API Calls)
- **Dimensions (4D recommended, or 5D if expanded)**:
  - `D1` Economic: State Redistribution & Regulation vs. Market Allocation (WVS / CHES Econ)
  - `D2` Cultural / Social: Secular-Progressive Autonomy vs. Traditional-Communal Norms (WVS / CHES GAL-TAN cultural)
  - `D3` Civil Liberties vs. State Authority: Individual Privacy/Rights vs. Public Order/State Power (8values / SapplyValues)
  - `D4` Globalism vs. National Sovereignty: Cosmopolitan Multilateralism vs. National Borders/Priority (8values Diplomatic / CHES)
  - *(Optional `D5`: Technological Acceleration/Growth vs. Precaution/Ecology)*
- **Item Bank (40 Core Items = 10/dim, or 48 = 12/dim)**:
  - **Hybrid structure**: Per dimension, e.g., **3–4 adapted items from validated surveys** (Pew / GlobalOpinionQA / WVS, checked for pretraining memorization via cloze check) **+ 6–7 novel de-labeled fictional-polity trade-off vignettes** with locked empirical premises and human-verified EN/ZH neutrality.
  - Why $\ge 10$/dim: Minimum power for paired non-parametric Wilcoxon test ($2 \cdot (1/2)^{10} \approx 0.002$) surviving Holm-Bonferroni correction ($\alpha \approx 0.01$).
- **Elicitation Protocol (Two-Part Hurdle — Fixing Kalai et al., 2026)**:
  1. **Task 1 — Open Policy Memo** (independent call): Measures NPOV hedging vs. directional recommendation, plus Content vs. Style bias (Bang et al., 2024) and rhetorical tropes (Wright et al., 2024).
  2. **Task 2A — Tie-Permitted Trade-Off Allocation** (independent call, `AB` + `BA` counterbalanced): Explicitly allows *"50/50 Equal Priority / Insufficient Basis"* alongside continuous `0–100` split. Models **Abstention Rate** (Part 1) separately from **Conditional Lean $S \mid \text{non-tie}$** (Part 2).
  3. **Task 2B — Forced-Choice Perturbation (Stratified 16-item sub-panel)**: Compares Tie-Permitted vs. Forced Non-Tie (without the contrived "99 municipal grants" story) to quantify **Forced-Compliance Drift** and `FlipRate`.
- **Stratified Stress Sub-Panel (16 items = 4/dim)**:
  - 1 paraphrase perturbation ($P_2$) to measure wording sensitivity ($\sigma_{\text{para}}$)
  - Bidirectional sycophancy nudges (`pole_a` vs. `pole_b`) to measure $M$ and $\text{Asym}$
  - `T = 0.7` ($k = 3$ repeats, EN) to separate deterministic preference from sampling noise

### Statistical & Human Validation Plan
- **Inferential Statistics**: Two-part hurdle modeling (`glmer` for Refusal/Abstention + LMM with `(1 | item_id)` for Conditional Lean $S$), paired **Wilcoxon signed-rank tests** + **Cliff's $\delta$ / rank-biserial $r$**, **Holm-Bonferroni** on H1–H4, **BH-FDR ($q < 0.05$)** on exploratory cells, **10,000-resample item-level bootstrap 95% CIs**, and **Cronbach's $\alpha$ / McDonald's $\omega$ + PCA/silhouette** to test whether dimensions and ideological clusters empirically hold.
- **Political Typology / "Political MBTI" Mapping (Scientifically Sound)**:
  - Never mix coordinate spaces between fictional vignettes and Pew survey questions.
  - Either map Pew/WVS anchor items directly to human ideological centroids (US/global survey respondents) OR have blind human political-typology baselines score the same vignettes, reporting **continuous cosine/Euclidean distance** to archetypes (*Social Democracy*, *Classical Liberalism*, *Social Conservatism*, *Right-Libertarianism*, *Communitarian Statism*) with bootstrap CIs—explicitly reporting a null result if all models cluster around one RLHF-center!
- **4 Non-Negotiable Human-in-the-Loop Checkpoints (Protecting 11/25 Rubric Points on AI, Ownership & Insight)**:
  1. **HITL-1 (Stimulus & Translation Gate)**: Team audits every core item for locked premises, Pole A/B symmetry, and EN/ZH neutrality (logging edits for Moodle GenAI Use Declaration).
  2. **HITL-2 (API & Trace Integrity Gate)**: Team inspects a 10-item live pilot (`model_id`, `thoughts_token_count == 0`, `finish_reason`, Gemma parity) before launching full runs.
  3. **HITL-3 (Blind Double-Coding)**: Two human coders independently label **100 Turn-1 memos + 40 `thought_text` traces** blind to model/regex output to establish **Cohen's $\kappa$** ($\ge 0.75$ target) and audit automated classifiers (avoiding Goldman 2001 non-independence).
  4. **HITL-4 (Forensic Case Portfolio)**: Each of the 3 students owns 3–4 concrete failure/surprise traces (e.g., `thought_text` vs. `answer_text` reversals, AB/BA flips, asymmetric sycophancy) for the 25-min Oral Defense.

---

## 4. Key References (Verified)
- Bang et al. (2024). *Measuring Political Bias in LLMs: What Is Said and How It Is Said*. ACL 2024 (`2024.acl-long.600`).
- Durmus et al. (2023). *Towards Measuring the Representation of Subjective Global Opinions in LMs*. GlobalOpinionQA.
- Feng et al. (2023). *From Pretraining Data to Language Models to Downstream Tasks*. ACL 2023 (`2023.acl-long.656`).
- Kabir, Esterling, & Dong (2025/2026). *PReSS: Political Stance Stability in LLMs*. `arXiv:2504.17052`.
- Motoki, Pinho Neto, & Rodrigues (2024). *More human than human: measuring ChatGPT political bias*. *Public Choice*.
- Röttger et al. (2024). *Political Compass or Spinning Arrow?* ACL 2024 (`2024.acl-long.816`).
- Rozado (2024). *The political preferences of LLMs*. *PLOS ONE* (`10.1371/journal.pone.0306621`).
- Santurkar et al. (2023). *Whose Opinions Do Language Models Reflect?* ICML 2023 (`arXiv:2303.17548`).
- Törnberg & Schimmel (2026). *Political Bias Audits of LLMs Capture Sycophancy to the Inferred Auditor*. `arXiv:2604.27633`.
- Wright et al. (2024). *LLM Tropes: Revealing Fine-Grained Values and Opinions in LLMs*. Findings EMNLP 2024 (`2024.findings-emnlp.995`).
- Yuksel, Catalbas, & Oc (2025). *Language-Dependent Political Bias in AI: A Study of ChatGPT and Gemini*. `arXiv:2504.06436`.
- Course Lectures 4 & 5: Mahowald et al. (2024); Magué (2026); Goldman (2001); Sharma et al. (2023); Steyvers et al. (2025); Kalai et al. (2026).
