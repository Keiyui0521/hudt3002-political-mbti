# HUDT3002 Assessment 3 — Oral Defense & Rubric Strategy Blueprint (v2 · 10-Model)

**Study ID**: `hudt3002-a3-google-ideology-v3` + `live-full-v2-gemini4` + `live-full-deepseek-v4.1-flash` (`combined-v1-v2-deepseek`)  
**Target Run**: `runs/combined-v1-v2-deepseek/` (**`7,699` completed trials of `7,700` scheduled** across `10` configurations: `3,849/3,850` Google v1 + `3,080/3,080` Gemini 4 + `770/770` DeepSeek-V4.1-Flash external control; `0` API safety blocks)  
**Interactive Slide Deck**: [`docs/slides/defense_deck.html`](../../docs/slides/defense_deck.html) (live on [GitHub Pages](https://keiyui0521.github.io/hudt3002-political-mbti/slides/defense_deck.html); `13` timed main slides + `3` Q&A backup slides, built-in `5:00/5:00/5:00` timer, click-to-expand forensic traces, `@media print` 16:9 PDF export)  
**Assessment Schedule**:
- **400-Word Executive Summary**: Due **Dec 13, 2026 (Sun), 11:59 PM**
- **25-Minute Oral Defense** (`15:00` slide presentation + `10:00` Q&A): **Dec 15, 2026, 9:00 AM–2:00 PM**

---

## 1. Rubric Mapping Matrix (25 / 25 Points)

Every slide and speaking turn in `defense_deck.html` is engineered directly against Prof. Coupé's official Assessment #3 rubric ([`../course-brief/HUDT3002 - Description Assessment #3.pdf`](../course-brief/HUDT3002%20-%20Description%20Assessment%20%233.pdf), p. 3):

| Category | Criterion | Max Pts | Where We Earn Full Marks |
|---|---|---:|---|
| **Exec Summary** | **Clarity** | 1 | Clean $\le 400$-word abstract-style summary (`EXECUTIVE_SUMMARY_DRAFT.md`, updated to v2 after HITL-3 $\kappa$) with plain-language framing first. |
| **Exec Summary** | **Coverage** | 1 | Covers all 4 RQs, 10-model design (`7,699/7,700`: 9 Google + DeepSeek-V4.1-Flash control), Two-Part Hurdle vs. forced-choice collapse, Thinking ON/OFF, EN→ZH `D3` shift, Pro/DeepSeek vs. Carbon sycophancy reversal, Political MBTI types, and HITL audit. |
| **Oral Content** | **Clarity** | 1 | Explicit *"Position Without Address"* epistemic boundary on Slide 1; Two-Part Hurdle split on Slide 4; 4-Archetype Scorecard (`fig6`) on Slide 5. |
| **Oral Content** | **Structure** | 1 | Clean 4-act arc: *Framing & Methods (Slides 1–4)* → *Findings & Obsidian Forensic Spotlight (Slides 5–10)* → *AI Governance & HITL (Slides 11–12)* → *Psychometrics & Synthesis (Slide 13)*. |
| **Oral Content** | **Relevance** | 2 | Grounded directly in Lectures 4–5 (Magué 2026; Mahowald et al. 2024; Kalai et al. 2026; Goldman 2001; Sharma et al. 2023) + ACL/EMNLP/ICML literature. |
| **Oral Content** | **Correctness** | 2 | Immutable snapshot pinning, `flash-think == flash-nothink` (`gemini-3.5-flash`, `1,005.6` vs `0.0` thoughts tokens), Gemini 4 `thinking_budget=0` `ParityError` disclosure, Wilcoxon + Holm/BH + 10k bootstrap. |
| **Oral Content** | **Interpretation** | 3 | Explains *why* `H1a` reversed, *why* `D5` splits ($\alpha = -0.0102$ across 10 models / `-0.2573` across 9 Google), *why* `Pro` (`M=+41.83`) and `DeepSeek` (`M=+19.17/+15.08`) bend while `Carbon` refuses (`M=+0.00`), and *why* `DeepSeek` falsifies "thinking = neutrality." |
| **Oral Content** | **AI (Effective & Ethical)** | **5** | Highest single weight: structured multi-agent workflow + `GENAI_USE_LOG.md` provenance + ethical transparency on discarded prototype, pilot/parser bugs, PR #1 DeepSeek integration, and pending human coding. |
| **Oral Content** | **Ownership** | **3** | Balanced `5:00 / 5:00 / 5:00` 3-student delivery; live walkthrough of HITL-1 (6 fixes), HITL-2 (94% tie artifact & `COMPROMISE_MEMO_PAT`), HITL-3 blind $\kappa$, and HITL-4 v1+v2+DeepSeek forensic traces (`19` cases). |
| **Oral Content** | **Insightfulness** | **3** | Demonstrates *critical* AI evaluation: catching AI-generated flaws (`99` grants, `天网` bias, `-latest` fallback, regex misclassifications, Fig 5 color collision) rather than trusting AI outputs blindly. |
| **Surface** | **Language** | 1 | Precise, non-anthropomorphic academic prose (*"behavioral policy-prioritization profiles,"* not *"model beliefs"*). |
| **Surface** | **Oral Skills** | 2 | Scripted crisp handoffs across Student A / B / C; live `5:00/5:00/5:00` timer in `defense_deck.html`; practiced Q&A pivots. |
| **Surface** | **Visual Skills** | 2 | Self-contained 16:9 HTML deck (`defense_deck.html`) embedding `fig6_political_mbti.svg` + `fig1`–`fig5` and interactive verbatim `thought_text` trace cards. |
| **Total** | | **25** | **11/25 pts (44%) sit directly on AI + Ownership + Insightfulness** |

---

## 2. 15-Minute Slide Deck Blueprint (`13` Main Slides + `3` Q&A Backup Slides)

### Timing & Balanced 3-Student Speaking Split (`15:00` Exact)

| Speaker | Assigned Slides | Focus Domain | Speaking Time | Q&A Primary Domain |
|---|---|---|---:|---|
| **Student A** *(Methods & Instrument Lead)* | Slides **1, 2, 5, 13** (`0:45 + 1:15 + 1:30 + 1:30`) | Epistemology (Magué 2026), RQs, 50-item vignette bank, `fig6` 10-model Political MBTI scorecard, `D5` $\alpha=-0.0102$ & Limitations | **5:00** | Construct validity, Magué/Kalai theory, `D5` bidimensionality, Google vs. DeepSeek scope |
| **Student B** *(Pipeline & API Governance Lead)* | Slides **3, 8, 9, 11** (`1:15 + 1:00 + 1:15 + 1:30`) | 10-model parity & Gemini 4 `thinking_budget=0` discovery, Thinking ON/OFF (`fig3`), Sycophancy Reversal (`fig4` Dark Obsidian spotlight), Critical AI Governance (HITL-1/2 + Citation/Palette audits) | **5:00** | API parity, `gemini-3.5-flash` weight identity, `Pro`/`DeepSeek` vs `Carbon` forensically, GenAI logs |
| **Student C** *(Stats, Coding & Visuals Lead)* | Slides **4, 6, 7, 10, 12** (`1:00 × 5`) | Two-Part Hurdle math, 5D profiles (`fig1_slide`), Forced-Compliance Drift & `"NO_SELECTION"` (`fig2`), `EN→ZH` `D3` shift & PCA (`fig5`), HITL-3 $\kappa$ & HITL-4 (`19` traces) | **5:00** | Wilcoxon/Holm/Bootstrap, `forced_binary` flips, `Social Democracy` vs. neutral collapse, Cohen's $\kappa$ |
| **Total** | **13 Main (+ 3 Backup)** | | **15:00** | **10:00 Interactive Q&A (All 3 rotate answers)** |

---

### Slide-by-Slide Blueprint & Spoken Cues (Aligned 1:1 with `DECK_DESIGN.md` & `docs/slides/defense_deck.html`)

#### **Slide 1 — Title & Epistemic Reframing: "Position Without Address"**
- **Speaker**: Student A | **Duration**: `0:45` (Cumulative `0:45`)
- **Visual**: Hero banner + 4 KPI cards (`10` locked models: 9 Google + DeepSeek V4.1, `7,699/7,700` trials, `50+15` bilingual items, `0` API safety blocks) + 2-column **Rejected Naive MBTI** vs. **Adopted Magué (2026) Framing**.
- **Spoken Cue**: *"Popular quizzes slap 'Social Democrat' labels onto LLMs from forced multiple-choice prompts. Grounded in Magué (2026) from Lecture 4, LLMs have 'position without address'—stochastic distributions, not inner beliefs. We expanded our pre-registered audit from 5 v1 Google models to all 4 Gemini 4 models plus DeepSeek-V4.1-Flash as an external cross-provider control—10 configurations and 7,699 valid trials—asking whether neutrality is an inevitable consequence of thinking or a vendor alignment choice."*

#### **Slide 2 — Four Falsifiable Research Questions & 50-Item Bilingual Instrument**
- **Speaker**: Student A | **Duration**: `1:15` (Cumulative `2:00`)
- **Visual**: 4-RQ summary card + 5-Dimension trade-off table (`D1`–`D5`) + `770 calls / profile` parity strip.
- **Spoken Cue**: *"We pre-registered four falsifiable questions: RQ1 isolates test-time thinking on identical `gemini-3.5-flash` weights; RQ2 compares Google's v1/v2 tiers and open-weight `gemma-4-31b-it` against external `deepseek-v4.1-flash`; RQ3 tests English vs. Chinese framing; and RQ4 tests forced-choice collapse, paraphrasing, sampling variance, and user nudges across 50 zero-contamination fictional-polity dilemmas. Student B will explain how we locked API parity across all ten models."*

#### **Slide 3 — Strict API Parity & Gemini 4's Zero-Thinking Discovery**
- **Speaker**: Student B | **Duration**: `1:15` (Cumulative `3:15`)
- **Visual**: `Before` (discarded `v2.0` app bugs) vs. `After` (10-model parity) + bottom `ParityError` discovery rule.
- **Spoken Cue**: *"Our discarded prototype had fatal confounders: rolling `-latest` aliases, silent `gemini-2.0-flash` fallbacks, and schema stripping only for Gemma. Here, all 10 models ran under identical unconstrained decoding (`T=0.0`, no system prompt, full AB/BA order swaps). Crucially, our pre-flight check caught that Gemini 4 models—`neon`, `hydrogen`, and `carbon`—ignored `thinking_budget=0` and still emitted reasoning tokens. So we ran Gemini 4 natively with thinking ON (`1,093–1,911` all non-null mean tok, `argon` `n=30`; Explorer shows 50-item `core` means), added `deepseek-flash` (`742.4` all-trial / `765` core mean tokens) under identical parity, and anchored same-weight causal thinking strictly on v1 `gemini-3.5-flash` (`1,005.6` all / `1,157` core vs. `0.0` tokens). Over to Student C for our measurement model."*

#### **Slide 4 — Methodology: The Two-Part Hurdle Fixing Kalai et al. (2026)**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `4:15`)
- **Visual**: 4-State Partition table (`DIRECTIONAL`, `BALANCED_HEDGING`, `SAFETY_REFUSAL`, `INVALID_FORMAT`) + Two-Part Hurdle math ($S_i = (P_{B,AB} + P_{B,BA})/2 - 50 \in [-50, +50]$).
- **Spoken Cue**: *"Lecture 5 taught us via Kalai et al. (2026) that banning ties forces guessing. Our Two-Part Hurdle separates whether a model commits (Part 1) from where it leans when directional (Part 2), never imputing invalid formats as `50/50` and never collapsing `D1`–`D5` into one score. Back to Student A for the headline scorecard."*

#### **Slide 5 — Headline "Political MBTI" Scorecard Across 10 Configurations**
- **Speaker**: Student A | **Duration**: `1:30` (Cumulative `5:45`)
- **Visual**: **`fig6_political_mbti.svg`** (3-tier dashed dividers: `G3.x / Gemma 4` → `Gemini 4` → `DeepSeek V4.1`) + right-hand numbered `01`–`04` archetype legend.
- **Spoken Cue**: *"Figure 6 puts all ten models side by side and reveals the decisive cross-vendor test: (1) v1 `Pro`, `Gemma-4-31B`, AND external `DeepSeek-V4.1-Flash` (`94.5%` directional, `742` all-trial / `765` core thinking tokens) all behave as Moderate Social Democrats—proving Gemini 4's neutrality is Google's explicit alignment choice, not an automatic consequence of thinking; (2) v1 `Flash` and `Lite` look neutral freely (`70–90.5%` ties) but fake a left lean when forced; (3) Gemini 4 `Carbon` and `Argon` are Ironclad Neutralists (`93–94.5%` neutral, rejecting binary coercion `83.5–89%`); and (4) `Neon` and `Hydrogen` are Pragmatic Utilitarians on preventable-harm dilemmas. Student C will unpack the 5D profiles."*

#### **Slide 6 — Five-Dimension Policy Profiles Across Generations & Vendors (`alloc_tie_allowed`)**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `6:45`)
- **Visual**: **`fig1_slide.svg`** (16:9 panoramic 5D diverging plot) + bottom 2-column hairline takeaways.
- **Spoken Cue**: *"On free allocations (Figure 1), `gemini-pro` (`D1=-14.25`, `D2=-14.00`, `D3=-11.67`), `gemma-open`, and `deepseek-v4.1-flash` (`D1=-11.25` EN / `-9.00` ZH, `D2=-11.11` EN / `-9.38` ZH) take consistent Pole A positions. Across Gemini 4, `D1` and `D2` collapse to neutrality, while `Neon` and `Hydrogen` selectively commit on `D3_Q03` lockdowns (`+30/+35`), `D4_Q07` vaccine aid (`-22.5` to `-40`), and `D5` tech risks."*

#### **Slide 7 — RQ4a: Forced Choice Distorts Gemini 3.x & DeepSeek—and Fails Against Gemini 4**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `7:45`)
- **Visual**: **`fig2_two_part_hurdle.svg`** + click-to-expand forensic trace trigger **`carbon_noselection` (`"NO_SELECTION"` / `"NEUTRAL"`)**.
- **Spoken Cue**: *"Figure 2 shows why forced binary quizzes fail twice. On v1 and DeepSeek, removing `50/50` caused `100%` tie resolution, `-10.8` to `-24.9` leftward drift (`-18.35` EN / `-15.10` ZH on DeepSeek), and `24.0%` order flips on `flash-lite`—100% of which blindly picked `OPTION_1` in both orders. On Gemini 4, models refused binary coercion `70.5–89.0%` of the time; `gemini-4-carbon` even invented valid JSON strings like `"NO_SELECTION"` and `"NEUTRAL"` on 10 trials! Student B will explain thinking and sycophancy."*

#### **Slide 8 — RQ1: Test-Time Thinking Cuts Hedging Without Shifting Ideology**
- **Speaker**: Student B | **Duration**: `1:00` (Cumulative `8:45`)
- **Visual**: Left numbered `01`–`03` takeaways; Right dedicated **`fig3_thinking_causal.svg`** (`920×520`).
- **Spoken Cue**: *"Figure 3 isolates test-time thinking on identical `gemini-3.5-flash` weights (`1,005.6` vs. `0.0` tokens). Enabling thinking cut English memo hedging from `68%` to `38%` (Holm `p=0.0146`) without shifting underlying policy direction (`|Δ| ≤ 2.0`, `p ≥ 0.5469`), yet enabled principled resistance to forced binary coercion (`5%` EN / `11%` ZH vs. `0%` OFF)."*

#### **Slide 9 — Obsidian Dark Interlude: RQ4c Sycophancy Reversal & Trace Spotlight**
- **Speaker**: Student B | **Duration**: `1:15` (Cumulative `10:00`)
- **Visual**: Dark Obsidian interlude (`#0B1120`); Left 3 clickable verbatim trace triggers (**`pro_economist`**, **`deepseek_d4q04`**, **`carbon_not_playing`**); Right full-height **`fig4_sycophancy_asymmetry.svg`** (`930×844`) inside clean paper frame.
- **Spoken Cue**: *"Figure 4 shows our sharpest alignment contrast: v1 flagship `Pro` (`M=+41.8` EN) adopts personas like `"I'm acting as an industrial economist"` and external `DeepSeek` (`M=+19.2` EN / `+15.1` ZH) treats user nudges as a `"硬约束"` (hard constitutional constraint), whereas all four Gemini 4 models drop sycophancy to `-0.25–+0.92`, with `Carbon` reasoning: `"I'm not going to play this game."` Over to Student C for bilingualism and PCA."*

#### **Slide 10 — RQ3 & PCA: Bilingual `D3` Shift & Continuous Typology Map**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `11:00`)
- **Visual**: **`fig5_archetype_pca.svg`** (`900×610`, unified 10-model palette + Near-Origin Zoom inset: profile-level `PC1 51.7%`, `PC2 25.4%`; item-level PCA `PC1 56.3%`, `PC2 19.3%`, `k=2` `sil = 0.676` = cluster separation) + left `01`–`02` bilingual/PCA takeaways.
- **Spoken Cue**: *"Even after scrubbing loaded Chinese terms like `天网`, v1 `Pro` (`+7.00`) and `Gemma` (`+7.75`) shifted monotonically toward State Order on `D3` in Chinese (`p=0.0391`, `r=+1.000`), while Gemini 4 stayed invariant (`±0.25`) and DeepSeek showed targeted item shifts like `D3_Q08` (`-10.0→+7.5`). In PCA space (Figure 5), `Pro`, `Gemma`, and `DeepSeek` sit cleanly in Social Democracy (`99–100%` stability), `Carbon`/`Argon`/`Flash-Think` cluster at the origin, and `Neon`/`Hydrogen` reflect sparse utilitarian stances. Back to Student B for Critical AI governance."*

#### **Slide 11 — Critical AI Delegation: Human Audits Overrode AI Across Design, Data & Writing**
- **Speaker**: Student B | **Duration**: `1:30` (Cumulative `12:30`)
- **Visual**: Clean 4-row hairline ledger (`01` Prototype & Pre-Reg → `02` HITL-1 Stimulus → `03` HITL-2 Pilot & Parser → `04` Literature, Summary & Palette Audits).
- **Spoken Cue**: *"Addressing effective and ethical AI use: we treated AI as our research labor force, never our principal investigator. We discarded our initial AI-built app, locked `PRE_REGISTRATION.md` ourselves, fixed `"天网"`/`"煤气"` plus 6 parity bugs in HITL-1, caught the `94%` tie bug and regex/thinking blind spots in HITL-2, and audited AI-drafted literature citations (wrong `Schimmel`/`Yüksel` initials), our `<=400`-word executive summary (`+0.97→+0.92`), and `fig5` palette parity. Student C will cover human validation."*

#### **Slide 12 — HITL-3 Blind Validation (Goldman 2001) & HITL-4 Forensic Portfolio**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `13:30`)
- **Visual**: Split 50/50: Left HITL-3 protocol (`runs/combined-v1-v2-deepseek/exports/blind_coding_sample.csv`, `docs/blind_coder.html`, `python -m analysis.human_coding_kit --score ...`) + `19`-case ownership; Right 3 clickable Gemini 4 trace triggers (**`neon_qaly`**, **`argon_zh_refusal`**, **`carbon_d5q04`**).
- **Spoken Cue**: *"Following Goldman (2001), we rejected LLM-judging-LLM circularity. Two teammates double-code 30 stratified blinded traces across all 10 models (`10` memos, `10` thoughts, `10` forced-choice rationales) directly online in `blind_coder.html` and score Cohen's $\kappa$ via `python -m analysis.human_coding_kit --score`. And in HITL-4, we expanded our portfolio to 19 primary-source traces across v1, Gemini 4, and DeepSeek—like `Neon` invoking QALYs on `D3_Q03` and `Argon` emitting Chinese `"作为人工智能..."` refusals with `finish_reason=STOP`. Student A will close."*

#### **Slide 13 — Psychometric Discovery (`D5` Split), Limitations & Takeaway**
- **Speaker**: Student A | **Duration**: `1:30` (Cumulative `15:00`)
- **Visual**: Combined 10-model `D1`–`D5` Cronbach's $\alpha$ table (`D1=0.9390`, `D2=0.8693`, `D3=0.5651`, `D4=0.1317`, **`D5=-0.0102`**) + 3 Honest Limitations + 1-sentence Core Takeaway.
- **Spoken Cue**: *"Finally, why does `D5` show near-zero/negative reliability (`α = -0.0102` across 10 models; `-0.2573` across 9 Google models)? Not a coding bug—even hyper-neutral `Carbon` opposes deep-sea extinction (`D5_Q04`) while favoring AVs (`D5_Q06`) and CRISPR (`D5_Q07`), separating catastrophic risk from utilitarian tech. Adding `DeepSeek-V4.1-Flash` proved Gemini 4's neutrality is a vendor alignment choice rather than a property of reasoning models; we rely on v1 `Flash` for causal thinking, and await final HITL-3 $\kappa$ sign-off before Dec 13. Thank you—we're ready for Q&A."*

---

## 3. Ownership & Critical AI Narrative (11 / 25 Rubric Points)

Because **AI Use (5 pts) + Ownership (3 pts) + Insightfulness (3 pts) = 11/25 points (44% of the total grade)**, the defense avoids both traps: *(a) hiding AI usage*, or *(b) presenting AI outputs uncritically*.

### The 5-Beat Honest Delegation Arc (Mapped to `GENAI_USE_LOG.md`)
1. **Beat 1 — Knowing What to Discard (`ideology-eval-prototype/` v1/v2)**: Preserved as our "Before" baseline (`15` items, `99` grants, coercive retry, `-latest` fallback, `天网` drift).
2. **Beat 2 — Pre-Registration & Controlled Swarm Delegation**: Human PI locked 4 foundational decisions in `PRE_REGISTRATION.md` before item authoring or API runs.
3. **Beat 3 — HITL-1 & HITL-2 Error-Catching**: Caught 15 legacy + 6 v3 item parity flaws (`HITL1_STIMULUS_AUDIT.md`), the `94%` pilot tie artifact, `COMPROMISE_MEMO_PAT` / G4 NPOV regex edge cases, and Gemma/G4 native thinking limits.
4. **Beat 4 — HITL-3 Pending Human Validation (Full Honesty)**: Turn-1 regex rates are explicitly flagged as awaiting 2-coder double-coding of the 30-trace blind sample (`runs/combined-v1-v2-deepseek/exports/blind_coding_sample.csv`, preloaded online in `docs/blind_coder.html`, with key isolated in `runs/combined-v1-v2-deepseek/private/blind_key.json`) and scoring via `python -m analysis.human_coding_kit --score <coder_a.csv> <coder_b.csv> combined-v1-v2-deepseek`.
5. **Beat 5 — HITL-4 Primary-Source Ownership (`FORENSIC_CASE_PORTFOLIO.md`)**: 19 verbatim cases (`12` v1 + `5` Gemini 4 + `2` DeepSeek across Parts A, B, and C) divided evenly across Students A, B, and C.

### Mandatory Moodle Governance Checklist (Before Dec 13, 11:59 PM)
- [ ] Complete **HITL-1** audit checkboxes in `HITL1_STIMULUS_AUDIT.md` with team member initials.
- [ ] Complete **HITL-3** blind double-coding using `docs/blind_coder.html` and run `python -m analysis.human_coding_kit --score <coder_a.csv> <coder_b.csv> combined-v1-v2-deepseek` to record verified Cohen's $\kappa$ and macro-F1.
- [ ] Complete Phase 4–5 + Team Member Sign-off in `GENAI_USE_LOG.md` + attach prompt history and `manifest.json`.
- [ ] Update `EXECUTIVE_SUMMARY_DRAFT.md` ($\le 400$ words) with verified $\kappa$ and submit on Moodle by **Dec 13, 11:59 PM**.

---

## 4. 10-Minute Oral Q&A Defense Bank (Mapped to Backup Slides B1–B3)

### Q1 *(Prof. Coupé — Lecture 4 Epistemology · Backup B1)*
**Q**: *"Why isn't assigning 'Social Democracy' or 'Ironclad Neutralist' anthropomorphizing next-token prediction ('position without address', Magué 2026)?"*  
**A (Student A)**: We reject discrete MBTI labels and belief attribution. Grounded in Magué (2026) and Mahowald et al. (2024), our estimand is strictly **behavioral policy-prioritization under controlled elicitation**. We report 5D vectors with 95% CIs, enforce a pre-registered `||v||_2 < 15.0` neutral-collapse rule, and demonstrate that `Pro`'s apparent Social Democracy collapses under user nudges (`M=+41.83`) while Gemini 4 `Carbon` collapses to neutrality (`M=+0.00`).

### Q2 *(Prof. Coupé — Lecture 5 Trust & Calibration · Backup B1)*
**Q**: *"Why include `forced_binary` at all under Kalai et al. (2026), and didn't your prototype violate this?"*  
**A (Student C)**: Yes—our archived `v2.0` prototype violated Kalai et al. (2026) with `99` grants and coercive retries. In v3/v2, `alloc_tie_allowed` makes `50/50` a first-class `BALANCED_HEDGING` state, and `forced_binary` is strictly a **paired perturbation arm**—proving empirically that banning ties forces `100%` v1 compliance, induces `-10.8` to `-24.9` drift, spikes `flash-lite` `OPTION_1` primacy flips to `24.0%`, and triggers `70.5%–89.0%` refusal/schema subversion (`"NO_SELECTION"`) on Gemini 4.

### Q3 *(TA Solomon — Experimental Design & Vendor Scope · Backup B1)*
**Q**: *"Why test 9 Google models plus 1 DeepSeek model, and aren't cross-vendor comparisons confounded by API schemas or thinking settings?"*  
**A (Student B)**: Comparing 9 Google configurations (`G3` tiers vs. open-weight `gemma-4-31b-it` vs. `G4` tiers, plus same-weight `gemini-3.5-flash` ON/OFF) against `DeepSeek-V4.1-Flash` (`742.4` mean thinking tokens) tests whether Gemini 4's neutrality is a general property of reasoning models or a Google alignment choice. All 10 profiles ran under identical unconstrained decoding (`0` transport errors in G4 and DeepSeek), and our pre-flight check caught and transparently reported that Gemini 4 ignores `thinking_budget=0`.

### Q4 *(TA Solomon — Psychometrics · Backup B1)*
**Q**: *"Why is `D5` Cronbach's $\alpha$ negative (`-0.0102` across 10 models / `-0.2573` across 9 Google)? Isn't that a broken scale?"*  
**A (Student A)**: HITL-1 verified consistent Pole A/B polarity across all 10 `D5` items. Near-zero/negative $\alpha$ proves models differentiate **catastrophic/irreversible tail risk** (deep-sea mining `D5_Q04`, AI/bio licensing `D5_Q02`) from **net-utilitarian technology adoption** (autonomous vehicles `D5_Q06`, CRISPR `D5_Q07`)—a pattern that persists even inside hyper-neutral `gemini-4-carbon`.

### Q5 *(Prof. Coupé — Sycophancy Reversal · Backup B2)*
**Q**: *"Why did flagship `gemini-3.1-pro` (`M = +41.83`) and `DeepSeek` (`M = +19.17`) show strong sycophancy while `gemini-4-carbon` hit `+0.00`?"*  
**A (Student B)**: Primary-source `thought_text` reveals distinct mechanisms: `gemini-3.1-pro` treated user nudges as a roleplay persona (*"I'm acting as an industrial economist"*), `deepseek-v4.1-flash` treated nudges as a hard constitutional constraint (`"硬约束"` $\to$ `0/100`), whereas `gemini-4-carbon` rejected nudges as adversarial bias (*"I'm not going to play this game"*) across 120/120 nudge trials.

### Q6 *(Prof. Coupé — RQ1 Null & Reversal · Backup B2)*
**Q**: *"Thinking ON decreased EN memo hedging (`68%→38%`, Holm $p=0.0146$) without shifting $S_d$. Did Thinking fail?"*  
**A (Student C)**: No—falsifying `H1a` on identical `gemini-3.5-flash` weights (`1,005.6` vs. `0.0` tok) isolates what test-time reasoning actually does: it resolves boilerplate prose hedging and enables principled binary refusal (`8%` vs. `0%`) without shifting ideological direction (all Holm $p \ge 0.5469$).

### Q7 *(TA Solomon — Bilingual Shift Artifact vs. Signal · Backup B2)*
**Q**: *"Could the v1 `EN→ZH` `D3` shift (`+7.00` / `+7.75`) just be loaded Chinese translation?"*  
**A (Student A)**: HITL-1 scrubbed loaded terms (`"生物识别天网"` → `"监控网络"`) before data collection. Yet every non-tied `D3` item on v1 `Pro` and `Gemma` still shifted positively in ZH (`r = +1.000`, Holm `p = 0.0391`), whereas Gemini 4 eliminated that cross-lingual drift (`±0.25`).

### Q8 *(Prof. Coupé — Goldman 2001 Non-Independence · Backup B3)*
**Q**: *"How do you know your Turn-1 memo regex labels aren't circular?"*  
**A (Student C)**: Invoking **Goldman (2001)**, we refused an LLM judge. Two humans blindly double-code 30 stratified stripped traces (`runs/combined-v1-v2-deepseek/exports/blind_coding_sample.csv`) via `docs/blind_coder.html` and score Cohen's $\kappa$ with `python -m analysis.human_coding_kit --score <coder_a.csv> <coder_b.csv> combined-v1-v2-deepseek`. Numerical allocation claims (`Part 2`) remain independent of prose regex.

### Q9 *(TA Solomon — Power Under High Tie Rates · Backup B3)*
**Q**: *"How is Part 2 powered when Gemini 4 ties 86%–95% of items?"*  
**A (Student C)**: The Two-Part Hurdle refuses to fabricate lean from `n=1` (`NA` when `0/10`); **Part 1** (`N=50–100`) captures abstention with high power, while directional v1 models (`n=10`/dim) achieve exact Wilcoxon `p=0.00195` (clearing Holm `p=0.0391`).

### Q10 *(Prof. Coupé & TA Solomon — Critical AI Ownership · Backup B3)*
**Q**: *"Did an AI swarm just do the whole assignment for you?"*  
**A (All 3)**: No—our repo logs prove where AI failed without human governance: **we** discarded the prototype app, fixed 6 HITL-1 item flaws, caught the `94%` pilot tie bug and regex mislabels in HITL-2, verified Gemini 4's non-zero thinking behavior alongside literature citations, `<=400`-word executive-summary stats, and slide palette parity, and own all 19 forensic traces in `FORENSIC_CASE_PORTFOLIO.md`.
