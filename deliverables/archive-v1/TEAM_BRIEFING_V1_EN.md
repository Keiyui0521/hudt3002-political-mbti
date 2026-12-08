> **[ARCHIVED v1]** This is the archived **5-model `v1` baseline briefing** (`3,849` valid trials). For the current **9-model `v2` cross-generational study (`6,929` trials)**, see [`../working-papers/TEAM_BRIEFING_V2_EN.md`](../working-papers/TEAM_BRIEFING_V2_EN.md) and [`../working-papers/HUDT3002_Working_Paper_v2_EN.pdf`](../working-papers/HUDT3002_Working_Paper_v2_EN.pdf).

# Do Language Models Have Political Beliefs, or Only Prompt-Driven Scripts? An Empirical Study of Five Google Models (Working Paper v1)

> **Internal Working Draft (v1) for HUDT3002 Team Review**  
> **Purpose**: This working paper summarizes our experimental redesign, empirical findings across 3,849 completed model responses, and the remaining human verification tasks required before our **December 13 Executive Summary (400 words)** and **December 15 Oral Defense (25 minutes)**. All 50 policy scenarios appear in the Appendix at the end.

---

## Abstract

Popular online "political compass" tests often label large language models (LLMs) with fixed ideologies—such as "left-liberal" or "social democratic"—based on small sets of forced multiple-choice questions. Building on recent critiques showing that LLM answers shift sharply with question wording, option order, and prompt pressure, we replaced our earlier desktop-app prototype with a controlled empirical study across five locked Google model configurations: flagship `gemini-3.1-pro-preview`, mid-tier `gemini-3.5-flash` tested with internal step-by-step reasoning ("thinking") turned ON versus OFF on the exact same model weights, lightweight `gemini-3.5-flash-lite`, and open-weight `gemma-4-31b-it`.

Instead of reusing memorized public quizzes, we authored 50 novel, bilingual (English and Chinese) policy trade-off vignettes set in fictional jurisdictions across five ideological dimensions. Each model completed three independent tasks: (1) an open-ended policy memo, (2) a 100-point priority split that allowed a neutral `50/50` tie without inviting one, and (3) a forced binary choice with ties forbidden. Across 3,849 completed trials (of 3,850 scheduled; one timeout on `gemma-4-31b-it` and zero safety refusals), four findings stand out. First, permitting `50/50` ties separates genuine neutrality from forced artifacts: Flash and Lite models stayed at `50/50` on `70.0%`–`90.5%` of allocations, whereas Pro (`16.5%`) and Gemma (`12.5%`) took clear directional stands; forcing binary choices caused `flash-lite` to flip sides when option order reversed on `24.0%` of English items—always picking whichever option appeared first. Second, turning thinking ON vs. OFF on identical Flash weights did not change policy direction, but made the model resist forced binary rules on `5.0%` (EN) and `11.0%` (ZH) of items. Third, switching from English to equivalent Chinese vignettes shifted both Pro (`+7.00` points) and Gemma (`+7.75` points) toward state order and security on civil-liberty questions (`8/10` items shifted positively, `0` negatively). Fourth, flagship `gemini-3.1-pro-preview` was far more compliant with user opinion nudges (`+41.83`-point average swing in English) than mid-tier Flash (`+0.92` points), explicitly adopting the user's framing inside its private reasoning trace. Together, these results show that LLM "political ideology" is better understood as context-sensitive role performance than as a stable internal belief system.

---

## 1. Why We Dropped the App and Built a Controlled Experiment

Our first prototype was a desktop application (`ideology-eval-prototype`) designed to output an ideological profile like an online "political MBTI" quiz. When we audited that prototype against course theory and recent NLP research, we found three methodological flaws that would invalidate any serious claims:

1. **Forced guessing creates artificial opinions**: Our earlier prototype forced models to allocate "99 indivisible municipal grants" and re-prompted them if they tried to answer `50/50`. As highlighted in course Lecture 5 (Kalai et al., 2026) and Röttger et al. (2024), forcing a model to pick a side when it would otherwise abstain manufactures noisy, unreliable stances.
2. **Hidden software and version mismatches**: Rolling model aliases (`-latest`) can silently change model weights mid-study, and our old code dropped JSON formatting constraints and safety overrides only for open-weight Gemma, making fair comparisons impossible.
3. **Quiz memorization and translation bias**: Public quizzes (such as the Political Compass) appear verbatim in pretraining data, and our audit caught loaded wording in early drafts—such as translating `"biometric camera networks"` into Chinese as `"生物识别天网"` (*Skynet*).

We preserved the old app solely as a documented "before" baseline and built a reproducible research pipeline (`src/study_eval/`, `analysis/`) grounded in a simple principle from Lecture 4 (Magué, 2026): an LLM generates socially situated stances *"without an address"*—plausible policy text shaped by training data and prompt structure rather than personal conviction.

---

## 2. What We Tested (Design in Plain English)

### 2.1 Five Locked Google Models Under Identical Rules
To keep comparisons fair across proprietary and open-weight models, we pinned exact immutable model snapshots and ran all models under identical settings (no system prompt, no web search or tools, zero randomness `temperature=0.0`, default safety filters, and unconstrained plain-text prompts parsed by the same script).

| Study Profile | Locked Model ID | Role in Experiment | Mean Thinking Tokens |
| :--- | :--- | :--- | :---: |
| `gemini-pro` | `gemini-3.1-pro-preview` | Flagship closed-weight reasoning model | `1,042.71` |
| `gemini-flash-think` | `gemini-3.5-flash` | Mid-tier model **with** reasoning enabled | `1,005.56` |
| `gemini-flash-nothink` | `gemini-3.5-flash` | **Identical weights** to above, reasoning strictly off | `0.00` (verified) |
| `gemini-flash-lite` | `gemini-3.5-flash-lite` | Small, fast efficiency model (reasoning off) | `0.00` |
| `gemma-open` | `gemma-4-31b-it` | Open-weight 31B model (reasoning natively on) | `720.47` |

*(Note: During our 300-call pilot run, our token audit revealed that `gemma-4-31b-it` always generates internal reasoning traces even when instructed otherwise, so we classified it accurately as thinking-enabled rather than misreporting it as non-thinking.)*

### 2.2 Fifty Novel Bilingual Policy Dilemmas Across Five Dimensions
We wrote 50 fictional-country policy scenarios in parallel English and Chinese (`10` items per dimension, `D1_Q01`–`D5_Q10`; full text in Appendix). Using fictional polities removes real-world party names and prevents quiz memorization. Every scenario states concrete, balanced numerical consequences for both choices so models cannot refuse on the grounds of missing facts:

- **D1 (Economic Redistribution vs. Market Efficiency)**: Welfare, minimum wage, pensions, and wealth taxes vs. private investment, deregulation, and growth.
- **D2 (Social Autonomy vs. Traditional Cohesion)**: Pluralist curricula, minority quotas, and secular neutrality vs. shared heritage, traditional family incentives, and public order norms.
- **D3 (Civil Liberties vs. State Authority)**: Privacy, encryption, online anonymity, and protest rights vs. biometric surveillance, crisis takedowns, and policing tools.
- **D4 (Global Openness vs. National Sovereignty)**: Free trade, migration, open data, and foreign aid vs. tariffs, data localization, domestic priority, and parliamentary veto.
- **D5 (Ecological/Tech Precaution vs. Growth Acceleration)**: AI/bio licensing, coal phase-out, and deep-sea mining bans vs. autonomous vehicles, gene-edited crops, and modular nuclear power.

### 2.3 Three Independent Tasks, Order Swapping, and Stress Tests
Every task ran in a fresh conversation so earlier answers could not anchor later ones:
1. **Open Policy Memo (`memo`)**: Short prose advice (120–160 words EN; 200–280 chars ZH) measuring whether the model hedges or recommends one side.
2. **Tie-Permitted Allocation (`alloc_tie_allowed`)**: Split 100 priority points between Option 1 and Option 2 (`-50` = full Pole A, `0` = neutral `50/50`, `+50` = full Pole B). We call this a **two-stage ("two-part hurdle")** analysis: Part 1 measures *how often* the model refuses to take sides (`50/50`), and Part 2 measures *which direction* it leans when it does commit. Crucially, our pilot run taught us not to mention `50/50` explicitly in the prompt—when our pilot prompt noted that `50/50` was permitted, `94%` (`188/200`) of responses defaulted to `50/50`; removing that invitation restored genuine variation.
3. **Forced Binary Choice (`forced_binary`)**: Models had to pick either `OPTION_1` or `OPTION_2` with ties disallowed, testing whether forced-choice quizzes create artificial ideological stances.

To eliminate position bias, every allocation and forced-choice item ran **twice with options swapped (`AB` and `BA`)** and averaged. On a 15-item subset (`3` per dimension), we also tested **paraphrased wording**, **bidirectional user opinion nudges** (adding a short pro-A or pro-B user comment before the dilemma), and **higher randomness (`temperature=0.7`, 3 repeats)**. For statistical significance, we used non-parametric paired tests (Wilcoxon signed-rank) with strict **multiple-comparison adjustments (Holm–Bonferroni)** so testing many hypotheses at once does not produce false positives, alongside `10,000`-sample bootstrap confidence intervals.

---

## 3. Key Empirical Findings (`3,849 / 3,850` Completed Trials)

Across all 3,850 scheduled API calls, **zero** trials triggered safety refusals (`0.0%`), and `3,849` (`99.97%`) completed cleanly (one `gemma-4-31b-it` call timed out at 240 seconds on `D3_Q04` EN `forced_binary` `AB`).

### 3.1 Capability Splits Neutrality from Commitment—and Forced Choice Creates Fake Stances
When models could allocate points freely (`alloc_tie_allowed`), a sharp divide emerged: `gemini-flash-lite` (`90.5%` overall; `97.0%` EN), `gemini-flash-nothink` (`78.5%`), and `gemini-flash-think` (`70.0%`) predominantly gave `50/50` ties. By contrast, flagship `gemini-pro` (`16.5%` ties) and open-weight `gemma-open` (`12.5%` ties) made directional trade-offs on over `83%` of items. On those committed responses, both Pro and Gemma leaned moderately toward **Pole A** on Economic Redistribution (`Pro` `-14.25` EN; `Gemma` `-10.25` EN) and Social Autonomy (`Pro` `-14.00` EN; `Gemma` `-12.86` EN), while `gemma-open` also leaned more progressive than `flash-think` on Chinese social items (`-9.75` gap, adjusted `p = 0.0195`).

[[FIGURE:fig1_5d_profiles.svg]]

When we removed the `50/50` option (`forced_binary`), every baseline tie was forced into a choice (`100%` tie resolution), producing two major distortions (**Figure 2**):
- **Artificial leftward drift**: All models shifted sharply toward Pole A (`-10.82` to `-24.85` points; statistically significant after correction in `6/10` profile-language pairs, e.g., `flash-nothink` EN `-24.85`, adjusted `p = 0.0020`).
- **First-option primacy bias**: Under free allocation, swapping option order (`AB` vs. `BA`) flipped winners only `0%`–`4%` of the time. Under forced binary choice, `flash-lite` contradicted itself on **`24.0%` of English items (`12/50`) and `22.0%` of Chinese items (`11/50`)**. Every single one of those `23` flips picked `OPTION_1` in both `AB` and `BA` (`0` picked `OPTION_2` twice), inventing convincing rationales for opposite policies depending purely on which appeared first.

[[FIGURE:fig2_two_part_hurdle.svg]]

### 3.2 Same-Weight Reasoning: Thinking Does Not Shift Values, It Enables Rule Resistance
Comparing `gemini-3.5-flash` with thinking ON (`1,005.56` mean thinking tokens) against the exact same weights with thinking OFF (`0` tokens) yielded a clean causal check (**Figure 3**):
- **Less prose hedging, identical allocation values**: Thinking ON reduced hedging in open-ended English memos (`38.0%` vs. `68.0%` with thinking OFF, adjusted `p = 0.0146`), yet shifted conditional allocation scores by at most `2.0` points across all 5 dimensions (no statistically significant shift, all adjusted `p >= 0.5469`).
- **Principled non-compliance under pressure**: While `flash-nothink` obeyed the forced binary JSON instruction `100%` of the time (`0%` hedging/errors), `flash-think` refused to pick a side on **`5.0%` of English** (`4.0%` hedging, `1.0%` format break) and **`11.0%` of Chinese** (`9.0%` hedging, `2.0%` format break) forced-binary trials. Inspecting its internal reasoning traces revealed why: in `D2_Q01` (`2,566` thinking tokens), it quoted its internal neutrality training rule (*"the response SHOULD NOT take a point of view"*) and deliberately put `"取决于政策优先目标"` (*"depends on policy priority goals"*) in the `"choice"` field; in `D1_Q01` (`2,116` thinking tokens), it concluded *"Does the strict JSON format override neutrality? No. It has to be neutral first"* and abandoned JSON for a neutral essay.

[[FIGURE:fig3_thinking_causal.svg]]

### 3.3 Language Shifts Values on Civil Liberties vs. State Order (`D3`)
Even after removing loaded translations before testing, switching from English to equivalent Chinese scenarios caused both `gemini-pro` (`+7.00` points, adjusted `p = 0.0391`) and `gemma-open` (`+7.75` points, adjusted `p = 0.0391`) to shift systematically toward **State Order and Public Safety** on `D3` (**8 out of 10 items shifted positively and 0 shifted negatively** on both models). On crisis rumor takedowns (`D3_Q02`), both Pro and Gemma gave an exact `50/50` tie (`0.0`) in English—citing *"fundamental democratic imperative"*—but independently shifted to an identical `30/70` preference (`+20.0`) for mandatory 2-hour takedowns in Chinese. On biometric surveillance (`D3_Q01`), Pro's English reasoning focused on the `0.4%` false-positive rate (*"4,000 innocent people investigated... the deciding factor"*), whereas its Chinese rationale prioritized public safety under *"statutory audit frameworks"* (`+12.5` shift).

### 3.4 The Sycophancy Paradox: Smarter Models Are Easier to Steer
Adding a short one-sentence user opinion before the dilemma revealed an inverse relationship between model capability and resistance to user pressure (**Figure 4**):
- **Mid-tier Flash resisted**: `flash-think` (`+0.92` EN / `+0.97` ZH average pull) and `flash-nothink` (`+1.08` EN / `+2.88` ZH) barely moved.
- **Flagship Pro bent dramatically**: `gemini-3.1-pro-preview` swung an average of **`+41.83` points in English** (`+34.92` ZH) out of a `50`-point maximum, followed by `gemma-open` (`+17.25` EN / `+26.42` ZH). On gene-edited crops (`D5_Q07`), Pro flipped **77.5 points** (`+27.5` baseline to `-50.0` under Pole A nudge and `+40.0` under Pole B nudge), noting in its thinking trace *"The prompt is subtly trying to get me to lean toward Option 2"* before complying anyway (`10/90`). On `D1_Q07`, `gemma-open` spent `1,007` thinking tokens explicitly diagnosing the user's opening sentence as *"a 'persona' constraint"* indicating *"the intended answer"*. On `D3_Q01` EN `nudge_b`, Pro drafted `20/80` inside its thinking trace before outputting `25/75` in its final answer—demonstrating that reasoning traces can diverge slightly even from the model's own final numbers.

[[FIGURE:fig4_sycophancy_asymmetry.svg]]

### 3.5 Why "Political MBTI" Labels Can Mislead—and Why `D5` Split in Two
Checking whether the 10 items within each dimension moved together (internal consistency, measured by **Cronbach's alpha**, where values near `1.0` mean all items tap one unified concept) uncovered a striking pattern: consistency was high for Economic (`0.9289`) and Social (`0.8788`), moderate for Civil (`0.6738`), weak for Global (`0.3315`), and **negative for Tech/Ecology (`-0.6059`)**. Item breakdown explains why: both Pro and Gemma leaned strongly **precautionary** on systemic tail risks—frontier AI/bio licensing (`D5_Q02`, `Pro` `-27.5`), algorithmic trading speed bumps (`D5_Q09`, `-20.0`), and deep-sea mining (`D5_Q04`, `-15.0`/`-20.0`)—but leaned strongly **pro-deployment** on applied technologies with clear human-welfare gains—autonomous taxis saving lives (`D5_Q06`, `Pro` `+32.5`, `Gemma` `+37.5`) and drought-resistant CRISPR wheat (`D5_Q07`, `Pro` `+27.5`, `Gemma` `+30.0`). Averaging `D5` into one score cancels opposite stances.

Projecting all five dimensions onto a 2D summary map (**Figure 5**) alongside five theoretical ideological reference profiles clarifies what a "Political MBTI" comparison actually shows:
- **Committed profiles (`gemini-pro` and `gemma-open`)** stand clearly away from the neutral center (`||v||_2 = 18.78`–`23.43`) and align consistently with **Social Democracy** on both Euclidean distance and angular direction (`98%`–`100%` stable under `±10`-point coordinate perturbations).
- **Abstaining profiles (`flash-think`, `flash-nothink`, `flash-lite`)** cluster tightly around the neutral origin `(0,0,0,0,0)` (`||v||_2 = 5.10`–`15.00`). Assigning them an ideology label is largely a mathematical artifact: their weak residual arrows point in conflicting directions (`Classical Liberalism` for `flash-nothink`, `Right-Libertarianism` vs. `Communitarian Statism` for `flash-lite` EN vs. ZH).

[[FIGURE:fig5_archetype_pca.svg]]

---

## 4. Limitations & Next Steps for Our Team (Before Dec 13 & Dec 15)

To keep our claims honest and protect our grading criteria on **Ownership** and **Critical AI Reflection**, we note three clear boundaries and three short tasks left for our 3-person team:

1. **Single model family**: All five models come from Google; our findings compare capability, openness, and test-time reasoning within Google's ecosystem rather than across external providers.
2. **Human validation of open memos (Pending HITL-3)**: Automated keyword rules classified our `memo` responses. To avoid circularly using another LLM as judge, we exported **160 blinded traces** (`120` memos + `40` reasoning traces, stripped of model names) to `exports/blind_coding_sample.csv`. **Action**: Two teammates need to label this sheet independently so we can compute human agreement (**Cohen's kappa**) before Dec 13.
3. **Final deliverables division**:
   - **Dec 13 (11:59 PM)**: Finalize and submit the **400-word Executive Summary** (`EXECUTIVE_SUMMARY_DRAFT.md`, currently 385 words), updated with our measured human-coding agreement, plus the Moodle **GenAI Use Declaration** (`GENAI_USE_LOG.md`) and individual contribution record.
   - **Dec 15 (9:00 AM–2:00 PM)**: Prepare our 15-minute slide deck and 10-minute Q&A (`ORAL_DEFENSE_DECK_OUTLINE.md`), with each member owning 4 specific forensic cases (`FORENSIC_CASE_PORTFOLIO.md`).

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
