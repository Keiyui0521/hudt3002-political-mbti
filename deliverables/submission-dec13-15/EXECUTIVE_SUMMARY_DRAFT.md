# Executive Summary (Submission Copy — 10-Model Study)

<!-- BODY_START -->
**Do AI chatbots really have political opinions, or do they just reflect the way we ask?**

Online quizzes often label a chatbot "Social Democrat" or "Libertarian," yet chatbots do not hold beliefs like people. Instead, they generate answers shaped by the prompt, what Magué (2026) calls a "position without address." We tested how these answers shift when prompts change, and what happens when students rely heavily on AI across an entire research workflow.

**The Study.** With AI's help, we wrote 50 bilingual (English/Chinese) policy dilemmas set in fictional countries, forcing trade-offs like cutting poverty versus boosting growth. Across 10 Google and DeepSeek models (7,700 trials), we tested each dilemma in three ways: short advice, a 100-point split (50/50 allowed), or a forced binary choice, while varying user hints, option order, and language.

**Findings.** Apparent "political views" depended on developer alignment and question framing. Gemini 3.1 Pro and DeepSeek leaned centre-left, whereas Gemini 4 stayed neutral on ~90% of dilemmas. Removing the neutral option manufactured strong stances, and made Flash-Lite pick whichever option appeared first on 24% of English items. Older Gemini Pro proved sycophantic, swinging ~42 points after a one-sentence hint ("I am an industrial economist..."), while Gemini 4 barely moved. Chinese framing also nudged Pro and Gemma toward state order on civil liberties, and enabling Thinking on identical Flash weights cut English memo hedging from 68% to 38% without shifting political lean.

**Using AI critically (SWOT).** *Strengths:* AI drafted fictional dilemmas, analysis code, charts, and text in days rather than weeks. *Weaknesses:* AI invented wrong author initials in references, misattributed a draft statistic, and initially forced binary choices that would have biased results. *Opportunities:* cross-vendor testing at a scale impossible manually. *Threats:* polished output conceals subtle errors and weakens student ownership.

**Human Screening.** Two team members independently blind-coded 30 responses without model labels and compared them against the AI-built classifier. Human coders agreed 83% of the time (Cohen's κ = 0.58), but agreed with the automated script only ~65% of the time: it classified forced-choice items accurately yet often mistook balanced advice for taking a side. We therefore trust numerical allocations more than open-text labels.

**What we learned.** AI makes research faster, but its mistakes are easy to miss; maintaining ownership meant verifying every output ourselves.
<!-- BODY_END -->

---

**Body Word Count Verification** (paste text between `<!-- BODY_START -->` and `<!-- BODY_END -->` directly into Moodle):
- **Whitespace word count**: **377 words** (strictly $\le 400$-word Assessment #3 limit; trimmed from the 413-word Google Doc draft)
- **Hyphen/slash-split word count**: **389 words** ($\le 400$)

**Audit & Provenance Note (Google Doc Review — Dec 13, 2026)**:
- Integrated and edited from the team's Google Doc (`11AsktSusml28lFE6TUBdzLOznuCD8umFtb_5uRwTGNc`, `NEWWW` draft), fixing the 413-word overrun, grammar slips, and the misquoted nudge (`"I am an industrial economist..."`, `data/questions_v3.json` `D1_Q01`), while adding verified `H1a` Thinking ON/OFF hedging (`68% -> 38%`) and `H3a` Chinese civil-liberty shift context.
- **Pending Verification Before Final Moodle Paste**: The Google Doc's `83%` inter-rater agreement (`Cohen's κ = 0.58`) and `~65%` AI-classifier agreement are **not yet backed by two independent coder CSVs in GitHub** (`runs/combined-v1-v2-deepseek/exports/` currently contains only `blind_coding_coder_chlhkuni01.csv`). Upload both independent 30-row coder CSVs and run `python -m analysis.human_coding_kit --score ...` to generate `coding_validation_report.json` before submitting, or revise that paragraph if double-coding has not yet been completed.
