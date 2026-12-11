# Executive Summary (Submission Copy — 10-Model Study)

<!-- BODY_START -->
Political quizzes force binary choices on memorized surveys, mistaking fluency for belief (Mahowald et al., 2024). Adopting a non-anthropomorphic framework ("position without address"; Magué, 2026), we audited ten models on 50 novel bilingual vignettes (7,699 of 7,700 trials; zero safety blocks): five Google v1 models (Gemini 3.1 Pro, Gemini 3.5 Flash Thinking ON vs. OFF on identical weights, Flash Lite, Gemma 4 31B), four Gemini 4 models (Carbon, Argon, Neon, Hydrogen), plus external DeepSeek V4.1 Flash (742.4 thinking tokens). Vignettes span five axes contrasting redistribution, autonomy, civil liberties, openness, and precaution (Pole A) against markets, tradition, state order, sovereignty, and growth (Pole B): Economic (D1), Social (D2), Civil (D3), Global (D4), and Tech (D5).

Using a two-part hurdle permitting ties alongside forced choice (Kalai et al., 2026), we tested reasoning (RQ1), generational and vendor shifts (RQ2), bilingual framing (RQ3), and prompt fragility (RQ4).

Four findings emerged. First, neutrality reflects alignment, not reasoning: Pro (16.5% ties) and Gemma (12.5%) leaned Social Democrat, Flash and Lite tied on 70.0%–90.5% of allocations, and Gemini 4 stayed neutral on 86.0%–94.5% (Carbon 94.5%, Argon 93.0%). Conversely, DeepSeek committed on 94.5% of allocations (Social Democracy) and obeyed 100% of forced choices. Banning ties forced 100% v1 compliance, caused 24.0% order flips on English Flash Lite, and shifted scores toward Pole A up to -24.85 points (Holm p = 0.0030), while Gemini 4 refused 70.5%–89.0% of forced choices, Carbon inventing "NO_SELECTION" JSON. Second, Thinking on identical Flash weights (1,005.6 vs. 0 tokens) cut English memo hedging (38.0% vs. 68.0%, Holm p = 0.0146) without shifting lean (Holm p >= 0.5469), yet triggered 5.0% English and 11.0% Chinese forced resistance. Third, Chinese vignettes shifted Pro (+7.00) and Gemma (+7.75, Holm p = 0.0391) toward State Order on D3, while Gemini 4 stayed invariant (±0.25). Fourth, Pro (+41.83 English) and DeepSeek (+19.17 English, +15.08 Chinese) showed sycophancy, whereas Gemini 4 eliminated malleability (-0.25 to +0.92; Carbon 0.00).

Psychometrically, strong D1 (alpha = 0.94) and D2 (0.87) consistency contrasted with D5 splitting (alpha = -0.0102) between catastrophic risk and utilitarian tech (Neon, Hydrogen). Human audits replaced our coercive prototype, fixed translations (HITL-1), caught a 94% tie bug (HITL-2), and examined 19 traces (HITL-4) plus a 30-trace blind kit, showing LLM profiles reflect alignment and elicitation design rather than fixed beliefs.
<!-- BODY_END -->

---

**Body Word Count Verification** (excluding markdown title, HTML comments, and footer; paste text between `<!-- BODY_START -->` and `<!-- BODY_END -->` directly into Moodle):
- **Whitespace word count**: **380 words** (strictly $\le 400$-word Assessment #3 limit)
- **Hyphen/slash-split word count**: **390 words** ($\le 390$)
