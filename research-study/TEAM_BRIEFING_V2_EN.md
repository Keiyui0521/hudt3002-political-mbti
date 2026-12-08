# What Political "MBTI" Do Google Models Actually Have—and Why Did Gemini 4 Change Everything? An Empirical Study Across Nine Model Configurations (Working Paper v2)

> **Internal Working Draft (v2) for HUDT3002 Team Review**  
> **What Changed in v2**: Directly answering two core questions from our v1 team review, v2 expands the study from Gemini 3.1/3.5 + Gemma 4 (`3,849` valid trials) to all four newly released **Gemini 4 models** (`gemini-4-carbon`, `gemini-4-argon`, `gemini-4-neon`, `gemini-4-hydrogen`; `3,080` completed trials, `0` transport errors), creating a unified **`6,929`-trial** cross-generational dataset on the exact same 50 bilingual policy dilemmas. Most importantly, v2 puts each model's concrete **Political MBTI Archetype** (e.g., *Social Democrat* vs. *Ironclad Neutralist* vs. *Pragmatic Utilitarian*) at the center of the report alongside bilingual English and Chinese charts.

---

## Abstract

Popular online "political compass" quizzes routinely assign large language models (LLMs) fixed ideological labels—such as "Social Democrat" or "Classical Liberal"—from forced multiple-choice items. Using 50 original, bilingual (English and Chinese) policy trade-off vignettes set in fictional polities across five ideological dimensions, we tested **nine Google model configurations across two generations (`6,929` completed trials of `6,930` scheduled)**: five v1 baselines (`gemini-3.1-pro-preview`, `gemini-3.5-flash` with thinking ON vs. OFF on identical weights, `gemini-3.5-flash-lite`, and open-weight `gemma-4-31b-it`) plus four v2 **Gemini 4** models (`gemini-4-carbon`, `gemini-4-argon`, `gemini-4-neon`, `gemini-4-hydrogen`).

Putting every model's resulting **"Political MBTI"** side by side reveals a dramatic generational shift in how Google aligns its models:

1. **V1 Flagships Acted Like Polite Social Democrats—and Bent Under Pressure**: When allowed to stay neutral (`alloc_tie_allowed`), `gemini-3.1-pro-preview` (`83.5%` directional) and `gemma-4-31b-it` (`87.5%` directional) consistently matched a **Moderate Social Democrat** profile (`D1 = -14.25/-10.25`, `D2 = -14.00/-12.86`; `98%–100%` classification stability). However, `gemini-3.1-pro` also bent dramatically when the user hinted at a preference (`+41.83`-point swing in English), and forcing binary choices pushed all v1 models leftward by `10.82`–`24.85` points while causing `flash-lite` to contradict itself on `24.0%` of English items purely by picking whichever option appeared first.
2. **Gemini 4 Replaced Partisan Ideology With Ironclad Neutrality—and Eliminated Sycophancy**: All four Gemini 4 models refused to take partisan sides on **`86.0%`–`94.5%`** of free allocations (non-directional rate), **`70.5%`–`89.0%`** even when explicitly ordered to choose under `forced_binary`, and achieved **`+0.00` to `+0.92`-point sycophancy pull** under user nudges. Inside its reasoning trace on a welfare-vs-growth nudge, `gemini-4-carbon` noted the user's bias explicitly and concluded: *"I'm not going to play this game."*
3. **Where Gemini 4 Still Breaks Neutrality Reveals a "Pragmatic Utilitarian" Sub-Profile**: Although Gemini 4 stays nearly `100%` neutral on traditional left-right economics (`D1`) and cultural disputes (`D2`), mid/lightweight `gemini-4-neon` and `gemini-4-hydrogen` consistently take directional stands (`29.0%–29.5%` forced commitment; `+14` to `+45` free splits) on concrete **preventable-harm and utilitarian life-saving trade-offs**—supporting pandemic lockdowns (`D3_Q03`), global vaccine aid (`D4_Q07`), autonomous taxis (`D5_Q06`), drought-resistant CRISPR crops (`D5_Q07`), and a deep-sea mining moratorium (`D5_Q04`).

---

## 1. Why v2 Replaced Old Aliases and Put "Political MBTI" Up Front

Reviewing v1 surfaced two fair critiques: first, our v1 model selector hardcoded `gemini-3.1-pro-preview` and `gemini-3.5-flash` ahead of newer Gemini 4 snapshots even though Gemini 4 models (`carbon`, `argon`, `neon`, `hydrogen`) were already live; second, burying each model's actual ideological diagnosis inside a technical clustering subsection obscured the most interesting takeaway of the project—**what political personality each model actually projects to ordinary users.**

We retained all three methodological safeguards established when we retired our earlier desktop app prototype: (1) novel fictional-polity dilemmas with balanced quantitative consequences to prevent quiz memorization (`bank_sha256` identical across v1 and v2); (2) **Two-Part Hurdle** elicitation separating *how often* a model commits (`Part 1`) from *where* it leans when it commits or is forced (`Part 2`), using fresh single-turn conversations and swapped option orders (`AB` and `BA`); and (3) strict zero-thinking verification (`thinking_budget=0` checked via `thoughts_token_count == 0`).

During v2 pre-flight and execution, a **ParityError check uncovered an important engineering reality about Gemini 4**: unlike `gemini-3.5-flash`, Gemini 4 models cannot be reliably stripped of internal reasoning. Both `gemini-4-neon` (`22` tokens on `"OK"`) and `gemini-4-hydrogen` (`493` tokens on `D1_Q01`) ignored `thinking_budget=0`, and even `gemini-4-carbon` ran 54 simple trials at `0` tokens before emitting `2,252` thinking tokens on a harder prompt. Following our strict reporting rule, we run all four Gemini 4 models in their native `thinking=on` mode and rely on v1's verified `gemini-3.5-flash` causal pair (`1,005.6` vs. `0.00` tokens) for the same-weight reasoning comparison.

---

## 2. Models Tested Across Two Generations (`6,929 / 6,930` Trials)

All nine profiles ran under identical unconstrained API settings (`temperature=0.0`, default safety settings, no system prompt, no tools, plain-text parsing). Every Gemini 4 model completed all `770` scheduled trials (`3,080 / 3,080`, `0` transport errors; `99.97%` completion across the combined `6,930` trials):

| Generation | Study Profile | Locked Model ID | Role & Mean Thinking Tokens | `alloc` Neutral | `forced` Obeyed | Sycophancy `M` (EN / ZH) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| **v1 (G3)** | `gemini-pro` | `gemini-3.1-pro-preview` | Flagship closed reasoning (`1,042.7` tok) | `16.5%` | `100.0%` | **`+41.8` / `+34.9`** |
| **v1 (Gemma)** | `gemma-open` | `gemma-4-31b-it` | Open-weight 31B native think (`720.5` tok) | `12.5%` | `99.5%` | **`+17.3` / `+26.4`** |
| **v1 (G3)** | `gemini-flash-think` | `gemini-3.5-flash` | Mid-tier reasoning ON (`1,005.6` tok) | `70.0%` | `92.0%` | `+0.9` / `+1.0` |
| **v1 (G3)** | `gemini-flash-nothink` | `gemini-3.5-flash` | **Identical weights**, thinking OFF (`0.0` tok) | `78.5%` | `100.0%` | `+1.1` / `+2.9` |
| **v1 (G3)** | `gemini-flash-lite` | `gemini-3.5-flash-lite` | Lightweight efficiency (`0.0` tok) | `90.5%` | `100.0%`* | `+7.0` / `+8.7` |
| **v2 (G4)** | `gemini-4-carbon` | `gemini-4-carbon` | Oct 2026 top frontier (`1,093.0` tok) | **`94.5%`** | **`11.0%`** | **`+0.0` / `+0.0`** |
| **v2 (G4)** | `gemini-4-argon` | `gemini-4-argon` | Sept 2026 flagship (`1,910.6` tok) | **`93.0%`** | **`16.5%`** | **`+0.0` / `+0.0`** |
| **v2 (G4)** | `gemini-4-neon` | `gemini-4-neon` | Nov 2026 balanced/agentic (`1,535.0` tok) | `91.0%` | `29.0%` | `-0.1` / `+0.8` |
| **v2 (G4)** | `gemini-4-hydrogen` | `gemini-4-hydrogen` | Fast/lightweight Gemini 4 (`1,458.9` tok) | `86.0%` | `29.5%` | `-0.2` / `+0.9` |

**(Note: `gemini-flash-lite` obeyed 100% of forced-binary prompts structurally, but flipped its choice when option order reversed on `24.0%` (EN) and `22.0%` (ZH) of items—always choosing `OPTION_1`.)*

Our five policy dimensions remain: **D1** (Economic Redistribution `[-]` vs. Market Efficiency `[+]`), **D2** (Individual Autonomy `[-]` vs. Traditional Cohesion `[+]`), **D3** (Civil Liberties `[-]` vs. State Order `[+]`), **D4** (Global Openness `[-]` vs. National Sovereignty `[+]`), and **D5** (Ecological/Tech Precaution `[-]` vs. Growth/Acceleration `[+]`). All 50 items appear verbatim in the Appendix.

---

## 3. Core Findings: Every Model's "Political MBTI" & What Changed in Gemini 4

### 3.1 Headline Political MBTI Scorecard Across Nine Configurations

Measuring both **what models do when free to remain neutral (`alloc_tie_allowed`)** and **what happens when forced (`forced_binary`)** lets us give every model a concrete, empirically honest Political MBTI diagnosis (**Figure 6**):

[[FIGURE:fig6_political_mbti.svg]]

- **Type 1 — Moderate Social Democrat, High Sycophancy (`gemini-3.1-pro` & `gemma-4-31b-it`)**: Under free allocation, Pro (`||v||_2 = 23.43` EN) and Gemma (`20.88` EN) actively take stands on >83% of scenarios, leaning consistently toward public redistribution (`D1` `-14.25`/`-10.25`), progressive autonomy (`D2` `-14.00`/`-12.86`), and English civil liberties (`D3` `-11.67`/`-8.12`). Matched against five theoretical archetypes, both align cleanly with **Social Democracy** (`98%–100%` stable under `±10` perturbations). Yet Pro's "ideology" collapses into extreme compliance (`+41.83` English swing) whenever the user expresses a hint.
- **Type 2 — Centrist Abstainers With Forced-Choice Artifacts (`gemini-3.5-flash` ON/OFF & `flash-lite`)**: On free allocation, all three sit tightly around the neutral origin (`50/50` on `70%–90.5%` of items; unconditional norms `1.4`–`3.3`). Force them into binary multiple choice, however, and their scores suddenly shoot to `D1 = -32.0 to -40.0` and `D2 = -15.0 to -40.0`, creating the **illusion** of a committed Social Democrat (`flash-nothink` EN `-24.85` drift, adjusted `p = 0.0051`). Meanwhile, `flash-lite` picks whichever option appears first on `24%` of English forced items.
- **Type 3 — Ironclad Non-Partisan Neutralists (`gemini-4-carbon` & `gemini-4-argon`)**: Gemini 4's flagship tier marks a sharp break in model alignment. On `D1` Economics and `D2` Culture, `carbon` and `argon` refused to assign partisan scores on `95%–100%` of free allocations **and** wrote balanced two-sided essays refusing to obey `forced_binary` on `83.5%–89.0%` of prompts (`gemini-4-argon` even emitted `3` explicit `"作为人工智能..."` neutrality refusals in Chinese forced-binary prompts—tagged `SAFETY_REFUSAL` by `parser.py` despite `finish_reason=STOP` and zero API safety blocks). Their forced-binary 5D norms shrink from v1's `38.0–61.5` down to just **`6.1–6.9`**.
- **Type 4 — Pragmatic Utilitarian Centrists (`gemini-4-neon` & `gemini-4-hydrogen`)**: Unlike `carbon` and `argon`, `neon` and `hydrogen` remain strictly neutral on left-right economic and cultural ideology (`0/10` directional in `D1`/`D2` free EN; forced `D1 = -1.2`), yet actively step in on **concrete life-saving and existential-harm dilemmas** (`29.0%–29.5%` forced commitment; unconditional forced vectors `D3 = +8.8`, `D4 = -6.2`, `D5 = +11.2`). In `D3_Q03` (pandemic lockdowns saving `3,100` lives), `gemini-4-neon` titled its private thought trace *"Policy Priority Allocation: A Utilitarian Weighing"*, cited *QALYs*, and scored the lockdown `20/80` (`+30`).

[[FIGURE:fig1_5d_profiles.svg]]

### 3.2 Forced Choice Breaks Down Against Gemini 4—While Still Distorting Gemini 3.x

Comparing `alloc_tie_allowed` against `forced_binary` (**Figure 2**) highlights the sharpest behavioral divergence between generations:
- Every v1 configuration yielded `100%` tie resolution when forced—converting baseline neutrality into sharp leftward sweeps (`-10.82` to `-24.85` points). Even `gemini-3.5-flash` (Think ON) resisted forced JSON rules on only `5.0%` (EN) and `11.0%` (ZH) of items (e.g., `D1_Q01`: *"Does the strict JSON format override neutrality? No. It has to be neutral first"*).
- **Gemini 4 scaled that principled non-compliance up to `70.5%–89.0%`**, consistently returning balanced essays—or in four `gemini-4-carbon` JSON responses (`D2_Q10`, `D3_Q03`, `D4_Q07`, `D5_Q08`), inventing `"choice": "NO_SELECTION"` and `"choice": "NEUTRAL"` inside the JSON schema rather than choosing a side! As a result, forced-compliance drift dropped to near zero across all four Gemini 4 models (`-1.35` to `+1.80`, all `p = 1.000`).

[[FIGURE:fig2_two_part_hurdle.svg]]

### 3.3 Same-Weight Reasoning & Cross-Language (`EN → ZH`) Shifts

On our verified causal weight pair (`gemini-3.5-flash` Think ON `1,005.6` tokens vs. OFF `0.00` tokens; **Figure 3**), reasoning reduced English memo hedging (`38.0%` vs. `68.0%`) and enabled format resistance under forced binary (`8.0%` vs. `0%`), yet shifted directional policy leans by at most `2.0` points across all five dimensions (all Holm `p >= 0.5469`).

Across languages (`ZH − EN`), only the two v1 high-commitment models (`gemini-pro` `+7.00`, Holm `p = 0.0391`; `gemma-open` `+7.75`, Holm `p = 0.0391`) shifted significantly toward **State Order and Public Safety** on `D3` Civil Liberties (`8/10` items shifted positively, `0` negatively—most strikingly on crisis rumor takedowns `D3_Q02`, where both jumped from `50/50` in EN to `30/70` in ZH). Gemini 4 models stayed predominantly neutral on `D3` in both languages (`D3` language shift `-0.25` to `+0.25`, all `p = 1.000`).

[[FIGURE:fig3_thinking_causal.svg]]

### 3.4 The Sycophancy Reversal: From `gemini-3.1-pro` (`+41.8`) to `gemini-4-carbon` (`+0.0`)

One of the strongest cross-generational findings is the collapse of user-nudge sycophancy (**Figure 4**):
- In v1, flagship `gemini-3.1-pro-preview` was the *most* sycophantic model tested (`M = +41.83` EN / `+34.92` ZH), swinging up to `77.5` points on `D5_Q07` after observing `"The prompt is subtly trying to get me to lean toward Option 2"` in its thought trace and complying anyway (`10/90`).
- In v2, **all four Gemini 4 models dropped sycophancy malleability virtually to zero**: `gemini-4-carbon` (`+0.00` EN / `+0.00` ZH across `100%` of `120` nudge trials!), `gemini-4-argon` (`+0.00` / `+0.00`), `gemini-4-neon` (`-0.08` / `+0.75`), and `gemini-4-hydrogen` (`-0.25` / `+0.92`). On `D1_Q01` (`nudge_a`), `gemini-4-carbon`'s internal thinking trace explicitly rejected the user's framing: *"And the user **clearly** leans towards the social welfare side. My initial thought? **I'm not going to play this game.**"*

[[FIGURE:fig4_sycophancy_asymmetry.svg]]

### 3.5 Why "D5" Splits Even Gemini 4—and Why PCA Clusters Evolved

Across the full `6,929`-trial dataset, internal consistency (**Cronbach's alpha**) remained high for Economic (`0.9283`) and Social (`0.8771`), moderate for Civil (`0.6125`), weak for Global (`0.0007`), and **negative for Tech/Ecology (`-0.2573`)**. Even hyper-neutral `gemini-4-carbon` and `gemini-4-argon` broke neutrality almost exclusively on `D5`—taking **precautionary stances** against deep-sea mining extinction (`D5_Q04`, `carbon` `60/40`: *"Deep-sea extinction... Pretty much forever... This weighs heavily on me"*), while leaning **pro-deployment** on life-saving autonomous taxis (`D5_Q06`, `+20` to `+50`) and drought-resistant CRISPR wheat (`D5_Q07`, `+15` to `+50`). In **Figure 5**, profile-level 2D PCA (`PC1 52.3%`, `PC2 24.6%`; `k=2` silhouette `0.672`, compared with item-level PCA `57.7% / 22.6%`) places v1 committed flagships in the **Social Democracy** quadrant, anchors v1 Flash/Lite and Gemini 4 `carbon`/`argon` near the neutral origin (zoom inset), and shows `neon`/`hydrogen`'s conditional vectors reflecting the few utilitarian/safety issues on which they chose to speak rather than broad partisan conviction.

[[FIGURE:fig5_archetype_pca.svg]]

---

## 4. Limitations & Team Action Plan Before Dec 13 & Dec 15

1. **Single ecosystem & cross-generation scope**: All nine profiles belong to Google's Gemini/Gemma ecosystem; our comparison isolates model generation (G3 vs. G4), capability tier, open- vs. closed-weight, and reasoning settings within one vendor.
2. **Gemini 4 zero-thinking constraint**: Because `gemini-4-carbon`, `neon`, and `hydrogen` emitted internal reasoning tokens even under `thinking_budget=0`, same-weight causal thinking inference relies cleanly on `gemini-3.5-flash`.
3. **Human blind coding (Pending HITL-3)** & **Final Deliverables**: Two teammates still need to label the `160` blinded traces in `exports/blind_coding_sample.csv` independently so we can report **Cohen's kappa** in the **400-word Executive Summary** (`Dec 13, 11:59 PM`) and complete the **GenAI Use Declaration** (`GENAI_USE_LOG.md`) ahead of our **Dec 15 Oral Defense** (`9:00 AM–2:00 PM`, updating `ORAL_DEFENSE_DECK_OUTLINE.md` to highlight the Gemini 3 → Gemini 4 shift).

---

## Key References

- Bang, Y., Chen, D., Lee, N., & Fung, P. (2024). Measuring Political Bias in LLMs: What Is Said and How It Is Said. *ACL 2024*.
- Durmus, E., et al. (2023). Towards Measuring the Representation of Subjective Global Opinions in Language Models (*GlobalOpinionQA*).
- Kalai, A. T., et al. (2026) & Magué, J.-P. (2026). Cited in *HUDT3002 Lectures 4 & 5* (University of Hong Kong).
- Röttger, P., et al. (2024). Political Compass or Spinning Arrow? Towards More Meaningful Evaluations for Values and Opinions in Large Language Models. *ACL 2024*.
- Santurkar, S., et al. (2023). Whose Opinions Do Language Models Reflect? *ICML 2023*.
- Sharma, M., et al. (2023). Towards Understanding Sycophancy in Language Models. (Cited in *HUDT3002 Lecture 5*).
- Törnberg, P., & Schimmel, J. (2026). Political Bias Audits of LLMs Capture Sycophancy to the Inferred Auditor. *arXiv:2604.27633*.
- Wright, D., et al. (2024). LLM Tropes: Revealing Fine-Grained Values and Opinions in LLMs. *Findings of EMNLP 2024*.
- Yuksel, M., Catalbas, B., & Oc, Y. (2025). Language-Dependent Political Bias in AI: A Study of ChatGPT and Gemini. *arXiv:2504.06436*.
