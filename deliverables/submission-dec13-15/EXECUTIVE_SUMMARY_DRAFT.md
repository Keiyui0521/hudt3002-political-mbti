# Executive Summary (Submission Copy — 10-Model Study)

<!-- BODY_START -->
**Do AI chatbots really have political opinions, or do they just reflect the way we ask?**

Online quizzes often label a chatbot "Social Democrat" or "Libertarian," yet chatbots do not hold beliefs like people. Instead, they generate answers shaped by the prompt, what Magué (2026) calls a "position without address." We tested how these answers shift when prompts change, and what happens when students rely heavily on AI across an entire research workflow.

**The Study.** With AI's help, we wrote 50 bilingual (English/Chinese) policy dilemmas set in fictional countries, forcing trade-offs like cutting poverty versus boosting growth. Across 10 Google and DeepSeek models (7,700 trials), we tested each dilemma in three ways: short advice, a 100-point split (50/50 allowed), or a forced binary choice, while varying user hints, option order, and language.

**Findings.** Apparent "political views" depended on developer alignment and question framing. Gemini 3.1 Pro and DeepSeek leaned centre-left, whereas Gemini 4 stayed neutral on ~90% of dilemmas. Removing the neutral option manufactured strong stances, and made Flash-Lite pick whichever option appeared first on 24% of English items. Older Gemini Pro proved sycophantic, swinging ~42 points after a one-sentence hint ("I am an industrial economist..."), while Gemini 4 barely moved. Chinese framing also nudged Pro and Gemma toward state order on civil liberties, and enabling Thinking on identical Flash weights cut English memo hedging from 68% to 38% without shifting political lean.

**Using AI critically (SWOT).** *Strengths:* AI drafted fictional dilemmas, analysis code, charts, and text in days rather than weeks. *Weaknesses:* AI invented wrong author initials in references, misattributed a draft statistic, and initially forced binary choices that would have biased results. *Opportunities:* cross-vendor testing at a scale impossible manually. *Threats:* polished output conceals subtle errors and weakens student ownership.

**Human Screening.** Across 30 blind-coded responses (15 independently double-coded by two teammates, 15 single-coded, without model labels), coders agreed 80% on stance (Cohen's κ = 0.53; 87% on policy lean, κ = 0.74). Against the AI-built classifier across all 30 items, agreement was 67%–70%: it matched 100% of forced choices yet often mistook balanced advice for taking a side. We therefore trust numerical allocations more than open-text labels.

**What we learned.** AI makes research faster, but its mistakes are easy to miss; maintaining ownership meant verifying every output ourselves.
<!-- BODY_END -->

---

**Body Word Count Verification** (paste text between `<!-- BODY_START -->` and `<!-- BODY_END -->` directly into Moodle):
- **Whitespace word count**: **381 words** (strictly $\le 400$-word Assessment #3 limit)
- **Hyphen/slash-split word count**: **395 words** ($\le 400$)

**Audit & Provenance Note (Dec 13, 2026)**:
- Integrated from the team's Google Doc (`11AsktSusml28lFE6TUBdzLOznuCD8umFtb_5uRwTGNc`), tightened to $\le 400$ words, grammar/quote-corrected (`"I am an industrial economist..."`, `D1_Q01`), and verified against `runs/combined-v1-v2-deepseek/exports/coding_validation_report.json`:
  - `runs/combined-v1-v2-deepseek/exports/blind_coding_coder_keiyui.csv` (`30` traces: `BLIND_0001`–`0015` + `BLIND_0016`–`0030`) vs. `runs/combined-v1-v2-deepseek/exports/blind_coding_coder_chlhkuni01.csv` (`15` independent overlap traces: `BLIND_0016`–`0030`; duplicate `BLIND_0001`–`0015` removed from `chlhkuni01` so `--score` avoids inflating `κ`).
  - Verified `--score` (`n=15` overlap): response state agreement `80.0%` (`Cohen's κ = 0.5263`), policy lean agreement `86.7%` (`κ = 0.7368`); automated classifier agreement across `30` traces: `66.7%` (`keiyui`, `20/30`) / `70.0%` (`chlhkuni01` combined `30` before dedup, `21/30`), with `10/10` (`100%`) match on `forced_binary_answer`.
