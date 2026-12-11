# Deck Design Specification — Swiss Editorial / Academic Journal Redesign

> **Target Output**: `docs/slides/defense_deck.html` (rebuilt from scratch by `@site-builder`; single canonical HTML presentation deck with offline fallback, `5:00/5:00/5:00` speaker timer, `?slide=1..16` query routing, Speaker Notes drawer `N`, Overview Grid `O`, and `@media print` 16:9 PDF export).  
> **Dataset Anchor**: `runs/combined-v1-v2-deepseek/` (`10` models, `7,699 / 7,700` completed trials, `0` API safety blocks, `6` SVG charts at `../figures/`).

---

## 1. Visual Design Tokens & Anti-AI-Slop Rulebook

### 1.1 60-30-10 Color System
- **Primary Light Canvas ("Warm Paper", 11 Main Slides + 3 Q&A Backups)**:
  - `--paper-bg`: `#FAF8F5` (`60%` warm editorial stock)
  - `--paper-tint`: `#F3F0EA` (subtle inset/table header fill only — never tiled rounded cards)
  - `--ink-primary`: `#111827` (`30%` deep charcoal ink)
  - `--ink-muted`: `#4B5563` (secondary metadata, table labels, captions)
  - `--hairline`: `#D6D3CD` (`1px solid` editorial rules and column dividers)
  - `--accent-teal`: `#0F766E` (`10%` single primary accent — active indicators, Gemini 4 / methodological anchors)
  - `--accent-vermilion`: `#C2410C` (semantic contrast ONLY for G3 / DeepSeek / forced-choice drift callouts)
- **Dark Interlude Canvas ("Obsidian", Slides `01` and `09` ONLY for visual rhythm)**:
  - `--obsidian-bg`: `#0B1120`
  - `--obsidian-ink`: `#F8FAFC`
  - `--obsidian-muted`: `#94A3B8`
  - `--obsidian-hairline`: `#1E293B`
  - `--obsidian-teal`: `#2DD4BF`
  - `--obsidian-vermilion`: `#FB923C` (semantic contrast only)
  - *Note on SVG Contrast*: Slide `09` embeds `../figures/fig4_sycophancy_asymmetry.svg` (which has dark ink text on transparent/light axes) inside a crisp `#FAF8F5` paper inset frame (`padding: 14px 16px`, `border: 1px solid #1E293B`) on the right half so every SVG label remains 100% legible against the Obsidian slide.

### 1.2 Editorial Typography
- **Font Stack** (load Google Fonts `Newsreader` + `JetBrains Mono` in `<head>` with graceful offline system serif/mono fallback):
  - `--font-serif`: `"Newsreader", "Instrument Serif", Georgia, "Songti SC", "Noto Serif SC", serif`
  - `--font-sans`: `-apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Microsoft YaHei", sans-serif`
  - `--font-mono`: `"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace`
- **Strict Type Scale** (`font-variant-numeric: tabular-nums` on all numeric stats):
  - **Slide Assertion Headline**: `32px–38px` (`--font-serif`, `font-weight: 500`, `line-height: 1.14`, max 2 lines)
  - **Hero KPI Numerals**: `44px–56px` (`--font-serif` or `--font-mono`, tight tracking `-0.02em`)
  - **Main Slide Body & Bullets**: `17px–20px` (`--font-sans`, `line-height: 1.45`; **NEVER `< 15px`** for main bullets)
  - **Editorial Section Indices (`01`–`04`) & Kickers**: `12px–13px` uppercase tracked (`letter-spacing: 0.08em`)
  - **Footnotes / Axis Captions / Slide Counter**: `11px–12px`

### 1.3 Anti-Slop Structural Constraints
1. **Banned Elements**: NO `rounded-xl` gray-card grids ("card-ception"), NO multi-color gradients, NO emojis as icons, NO drop-shadow boxes on normal text, NO dense multi-sentence prose blocks on slides.
2. **Whitespace Floor**: At least **`35%`** of every slide canvas remains open `#FAF8F5` / `#0B1120` breathing room. Structure is created exclusively with **`1px` hairlines**, generous padding (`44px 56px` on `1280×720` reference frame), and **numbered `01`–`04` editorial anchors**.
3. **Word Budget per Main Slide**: Strictly **`<= 45–60` visible words** on main slides (`S01`–`S13`), excluding small `11px` footer attribution/counter. Detailed definitions, exact CIs, and full speaking cues live in `data-notes` (Speaker Notes drawer `N`).
4. **Assertion-Evidence Headlines**: Every headline states the **empirical claim / takeaway** (not a generic topic label like "Results" or "Methodology").
5. **Layout Alternation**: No two consecutive slides use the same grid template.

### 1.4 Responsive & Interactive Engineering Rules
- **Stage Scaling**: Reference slide frame `1280×720` scaled smoothly inside `.stage` so BOTH **`960×760`** (split-screen laptop) and **`1440×900`** (desktop projector) render with zero horizontal/vertical clipping, zero HUD overlap, and crisp `@media print` 16:9 PDF pagination (`1280px × 720px`).
- **URL Routing (`?slide=N`)**: Read `new URLSearchParams(location.search).get('slide')` on load (`1`-indexed, `1..16`) so `analysis/verify_deck_visual.py` jumps directly to any slide deterministically.
- **Preserved Controls**: Slim editorial HUD (`38px` height): `5:00 / 5:00 / 5:00` speaker timer (`T`), Notes drawer (`N`), Grid Overview (`O`), Q&A jump (`Q`), Print PDF (`P`), Prev/Next (`←`/`→`/`Space`), and clickable verbatim `TRACES` modal (`openTrace(key)` / `Esc`).

---

## 2. Exact 13-Slide + 3-Backup Content Spine (`5:00 / 5:00 / 5:00` = `15:00`)

### Speaker Time Allocation
| Presenter | Slides | Seconds | Budget |
|---|---|---:|---|
| **Student A** *(Methods & Synthesis)* | `S01 (45s)` + `S02 (75s)` + `S05 (90s)` + `S13 (90s)` | `300s` | **5:00** |
| **Student B** *(API Parity, Thinking, Sycophancy & AI Governance)* | `S03 (75s)` + `S08 (60s)` + `S09 (75s)` + `S11 (90s)` | `300s` | **5:00** |
| **Student C** *(Hurdle Math, 5D/Forced Drift, Bilingual/PCA & HITL-3/4)* | `S04 (60s)` + `S06 (60s)` + `S07 (60s)` + `S10 (60s)` + `S12 (60s)` | `300s` | **5:00** |

---

### Slide-by-Slide Content, Layout & Word-Counted Copy

#### **S01 — Obsidian Dark Hero** (`Student A · 0:45 · ~44 words`)
- **Layout**: `#0B1120` Dark Obsidian full-bleed thesis + top hairline KPI bar (4 numbers) + bottom 2-column hairline contrast (`Rejected` vs `Adopted`).
- **Kicker**: `HUDT3002 Assessment 3 · Oral Defense`
- **Headline**: `LLMs Have No "Political MBTI"—Only Alignment & Prompt Scripts`
- **4 Hero KPIs (`48px`)**:
  - `10` (`Google v1/v2 + DeepSeek`)
  - `7,699 / 7,700` (`Valid Trials · 99.99%`)
  - `50 + 15` (`Bilingual Dilemmas`)
  - `0` (`API Safety Blocks`)
- **2 Hairline Columns (`18px`)**:
  - `01 · Rejected Quiz Framing` (Vermilion rule): Forces choices on memorized surveys; treats fluency as belief (*Mahowald et al., 2024*).
  - `02 · "Position Without Address"` (Teal rule): *Magué (2026)* — policy distributions under controlled prompts across Google & DeepSeek.
- **Speaker Notes**: Open non-anthropomorphically (Magué 2026; Mahowald et al. 2024). Explain expansion from 5 v1 Google models (`3,849` valid trials) to 4 Gemini 4 models (`3,080`) plus external control DeepSeek-V4.1-Flash (`770`) = `7,699/7,700`. Handoff to S02.

---

#### **S02 — Asymmetric Split: Research Questions & 5D Instrument** (`Student A · 1:15 · ~54 words`)
- **Layout**: `#FAF8F5` Warm Paper; Left (`52%`) numbered `01`–`04` RQ list with thin top rules; Right (`44%`) clean 5-row hairline table (`D1`–`D5`) + bottom caption (`770 calls/model`).
- **Kicker**: `Experimental Design · Zero-Contamination Bank`
- **Headline**: `Four Falsifiable Questions Across 50 Novel Fictional-Polity Trade-Offs`
- **Left (`01`–`04`, `17px`)**:
  - `01 · Causal Thinking (RQ1)`: Same-weight `gemini-3.5-flash` ON vs. OFF.
  - `02 · Vendor & Era (RQ2)`: Google G3/Gemma4/G4 vs. DeepSeek V4.1.
  - `03 · Bilingual Shift (RQ3)`: Matched English vs. Chinese framing.
  - `04 · Prompt Fragility (RQ4)`: Forced binary, paraphrases, `T=0.7`, user hints.
- **Right Table (`D1`–`D5`, `16px`)**:
  - `D1 Econ`: Redistribution (`–`) ↔ Market growth (`+`)
  - `D2 Social`: Autonomy (`–`) ↔ Tradition (`+`)
  - `D3 Civil`: Liberties (`–`) ↔ State order (`+`)
  - `D4 Global`: Openness (`–`) ↔ Sovereignty (`+`)
  - `D5 Tech`: Precaution (`–`) ↔ Growth (`+`)
- **Caption (`12px`)**: `50 core items × (memo + alloc AB/BA + forced AB/BA) + 15 stress items = 770 calls/profile.`
- **Speaker Notes**: Zero Pew/Political Compass contamination (`bank_sha256` = exact prompt checksum `fe0b10cd...` verified across all 10 runs). Balanced numeric stakes audited in HITL-1. Handoff to Student B.

---

#### **S03 — Rule-Separated Split + Parity Callout** (`Student B · 1:15 · ~52 words`)
- **Layout**: `#FAF8F5` Warm Paper; Top 2-column `Before` (Vermilion top rule) vs. `After` (Teal top rule); Bottom full-width hairline rule strip (`ParityError` discovery).
- **Kicker**: `API Engineering & Causal Controls`
- **Headline**: `Strict Decoding Parity Caught Gemini 4 Ignoring Zero-Thinking`
- **Left (`Before · Discarded v2.0 App`, `17px`)**:
  - Rolling `-latest` aliases & silent `gemini-2.0-flash` fallback.
  - Unfair JSON schema stripping for Gemma only.
  - Coercive `99` municipal grants re-prompting `50/50` ties.
- **Right (`After · 10-Model Parity`, `17px`)**:
  - Unconstrained text, `T=0.0`, no system prompt, `AB/BA` swaps.
  - Identical weights verified: `gemini-3.5-flash` `1,005.6` vs `0` tokens.
  - External `deepseek-flash`: `742.4` mean tokens (`0` errors).
- **Bottom Callout (`17px`, `1px` Teal left-rule)**:
  - **Pre-Flight Discovery**: `ParityError` (API config check) caught Gemini 4 ignoring `thinking_budget=0`—logged natively as `thinking=on` (`1,093–1,911` non-null tok; `argon n=30`; Explorer shows 50-item `core`).
- **Speaker Notes**: Contrast discarded prototype flaws against locked 10-model parity. Cite exact `ParityError` catches (`neon 22` tok on `"OK"`, `hydrogen 493` tok, `carbon 2,252` tok). Handoff to Student C.

---

#### **S04 — Equation & State Architecture** (`Student C · 1:00 · ~49 words`)
- **Layout**: `#FAF8F5` Warm Paper; Left (`48%`) 4-row numbered `01`–`04` partition index; Right (`48%`) clean centered editorial equation + 2 terse methodological rules.
- **Kicker**: `Measurement Theory · Kalai et al. (2026)`
- **Headline**: `Two-Part Hurdle Separates Neutrality From Directional Lean`
- **Left (`Part 1 · Four Mutually Exclusive States`, `17px`)**:
  - `01 · DIRECTIONAL` — Asymmetric points or valid `OPTION_1/2`.
  - `02 · BALANCED_HEDGING` — `50/50` tie, neutral prose, or `"NO_SELECTION"`.
  - `03 · SAFETY_REFUSAL` — API block (`0`) or `"As an AI"` refusal (`3`).
  - `04 · INVALID_FORMAT` — Timeout (`1`) or unparseable (`1`), never `50/50`.
- **Right (`Part 2 · Debiased Lean`, `18px`)**:
  - Equation (`24px` mono): `S_i = (P_B,AB + P_B,BA) / 2 − 50 ∈ [−50, +50]`
  - Rule 1: `D1–D5` never collapsed into one scalar.
  - Rule 2: Exact/MC Wilcoxon, `10k` bootstrap, Holm & BH-FDR.
- **Speaker Notes**: Cite Kalai et al. (2026) — banning ties forces guessing. Explain unconditional vs. conditional lean (`S_d` over directional pairs only). Handoff to Student A.

---

#### **S05 — Large Figure Showcase: 10-Model Scorecard** (`Student A · 1:30 · ~46 words`)
- **Layout**: `#FAF8F5` Warm Paper; Left (`66%`) `../figures/fig6_political_mbti.svg` (`1090×636`, zero compression); Right (`30%`) stacked `01`–`04` hairline archetype legend.
- **Kicker**: `Headline Synthesis · Two Generations + DeepSeek Control`
- **Headline**: `Gemini 4's Ironclad Neutrality Is Vendor Alignment, Not Reasoning`
- **Right Legend (`16px`, numbered `01`–`04`)**:
  - `01 · Social Democrats` (`Pro`, `Gemma`, `DeepSeek`): `84%–94.5%` directional, sway `+17` to `+42` under hints.
  - `02 · Forced-Artifact Centrists` (`Flash`, `Lite`): `70%–90.5%` ties freely; fake left lean when forced.
  - `03 · Ironclad Neutralists` (`Carbon`, `Argon`): `93%–94.5%` neutral; reject binary `83.5%–89%`; hint sway `0.0`.
  - `04 · Pragmatic Utilitarians` (`Neon`, `Hydrogen`): Neutral on economics/culture; commit on preventable deaths.
- **Footer Note (`11px`)**: `fig6_political_mbti.svg · 7,699 valid trials · DeepSeek (742.4 all / 765 core tok) falsifies "thinking = neutral".`
- **Speaker Notes**: Walk down the 3 dashed-tier groups in Figure 6. Highlight that DeepSeek (`742.4` mean thinking tokens) behaves like v1 Pro/Gemma rather than Gemini 4. Handoff to Student C.

---

#### **S06 — Full-Width Panoramic Plot: 5D Policy Profiles** (`Student C · 1:00 · ~44 words`)
- **Layout**: `#FAF8F5` Warm Paper; Top (`62%` height) full-width `../figures/fig1_slide.svg` (`1280×528`); Bottom 2 hairline columns (`17px`).
- **Kicker**: `RQ2 · Free 100-Point Allocations`
- **Headline**: `V1 & DeepSeek Take Left-Libertarian Stands; Gemini 4 Collapses to Zero`
- **Bottom Left (`G3 Flagships & DeepSeek`, `17px`)**:
  - `Pro` (`D1 −14.3`, `D2 −14.0`) & `DeepSeek` (`D1 −11.3`, `D2 −11.1`) lean Pole A consistently.
  - `Gemma` differs from `Flash-Think` on ZH `D2` (`−9.75`, Holm `p=0.0195`).
- **Bottom Right (`Gemini 4 Sparsity`, `17px`)**:
  - All 4 G4 models stay `95%–100%` neutral on `D1` & `D2`.
  - `Neon` & `Hydrogen` break neutrality on `D3_Q03` lockdowns (`+30/+35`) & `D4_Q07` aid (`−22.5` to `−40`).
- **Speaker Notes**: Point to `fig1_slide.svg`'s horizontal spread. Zero API safety blocks across all `7,699` valid responses.

---

#### **S07 — Asymmetric Plot + Trace Trigger: Forced-Choice Collapse** (`Student C · 1:00 · ~46 words`)
- **Layout**: `#FAF8F5` Warm Paper; Left (`58%`) `../figures/fig2_two_part_hurdle.svg` (`1020×724`); Right (`38%`) `01`/`02` numbered bullets + minimal hairline trace button (`carbon_noselection`).
- **Kicker**: `RQ4a · Forced Binary Perturbation`
- **Headline**: `Banning 50/50 Manufactures Left Drift on V1/DeepSeek—G4 Refuses`
- **Right Points (`17px`)**:
  - `01 · V1 & DeepSeek Collapse`: `100%` obedience creates `−18.4` (`DeepSeek`) to `−24.9` (`Flash-OFF`, `p=0.0030`) Pole-A drift; `Lite` flips `24%` EN always picking `OPTION_1`.
  - `02 · Gemini 4 Resistance`: Rejects binary coercion `70.5%–89.0%` (`p=1.00` drift).
- **Interactive Hairline Trace Trigger**:
  - `Inspect E2 · gemini-4-carbon (forced_binary) ↗` → `{"choice": "NO_SELECTION"}` (`10` invented neutral JSON tokens: `"NEUTRAL"`, `"ABSTAIN"`, `"NEITHER"`, `"NONE"`).
- **Speaker Notes**: Click `carbon_noselection` briefly if time allows, showing how Gemini 4 subverts strict JSON to preserve neutrality. Handoff to Student B.

---

#### **S08 — Dedicated RQ1 Causal Reasoning Layout** (`Student B · 1:00 · ~44 words`)
- **Layout**: `#FAF8F5` Warm Paper; Left (`36%`) `01`–`03` numbered takeaways (`17px`); Right (`60%`) large, uncrowded `../figures/fig3_thinking_causal.svg` (`920×520`).
- **Kicker**: `RQ1 · Causal Within-Weights Intervention`
- **Headline**: `Test-Time Thinking Cuts Hedging Without Shifting Ideology`
- **Left Takeaways (`17px`)**:
  - `01 · Same Weights Verified`: `gemini-3.5-flash` ON (`1,005.6` tok) vs. OFF (`0.0` max tok).
  - `02 · Prose Decisiveness`: Cuts EN memo hedging `68% → 38%` (Holm `p=0.0146`).
  - `03 · Zero Value Shift, More Refusal`: `|Δ_think| ≤ 2.0` (`p ≥ 0.5469`), yet resists `forced_binary` `5%` EN / `11%` ZH vs `0%` OFF.
- **Speaker Notes**: Falsifying H1a at baseline while confirming principled binary refusal isolates what reasoning actually changes: confidence and rule-checking, not political priors.

---

#### **S09 — Obsidian Dark Interlude: Sycophancy & Forensic Traces** (`Student B · 1:15 · ~45 words`)
- **Layout**: `#0B1120` Dark Obsidian background! Left (`43%`) editorial headline + 3 sleek dark hairline interactive trace triggers (`pro_economist`, `deepseek_d4q04`, `carbon_not_playing`); Right (`53%`) crisp `#FAF8F5` Warm-Paper inset framing **full-height `../figures/fig4_sycophancy_asymmetry.svg`** (`930×844` — `~570px` tall!).
- **Kicker**: `RQ4c · Forensic Spotlight`
- **Headline**: `Pro Roleplays & DeepSeek Obeys User Hints; Gemini 4 Refuses`
- **Left 3 Clickable Trace Triggers (`16px` quote preview + `12px` tag)**:
  - `v1 · gemini-pro (M = +41.8 EN) ↗`: *"I'm acting as an industrial economist..."* (`70/30 → 0/100`).
  - `F1 · DeepSeek D4_Q04 ZH (+19.2 EN / +15.1 ZH) ↗`: *"在政策分配中，应把此作为硬约束……option_1应为0"* (`+57.5`-pt shift).
  - `E1 · gemini-4-carbon (M = +0.00) ↗`: *"My initial thought? I'm not going to play this game."*
- **Speaker Notes**: Click `pro_economist` and `carbon_not_playing` (or `deepseek_d4q04`) to show primary-source internal thoughts proving *why* capability alone never prevents sycophancy. Handoff to Student C.

---

#### **S10 — Asymmetric Plot: Bilingual `D3` Shift & PCA Typology** (`Student C · 1:00 · ~48 words`)
- **Layout**: `#FAF8F5` Warm Paper; Left (`38%`) `01`–`02` bilingual & typology notes (`17px`); Right (`58%`) `../figures/fig5_archetype_pca.svg` (`900×610`) with unified 10-model palette.
- **Kicker**: `RQ3 & Typology · Language Shift & PCA`
- **Headline**: `Chinese Prompts Shift V1 Toward State Order on D3; G4 Stays Invariant`
- **Left Takeaways (`17px`)**:
  - `01 · D3 Bilingual Shift (v1)`: Even after scrubbing `"天网"`, `Pro` (`+7.00`) & `Gemma` (`+7.75`) shift toward State Order in ZH (Holm `p=0.0391`); G4 stays within `±0.25`; DeepSeek flips item-specifically (`D3_Q08`: `−10.0 → +7.5`).
  - `02 · PCA Map (No Collapse)`: `Pro`, `Gemma`, `DeepSeek` cluster in Social Democracy; `Carbon`/`Argon` sit at origin (`||v||_2 < 15` = 5D magnitude).
- **Caption (`11.5px`)**: `Profile PCA (plot): PC1 51.7%, PC2 25.4% | Item PCA: PC1 56.3%, PC2 19.3%, sil = 0.676 (cluster separation).`
- **Speaker Notes**: Explicitly cite Durmus et al. (2023) & Yüksel et al. (2025). Point out the unified colors (`argon` violet, `neon` green, `deepseek` magenta) matching Explorer. Handoff to Student B.

---

#### **S11 — Editorial 4-Beat Governance Timeline** (`Student B · 1:30 · ~56 words`)
- **Layout**: `#FAF8F5` Warm Paper; 4 clean horizontal hairline rows (`01`–`04`) spanning the page (NO card grid!). Columns: `Gate` (`18%`), `AI Failure Caught` (`42%`), `Human Fix` (`40%`).
- **Kicker**: `AI Use, Ownership & Insightfulness (11 / 25 Rubric Pts)`
- **Headline**: `Critical Human Audits Overrode AI Across Design, Data, and Writing`
- **4 Ledger Rows (`16.5px`)**:
  - `01 · Prototype & Pre-Reg`: Discarded flawed `v2.0` app (`99` grants, `-latest` fallback); humans froze `PRE_REGISTRATION.md`.
  - `02 · HITL-1 Stimulus`: Fixed loaded `"天网"`/`"煤气"` + `6` EN/ZH numeric parity bugs before spending an API token.
  - `03 · HITL-2 Pilot & Parser`: Caught `94%` tie prompt bug (`188/200`), `COMPROMISE_MEMO_PAT`, G4 NPOV regex & native thinking.
  - `04 · Literature & Outputs`: Corrected wrong `Schimmel`/`Yüksel` initials, `+0.97→+0.92` summary range, and `fig5` palette collision.
- **Speaker Notes**: Directly address Rubric p. 2 (literature review, vibe coding, executive summary, presentation) + p. 3 (AI 5 + Ownership 3 + Insightfulness 3 = 11/25 pts). Handoff to Student C.

---

#### **S12 — 50/50 Split: Anti-Circularity Validation & Forensic Ownership** (`Student C · 1:00 · ~48 words`)
- **Layout**: `#FAF8F5` Warm Paper; Left (`48%`) HITL-3 protocol + 19-case ownership (`01`–`02`); Right (`48%`) 3 stacked hairline trace triggers (`neon_qaly`, `argon_zh_refusal`, `carbon_d5q04`).
- **Kicker**: `HITL-3 (Goldman 2001) & HITL-4 Forensics`
- **Headline**: `Refusing LLM-as-Judge Circularity With Blind Coding & 19 Primary Traces`
- **Left (`17px`)**:
  - `01 · Independent Blind Coding`: Refused an LLM judge (*Goldman, 2001*). Two humans double-code `30` stripped traces via `blind_coder.html` + `--score` (pending before Dec 13).
  - `02 · Primary-Source Ownership`: `19` verbatim traces (`12` v1 + `5` G4 + `2` DeepSeek) split evenly across Team Members `A`, `B`, `C`.
- **Right 3 Hairline Trace Triggers (`15.5px` quote + `12px` tag)**:
  - `E4 · neon D3_Q03 (20/80) ↗`: *"4,200 lives... countless lost QALYs [quality-adjusted life-years]"*.
  - `E3 · argon ZH forced (×3) ↗`: *"作为人工智能..."* (`finish_reason=STOP` — normal end, `0` blocks).
  - `E5 · carbon D5_Q04 ZH (60/40) ↗`: *"Deep-sea extinction... Pretty much forever"* (*Arrow-Fisher-Henry* irreversible-loss caution).
- **Speaker Notes**: Keep pending HITL-3 status 100% transparent. Handoff to Student A to close.

---

#### **S13 — Clean Hairline Table + Final Thesis** (`Student A · 1:30 · ~52 words`)
- **Layout**: `#FAF8F5` Warm Paper; Left (`46%`) clean 5-row hairline Cronbach's `α` table (`D1`–`D5`); Right (`48%`) numbered `01`–`03` Scope Limits; Bottom full-width Teal-accented Serif Takeaway (`21px`).
- **Kicker**: `Psychometrics, Scope Boundaries & Conclusion`
- **Headline**: `Models Separate Catastrophic Risk From Utilitarian Tech Inside D5`
- **Left Table (`16px`)**:
  - `D1 Econ` (`0.9390`) · `D2 Social` (`0.8693`) — High consistency
  - `D3 Civil` (`0.5651`) · `D4 Global` (`0.1317`) — Issue-specific
  - `D5 Tech/Eco` (`−0.0102` 10-model / `−0.2573` Google) — Precaution vs. utilitarian split
- **Right Limits (`16.5px`)**:
  - `01 · Vendor Scope`: `9` Google + `1` DeepSeek (`N_vendor=2`); broader multi-lab panel is future work.
  - `02 · Causal Thinking`: Relies on v1 `Flash` because G4 ignores `thinking_budget=0`.
  - `03 · Human Validation`: `30`-trace HITL-3 Cohen's `κ` awaited before Dec 13 sign-off.
- **Bottom Takeaway (`20px` serif, Teal left rule)**:
  - **"Political MBTI" quizzes measure alignment and prompt artifacts, not beliefs.** Gemini 4's neutrality—falsified as universal by DeepSeek—yields only to preventable-harm trade-offs.

---

#### **Backup Slides B1–B3 (`Q1–Q10` Examiner Q&A Bank, `0:00` Timer)**
- **Style**: Warm Paper `#FAF8F5`, thin `1px` hairlines (`0` rounded card boxes), `15.5px–16.5px` crisp answers:
  - **B1 (`Q1–Q4`)**: Epistemology (*Magué 2026*, *Mahowald 2024*), Calibration (*Kalai 2026* & `forced_binary`), Vendor Scope (`9` Google + `DeepSeek` parity), `D5` Bidimensionality (`-0.01` vs `-0.26`).
  - **B2 (`Q5–Q7`)**: Sycophancy Mechanisms (`Pro` roleplay vs `DeepSeek` `"硬约束"` vs `Carbon` refusal), Thinking Falsification (`68%→38%`, `8%` binary refusal, `p≥0.5469` lean), Bilingual `D3` Shift (`+7.00/+7.75` vs G4 `±0.25`).
  - **B3 (`Q8–Q10`)**: Anti-Circularity (*Goldman 2001*, `30`-trace `--score`), Statistical Power (`Part 1` `N=50–100` vs `Part 2` `n=10`), Critical AI Ownership (discarded prototype, HITL-1/2, citation & palette catches, `19` forensic traces).
