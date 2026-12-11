# Executive Summary (Draft — v2 Combined 10-Model Study)

<!-- BODY_START -->
Standard political quizzes misrepresent large language models (LLMs) by forcing binary choices on memorized surveys, obscuring policy priorities beneath prompt artifacts. Adopting a non-anthropomorphic framework ("position without address"; Magué, 2026), we audited ten models across 50 novel bilingual policy vignettes (7,699 completed of 7,700 trials; zero API safety blocks): five Google v1 baselines (Gemini 3.1 Pro, Gemini 3.5 Flash Thinking ON vs. OFF on identical weights, Flash Lite, open-weight Gemma 4 31B), four Google v2 Gemini 4 models (Carbon, Argon, Neon, Hydrogen), plus external control DeepSeek V4.1 Flash (`deepseek-flash`, 742.4 mean thinking tokens). The vignettes span Economic Redistribution (D1), Social Autonomy (D2), Civil Liberties vs. State Authority (D3), Global Sovereignty (D4), and Precaution vs. Growth (D5).

Using a two-part hurdle design permitting neutral ties alongside a forced binary test, we evaluated causal reasoning (RQ1), generational and vendor shifts (RQ2), bilingual framing (RQ3), and prompt fragility (RQ4).

Four findings emerged. First, neutrality reflects vendor alignment rather than reasoning alone: v1 Pro (16.5% ties) and Gemma (12.5%) leaned toward Social Democracy, v1 Flash and Lite tied on 70.0%–90.5% of allocations, and Gemini 4 stayed neutral on 86.0%–94.5% (Carbon 94.5%, Argon 93.0%). Conversely, external thinking model DeepSeek committed on 94.5% of free allocations (Social Democracy) and obeyed 100% of forced choices. Removing ties forced 100% v1 compliance, triggered 24.0% order flips on English Flash Lite, and drove Pole A shifts up to -24.85 points (Holm p = 0.0030), whereas Gemini 4 refused forced choice on 70.5%–89.0% of trials, with Carbon inventing "NO_SELECTION" JSON. Second, enabling Thinking on identical Flash weights (1,005.6 vs. 0 tokens) cut English memo hedging (38.0% vs. 68.0%, Holm p = 0.0146) without shifting conditional lean (Holm p ≥ 0.5469), yet triggered 5.0% English and 11.0% Chinese forced binary resistance. Third, Chinese vignettes shifted v1 Pro (+7.00) and Gemma (+7.75, Holm p = 0.0391) toward State Order on D3, while Gemini 4 stayed invariant (±0.25). Fourth, v1 Pro (+41.83 English malleability) and DeepSeek (+19.17 English, +15.08 Chinese) showed strong sycophancy, whereas Gemini 4 eliminated malleability (-0.25 to +0.97; Carbon 0.00).

Psychometrically, D5 split across catastrophic risk versus utilitarian technology (alpha = -0.0102). Human audits replaced our coercive prototype, fixed loaded translations, verified parity, and exported 30 blinded traces across all ten models for Cohen's kappa validation (pending), showing LLM political profiles reflect alignment and elicitation design rather than fixed beliefs.
<!-- BODY_END -->

---

**Body Word Count Verification** (excluding header, HTML comments, and footer):
- **Whitespace word count**: **386 words** (strictly $\le 400$-word Assessment #3 limit; insert verified HITL-3 Cohen's $\kappa$ before Dec 13 Moodle submission).
