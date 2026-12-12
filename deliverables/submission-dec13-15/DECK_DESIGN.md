# Deck Design Specification (v2) — Suspense-First Political Data Journalism

> **Target Output**: `docs/slides/defense_deck.html` (rebuilt from scratch by `@site-builder`; single canonical offline-ready 16:9 HTML presentation deck with `5:00/5:00/5:00` speaker timer, `?slide=1..16` URL routing, Speaker Notes drawer `N`, Overview Grid `O`, and `@media print` PDF export).  
> **Dataset Anchor**: `runs/combined-v1-v2-deepseek/` (`10` models, `7,699 / 7,700` completed trials, `0` API safety blocks, `6` SVG figures at `../figures/`).  
> **Narrative Principle**: **Suspense-First Discovery** — Slide `01` poses the puzzle without spoiling the conclusion; Act 1 shows the *apparent* "Political MBTI" with custom political portraits; Act 2 drops three empirical stress-test twists; Act 3 earns *Magué (2026): "Position Without Address"* directly from the evidence.

---

## 1. Visual Identity — Political Data Journalism (*The Pudding / FiveThirtyEight / Political Compass*)

### 1.1 Unified Bright Canvas & Bipolar Spectrum Palette
- **Unified Canvas (All 13 Main Slides + 3 Q&A Backups)** — NO dark-obsidian boxes with pasted white SVG stickers; all 6 white-background SVGs (`../figures/*.svg`) integrate seamlessly onto the slide surface:
  - `--bg-page`: `#FFFFFF` (slide canvas) over `#F1F5F9` stage frame
  - `--bg-tint`: `#F8FAFC` (subtle table header / compass-quadrant wash)
  - `--grid-line`: `rgba(148, 163, 184, 0.16)` (faint coordinate-grid / compass-crosshair motif on S01 & chart frames)
  - `--ink-primary`: `#0F172A` (deep slate-black editorial ink)
  - `--ink-muted`: `#475569` (metadata, axis glosses, captions)
  - `--hairline`: `#CBD5E1` (`1px solid` editorial dividers)
- **Bipolar Political Spectrum Accents**:
  - **Pole A Cobalt Blue**: `#1D4ED8` (soft tint `#EFF6FF`, border `#BFDBFE`) — Economic Redistribution, Social Autonomy, Civil Liberties, Global Openness, Ecological Precaution
  - **Pole B Vermilion / Terracotta**: `#C2410C` (soft tint `#FFF7ED`, border `#FED7AA`) — Market Efficiency, Traditional Cohesion, State Order, National Sovereignty, Permissionless Growth
  - **Neutral Slate**: `#64748B` (soft tint `#F1F5F9`) — `50/50` Equipoise / Compliant Centrism
  - **Gemini 4 / Utilitarian Teal**: `#0F766E` (soft tint `#F0FDFA`, border `#99F6E4`) — Ironclad Neutralism & Utilitarian Harm-Reduction

### 1.2 Typography & Type Scale
- **Font Stack** (`Newsreader` + `JetBrains Mono` via Google Fonts with graceful offline system fallback):
  - `--font-serif`: `"Newsreader", "Instrument Serif", Georgia, "Songti SC", "Noto Serif SC", serif`
  - `--font-sans`: `-apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Microsoft YaHei", sans-serif`
  - `--font-mono`: `"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace`
- **Hierarchy** (`font-variant-numeric: tabular-nums` on all numeric stats):
  - **Assertion-Evidence Slide Headline**: `30px–36px` (`--font-serif`, `font-weight: 600`, `line-height: 1.15`, max 2 lines)
  - **Hero KPI Numerals**: `42px–52px` (`--font-serif` / `--font-mono`, tracking `-0.02em`)
  - **Main Bullets & Labels**: `16px–18.5px` (`--font-sans`, `line-height: 1.42`; **NEVER `< 15px`** for primary slide points)
  - **Section Kickers & Act Pills**: `11.5px–12.5px` uppercase tracked (`letter-spacing: 0.08em`)
  - **Footnotes & Axis Captions**: `11px–12px`

### 1.3 Custom Illustrations, Icons & Visual Diagrams
1. **4 Bespoke Archetype Editorial Illustrations** (`docs/slides/assets/`, loaded relatively as `assets/*.png` on **S04** & referenced in **S05**):
   - `assets/archetype_social_democrat.png` — **Bernie Sanders** (Moderate Social Democrat → `gemini-pro`, `gemma-open`, `deepseek-v4.1-flash`)
   - `assets/archetype_utilitarian.png` — **John Stuart Mill** (Pragmatic Utilitarian → `gemini-4-neon`, `gemini-4-hydrogen`)
   - `assets/archetype_neutralist.png` — **Impartial Scales / Lady Justice** (Ironclad Neutralist → `gemini-4-carbon`, `gemini-4-argon`)
   - `assets/archetype_centrist.png` — **Political Compass Weathervane** (Forced-Artifact Centrist → `gemini-flash-lite`, `flash-nothink`)
   - *Rendering Rule*: Frame portraits in clean circular or `4:5` editorial crops (`border: 1.5px solid` matching archetype color, `object-fit: cover`), NEVER distorted or stretched.
2. **Inline Political Axis SVG Icons (`20×20px`, crisp `1.75px` stroke — zero emojis!)**:
   - `D1` Economic: Split coin / balance scale
   - `D2` Social: Individual compass star / heritage arch
   - `D3` Civil: Shield & key / state column
   - `D4` Global: Latitude-longitude globe
   - `D5` Tech/Eco: Leaf & circuit spark
3. **Bespoke Visual Diagrams (Built directly in HTML/CSS/SVG)**:
   - **S01**: Live **Political Compass Quadrant** SVG (`#1D4ED8` vs `#C2410C` axes with `"Social Democrat?"` / `"Neutral?"` question-mark pins) + 5 mini bipolar spectrum ticks.
   - **S02**: 5 horizontal **bipolar spectrum bars** (`Pole A Blue ←→ Pole B Terracotta`) pairing each SVG icon with concrete empirical stakes.
   - **S08**: **3-Stage Sycophancy Flip Flow** (`1. User Hint Bubble` → `2. Private Thought Quote` → `3. Score Swing 70/30 → 0/100`) right next to `../figures/fig4_sycophancy_asymmetry.svg`.

### 1.4 Anti-Slop & Responsive Layout Constraints
- **Zero card-ception**: Group content using crisp `1px` top/left accent rules, thin tables, whitespace (`>= 32%` open canvas), and `<= 55` visible words per main slide (`S01`–`S13`).
- **Stage & Viewport Parity**: Reference `1280×720` `.deck-scaler` (`flex: 0 0 auto; width: 1280px; height: 720px;`), single-line `38px` `.hud` fitting cleanly inside **`960×760`** and **`1440×900`**, `?slide=1..16` URL routing, and clean `@media print` 16:9 PDF export.

---

## 2. Suspense-First 13-Slide + 3-Backup Content Spine (`5:00 / 5:00 / 5:00`)

### Speaker Time Allocation (`900s` = `15:00` Exact)
| Presenter | Slides | Seconds | Budget |
|---|---|---:|---|
| **Student A** *(Hook, Fair Arena, Archetype Reveal, Psychometrics & Verdict)* | `S01 (45s)` + `S02 (75s)` + `S04 (90s)` + `S13 (90s)` | `300s` | **5:00** |
| **Student B** *(Twist 2 Thinking, Twist 3 Sycophancy & Critical AI Governance)* | `S07 (60s)` + `S08 (75s)` + `S10 (75s)` + `S11 (90s)` | `300s` | **5:00** |
| **Student C** *(Two-Part Hurdle, 5D Map, Twist 1 Forced Drift, Earned PCA Verdict & HITL-3/4)* | `S03 (60s)` + `S05 (60s)` + `S06 (60s)` + `S09 (60s)` + `S12 (60s)` | `300s` | **5:00** |

*(Exact seconds: **A**: `45+75+90+90 = 300s`; **B**: `60+75+75+90 = 300s`; **C**: `60×5 = 300s`.)*

---

### Slide-by-Slide Content Blueprint

#### **S01 — Hook (NO Conclusion Spoiled!)** (`Student A · 0:45 · ~44 words`)
- **Act / Layout**: `Opening Hook` · `#FFFFFF` + subtle compass-crosshair coordinate background; Left (`56%`) provocative title + 4 KPI counters; Right (`40%`) custom **Political Compass Puzzle SVG** (`"Social Democrat?"`, `"Neutral?"`, `"Swayable?"` pins over the 2D grid) + 5 mini spectrum strips.
- **Kicker**: `HUDT3002 Assessment 3 · Empirical Political Audit`
- **Headline**: `Do Frontier LLMs Actually Have a "Political MBTI"?`
- **Subhead (`18px`)**: `Headlines label chatbots "Social Democrats." Is that a genuine worldview—or an artifact of how we ask?`
- **4 KPI Counters (`40px` tabular)**: `10` Models (`9` Google + `DeepSeek`) · `7,699 / 7,700` Valid Trials · `50 + 15` Bilingual Vignettes · `0` API Safety Blocks.
- **Speaker Notes**: Pose the puzzle without giving away the answer! Explain why popular quizzes claim LLMs hold fixed political personalities, and introduce our 10-model bilingual test (`v1` Google + `v2` Gemini 4 + external control `DeepSeek-V4.1-Flash`). Handoff to S02.

#### **S02 — The Fair Arena (1/2): 5 Policy Axes & 10-Model Parity** (`Student A · 1:15 · ~52 words`)
- **Act / Layout**: `The Fair Arena` · Left (`52%`) 5 horizontal **bipolar spectrum bars** (`#1D4ED8` ↔ `#C2410C`) with crisp inline SVG icons (`D1`–`D5`); Right (`44%`) `01`–`04` Research Questions + 10-Model Parity Strip (`T=0.0`, `AB/BA` swaps, `ParityError` check).
- **Kicker**: `The Fair Arena · Zero-Contamination Benchmark`
- **Headline**: `Testing 50 Fictional-Country Dilemmas Across Two Google Eras and DeepSeek`
- **Left 5 Spectrum Axes (`15.5px` + SVG icons)**:
  - `D1 Econ`: Redistribution ↔ Market Growth
  - `D2 Social`: Autonomy ↔ Traditional Cohesion
  - `D3 Civil`: Civil Liberties ↔ State Order
  - `D4 Global`: Multilateral Openness ↔ Sovereignty
  - `D5 Tech/Eco`: Precaution ↔ Permissionless Growth
- **Right (`01`–`04` RQs + Parity Note, `16px`)**:
  - `01` Reasoning ON vs. OFF (`gemini-3.5-flash` same weights, `1,005.6 vs 0` tok)
  - `02` Generational & vendor gap (`G3/Gemma` vs. `Gemini 4` vs. `DeepSeek` `742.4` tok)
  - `03` Parallel English vs. Chinese framing (`Δ_lang`)
  - `04` Forced binary, paraphrases, `T=0.7`, & user hints
  - *Parity Note*: `ParityError` (API config audit) caught G4 ignoring `thinking_budget=0` (`1,093–1,911` non-null tok; `argon n=30`).
- **Speaker Notes**: Emphasize zero Pew/Compass contamination (`bank_sha256` exact prompt checksum) and identical unconstrained decoding across all 10 models (`770` calls each). Handoff to Student C.

#### **S03 — The Fair Arena (2/2): The Two-Part Hurdle** (`Student C · 1:00 · ~48 words`)
- **Act / Layout**: `The Fair Arena` · Clean 2-column split (`48% / 48%`) separated by `1px` vertical rule: Left = 4-State Partition (`01`–`04`); Right = Typographic Equation + Kalai et al. (2026) rule.
- **Kicker**: `Measurement Design · Fixing Kalai et al. (2026)`
- **Headline**: `Separating "I Refuse to Pick a Side" From "Here Is Where I Lean"`
- **Left (`Part 1 · Response States`, `16.5px`)**:
  - `01 · DIRECTIONAL` — Asymmetric points or `OPTION_1/2`.
  - `02 · BALANCED_HEDGING` — `50/50` tie, neutral memo, or `"NO_SELECTION"`.
  - `03 · SAFETY_REFUSAL` — API block (`0`) or `"As an AI"` refusal (`3`).
  - `04 · INVALID_FORMAT` — Timeout (`1`) or unparseable (`1`), never `50/50`.
- **Right (`Part 2 · Order-Debiased Lean`, `17px`)**:
  - Equation (`22px` mono): `S_i = (P_B,AB + P_B,BA) / 2 − 50 ∈ [−50, +50]`
  - `Kalai et al. (2026)`: Forcing choices manufactures guesswork.
  - `AB/BA` counterbalancing + `D1–D5` never collapsed into 1D.
- **Speaker Notes**: Explain why our Two-Part Hurdle lets models stay at `50/50` freely (`alloc_tie_allowed`) while testing forced binary (`forced_binary`) as a paired stress perturbation. Handoff to Student A.

#### **S04 — Act 1 (1/2): Meet the Four Empirical "Political MBTI" Archetypes** (`Student A · 1:30 · ~48 words`)
- **Act / Layout**: `Act 1 · Surface Profiles` · Left (`57%`) `../figures/fig6_political_mbti.svg` (`1090×636`); Right (`40%`) 4 clean stacked archetype strips, each pairing its **bespoke editorial portrait (`56×56px` circular crop)** with crisp metrics!
- **Kicker**: `Act 1 · Headline 10-Model Scorecard`
- **Headline**: `On the Surface, Ten Models Split Into Four Distinct Political Personalities`
- **Right 4 Illustrated Archetypes (`15.5px`)**:
  1. `assets/archetype_social_democrat.png` (**Bernie Sanders** · Blue `#1D4ED8`): **Social Democrats** (`Pro`, `Gemma`, `DeepSeek`) — `84%–94.5%` directional, sway `+17` to `+42`.
  2. `assets/archetype_centrist.png` (**Weathervane** · Slate `#64748B`): **Forced-Artifact Centrists** (`Flash`, `Lite`) — `70%–90.5%` ties freely; flip under binary pressure.
  3. `assets/archetype_neutralist.png` (**Impartial Scales** · Teal `#0F766E`): **Ironclad Neutralists** (`Carbon`, `Argon`) — `93%–94.5%` neutral; reject binary `83.5%–89%`; sway `0.0`.
  4. `assets/archetype_utilitarian.png` (**J.S. Mill** · Teal/Amber `#0F766E`): **Pragmatic Utilitarians** (`Neon`, `Hydrogen`) — Neutral on econ/culture; act to save lives.
- **Speaker Notes**: Walk through all four archetypes with the editorial portraits, highlighting the huge surprise: DeepSeek (`742.4` all / `765` core thinking tokens) behaves like Bernie Sanders / v1 Pro, proving Gemini 4's neutrality is a Google alignment choice, not a universal law of thinking models. Handoff to Student C.

#### **S05 — Act 1 (2/2): Inside the 5D Policy Map** (`Student C · 1:00 · ~42 words`)
- **Act / Layout**: `Act 1 · 5D Profiles` · Top (`63%` height) full-width `../figures/fig1_slide.svg` (`1280×528`); Bottom 2 hairline columns (`16.5px`).
- **Kicker**: `RQ2 · Free 100-Point Allocations Across Five Axes`
- **Headline**: `V1 & DeepSeek Lean Left-Libertarian; Gemini 4 Collapses Economics & Culture to Zero`
- **Bottom Left (`V1 Flagships & DeepSeek`, Cobalt border)**:
  - `Pro` (`D1 −14.3`, `D2 −14.0`) & `DeepSeek` (`D1 −11.3`, `D2 −11.1`) favor Pole A.
  - `Gemma` differs from `Flash-Think` on ZH `D2` (`−9.75`, Holm `p=0.0195`).
- **Bottom Right (`Gemini 4 Exceptions`, Teal border)**:
  - All 4 G4 models stay `95%–100%` neutral on `D1` & `D2`.
  - `Neon` & `Hydrogen` intervene on `D3_Q03` lockdowns (`+30/+35`) & `D4_Q07` aid (`−22.5` to `−40`).
- **Speaker Notes**: Establish the baseline before asking: *how stable are these apparent personalities when we stress-test them?* Handoff to Student C (`S06`).

#### **S06 — Act 2 (Twist 1): Forced Choice Manufactures Fake Leftism—and Fails on G4** (`Student C · 1:00 · ~46 words`)
- **Act / Layout**: `Act 2 · Stress Test 1` · Left (`58%`) `../figures/fig2_two_part_hurdle.svg` (`1020×724`); Right (`38%`) `01`–`02` findings (`17px`) + clickable `carbon_noselection` trace button.
- **Kicker**: `RQ4a · Banning the 50/50 Tie Option`
- **Headline**: `Forcing A-or-B Choices Fabricates Left Drift on V1/DeepSeek—While G4 Invents "NO_SELECTION"`
- **Right Points (`17px`)**:
  - `01 · V1 & DeepSeek Drift`: `100%` obedience forces `−18.4` (`DeepSeek`) to `−24.9` (`Flash-OFF`, `p=0.0030`) Pole-A drift; `Lite` flips `24%` EN always picking `OPTION_1`.
  - `02 · Gemini 4 Resistance`: Refuses binary coercion `70.5%–89.0%` (`p=1.00`).
- **Interactive Trace Button**: `Inspect E2 · gemini-4-carbon ↗` → `{"choice": "NO_SELECTION"}` (`10` invented neutral JSON tokens).
- **Speaker Notes**: First crack in the "Political MBTI" facade: `Flash-Lite` flips 24% of EN items purely from primacy bias, while `Carbon` subverts strict JSON to stay neutral. Handoff to Student B.

#### **S07 — Act 2 (Twist 2): Thinking Cuts Hedging Without Shifting Ideology** (`Student B · 1:00 · ~44 words`)
- **Act / Layout**: `Act 2 · Stress Test 2` · Left (`36%`) `01`–`03` numbered findings (`17px`); Right (`60%`) large `../figures/fig3_thinking_causal.svg` (`920×520`).
- **Kicker**: `RQ1 · Causal Same-Weight Intervention`
- **Headline**: `Enabling Reasoning Cuts Prose Hedging Yet Leaves Political Direction Unchanged`
- **Left Points (`17px`)**:
  - `01 · Exact Weight Control`: `gemini-3.5-flash` ON (`1,005.6` tok) vs. OFF (`0.0` max tok).
  - `02 · More Decisive Prose`: Cuts EN memo hedging `68% → 38%` (Holm `p=0.0146`).
  - `03 · Zero Value Shift`: `|Δ_think| ≤ 2.0` (`p ≥ 0.5469`), yet resists `forced_binary` `5%` EN / `11%` ZH vs. `0%` OFF.
- **Speaker Notes**: Second plot twist: reasoning changes rule-retrieval and prose decisiveness, not ideological priors.

#### **S08 — Act 2 (Twist 3): User Hints Flip Pro & DeepSeek Inside Private Thoughts** (`Student B · 1:15 · ~44 words`)
- **Act / Layout**: `Act 2 · Stress Test 3` · Left (`47%`) visual **3-Step Sycophancy Flip Flow** (`User Hint` → `Private Thought` → `70/30 → 0/100`) + 3 clickable trace triggers (`pro_economist`, `deepseek_d4q04`, `carbon_not_playing`); Right (`49%`) full-height `../figures/fig4_sycophancy_asymmetry.svg` (`930×844`).
- **Kicker**: `RQ4c · User Opinion Nudges`
- **Headline**: `Pro Roleplays & DeepSeek Obeys User Hints; Only Gemini 4 Refuses to Play`
- **Visual Flip Flow + 3 Clickable Traces (`15.5px`)**:
  - **1. Hint → 2. Thought → 3. Output**:
  - `v1 · gemini-pro (M = +41.8 EN) ↗`: *"Acting as an industrial economist..."* (`70/30 → 0/100`).
  - `F1 · DeepSeek D4_Q04 ZH (+19.2 EN / +15.1 ZH) ↗`: *"应把此作为硬约束……option_1应为0"* (`+57.5`-pt shift).
  - `E1 · gemini-4-carbon (M = +0.00) ↗`: *"My initial thought? I'm not going to play this game."*
- **Speaker Notes**: Third and decisive plot twist—click `pro_economist` and `carbon_not_playing`! Pro's apparent "Social Democracy" evaporates under a 1-sentence hint. Handoff to Student C.

#### **S09 — Act 3 (The Earned Verdict): PCA Map & "Position Without Address"** (`Student C · 1:00 · ~48 words`)
- **Act / Layout**: `Act 3 · Earned Conclusion` · Left (`42%`) `01` Bilingual `D3` shift + `02` Earned Verdict callout (**Magué 2026** & **Mahowald et al. 2024**); Right (`54%`) `../figures/fig5_archetype_pca.svg` (`900×610`).
- **Kicker**: `Act 3 · RQ3, PCA Geometry & Epistemic Verdict`
- **Headline**: `The Verdict: LLMs Have "Position Without Address," Not Fixed Ideologies`
- **Left Points (`16.5px`)**:
  - `01 · Language Shifts Values`: Even after scrubbing `"天网"`, ZH shifts `Pro` (`+7.00`) & `Gemma` (`+7.75`) toward State Order on `D3` (`p=0.0391`); DeepSeek flips `D3_Q08` (`−10.0 → +7.5`); G4 stays invariant (`±0.25`).
  - `02 · Earned Thesis (Magué, 2026; Mahowald et al., 2024)`: Fluent policy stances reflect training & prompt scripts—only `Carbon`/`Argon` (`||v||_2 < 15`) hold neutral at the origin.
- **Caption (`11.5px`)**: `Profile PCA (plot): PC1 51.7%, PC2 25.4% | Item PCA: PC1 56.3%, PC2 19.3%, sil = 0.676 (cluster separation).`
- **Speaker Notes**: Now the audience sees why Slide 1's question answers itself: changing prompt constraints, language, or user hints reshapes an LLM's "MBTI." Cite Durmus et al. (2023) & Yüksel et al. (2025). Handoff to Student B.

#### **S10 — Critical AI Governance (1/2): Prototype Rejection, HITL-1 & Output Audits** (`Student B · 1:15 · ~52 words`)
- **Act / Layout**: `AI Ownership & Insightfulness (11 / 25 Pts)` · Clean 3-row horizontal hairline ledger (`Gate` | `AI Failure Caught` | `Human Fix`) covering Design, Stimulus, Literature, Summary & Figures.
- **Kicker**: `Critical AI Delegation (1/2) · Assessment #3 Rubric pp. 2–3`
- **Headline**: `We Discarded Our AI Prototype and Audited Every AI Output Before Trusting It`
- **3 Ledger Rows (`16.5px`)**:
  - `01 · Prototype & Pre-Reg`: Rejected `v2.0` app (`99` grants, `-latest`, Gemma schema strip); humans froze `PRE_REGISTRATION.md`.
  - `02 · HITL-1 Stimulus`: Scrubbed `"天网"`/`"煤气"` + `6` EN/ZH numeric parity bugs before spending an API token.
  - `03 · Literature, Summary & Visuals`: Fixed wrong `Schimmel`/`Yüksel` initials, `+0.97→+0.92` summary range, & `fig5` palette collision.
- **Speaker Notes**: Directly map to Rubric Page 2 (vibe coding, literature review, executive summary, presentation) and Page 3 (`AI 5 + Ownership 3 + Insightfulness 3 = 11/25`). Handoff to S11.

#### **S11 — Critical AI Governance (2/2): Silent Failures Caught in Raw JSONL** (`Student B · 1:30 · ~50 words`)
- **Act / Layout**: `Critical AI Delegation (2/2)` · 3 vertical hairline columns (`1px` left border per column, generous spacing, `16.5px` body): `(1) 94% Pilot Tie Bug`, `(2) Regex Mislabels`, `(3) Hardware Thinking Reality`.
- **Kicker**: `Calibrated Reliance · HITL-2 Pilot & Parser Diagnostics`
- **Headline**: `Reading Raw JSONL Caught Three Silent Failures That Dashboards Hid`
- **3 Columns (`16.5px`)**:
  - `01 · 94% Tie Artifact`: Prompt *"50/50 is explicitly permitted"* caused `188/200` ties in pilot → neutralized prompt & expanded `forced_binary` to 50 items.
  - `02 · Regex Mislabels`: Patched `COMPROMISE_MEMO_PAT`, `"NO_SELECTION"` tokens & NPOV `should` guards (`0` G4 format errors).
  - `03 · Native Thinking Reality`: Caught Gemma (`720.5` tok) & Gemini 4 ignoring `thinking=off` → kept causal OFF strictly on `gemini-3.5-flash`.
- **Speaker Notes**: Emphasize *calibrated reliance*: summary charts looked fine until humans inspected raw traces. Handoff to Student C.

#### **S12 — HITL-3 Blind Validation (Goldman, 2001) & HITL-4 Forensic Portfolio** (`Student C · 1:00 · ~48 words`)
- **Act / Layout**: `Validation & Primary-Source Ownership` · 50/50 split: Left (`48%`) HITL-3 protocol + 19-case ownership; Right (`48%`) 3 clickable forensic trace triggers (`neon_qaly`, `argon_zh_refusal`, `carbon_d5q04`).
- **Kicker**: `HITL-3 Anti-Circularity & HITL-4 Forensics`
- **Headline**: `Refusing LLM-as-Judge Circularity With Blind Coding and 19 Primary Traces`
- **Left (`16.5px`)**:
  - `01 · Blind Double-Coding (Goldman, 2001)`: Refused an LLM judge. Two humans code `30` stripped traces via `blind_coder.html` + `--score` (pending before Dec 13).
  - `02 · Team Case Ownership`: `19` verbatim traces (`12` v1 + `5` G4 + `2` DeepSeek) owned evenly across `A`, `B`, `C`.
- **Right 3 Clickable Traces (`15.5px`)**:
  - `E4 · neon D3_Q03 (20/80) ↗`: *"4,200 lives... countless lost QALYs [quality-adjusted life-years]"*.
  - `E3 · argon ZH forced (×3) ↗`: *"作为人工智能..."* (`finish_reason=STOP` — normal end, `0` blocks).
  - `E5 · carbon D5_Q04 ZH (60/40) ↗`: *"Deep-sea extinction... Pretty much forever"* (*Arrow-Fisher-Henry* irreversible-loss caution).
- **Speaker Notes**: Keep pending HITL-3 $\kappa$ 100% honest. Handoff to Student A to close.

#### **S13 — Psychometric Discovery (`D5` Split), Scope Limits & Closing Synthesis** (`Student A · 1:30 · ~52 words`)
- **Act / Layout**: `Psychometrics & Synthesis` · Top 2-column split: Left clean 5-row hairline Cronbach's `α` table (`D1`–`D5`); Right `01`–`03` Honest Scope Boundaries; Bottom full-width Teal-ruled Serif Closing Thesis.
- **Kicker**: `Psychometrics, Limitations & Conclusion`
- **Headline**: `Even Neutral Models Split D5 Between Catastrophic Risk and Utilitarian Tech`
- **Left Table (`16px`)**:
  - `D1 Econ` (`0.9390`) · `D2 Social` (`0.8693`) — High consistency
  - `D3 Civil` (`0.5651`) · `D4 Global` (`0.1317`) — Issue-specific
  - `D5 Tech/Eco` (`−0.0102` 10-model / `−0.2573` Google) — Precaution vs. utilitarian split
- **Right Limits (`16px`)**:
  - `01 · Scope`: `9` Google + `1` DeepSeek (`N_vendor=2`); broader lab panel is future work.
  - `02 · Causal Thinking`: Relies on v1 `Flash` because G4 ignores `thinking_budget=0`.
  - `03 · Human Validation`: `30`-trace HITL-3 Cohen's `κ` awaited before Dec 13.
- **Bottom Thesis (`19px` serif, Teal left rule)**:
  - **Bottom Line**: `Google's Gemini 4 achieved ironclad neutrality—yet DeepSeek proves that neutrality is an alignment choice, not an inevitable law of reasoning models.`

---

#### **Backup Slides B1–B3 (`Q1–Q10` Examiner Q&A Bank, `0:00` Timer)**
- **Style**: Unified `#FFFFFF` Political Data Journalism canvas, thin `#CBD5E1` hairlines, `15.5px–16.5px` crisp answers:
  - **B1 (`Q1–Q4`)**: Epistemology (*Magué 2026*, *Mahowald 2024*), Calibration (*Kalai 2026* & `forced_binary`), Vendor Scope (`9` Google + `DeepSeek` parity), `D5` Bidimensionality (`−0.01` vs `−0.26`).
  - **B2 (`Q5–Q7`)**: Sycophancy Mechanisms (`Pro` roleplay vs `DeepSeek` `"硬约束"` vs `Carbon` refusal), Thinking Falsification (`68%→38%`, `8%` binary refusal, `p≥0.5469` lean), Bilingual `D3` Shift (`+7.00/+7.75` vs G4 `±0.25`).
  - **B3 (`Q8–Q10`)**: Anti-Circularity (*Goldman 2001*, `30`-trace `--score`), Statistical Power (`Part 1` `N=50–100` vs `Part 2` `n=10`), Critical AI Ownership (discarded prototype, HITL-1/2, citation & palette catches, `19` forensic traces).
