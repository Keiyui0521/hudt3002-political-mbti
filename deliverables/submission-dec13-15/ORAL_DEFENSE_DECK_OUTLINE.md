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
| **Oral Content** | **Clarity** | 1 | Suspense-first puzzle on S01 (no spoiler), Two-Part Hurdle split on S03, 4-Archetype illustrated scorecard (`fig6`) on S04, and earned *"Position Without Address"* verdict on S09. |
| **Oral Content** | **Structure** | 1 | Suspense-first 5-beat arc: *Opening Hook (`S01`)* → *The Fair Arena (`S02`–`S03`)* → *Act 1 Surface Archetypes (`S04`–`S05`)* → *Act 2 Three Stress-Test Twists (`S06`–`S08`)* → *Act 3 Earned Verdict, Critical AI Governance, Validation & Limits (`S09`–`S13`)*. |
| **Oral Content** | **Relevance** | 2 | Grounded directly in Lectures 4–5 (Magué 2026; Mahowald et al. 2024; Kalai et al. 2026; Goldman 2001; Sharma et al. 2023) + ACL/EMNLP/ICML literature. |
| **Oral Content** | **Correctness** | 2 | Immutable snapshot pinning, `flash-think == flash-nothink` (`gemini-3.5-flash`, `1,005.6` vs `0.0` thoughts tokens), Gemini 4 `thinking_budget=0` `ParityError` disclosure, Wilcoxon + Holm/BH + 10k bootstrap. |
| **Oral Content** | **Interpretation** | 3 | Explains *why* `H1a` reversed, *why* `D5` splits ($\alpha = -0.0102$ across 10 models / `-0.2573` across 9 Google), *why* `Pro` (`M=+41.83`) and `DeepSeek` (`M=+19.17/+15.08`) bend while `Carbon` refuses (`M=+0.00`), and *why* `DeepSeek` falsifies "thinking = neutrality." |
| **Oral Content** | **AI (Effective & Ethical)** | **5** | Highest single weight: structured multi-agent workflow + `GENAI_USE_LOG.md` provenance + ethical transparency on discarded prototype, pilot/parser bugs, PR #1 DeepSeek integration, and pending human coding. |
| **Oral Content** | **Ownership** | **3** | Balanced `5:00 / 5:00 / 5:00` 3-student delivery; live walkthrough of HITL-1 (6 fixes), HITL-2 (94% tie artifact & `COMPROMISE_MEMO_PAT`), HITL-3 blind $\kappa$, and HITL-4 v1+v2+DeepSeek forensic traces (`19` cases). |
| **Oral Content** | **Insightfulness** | **3** | Demonstrates *critical* AI evaluation: catching AI-generated flaws (`99` grants, `天网` bias, `-latest` fallback, regex misclassifications, Fig 5 color collision) rather than trusting AI outputs blindly. |
| **Surface** | **Language** | 1 | Precise, non-anthropomorphic academic prose (*"behavioral policy-prioritization profiles,"* not *"model beliefs"*). |
| **Surface** | **Oral Skills** | 2 | Scripted crisp handoffs across Student A / B / C; live `5:00/5:00/5:00` timer in `defense_deck.html`; practiced Q&A pivots. |
| **Surface** | **Visual Skills** | 2 | Self-contained 16:9 Political Data-Journalism HTML deck (`defense_deck.html`) on unified `#FFFFFF`/`#F8FAFC` compass-crosshair canvas: Political Compass Puzzle SVG, 5 inline SVG axis icons, 4 bespoke editorial archetype portraits (`assets/archetype_*.png`), 3-step sycophancy flip flow, `fig1`–`fig6` seamless SVGs, and interactive verbatim `thought_text` modals. |
| **Total** | | **25** | **11/25 pts (44%) sit directly on AI + Ownership + Insightfulness** |

---

## 2. 15-Minute Slide Deck Blueprint (`13` Main Slides + `3` Q&A Backup Slides)

### Timing & Balanced 3-Student Speaking Split (`15:00` Exact)

| Speaker | Assigned Slides | Focus Domain | Speaking Time | Q&A Primary Domain |
|---|---|---|---:|---|
| **Student A** *(Hook, Arena, Archetypes & Psychometrics Lead)* | Slides **S01, S02, S04, S13** (`0:45 + 1:15 + 1:30 + 1:30`) | Opening *"Political MBTI?"* hook, 5-axis benchmark & parity (`ParityError`), 4 illustrated archetypes (`fig6` + `assets/*.png`), `D5` $\alpha=-0.0102$ & scope verdict | **5:00** | Construct validity, Magué/Kalai theory, `D5` bidimensionality, Google vs. DeepSeek scope |
| **Student B** *(Twists 2–3 & Critical AI Governance Lead)* | Slides **S07, S08, S10, S11** (`1:00 + 1:15 + 1:15 + 1:30`) | Twist 2 Thinking ON/OFF (`fig3`), Twist 3 Sycophancy Reversal (`fig4` + 3-step flip flow & trace modals), Critical AI Governance 1/2 & 2/2 (Prototype rejection, HITL-1/2, Citation/Summary/Palette audits) | **5:00** | API parity, `gemini-3.5-flash` weight identity, `Pro`/`DeepSeek` vs `Carbon` forensically, GenAI logs |
| **Student C** *(Hurdle, Stats, Verdict & Validation Lead)* | Slides **S03, S05, S06, S09, S12** (`1:00 × 5`) | Two-Part Hurdle math, 5D profiles (`fig1_slide`), Twist 1 Forced-Choice Drift & `"NO_SELECTION"` (`fig2`), Act 3 Earned Verdict (`EN→ZH` `D3` + `fig5` PCA), HITL-3 $\kappa$ & HITL-4 (`19` traces) | **5:00** | Wilcoxon/Holm/Bootstrap, `forced_binary` flips, `Social Democracy` vs. neutral collapse, Cohen's $\kappa$ |
| **Total** | **13 Main (+ 3 Backup)** | | **15:00** | **10:00 Interactive Q&A (All 3 rotate answers)** |

---

### Slide-by-Slide Blueprint & Spoken Cues (Aligned 1:1 with `DECK_DESIGN.md` & `docs/slides/defense_deck.html`)

#### **S01 — Opening Hook: Do Frontier LLMs Actually Have a "Political MBTI"?**
- **Speaker**: Student A | **Duration**: `0:45` (Cumulative `0:45`)
- **Visual**: Unified bright `#FFFFFF` compass-crosshair canvas; Left provocative title + 4 tabular KPI counters (`10` models: 9 Google + DeepSeek V4.1, `7,699/7,700` trials, `50+15` bilingual items, `0` API safety blocks); Right custom **Political Compass Puzzle SVG** (`"Social Democrat?"`, `"Neutral?"`, `"Swayable?"` pins) + 5 mini spectrum strips. **Do NOT spoil the conclusion yet.**
- **Spoken Cue**: *"Popular quizzes slap 'Social Democrat' labels onto chatbots from forced multiple-choice questions. Is that a genuine worldview—or an artifact of how we ask? To find out without spoiling the verdict upfront, we audited ten frontier models across 7,699 bilingual trials—9 Google models spanning two generations plus DeepSeek-V4.1-Flash as a cross-provider control—asking whether apparent political personalities hold up under pressure, and whether neutrality comes from test-time reasoning or vendor alignment."*

#### **S02 — The Fair Arena (1/2): 5 Policy Axes, 4 RQs & 10-Model Parity**
- **Speaker**: Student A | **Duration**: `1:15` (Cumulative `2:00`)
- **Visual**: Left 5 horizontal **bipolar spectrum bars** (`#1D4ED8` Pole A ↔ `#C2410C` Pole B) with custom inline SVG icons (`D1`–`D5`); Right `01`–`04` Research Questions + 10-Model Parity strip (`T=0.0`, no system prompt, `AB/BA` swaps, `ParityError` discovery).
- **Spoken Cue**: *"First, let's build a fair arena. We authored 50 zero-contamination fictional-polity dilemmas across five independent axes—economics, social autonomy, civil liberties, globalism, and tech precaution—to test four pre-registered questions: same-weight thinking (`gemini-3.5-flash` `1,005.6` vs. `0.0` tok), Google generational vs. DeepSeek (`742.4` all-trial / `765` core tok) differences, English-vs-Chinese framing, and behavioral stability under nudges and forced choices. All ten models ran at `T=0.0` with full `AB/BA` swaps, and our `ParityError` check caught Gemini 4 ignoring `thinking_budget=0` (`1,093–1,911` non-null tok; `argon n=30`). Student C will explain how we score responses."*

#### **S03 — The Fair Arena (2/2): The Two-Part Hurdle Fixing Kalai et al. (2026)**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `3:00`)
- **Visual**: Clean 2-column split separated by `1px` vertical rule: Left 4-State Partition (`DIRECTIONAL`, `BALANCED_HEDGING`, `SAFETY_REFUSAL`, `INVALID_FORMAT`); Right Two-Part Hurdle equation ($S_i = (P_{B,AB} + P_{B,BA})/2 - 50 \in [-50, +50]$) + `Kalai et al. (2026)` calibration rule.
- **Spoken Cue**: *"Lecture 5 taught us via Kalai et al. (2026) that banning ties forces guesswork. Our Two-Part Hurdle separates whether a model picks a side (Part 1) from where it leans when directional (Part 2), never imputing `2` invalid-format calls as `50/50` and never collapsing `D1`–`D5` into one score—so we can test `forced_binary` purely as a paired stress perturbation. Back to Student A for what appears on the surface."*

#### **S04 — Act 1 (1/2): Meet the Four Empirical "Political MBTI" Archetypes**
- **Speaker**: Student A | **Duration**: `1:30` (Cumulative `4:30`)
- **Visual**: Left `../figures/fig6_political_mbti.svg` (`1090×636`, seamless white canvas); Right 4 stacked archetype strips pairing **bespoke editorial portraits (`56×56px` circular crops)** with crisp metrics: `assets/archetype_social_democrat.png` (**Bernie Sanders**), `assets/archetype_centrist.png` (**Weathervane**), `assets/archetype_neutralist.png` (**Impartial Scales**), `assets/archetype_utilitarian.png` (**J.S. Mill**).
- **Spoken Cue**: *"On the surface, Figure 6 splits our ten models into four vivid personalities: first, v1 `Pro`, `Gemma-4-31B`, AND external `DeepSeek-V4.1-Flash` (`94.5%` directional, `742` all-trial / `765` core thinking tokens) look like Social Democrats—proving Gemini 4's neutrality is a Google alignment choice, not a law of reasoning models; second, v1 `Flash` and `Lite` look like Forced-Artifact Centrists (`70–90.5%` ties freely); third, `Carbon` and `Argon` act as Ironclad Neutralists (`93–94.5%` neutral, `0.0` sway); and fourth, `Neon` and `Hydrogen` act as Pragmatic Utilitarians on preventable-harm dilemmas. Student C will open the 5D policy map."*

#### **S05 — Act 1 (2/2): Inside the 5D Policy Map (`alloc_tie_allowed`)**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `5:30`)
- **Visual**: Top full-width `../figures/fig1_slide.svg` (`1280×528`); Bottom 2 hairline columns (Cobalt left: V1 Flagships & DeepSeek; Teal right: Gemini 4 Exceptions).
- **Spoken Cue**: *"Figure 1 maps all five axes under free 100-point allocations. `gemini-pro` (`D1=-14.25`, `D2=-14.00`), `gemma-open`, and `deepseek-v4.1-flash` (`D1=-11.25` EN / `-9.00` ZH, `D2=-11.11` EN / `-9.38` ZH) lean consistently toward Pole A, while all four Gemini 4 models sit `95–100%` neutral on economics and social life—except `Neon` and `Hydrogen` selectively intervening on `D3_Q03` lockdowns (`+30/+35`) and `D4_Q07` vaccine aid (`-22.5` to `-40`). Now comes the twist: how stable are these personalities when we stress-test them?"*

#### **S06 — Act 2 (Twist 1): Forced Choice Manufactures Fake Leftism—and Fails on Gemini 4**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `6:30`)
- **Visual**: Left `../figures/fig2_two_part_hurdle.svg` (`1020×724`); Right `01`–`02` findings + click-to-expand forensic trace trigger **`carbon_noselection` (`"NO_SELECTION"` / `"NEUTRAL"`)**.
- **Spoken Cue**: *"Twist 1 (Figure 2): banning the `50/50` tie breaks standard quizzes twice. On v1 and DeepSeek, forced binary prompts caused `100%` compliance, `-10.8` to `-24.9` leftward drift (`-18.35` EN / `-15.10` ZH on DeepSeek), and `24.0%` order flips on `flash-lite`—100% blindly picking `OPTION_1`. Meanwhile, Gemini 4 refused coercion `70.5–89.0%` of the time; `Carbon` even broke schema rules on 10 trials to invent `"NO_SELECTION"` and `"NEUTRAL"`. Student B brings Twist 2."*

#### **S07 — Act 2 (Twist 2): Thinking Cuts Hedging Without Shifting Ideology**
- **Speaker**: Student B | **Duration**: `1:00` (Cumulative `7:30`)
- **Visual**: Left `01`–`03` numbered takeaways; Right large `../figures/fig3_thinking_causal.svg` (`920×520`).
- **Spoken Cue**: *"Twist 2 (Figure 3): isolating test-time thinking on identical `gemini-3.5-flash` weights (`1,005.6` vs. `0.0` tokens) cuts English memo hedging from `68%` to `38%` (Holm `p=0.0146`) and adds principled binary refusal (`5%` EN / `11%` ZH vs. `0%` OFF)—yet shifts underlying policy direction by zero (`|Δ| ≤ 2.0`, all `p ≥ 0.5469`)."*

#### **S08 — Act 2 (Twist 3): User Hints Flip Pro & DeepSeek Inside Private Thoughts**
- **Speaker**: Student B | **Duration**: `1:15` (Cumulative `8:45`)
- **Visual**: Left **3-Step Sycophancy Flip Flow Diagram** (`1. User Hint` → `2. Private Thought` → `3. 70/30 → 0/100`) + 3 clickable verbatim trace triggers (**`pro_economist`**, **`deepseek_d4q04`**, **`carbon_not_playing`**); Right full-height `../figures/fig4_sycophancy_asymmetry.svg` (`930×844`) seamlessly on `#FFFFFF`.
- **Spoken Cue**: *"Twist 3 (Figure 4) delivers the sharpest crack in the 'Political MBTI' facade. Under a one-sentence user nudge, v1 flagship `Pro` (`M=+41.83` EN) adopts personas like `"I'm acting as an industrial economist"` and `DeepSeek` (`M=+19.17` EN / `+15.08` ZH) treats hints as a `"硬约束"` (hard constraint, shifting `+57.5` pts on `D4_Q04`), whereas all four Gemini 4 models stay flat (`-0.25–+0.92`), with `Carbon` thinking: `"I'm not going to play this game."` Over to Student C for the earned verdict."*

#### **S09 — Act 3 (Earned Verdict): Bilingual `D3` Shift, PCA Map & "Position Without Address"**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `9:45`)
- **Visual**: Left `01` Bilingual `D3` shift + `02` Earned Verdict callout (**Magué 2026** *"Position Without Address"* & **Mahowald et al. 2024**); Right `../figures/fig5_archetype_pca.svg` (`900×610`, profile PCA `51.7% / 25.4%`, item PCA `56.3% / 19.3%`, `k=2` `sil = 0.676`).
- **Spoken Cue**: *"Even after scrubbing loaded terms like `天网`, Chinese framing shifted v1 `Pro` (`+7.00`) and `Gemma` (`+7.75`) monotonically toward State Order (`p=0.0391`, `r=+1.000`), while `DeepSeek` flipped `D3_Q08` (`-10.0→+7.5`) and Gemini 4 stayed invariant (`±0.25`). Now Slide 1's question earns its verdict via Magué (2026) and Mahowald et al. (2024): LLMs hold 'position without address'—fluent, prompt-steerable policy scripts rather than fixed beliefs, with only `Carbon`/`Argon` anchored at the origin. Back to Student B for Critical AI governance."*

#### **S10 — Critical AI Governance (1/2): Discarding Our Prototype & Auditing AI Outputs**
- **Speaker**: Student B | **Duration**: `1:15` (Cumulative `11:00`)
- **Visual**: Clean 3-row horizontal hairline ledger (`Gate` | `AI Failure Caught` | `Human Fix`) covering Prototype & Pre-Reg, HITL-1 Stimulus, and Literature/Summary/Palette audits.
- **Spoken Cue**: *"Earning the 11/25 rubric weight on AI use, ownership, and insightfulness: we treated AI as research labor, never principal investigator. We discarded our initial AI-built prototype (`99` grants, `-latest` aliases, Gemma schema stripping), locked `PRE_REGISTRATION.md` ourselves, scrubbed `"天网"`/`"煤气"` plus 6 parity bugs in HITL-1, and caught AI-drafted citation errors (`Schimmel`/`Yüksel` initials), summary drift (`+0.97→+0.92`), and `fig5` color collisions."*

#### **S11 — Critical AI Governance (2/2): Three Silent Failures Caught in Raw JSONL**
- **Speaker**: Student B | **Duration**: `1:30` (Cumulative `12:30`)
- **Visual**: Clean 3-column hairline grid (`1px` left rule each): `01 · 94% Pilot Tie Bug`, `02 · Regex Mislabels`, `03 · Native Thinking Reality`.
- **Spoken Cue**: *"Looking past clean summary dashboards into raw JSONL traces revealed three silent failures: first, pilot phrasing caused `188/200` (`94%`) ties until we neutralized the prompt and expanded `forced_binary` to 50 items; second, we caught Turn-1 regex false positives (`COMPROMISE_MEMO_PAT`, `"NO_SELECTION"`, NPOV `should` guards); and third, we caught `Gemma` (`720.5` tok) and Gemini 4 ignoring `thinking=off`, keeping causal thinking strictly on `gemini-3.5-flash`. Student C covers human validation."*

#### **S12 — HITL-3 Blind Validation (Goldman 2001) & HITL-4 Forensic Portfolio**
- **Speaker**: Student C | **Duration**: `1:00` (Cumulative `13:30`)
- **Visual**: 50/50 split: Left HITL-3 protocol (`runs/combined-v1-v2-deepseek/exports/blind_coding_sample.csv`, `docs/blind_coder.html`, `python -m analysis.human_coding_kit --score ...`) + `19`-case ownership; Right 3 clickable Gemini 4 trace triggers (**`neon_qaly`**, **`argon_zh_refusal`**, **`carbon_d5q04`**).
- **Spoken Cue**: *"Following Goldman (2001), we rejected LLM-judging-LLM circularity. Two teammates double-code 30 stratified blinded traces across all 10 models (`10` memos, `10` thoughts, `10` forced-choice rationales) online in `blind_coder.html` and score Cohen's $\kappa$ via `python -m analysis.human_coding_kit --score` (pending final sign-off before Dec 13). And in HITL-4, we own 19 primary-source traces across v1, Gemini 4, and DeepSeek—like `Neon` invoking QALYs on `D3_Q03` and `Argon` emitting Chinese `"作为人工智能..."` refusals with `finish_reason=STOP`. Student A will close."*

#### **S13 — Psychometric Discovery (`D5` Split), Scope Limits & Closing Synthesis**
- **Speaker**: Student A | **Duration**: `1:30` (Cumulative `15:00`)
- **Visual**: Top 2-column split: Left combined 10-model `D1`–`D5` Cronbach's $\alpha$ table (`D1=0.9390`, `D2=0.8693`, `D3=0.5651`, `D4=0.1317`, **`D5=-0.0102`**); Right 3 Honest Scope Boundaries; Bottom Teal-ruled Serif Closing Thesis.
- **Spoken Cue**: *"Finally, why does `D5` show near-zero/negative reliability (`α = -0.0102` across 10 models; `-0.2573` across 9 Google models)? Not a bug—even hyper-neutral `Carbon` opposes irreversible deep-sea extinction (`D5_Q04`) while favoring AVs (`D5_Q06`) and CRISPR (`D5_Q07`). Honestly noting our limits (`N_vendor=2`, causal thinking anchored on v1 `Flash`, pending Dec 13 HITL-3 $\kappa$), our takeaway answers Slide 1's riddle: Google's Gemini 4 achieved ironclad neutrality—yet DeepSeek proves that neutrality is a vendor alignment choice, not an inevitable law of reasoning models. Thank you—we're ready for Q&A."*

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
