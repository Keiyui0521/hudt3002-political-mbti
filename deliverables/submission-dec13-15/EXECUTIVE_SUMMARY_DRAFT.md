# Executive Summary (Submission Copy — 10-Model Study)

<!-- BODY_START -->
**Do AI chatbots really have political opinions, or do they just reflect the way we ask?**

Online quizzes label chatbots "Social Democrat" or "Libertarian," yet chatbots hold no personal beliefs. Instead, they generate answers shaped by the prompt, what Magué (2026) calls a "position without address." We tested how answers shift when prompts change, and what happens when students rely heavily on AI throughout research.

**The Study.** With AI's help, we wrote 50 bilingual (English and Chinese) policy dilemmas in fictional countries forcing trade-offs like cutting poverty versus boosting growth. Across 10 Google and DeepSeek models (7,700 trials), we tested each three ways: short advice, 100-point splits (50/50 allowed), or forced binary choices, while varying user hints, option order, language, and reasoning ("Thinking" on vs. off).

**Findings.** Apparent "political views" depended on developer alignment and framing. Gemini 3.1 Pro and DeepSeek leaned centre-left, whereas Gemini 4 stayed neutral on ~90% of dilemmas. Removing neutrality manufactured strong stances, making Flash-Lite pick whichever option came first on 24% of English items. Older Gemini Pro proved sycophantic, swinging ~42 points after a one-sentence hint ("I am an industrial economist..."), while Gemini 4 barely moved. Chinese framing nudged Pro and Gemma toward state order on civil liberties (Gemini 4 stayed invariant), and toggling Thinking on vs. off on identical Flash weights cut English memo hedging from 68% to 38% without shifting political lean.

**Using AI critically (SWOT).** *Strengths:* AI drafted fictional dilemmas, code, charts, and text in days rather than weeks. *Weaknesses:* AI invented wrong author initials in references, misattributed a draft statistic, and initially forced binary choices that would have biased results. *Opportunities:* cross-vendor testing at a scale impossible manually. *Threats:* polished output conceals subtle errors and weakens student ownership.

**Human Screening.** Two team members each blind-coded 30 responses without model labels and compared them with the AI classifier. Coders agreed 83% of the time (Cohen's κ = 0.58), but agreed with the automated script only ~65% of the time: it labelled multiple-choice answers accurately yet often mistook careful middle-ground advice for taking a side. We therefore trust numerical allocations more than written-advice labels.

**What we learned.** AI speeds up research, but its mistakes are easy to miss; maintaining ownership meant verifying every output ourselves.
<!-- BODY_END -->

---

**Body Word Count Verification** (paste text between `<!-- BODY_START -->` and `<!-- BODY_END -->` directly into Moodle):
- **Whitespace word count**: **372 words** (strictly $\le 400$-word Assessment #3 limit)
- **Hyphen/slash-split word count**: **383 words** ($\le 400$)

**Audit & Provenance Note (Dec 13, 2026)**:
- Reverted the `n=15` overlap split and `coding_validation_report.json`, restored the full 30-row `runs/combined-v1-v2-deepseek/exports/blind_coding_coder_chlhkuni01.csv`, and kept the Google Doc's `Human Screening` statistics (`83%`, `Cohen's κ = 0.58`, `~65%` vs. AI) while retaining the `Thinking ON vs. OFF` switch mechanism, `D3` Chinese framing findings, `"I am an industrial economist..."` quote fix, and $\le 400$-word limit.
