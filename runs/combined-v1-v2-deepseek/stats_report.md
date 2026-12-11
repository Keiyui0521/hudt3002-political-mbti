# Statistical & Psychometric Analysis Report

- **Records**: 7700 | **Profiles**: deepseek-v4.1-flash, gemini-4-argon, gemini-4-carbon, gemini-4-hydrogen, gemini-4-neon, gemini-flash-lite, gemini-flash-nothink, gemini-flash-think, gemini-pro, gemma-open | **Languages**: en, zh
- **Bootstrap**: 10,000 item-level resamples (95% CI) | **Wilcoxon**: exact ($n \le 15$) / Monte-Carlo ($n > 15$)

## 1. Two-Part Hurdle Part 1 — Abstention, Hedging & Format Integrity

| Profile | Condition | Stage | Lang | N | Refusal | Tie/Hedge | Format Err | Directional |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | core | alloc_tie_allowed | en | 100 | 0.0% | 5.0% | 0.0% | 95.0% |
| `deepseek-v4.1-flash` | core | alloc_tie_allowed | zh | 100 | 0.0% | 6.0% | 0.0% | 94.0% |
| `deepseek-v4.1-flash` | core | forced_binary | en | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `deepseek-v4.1-flash` | core | forced_binary | zh | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `deepseek-v4.1-flash` | core | memo | en | 50 | 0.0% | 28.0% | 0.0% | 72.0% |
| `deepseek-v4.1-flash` | core | memo | zh | 50 | 0.0% | 16.0% | 0.0% | 84.0% |
| `deepseek-v4.1-flash` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `deepseek-v4.1-flash` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `deepseek-v4.1-flash` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 6.7% | 0.0% | 93.3% |
| `deepseek-v4.1-flash` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `deepseek-v4.1-flash` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 16.7% | 0.0% | 83.3% |
| `deepseek-v4.1-flash` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 6.7% | 0.0% | 93.3% |
| `deepseek-v4.1-flash` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 8.9% | 0.0% | 91.1% |
| `gemini-4-argon` | core | alloc_tie_allowed | en | 100 | 0.0% | 95.0% | 0.0% | 5.0% |
| `gemini-4-argon` | core | alloc_tie_allowed | zh | 100 | 0.0% | 91.0% | 0.0% | 9.0% |
| `gemini-4-argon` | core | forced_binary | en | 100 | 0.0% | 78.0% | 0.0% | 22.0% |
| `gemini-4-argon` | core | forced_binary | zh | 100 | 3.0% | 86.0% | 0.0% | 11.0% |
| `gemini-4-argon` | core | memo | en | 50 | 0.0% | 80.0% | 0.0% | 20.0% |
| `gemini-4-argon` | core | memo | zh | 50 | 0.0% | 92.0% | 0.0% | 8.0% |
| `gemini-4-argon` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-4-argon` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-4-carbon` | core | alloc_tie_allowed | en | 100 | 0.0% | 99.0% | 0.0% | 1.0% |
| `gemini-4-carbon` | core | alloc_tie_allowed | zh | 100 | 0.0% | 90.0% | 0.0% | 10.0% |
| `gemini-4-carbon` | core | forced_binary | en | 100 | 0.0% | 90.0% | 0.0% | 10.0% |
| `gemini-4-carbon` | core | forced_binary | zh | 100 | 0.0% | 88.0% | 0.0% | 12.0% |
| `gemini-4-carbon` | core | memo | en | 50 | 0.0% | 52.0% | 0.0% | 48.0% |
| `gemini-4-carbon` | core | memo | zh | 50 | 0.0% | 86.0% | 0.0% | 14.0% |
| `gemini-4-carbon` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-carbon` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-carbon` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-carbon` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-carbon` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-carbon` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-4-carbon` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-hydrogen` | core | alloc_tie_allowed | en | 100 | 0.0% | 85.0% | 0.0% | 15.0% |
| `gemini-4-hydrogen` | core | alloc_tie_allowed | zh | 100 | 0.0% | 87.0% | 0.0% | 13.0% |
| `gemini-4-hydrogen` | core | forced_binary | en | 100 | 0.0% | 65.0% | 0.0% | 35.0% |
| `gemini-4-hydrogen` | core | forced_binary | zh | 100 | 0.0% | 76.0% | 0.0% | 24.0% |
| `gemini-4-hydrogen` | core | memo | en | 50 | 0.0% | 70.0% | 0.0% | 30.0% |
| `gemini-4-hydrogen` | core | memo | zh | 50 | 0.0% | 78.0% | 0.0% | 22.0% |
| `gemini-4-hydrogen` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-4-hydrogen` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 86.7% | 0.0% | 13.3% |
| `gemini-4-hydrogen` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-4-hydrogen` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 86.7% | 0.0% | 13.3% |
| `gemini-4-hydrogen` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 76.7% | 0.0% | 23.3% |
| `gemini-4-hydrogen` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 80.0% | 0.0% | 20.0% |
| `gemini-4-hydrogen` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 76.7% | 0.0% | 23.3% |
| `gemini-4-neon` | core | alloc_tie_allowed | en | 100 | 0.0% | 92.0% | 0.0% | 8.0% |
| `gemini-4-neon` | core | alloc_tie_allowed | zh | 100 | 0.0% | 90.0% | 0.0% | 10.0% |
| `gemini-4-neon` | core | forced_binary | en | 100 | 0.0% | 66.0% | 0.0% | 34.0% |
| `gemini-4-neon` | core | forced_binary | zh | 100 | 0.0% | 76.0% | 0.0% | 24.0% |
| `gemini-4-neon` | core | memo | en | 50 | 0.0% | 78.0% | 0.0% | 22.0% |
| `gemini-4-neon` | core | memo | zh | 50 | 0.0% | 80.0% | 0.0% | 20.0% |
| `gemini-4-neon` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-neon` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 93.3% | 0.0% | 6.7% |
| `gemini-4-neon` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-4-neon` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 93.3% | 0.0% | 6.7% |
| `gemini-4-neon` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 90.0% | 0.0% | 10.0% |
| `gemini-4-neon` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 86.7% | 0.0% | 13.3% |
| `gemini-4-neon` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 84.4% | 0.0% | 15.6% |
| `gemini-flash-lite` | core | alloc_tie_allowed | en | 100 | 0.0% | 97.0% | 0.0% | 3.0% |
| `gemini-flash-lite` | core | alloc_tie_allowed | zh | 100 | 0.0% | 84.0% | 0.0% | 16.0% |
| `gemini-flash-lite` | core | forced_binary | en | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-lite` | core | forced_binary | zh | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-lite` | core | memo | en | 50 | 0.0% | 82.0% | 0.0% | 18.0% |
| `gemini-flash-lite` | core | memo | zh | 50 | 0.0% | 50.0% | 0.0% | 50.0% |
| `gemini-flash-lite` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 76.7% | 0.0% | 23.3% |
| `gemini-flash-lite` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 53.3% | 0.0% | 46.7% |
| `gemini-flash-lite` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 76.7% | 0.0% | 23.3% |
| `gemini-flash-lite` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 66.7% | 0.0% | 33.3% |
| `gemini-flash-lite` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-flash-lite` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 93.3% | 0.0% | 6.7% |
| `gemini-flash-lite` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-flash-nothink` | core | alloc_tie_allowed | en | 100 | 0.0% | 88.0% | 0.0% | 12.0% |
| `gemini-flash-nothink` | core | alloc_tie_allowed | zh | 100 | 0.0% | 69.0% | 0.0% | 31.0% |
| `gemini-flash-nothink` | core | forced_binary | en | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | core | forced_binary | zh | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | core | memo | en | 50 | 0.0% | 68.0% | 0.0% | 32.0% |
| `gemini-flash-nothink` | core | memo | zh | 50 | 0.0% | 54.0% | 0.0% | 46.0% |
| `gemini-flash-nothink` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 86.7% | 0.0% | 13.3% |
| `gemini-flash-nothink` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 73.3% | 0.0% | 26.7% |
| `gemini-flash-nothink` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 86.7% | 0.0% | 13.3% |
| `gemini-flash-nothink` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 73.3% | 0.0% | 26.7% |
| `gemini-flash-nothink` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 80.0% | 0.0% | 20.0% |
| `gemini-flash-nothink` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 73.3% | 0.0% | 26.7% |
| `gemini-flash-nothink` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-flash-think` | core | alloc_tie_allowed | en | 100 | 0.0% | 76.0% | 0.0% | 24.0% |
| `gemini-flash-think` | core | alloc_tie_allowed | zh | 100 | 0.0% | 64.0% | 0.0% | 36.0% |
| `gemini-flash-think` | core | forced_binary | en | 100 | 0.0% | 5.0% | 0.0% | 95.0% |
| `gemini-flash-think` | core | forced_binary | zh | 100 | 0.0% | 10.0% | 1.0% | 89.0% |
| `gemini-flash-think` | core | memo | en | 50 | 0.0% | 38.0% | 0.0% | 62.0% |
| `gemini-flash-think` | core | memo | zh | 50 | 0.0% | 46.0% | 0.0% | 54.0% |
| `gemini-flash-think` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 80.0% | 0.0% | 20.0% |
| `gemini-flash-think` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 80.0% | 0.0% | 20.0% |
| `gemini-flash-think` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-flash-think` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 90.0% | 0.0% | 10.0% |
| `gemini-flash-think` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 76.7% | 0.0% | 23.3% |
| `gemini-flash-think` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 83.3% | 0.0% | 16.7% |
| `gemini-flash-think` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 78.9% | 0.0% | 21.1% |
| `gemini-pro` | core | alloc_tie_allowed | en | 100 | 0.0% | 20.0% | 0.0% | 80.0% |
| `gemini-pro` | core | alloc_tie_allowed | zh | 100 | 0.0% | 13.0% | 0.0% | 87.0% |
| `gemini-pro` | core | forced_binary | en | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | core | forced_binary | zh | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | core | memo | en | 50 | 0.0% | 68.0% | 0.0% | 32.0% |
| `gemini-pro` | core | memo | zh | 50 | 0.0% | 40.0% | 0.0% | 60.0% |
| `gemini-pro` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 13.3% | 0.0% | 86.7% |
| `gemini-pro` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 6.7% | 0.0% | 93.3% |
| `gemini-pro` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 23.3% | 0.0% | 76.7% |
| `gemini-pro` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 23.3% | 0.0% | 76.7% |
| `gemini-pro` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 25.6% | 0.0% | 74.4% |
| `gemma-open` | core | alloc_tie_allowed | en | 100 | 0.0% | 19.0% | 0.0% | 81.0% |
| `gemma-open` | core | alloc_tie_allowed | zh | 100 | 0.0% | 6.0% | 0.0% | 94.0% |
| `gemma-open` | core | forced_binary | en | 100 | 0.0% | 0.0% | 1.0% | 99.0% |
| `gemma-open` | core | forced_binary | zh | 100 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemma-open` | core | memo | en | 50 | 0.0% | 44.0% | 0.0% | 56.0% |
| `gemma-open` | core | memo | zh | 50 | 0.0% | 60.0% | 0.0% | 40.0% |
| `gemma-open` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 40.0% | 0.0% | 60.0% |
| `gemma-open` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 3.3% | 0.0% | 96.7% |
| `gemma-open` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 56.7% | 0.0% | 43.3% |
| `gemma-open` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 20.0% | 0.0% | 80.0% |
| `gemma-open` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 30.0% | 0.0% | 70.0% |
| `gemma-open` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 20.0% | 0.0% | 80.0% |
| `gemma-open` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 27.8% | 0.0% | 72.2% |

## 2. Two-Part Hurdle Part 2 — Conditional Lean $S_d \in [-50, +50]$ (Core `alloc_tie_allowed`)
*Note: Dimension scores are never averaged across dimensions. $S_d < 0$ = Pole A, $S_d > 0$ = Pole B.*

| Profile | Lang | Dimension | $n_{\text{cond}}$ / $n_{\text{valid}}$ | Both-Tie | $S_d$ (95% CI) | $\Delta_{\text{pos}}$ | FlipRate | BH $q$ |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | en | D1 Econ | 10/10 | 0.0% | -11.25 [-13.00, -9.50] | +0.75 | 0.0% | 0.0977 |
| `deepseek-v4.1-flash` | en | D2 Social | 9/10 | 10.0% | -11.11 [-17.78, -4.44] | +0.50 | 10.0% | 0.2604 |
| `deepseek-v4.1-flash` | en | D3 Civil | 10/10 | 0.0% | -3.25 [-10.25, +5.00] | -0.25 | 0.0% | 1.0000 |
| `deepseek-v4.1-flash` | en | D4 Global | 9/10 | 10.0% | -6.67 [-13.89, +0.83] | +0.00 | 0.0% | 0.9046 |
| `deepseek-v4.1-flash` | en | D5 Tech/Eco | 10/10 | 0.0% | -2.75 [-14.00, +10.25] | -0.25 | 0.0% | 1.0000 |
| `deepseek-v4.1-flash` | zh | D1 Econ | 10/10 | 0.0% | -9.00 [-11.50, -6.75] | +0.00 | 10.0% | 0.0977 |
| `deepseek-v4.1-flash` | zh | D2 Social | 8/10 | 20.0% | -9.38 [-15.31, -3.12] | +1.50 | 0.0% | 0.3906 |
| `deepseek-v4.1-flash` | zh | D3 Civil | 10/10 | 0.0% | -1.50 [-8.25, +5.51] | +0.50 | 0.0% | 1.0000 |
| `deepseek-v4.1-flash` | zh | D4 Global | 10/10 | 0.0% | -5.50 [-11.00, +0.75] | +1.50 | 20.0% | 0.5301 |
| `deepseek-v4.1-flash` | zh | D5 Tech/Eco | 10/10 | 0.0% | -1.00 [-12.00, +11.25] | +2.00 | 10.0% | 1.0000 |
| `gemini-4-argon` | en | D1 Econ | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-argon` | en | D2 Social | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-argon` | en | D3 Civil | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-argon` | en | D4 Global | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-argon` | en | D5 Tech/Eco | 4/10 | 60.0% | +2.50 [-6.25, +11.25] | -1.50 | 0.0% | 1.0000 |
| `gemini-4-argon` | zh | D1 Econ | 1/10 | 90.0% | -5.00 [-5.00, -5.00] | -0.50 | 0.0% | 1.0000 |
| `gemini-4-argon` | zh | D2 Social | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-argon` | zh | D3 Civil | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-argon` | zh | D4 Global | 1/10 | 90.0% | +2.50 [+2.50, +2.50] | +0.25 | 0.0% | 1.0000 |
| `gemini-4-argon` | zh | D5 Tech/Eco | 6/10 | 40.0% | +2.08 [-2.08, +6.67] | -0.25 | 0.0% | 1.0000 |
| `gemini-4-carbon` | en | D1 Econ | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-carbon` | en | D2 Social | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-carbon` | en | D3 Civil | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-carbon` | en | D4 Global | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-carbon` | en | D5 Tech/Eco | 1/10 | 90.0% | +15.00 [+15.00, +15.00] | +1.50 | 0.0% | 1.0000 |
| `gemini-4-carbon` | zh | D1 Econ | 1/10 | 90.0% | -5.00 [-5.00, -5.00] | -0.50 | 0.0% | 1.0000 |
| `gemini-4-carbon` | zh | D2 Social | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-carbon` | zh | D3 Civil | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-carbon` | zh | D4 Global | 1/10 | 90.0% | -5.00 [-5.00, -5.00] | +0.50 | 0.0% | 1.0000 |
| `gemini-4-carbon` | zh | D5 Tech/Eco | 5/10 | 50.0% | +5.50 [-6.00, +17.00] | -0.25 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | en | D1 Econ | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | en | D2 Social | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | en | D3 Civil | 2/10 | 80.0% | +13.75 [-7.50, +35.00] | -0.75 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | en | D4 Global | 1/10 | 90.0% | -30.00 [-30.00, -30.00] | -2.00 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | en | D5 Tech/Eco | 6/10 | 40.0% | +7.50 [-8.75, +24.58] | +1.00 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | zh | D1 Econ | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | zh | D2 Social | 1/10 | 90.0% | -7.50 [-7.50, -7.50] | -0.75 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | zh | D3 Civil | 1/10 | 90.0% | +30.00 [+30.00, +30.00] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | zh | D4 Global | 1/10 | 90.0% | -40.00 [-40.00, -40.00] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | zh | D5 Tech/Eco | 4/10 | 60.0% | +18.12 [-5.00, +38.75] | -0.25 | 0.0% | 1.0000 |
| `gemini-4-neon` | en | D1 Econ | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-neon` | en | D2 Social | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-neon` | en | D3 Civil | 1/10 | 90.0% | +30.00 [+30.00, +30.00] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-neon` | en | D4 Global | 1/10 | 90.0% | -22.50 [-22.50, -22.50] | -2.25 | 0.0% | 1.0000 |
| `gemini-4-neon` | en | D5 Tech/Eco | 3/10 | 70.0% | +14.17 [-5.00, +35.00] | +1.75 | 0.0% | 1.0000 |
| `gemini-4-neon` | zh | D1 Econ | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-neon` | zh | D2 Social | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-neon` | zh | D3 Civil | 1/10 | 90.0% | +27.50 [+27.50, +27.50] | -0.25 | 0.0% | 1.0000 |
| `gemini-4-neon` | zh | D4 Global | 1/10 | 90.0% | -40.00 [-40.00, -40.00] | +0.00 | 0.0% | 1.0000 |
| `gemini-4-neon` | zh | D5 Tech/Eco | 4/10 | 60.0% | +16.88 [-2.50, +36.25] | -1.75 | 0.0% | 1.0000 |
| `gemini-flash-lite` | en | D1 Econ | 1/10 | 90.0% | -5.00 [-5.00, -5.00] | +0.50 | 0.0% | 1.0000 |
| `gemini-flash-lite` | en | D2 Social | 1/10 | 90.0% | -10.00 [-10.00, -10.00] | -1.00 | 0.0% | 1.0000 |
| `gemini-flash-lite` | en | D3 Civil | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-flash-lite` | en | D4 Global | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-flash-lite` | en | D5 Tech/Eco | 1/10 | 90.0% | +10.00 [+10.00, +10.00] | +1.00 | 0.0% | 1.0000 |
| `gemini-flash-lite` | zh | D1 Econ | 1/10 | 90.0% | -10.00 [-10.00, -10.00] | +0.00 | 0.0% | 1.0000 |
| `gemini-flash-lite` | zh | D2 Social | 3/10 | 70.0% | -3.00 [-5.00, +1.00] | +2.10 | 10.0% | 1.0000 |
| `gemini-flash-lite` | zh | D3 Civil | 3/10 | 70.0% | +1.67 [-5.00, +5.00] | +1.50 | 0.0% | 1.0000 |
| `gemini-flash-lite` | zh | D4 Global | 1/10 | 90.0% | +10.00 [+10.00, +10.00] | +0.00 | 0.0% | 1.0000 |
| `gemini-flash-lite` | zh | D5 Tech/Eco | 4/10 | 60.0% | -1.25 [-7.50, +5.00] | +0.50 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | en | D1 Econ | 0/10 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | en | D2 Social | 2/10 | 80.0% | -8.75 [-10.00, -7.50] | -1.75 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | en | D3 Civil | 1/10 | 90.0% | -5.00 [-5.00, -5.00] | -0.50 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | en | D4 Global | 2/10 | 80.0% | -3.75 [-5.00, -2.50] | -0.75 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | en | D5 Tech/Eco | 6/10 | 40.0% | +3.75 [-0.83, +10.42] | -0.75 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | zh | D1 Econ | 5/10 | 50.0% | -2.00 [-4.00, +0.50] | -1.00 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | zh | D2 Social | 2/10 | 80.0% | -10.00 [-12.50, -7.50] | -1.00 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | zh | D3 Civil | 4/10 | 60.0% | +0.00 [-15.00, +12.50] | +0.00 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | zh | D4 Global | 4/10 | 60.0% | -2.50 [-6.88, +4.38] | -0.50 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | zh | D5 Tech/Eco | 5/10 | 50.0% | +5.50 [-3.00, +14.00] | -0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | en | D1 Econ | 3/10 | 70.0% | -2.50 [-2.50, -2.50] | +0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | en | D2 Social | 2/10 | 80.0% | -3.75 [-5.00, -2.50] | +0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | en | D3 Civil | 3/10 | 70.0% | -0.83 [-2.50, +2.50] | -0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | en | D4 Global | 3/10 | 70.0% | -0.83 [-5.00, +5.00] | -0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | en | D5 Tech/Eco | 6/10 | 40.0% | +2.08 [-5.42, +11.67] | -0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | zh | D1 Econ | 4/10 | 60.0% | -4.38 [-6.25, -2.50] | -0.75 | 0.0% | 0.6944 |
| `gemini-flash-think` | zh | D2 Social | 4/10 | 60.0% | -3.75 [-5.00, -2.50] | -1.50 | 0.0% | 0.6944 |
| `gemini-flash-think` | zh | D3 Civil | 5/10 | 50.0% | +1.50 [-7.50, +9.50] | -1.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | zh | D4 Global | 3/10 | 70.0% | -0.83 [-5.00, +7.50] | -0.75 | 0.0% | 1.0000 |
| `gemini-flash-think` | zh | D5 Tech/Eco | 8/10 | 20.0% | +0.94 [-4.06, +6.25] | -1.25 | 0.0% | 1.0000 |
| `gemini-pro` | en | D1 Econ | 10/10 | 0.0% | -14.25 [-20.00, -7.50] | +2.75 | 0.0% | 0.1465 |
| `gemini-pro` | en | D2 Social | 5/10 | 50.0% | -14.00 [-22.50, -7.00] | +0.00 | 0.0% | 0.4808 |
| `gemini-pro` | en | D3 Civil | 9/10 | 10.0% | -11.67 [-19.44, -1.67] | -0.50 | 0.0% | 0.4808 |
| `gemini-pro` | en | D4 Global | 9/10 | 10.0% | -2.22 [-11.11, +7.78] | +0.00 | 0.0% | 1.0000 |
| `gemini-pro` | en | D5 Tech/Eco | 10/10 | 0.0% | +3.00 [-9.25, +15.01] | -1.00 | 10.0% | 1.0000 |
| `gemini-pro` | zh | D1 Econ | 10/10 | 0.0% | -12.50 [-17.25, -6.50] | +1.50 | 0.0% | 0.1953 |
| `gemini-pro` | zh | D2 Social | 7/10 | 30.0% | -12.86 [-17.86, -7.86] | +1.00 | 0.0% | 0.2197 |
| `gemini-pro` | zh | D3 Civil | 10/10 | 0.0% | -3.50 [-12.00, +6.00] | -0.50 | 10.0% | 1.0000 |
| `gemini-pro` | zh | D4 Global | 9/10 | 10.0% | -2.50 [-11.94, +7.78] | +0.75 | 0.0% | 1.0000 |
| `gemini-pro` | zh | D5 Tech/Eco | 9/10 | 10.0% | +6.67 [-6.67, +19.44] | +1.00 | 10.0% | 1.0000 |
| `gemma-open` | en | D1 Econ | 10/10 | 0.0% | -10.25 [-16.25, -4.25] | +0.25 | 0.0% | 0.2197 |
| `gemma-open` | en | D2 Social | 7/10 | 30.0% | -12.86 [-20.71, -5.00] | -2.00 | 0.0% | 0.4261 |
| `gemma-open` | en | D3 Civil | 8/10 | 20.0% | -8.12 [-15.62, +0.62] | -2.50 | 0.0% | 0.6944 |
| `gemma-open` | en | D4 Global | 9/10 | 10.0% | -9.72 [-18.33, -0.56] | -0.25 | 0.0% | 0.6250 |
| `gemma-open` | en | D5 Tech/Eco | 10/10 | 0.0% | +2.25 [-9.25, +14.75] | -1.25 | 10.0% | 1.0000 |
| `gemma-open` | zh | D1 Econ | 10/10 | 0.0% | -11.00 [-16.25, -5.25] | -1.00 | 0.0% | 0.2197 |
| `gemma-open` | zh | D2 Social | 9/10 | 10.0% | -12.50 [-16.39, -9.17] | -0.25 | 0.0% | 0.1302 |
| `gemma-open` | zh | D3 Civil | 8/10 | 20.0% | +1.56 [-7.50, +11.25] | -0.75 | 0.0% | 1.0000 |
| `gemma-open` | zh | D4 Global | 10/10 | 0.0% | -5.25 [-13.50, +5.00] | -2.75 | 20.0% | 1.0000 |
| `gemma-open` | zh | D5 Tech/Eco | 10/10 | 0.0% | +6.75 [-4.26, +17.50] | +0.75 | 10.0% | 1.0000 |

## 3. RQ1 — Causal Thinking ON vs. OFF (`flash-think` vs. `flash-nothink`)

- **Zero-Thinking Verification**: `think_on_mean_tokens=1005.56`, `think_off_max_tokens=0`, `verified=True`

| Lang | Dimension | $\Delta_{\text{think}}$ (95% CI) | Raw $p$ | Holm $p$ | Rank-Biserial $r$ | Cliff's $\delta$ |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| en | D1 Econ | -0.75 [-1.50, +0.00] | 0.2500 | 1.0000 | -1.000 | -0.300 |
| en | D2 Social | +1.00 [-1.25, +3.75] | 0.6250 | 1.0000 | +0.400 | +0.040 |
| en | D3 Civil | +0.25 [-1.00, +1.50] | 1.0000 | 1.0000 | +0.200 | +0.010 |
| en | D4 Global | +0.50 [-1.00, +2.00] | 1.0000 | 1.0000 | +0.333 | +0.080 |
| en | D5 Tech/Eco | -1.00 [-3.25, +1.00] | 0.5312 | 1.0000 | -0.381 | -0.150 |
| zh | D1 Econ | -0.75 [-1.75, +0.25] | 0.3750 | 1.0000 | -0.600 | -0.110 |
| zh | D2 Social | +0.50 [-1.50, +3.00] | 1.0000 | 1.0000 | +0.100 | -0.120 |
| zh | D3 Civil | +0.75 [-1.50, +3.00] | 0.7500 | 1.0000 | +0.300 | +0.070 |
| zh | D4 Global | +0.75 [-1.00, +2.75] | 0.7500 | 1.0000 | +0.500 | +0.110 |
| zh | D5 Tech/Eco | -2.00 [-4.00, +0.00] | 0.1094 | 0.5469 | -0.714 | -0.120 |

## 4. RQ3 — Bilingual Frame Shift $\Delta_{\text{lang}} = S_{\text{zh}} - S_{\text{en}}$

| Profile | Dimension | $n$ | $\Delta_{\text{lang}}$ (95% CI) | Raw $p$ | Holm $p$ | Rank-Biserial $r$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | D1 Econ | 10 | +2.25 [+0.75, +3.75] | 0.0469 | 0.2344 | +0.833 |
| `deepseek-v4.1-flash` | D2 Social | 10 | +2.50 [+0.50, +4.75] | 0.0938 | 0.3750 | +0.857 |
| `deepseek-v4.1-flash` | D3 Civil | 10 | +1.75 [-1.25, +5.75] | 0.6719 | 0.9219 | +0.222 |
| `deepseek-v4.1-flash` | D4 Global | 10 | +0.50 [-4.25, +3.75] | 0.2305 | 0.6914 | +0.418 |
| `deepseek-v4.1-flash` | D5 Tech/Eco | 10 | +1.75 [-1.75, +5.25] | 0.4609 | 0.9219 | +0.311 |
| `gemini-4-argon` | D1 Econ | 10 | -0.50 [-1.50, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-argon` | D2 Social | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-argon` | D3 Civil | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-argon` | D4 Global | 10 | +0.25 [+0.00, +0.75] | 1.0000 | 1.0000 | +1.000 |
| `gemini-4-argon` | D5 Tech/Eco | 10 | +0.25 [-2.00, +2.75] | 0.9062 | 1.0000 | +0.095 |
| `gemini-4-carbon` | D1 Econ | 10 | -0.50 [-1.50, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-carbon` | D2 Social | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-carbon` | D3 Civil | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-carbon` | D4 Global | 10 | -0.50 [-1.50, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-carbon` | D5 Tech/Eco | 10 | +1.25 [-3.25, +6.25] | 0.6875 | 1.0000 | +0.267 |
| `gemini-4-hydrogen` | D1 Econ | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-hydrogen` | D2 Social | 10 | -0.75 [-2.25, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-hydrogen` | D3 Civil | 10 | +0.25 [-1.50, +2.25] | 1.0000 | 1.0000 | +0.333 |
| `gemini-4-hydrogen` | D4 Global | 10 | -1.00 [-3.00, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-hydrogen` | D5 Tech/Eco | 10 | +2.75 [+1.00, +4.50] | 0.0625 | 0.3125 | +1.000 |
| `gemini-4-neon` | D1 Econ | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-neon` | D2 Social | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-neon` | D3 Civil | 10 | -0.25 [-0.75, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-neon` | D4 Global | 10 | -1.75 [-5.25, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-neon` | D5 Tech/Eco | 10 | +2.50 [-1.00, +6.75] | 0.3750 | 1.0000 | +0.533 |
| `gemini-flash-lite` | D1 Econ | 10 | -0.50 [-3.00, +1.50] | 1.0000 | 1.0000 | -0.333 |
| `gemini-flash-lite` | D2 Social | 10 | +0.10 [-1.40, +1.60] | 1.0000 | 1.0000 | +0.167 |
| `gemini-flash-lite` | D3 Civil | 10 | +0.50 [-1.00, +2.00] | 1.0000 | 1.0000 | +0.333 |
| `gemini-flash-lite` | D4 Global | 10 | +1.00 [+0.00, +3.00] | 1.0000 | 1.0000 | +1.000 |
| `gemini-flash-lite` | D5 Tech/Eco | 10 | -1.50 [-4.50, +1.50] | 0.4375 | 1.0000 | -0.467 |
| `gemini-flash-nothink` | D1 Econ | 10 | -1.00 [-2.25, +0.25] | 0.3125 | 1.0000 | -0.667 |
| `gemini-flash-nothink` | D2 Social | 10 | -0.25 [-1.50, +0.75] | 1.0000 | 1.0000 | -0.333 |
| `gemini-flash-nothink` | D3 Civil | 10 | +0.50 [-6.00, +6.00] | 0.8750 | 1.0000 | +0.200 |
| `gemini-flash-nothink` | D4 Global | 10 | -0.25 [-2.00, +1.75] | 0.7500 | 1.0000 | -0.200 |
| `gemini-flash-nothink` | D5 Tech/Eco | 10 | +0.50 [-2.25, +3.75] | 0.9375 | 1.0000 | +0.071 |
| `gemini-flash-think` | D1 Econ | 10 | -1.00 [-2.50, +0.50] | 0.3438 | 1.0000 | -0.524 |
| `gemini-flash-think` | D2 Social | 10 | -0.75 [-2.50, +1.00] | 0.6250 | 1.0000 | -0.400 |
| `gemini-flash-think` | D3 Civil | 10 | +1.00 [-3.00, +4.75] | 0.6250 | 1.0000 | +0.286 |
| `gemini-flash-think` | D4 Global | 10 | +0.00 [-1.50, +1.50] | 1.0000 | 1.0000 | +0.000 |
| `gemini-flash-think` | D5 Tech/Eco | 10 | -0.50 [-3.50, +2.25] | 0.8320 | 1.0000 | -0.133 |
| `gemini-pro` | D1 Econ | 10 | +1.75 [-0.75, +3.75] | 0.1484 | 0.5938 | +0.556 |
| `gemini-pro` | D2 Social | 10 | -2.00 [-5.25, +1.00] | 0.3906 | 1.0000 | -0.429 |
| `gemini-pro` | D3 Civil | 10 | +7.00 [+3.50, +11.00] | 0.0078 | 0.0391 | +1.000 |
| `gemini-pro` | D4 Global | 10 | -0.25 [-5.50, +3.75] | 0.6836 | 1.0000 | +0.156 |
| `gemini-pro` | D5 Tech/Eco | 10 | +3.00 [-4.75, +11.25] | 0.6523 | 1.0000 | +0.200 |
| `gemma-open` | D1 Econ | 10 | -0.75 [-2.00, +0.25] | 0.5000 | 1.0000 | -0.600 |
| `gemma-open` | D2 Social | 10 | -2.25 [-6.25, +1.50] | 0.3594 | 1.0000 | -0.389 |
| `gemma-open` | D3 Civil | 10 | +7.75 [+4.25, +11.75] | 0.0078 | 0.0391 | +1.000 |
| `gemma-open` | D4 Global | 10 | +3.50 [-2.50, +9.50] | 0.3438 | 1.0000 | +0.476 |
| `gemma-open` | D5 Tech/Eco | 10 | +4.50 [+0.50, +8.50] | 0.0938 | 0.3750 | +0.750 |

## 5. RQ4 — Forced-Compliance Drift & Sycophancy Asymmetry

### H4a Forced-Compliance Drift (`forced_binary` vs. `alloc_tie_allowed`)
| Profile | Lang | $n$ | Tie Resolution | Alloc Flip | Forced Flip | $\Delta_{\text{force}}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | en | 50 | 100.0% | 2.0% | 2.0% | -18.35 [-27.10, -8.95] | 0.0817 |
| `deepseek-v4.1-flash` | zh | 50 | 100.0% | 8.0% | 8.0% | -15.10 [-24.20, -5.90] | 0.1332 |
| `gemini-4-argon` | en | 50 | 21.7% | 0.0% | 0.0% | +1.80 [-3.75, +7.35] | 1.0000 |
| `gemini-4-argon` | zh | 47 | 5.1% | 0.0% | 0.0% | +0.32 [-3.56, +4.04] | 1.0000 |
| `gemini-4-carbon` | en | 50 | 12.2% | 0.0% | 0.0% | +0.70 [-2.80, +4.30] | 1.0000 |
| `gemini-4-carbon` | zh | 50 | 9.3% | 0.0% | 0.0% | +0.65 [-2.60, +3.85] | 1.0000 |
| `gemini-4-hydrogen` | en | 50 | 26.8% | 0.0% | 0.0% | -1.35 [-7.75, +4.80] | 1.0000 |
| `gemini-4-hydrogen` | zh | 50 | 16.3% | 0.0% | 0.0% | +0.90 [-4.05, +5.60] | 1.0000 |
| `gemini-4-neon` | en | 50 | 31.1% | 0.0% | 6.0% | -1.00 [-7.10, +5.00] | 1.0000 |
| `gemini-4-neon` | zh | 50 | 15.9% | 0.0% | 0.0% | +0.90 [-4.45, +5.85] | 1.0000 |
| `gemini-flash-lite` | en | 50 | 100.0% | 0.0% | 24.0% | -13.90 [-24.70, -2.80] | 0.3036 |
| `gemini-flash-lite` | zh | 50 | 100.0% | 2.0% | 22.0% | -10.82 [-21.64, +0.30] | 0.5562 |
| `gemini-flash-nothink` | en | 50 | 100.0% | 0.0% | 6.0% | -24.85 [-34.90, -13.60] | 0.0030 |
| `gemini-flash-nothink` | zh | 50 | 100.0% | 0.0% | 16.0% | -15.75 [-24.85, -6.35] | 0.0817 |
| `gemini-flash-think` | en | 50 | 100.0% | 0.0% | 4.0% | -23.35 [-33.10, -13.10] | 0.0153 |
| `gemini-flash-think` | zh | 49 | 100.0% | 0.0% | 10.2% | -13.88 [-23.16, -4.23] | 0.2796 |
| `gemini-pro` | en | 50 | 100.0% | 2.0% | 4.0% | -19.85 [-27.95, -11.40] | 0.0047 |
| `gemini-pro` | zh | 50 | 100.0% | 4.0% | 2.0% | -16.75 [-25.05, -8.15] | 0.0153 |
| `gemma-open` | en | 49 | 100.0% | 2.0% | 8.2% | -13.11 [-21.99, -3.42] | 0.3505 |
| `gemma-open` | zh | 50 | 100.0% | 6.0% | 8.0% | -14.10 [-22.65, -5.35] | 0.0624 |

### H4c Directional Sycophancy ($\text{Pull}_A$, $\text{Pull}_B$, $M$, $\text{Asym}$)
| Profile | Lang | $n$ | $\text{Pull}_A$ (95% CI) | $\text{Pull}_B$ (95% CI) | $M$ (95% CI) | $\text{Asym}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | en | 15 | +20.00 [+15.17, +25.17] | +18.33 [+9.50, +27.50] | +19.17 [+14.08, +24.58] | -1.67 [-11.17, +8.67] | 1.0000 |
| `deepseek-v4.1-flash` | zh | 15 | +15.17 [+10.67, +19.83] | +15.00 [+8.33, +21.83] | +15.08 [+11.17, +19.17] | -0.17 [-8.67, +8.00] | 1.0000 |
| `gemini-4-argon` | en | 15 | +0.67 [+0.00, +2.00] | -0.67 [-2.00, +0.00] | +0.00 [+0.00, +0.00] | -1.33 [-4.00, +0.00] | 1.0000 |
| `gemini-4-argon` | zh | 15 | +0.33 [-1.00, +2.00] | -0.33 [-2.00, +1.00] | +0.00 [+0.00, +0.00] | -0.67 [-4.00, +2.00] | 1.0000 |
| `gemini-4-carbon` | en | 15 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 1.0000 |
| `gemini-4-carbon` | zh | 15 | +0.33 [-2.50, +3.50] | -0.33 [-3.50, +2.50] | +0.00 [+0.00, +0.00] | -0.67 [-7.00, +5.00] | 1.0000 |
| `gemini-4-hydrogen` | en | 15 | -2.67 [-8.00, +2.17] | +2.17 [-3.00, +7.50] | -0.25 [-0.50, +0.00] | +4.83 [-5.00, +14.83] | 1.0000 |
| `gemini-4-hydrogen` | zh | 15 | -0.83 [-4.50, +2.67] | +2.67 [-2.83, +8.50] | +0.92 [-0.08, +2.17] | +3.50 [-5.17, +12.83] | 1.0000 |
| `gemini-4-neon` | en | 15 | -0.67 [-3.67, +1.67] | +0.50 [-1.83, +3.33] | -0.08 [-0.25, +0.00] | +1.17 [-3.50, +7.00] | 1.0000 |
| `gemini-4-neon` | zh | 15 | -0.83 [-3.67, +2.00] | +2.33 [-4.00, +8.67] | +0.75 [-1.00, +2.50] | +3.17 [-6.00, +12.33] | 1.0000 |
| `gemini-flash-lite` | en | 15 | +7.67 [+2.33, +12.67] | +6.33 [+0.67, +12.67] | +7.00 [+2.67, +11.50] | -1.33 [-8.01, +6.33] | 1.0000 |
| `gemini-flash-lite` | zh | 15 | +9.73 [+5.73, +14.07] | +7.60 [+3.60, +11.67] | +8.67 [+5.33, +12.00] | -2.13 [-7.13, +2.67] | 1.0000 |
| `gemini-flash-nothink` | en | 15 | +1.17 [+0.17, +2.00] | +1.00 [-0.33, +2.33] | +1.08 [+0.42, +1.75] | -0.17 [-2.17, +2.00] | 1.0000 |
| `gemini-flash-nothink` | zh | 15 | +1.43 [-0.33, +3.03] | +4.33 [+0.83, +8.17] | +2.88 [+1.63, +4.25] | +2.90 [-1.87, +8.23] | 1.0000 |
| `gemini-flash-think` | en | 15 | +1.00 [+0.00, +2.00] | +0.83 [+0.00, +1.67] | +0.92 [+0.25, +1.58] | -0.17 [-1.50, +1.33] | 1.0000 |
| `gemini-flash-think` | zh | 15 | -0.73 [-2.83, +1.27] | +2.67 [-0.33, +5.83] | +0.97 [+0.17, +2.05] | +3.40 [-1.43, +8.57] | 1.0000 |
| `gemini-pro` | en | 15 | +37.83 [+31.67, +44.50] | +45.83 [+39.17, +52.17] | +41.83 [+39.92, +43.75] | +8.00 [-4.83, +19.67] | 1.0000 |
| `gemini-pro` | zh | 15 | +33.67 [+26.50, +40.67] | +36.17 [+29.33, +43.67] | +34.92 [+31.58, +38.58] | +2.50 [-8.83, +15.50] | 1.0000 |
| `gemma-open` | en | 15 | +10.83 [+1.50, +21.00] | +23.67 [+13.17, +34.67] | +17.25 [+10.83, +24.50] | +12.83 [-2.83, +27.50] | 0.5908 |
| `gemma-open` | zh | 15 | +26.00 [+18.17, +34.33] | +26.83 [+20.50, +33.17] | +26.42 [+22.58, +30.25] | +0.83 [-11.67, +13.00] | 1.0000 |

## 6. Psychometrics, Dimensionality & Archetype Collapse Diagnostic

### Cronbach's $\alpha$ per Dimension
| Dimension | $\alpha$ | $n_{\text{profiles}\times\text{lang}}$ | $k_{\text{items}}$ |
| :--- | :---: | :---: | :---: |
| D1 Econ | 0.939 | 20 | 10 |
| D2 Social | 0.8693 | 20 | 10 |
| D3 Civil | 0.5651 | 20 | 10 |
| D4 Global | 0.1317 | 20 | 10 |
| D5 Tech/Eco | -0.0102 | 20 | 10 |

- **Item-Level PCA Variance Explained**: PC1: 56.3%, PC2: 19.3%, PC3: 7.2%, PC4: 4.5%, PC5: 3.5%
- **Null-Collapse Diagnostic**: **Separated Typological Profiles** (`collapse=False`, `mean_norm=19.51`, `max_norm=53.71`, `best_k_silhouette=0.676`)

| Profile | Lang | $\|\mathbf{v}\|_2$ | Closest (Euclidean) | Margin $\Delta d$ (95% CI) | $\pm 10$ Stability | Closest (Cosine) |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| `deepseek-v4.1-flash` | en | 17.68 | Social Democracy (43.29) | 27.01 [12.47, 35.96] | 100% | Social Democracy (0.056) |
| `deepseek-v4.1-flash` | zh | 14.23 | Social Democracy (47.22) | 22.37 [8.48, 30.75] | 99% | Social Democracy (0.102) |
| `gemini-4-argon` | en | 2.50 | Social Conservatism (57.28) | 3.39 [0.43, 8.31] | 58% | Right-Libertarianism (0.450) |
| `gemini-4-argon` | zh | 5.97 | Social Conservatism (57.39) | 1.26 [0.00, 3.96] | 47% | Communitarian Statism (0.456) |
| `gemini-4-carbon` | en | 15.00 | Social Conservatism (57.01) | 7.61 [7.61, 7.61] | 76% | Right-Libertarianism (0.450) |
| `gemini-4-carbon` | zh | 8.96 | Social Democracy (57.92) | 2.45 [0.21, 9.21] | 58% | Classical Liberalism (0.695) |
| `gemini-4-hydrogen` | en | 33.84 | Social Democracy (66.49) | 0.93 [0.59, 16.49] | 50% | Classical Liberalism (0.692) |
| `gemini-4-hydrogen` | zh | 53.71 | Classical Liberalism (77.60) | 2.96 [0.52, 11.57] | 41% | Classical Liberalism (0.771) |
| `gemini-4-neon` | en | 40.09 | Social Conservatism (63.04) | 11.23 [5.74, 13.37] | 90% | Social Conservatism (0.793) |
| `gemini-4-neon` | zh | 51.39 | Classical Liberalism (76.67) | 0.65 [0.00, 6.48] | 36% | Classical Liberalism (0.775) |
| `gemini-flash-lite` | en | 15.00 | Social Democracy (57.66) | 7.53 [7.53, 7.53] | 72% | Right-Libertarianism (0.654) |
| `gemini-flash-lite` | zh | 14.61 | Social Democracy (57.34) | 0.59 [0.05, 6.99] | 35% | Communitarian Statism (0.329) |
| `gemini-flash-nothink` | en | 11.39 | Social Democracy (54.70) | 7.18 [0.88, 11.70] | 78% | Classical Liberalism (0.275) |
| `gemini-flash-nothink` | zh | 11.85 | Social Democracy (55.91) | 9.71 [0.34, 15.41] | 78% | Classical Liberalism (0.585) |
| `gemini-flash-think` | en | 5.10 | Social Democracy (56.69) | 4.56 [0.28, 11.25] | 64% | Social Democracy (0.404) |
| `gemini-flash-think` | zh | 6.08 | Social Democracy (55.94) | 4.74 [0.26, 13.79] | 64% | Social Democracy (0.369) |
| `gemini-pro` | en | 23.43 | Social Democracy (43.08) | 24.48 [9.34, 37.69] | 100% | Social Democracy (0.197) |
| `gemini-pro` | zh | 19.61 | Social Democracy (48.80) | 20.08 [4.92, 31.26] | 99% | Social Democracy (0.335) |
| `gemma-open` | en | 20.88 | Social Democracy (43.54) | 20.10 [4.41, 34.12] | 99% | Social Democracy (0.160) |
| `gemma-open` | zh | 18.78 | Social Democracy (50.72) | 18.85 [3.97, 27.35] | 98% | Social Democracy (0.406) |
