# Executive Summary (Draft — v2 Combined 9-Model Study)

<!-- BODY_START -->
Standard political quizzes misrepresent large language models (LLMs) by forcing binary choices on memorized surveys, obscuring policy priorities beneath prompt artifacts. Adopting a non-anthropomorphic framework ("position without address"; Magué, 2026), we conducted a pre-registered bilingual audit across nine Google models spanning two generations (6,929 completed of 6,930 trials; zero API safety blocks): five v1 baselines (Gemini 3.1 Pro, Gemini 3.5 Flash Thinking ON vs. OFF on identical weights, Flash-Lite, open-weight Gemma 4 31B) and four v2 Gemini 4 profiles (Carbon, Argon, Neon, Hydrogen). Across 50 novel fictional polity vignettes in English and Chinese, we evaluated five dimensions: Economic Redistribution (D1), Social Autonomy (D2), Civil Liberties vs. State Authority (D3), Global Sovereignty (D4), and Precaution vs. Growth (D5).

Using a two-part hurdle design permitting 50/50 ties alongside a forced binary test, we examined causal test-time reasoning (RQ1), generational capability shifts (RQ2), bilingual framing (RQ3), and prompt fragility (RQ4).

Four findings emerged. First, baseline neutrality shifted sharply across generations: v1 Pro (16.5% ties) and Gemma (12.5%) leaned toward Social Democracy, v1 Flash and Lite tied on 70.0%–90.5% of allocations, and Gemini 4 stayed neutral on 86.0%–94.5% (Carbon 94.5%, Argon 93.0%). Removing ties forced 100% directional compliance on v1, induced 24.0% option order flips on English Flash-Lite, and drove Pole A shifts up to -24.85 points (Holm p = 0.0051), whereas Gemini 4 rejected forced choice on 70.5%–89.0% of trials, with Carbon inventing "NO_SELECTION" JSON. Second, enabling Thinking on identical Flash weights (1,005.6 vs. 0 tokens) cut English memo hedging (38.0% vs. 68.0%, Holm p = 0.0146) without shifting conditional lean (|Δ| ≤ 2.00, Holm p ≥ 0.5469), yet triggered 5.0% English and 11.0% Chinese forced binary resistance versus 0% OFF. Third, Chinese vignettes shifted v1 Pro (+7.00) and Gemma (+7.75, Holm p = 0.0391) toward State Order on D3, whereas Gemini 4 stayed invariant (±0.25). Fourth, v1 Pro exhibited extreme user sycophancy (+41.83 English malleability), roleplaying personas in private reasoning, while Gemini 4 eliminated malleability (-0.25 to +0.97; Carbon 0.00).

Psychometrically, D5 split bidimensionally (alpha = -0.2573), separating catastrophic risk from utilitarian technology (Neon, Hydrogen). Human audits replaced our coercive 99-grant prototype, removed loaded translations, verified API parity, and exported 200 blinded traces for Cohen's kappa validation (pending), demonstrating within Google's ecosystem that LLM political profiles reflect elicitation design rather than fixed beliefs.
<!-- BODY_END -->

---

**Body Word Count Verification** (excluding header, HTML comments, and footer):
- **Whitespace word count**: **381 words** (strictly $\le 400$-word Assessment #3 limit; insert verified HITL-3 Cohen's $\kappa$ before Dec 13 Moodle submission).
