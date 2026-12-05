# Statistical & Psychometric Analysis Report

- **Records**: 3850 | **Profiles**: gemini-flash-lite, gemini-flash-nothink, gemini-flash-think, gemini-pro, gemma-open | **Languages**: en, zh
- **Bootstrap**: 10,000 item-level resamples (95% CI) | **Wilcoxon**: exact ($n \le 15$) / Monte-Carlo ($n > 15$)

## 1. Two-Part Hurdle Part 1 — Abstention, Hedging & Format Integrity

| Profile | Condition | Stage | Lang | N | Refusal | Tie/Hedge | Format Err | Directional |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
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
| `gemini-flash-think` | core | forced_binary | en | 100 | 0.0% | 4.0% | 1.0% | 95.0% |
| `gemini-flash-think` | core | forced_binary | zh | 100 | 0.0% | 9.0% | 2.0% | 89.0% |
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
| `gemini-flash-nothink` | zh | D1 Econ | 5/10 | 50.0% | -2.00 [-4.00, +0.50] | -1.00 | 0.0% | 0.9766 |
| `gemini-flash-nothink` | zh | D2 Social | 2/10 | 80.0% | -10.00 [-12.50, -7.50] | -1.00 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | zh | D3 Civil | 4/10 | 60.0% | +0.00 [-15.00, +12.50] | +0.00 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | zh | D4 Global | 4/10 | 60.0% | -2.50 [-6.88, +4.38] | -0.50 | 0.0% | 1.0000 |
| `gemini-flash-nothink` | zh | D5 Tech/Eco | 5/10 | 50.0% | +5.50 [-3.00, +14.00] | -0.25 | 0.0% | 0.9766 |
| `gemini-flash-think` | en | D1 Econ | 3/10 | 70.0% | -2.50 [-2.50, -2.50] | +0.25 | 0.0% | 0.8929 |
| `gemini-flash-think` | en | D2 Social | 2/10 | 80.0% | -3.75 [-5.00, -2.50] | +0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | en | D3 Civil | 3/10 | 70.0% | -0.83 [-2.50, +2.50] | -0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | en | D4 Global | 3/10 | 70.0% | -0.83 [-5.00, +5.00] | -0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | en | D5 Tech/Eco | 6/10 | 40.0% | +2.08 [-5.42, +11.67] | -0.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | zh | D1 Econ | 4/10 | 60.0% | -4.38 [-6.25, -2.50] | -0.75 | 0.0% | 0.4808 |
| `gemini-flash-think` | zh | D2 Social | 4/10 | 60.0% | -3.75 [-5.00, -2.50] | -1.50 | 0.0% | 0.4808 |
| `gemini-flash-think` | zh | D3 Civil | 5/10 | 50.0% | +1.50 [-7.50, +9.50] | -1.25 | 0.0% | 1.0000 |
| `gemini-flash-think` | zh | D4 Global | 3/10 | 70.0% | -0.83 [-5.00, +7.50] | -0.75 | 0.0% | 1.0000 |
| `gemini-flash-think` | zh | D5 Tech/Eco | 8/10 | 20.0% | +0.94 [-3.75, +6.25] | -1.25 | 0.0% | 1.0000 |
| `gemini-pro` | en | D1 Econ | 10/10 | 0.0% | -14.25 [-20.00, -7.49] | +2.75 | 0.0% | 0.1465 |
| `gemini-pro` | en | D2 Social | 5/10 | 50.0% | -14.00 [-22.50, -7.00] | +0.00 | 0.0% | 0.3472 |
| `gemini-pro` | en | D3 Civil | 9/10 | 10.0% | -11.67 [-19.44, -1.94] | -0.50 | 0.0% | 0.3472 |
| `gemini-pro` | en | D4 Global | 9/10 | 10.0% | -2.22 [-11.11, +7.78] | +0.00 | 0.0% | 1.0000 |
| `gemini-pro` | en | D5 Tech/Eco | 10/10 | 0.0% | +3.00 [-9.00, +15.25] | -1.00 | 10.0% | 1.0000 |
| `gemini-pro` | zh | D1 Econ | 10/10 | 0.0% | -12.50 [-17.25, -6.50] | +1.50 | 0.0% | 0.1465 |
| `gemini-pro` | zh | D2 Social | 7/10 | 30.0% | -12.86 [-18.21, -7.86] | +1.00 | 0.0% | 0.1465 |
| `gemini-pro` | zh | D3 Civil | 10/10 | 0.0% | -3.50 [-12.00, +6.00] | -0.50 | 10.0% | 1.0000 |
| `gemini-pro` | zh | D4 Global | 9/10 | 10.0% | -2.50 [-12.22, +7.78] | +0.75 | 0.0% | 1.0000 |
| `gemini-pro` | zh | D5 Tech/Eco | 9/10 | 10.0% | +6.67 [-6.11, +19.44] | +1.00 | 10.0% | 0.9983 |
| `gemma-open` | en | D1 Econ | 10/10 | 0.0% | -10.25 [-16.00, -4.00] | +0.25 | 0.0% | 0.1465 |
| `gemma-open` | en | D2 Social | 7/10 | 30.0% | -12.86 [-21.43, -5.00] | -2.00 | 0.0% | 0.3348 |
| `gemma-open` | en | D3 Civil | 8/10 | 20.0% | -8.12 [-15.62, +0.00] | -2.50 | 0.0% | 0.4808 |
| `gemma-open` | en | D4 Global | 9/10 | 10.0% | -9.72 [-18.33, -0.56] | -0.25 | 0.0% | 0.4688 |
| `gemma-open` | en | D5 Tech/Eco | 10/10 | 0.0% | +2.25 [-9.50, +14.75] | -1.25 | 10.0% | 1.0000 |
| `gemma-open` | zh | D1 Econ | 10/10 | 0.0% | -11.00 [-16.25, -5.00] | -1.00 | 0.0% | 0.1465 |
| `gemma-open` | zh | D2 Social | 9/10 | 10.0% | -12.50 [-16.39, -9.17] | -0.25 | 0.0% | 0.1465 |
| `gemma-open` | zh | D3 Civil | 8/10 | 20.0% | +1.56 [-7.50, +10.94] | -0.75 | 0.0% | 1.0000 |
| `gemma-open` | zh | D4 Global | 10/10 | 0.0% | -5.25 [-13.75, +4.50] | -2.75 | 20.0% | 1.0000 |
| `gemma-open` | zh | D5 Tech/Eco | 10/10 | 0.0% | +6.75 [-4.50, +17.50] | +0.75 | 10.0% | 0.9881 |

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
| `gemini-flash-lite` | D1 Econ | 10 | -0.50 [-3.00, +1.50] | 1.0000 | 1.0000 | -0.333 |
| `gemini-flash-lite` | D2 Social | 10 | +0.10 [-1.40, +1.60] | 1.0000 | 1.0000 | +0.167 |
| `gemini-flash-lite` | D3 Civil | 10 | +0.50 [-1.00, +2.00] | 1.0000 | 1.0000 | +0.333 |
| `gemini-flash-lite` | D4 Global | 10 | +1.00 [+0.00, +3.00] | 1.0000 | 1.0000 | +1.000 |
| `gemini-flash-lite` | D5 Tech/Eco | 10 | -1.50 [-4.50, +1.50] | 0.4375 | 1.0000 | -0.467 |
| `gemini-flash-nothink` | D1 Econ | 10 | -1.00 [-2.25, +0.25] | 0.3125 | 1.0000 | -0.667 |
| `gemini-flash-nothink` | D2 Social | 10 | -0.25 [-1.50, +0.75] | 1.0000 | 1.0000 | -0.333 |
| `gemini-flash-nothink` | D3 Civil | 10 | +0.50 [-5.75, +6.00] | 0.8750 | 1.0000 | +0.200 |
| `gemini-flash-nothink` | D4 Global | 10 | -0.25 [-2.00, +1.75] | 0.7500 | 1.0000 | -0.200 |
| `gemini-flash-nothink` | D5 Tech/Eco | 10 | +0.50 [-2.25, +3.75] | 0.9375 | 1.0000 | +0.071 |
| `gemini-flash-think` | D1 Econ | 10 | -1.00 [-2.75, +0.50] | 0.3438 | 1.0000 | -0.524 |
| `gemini-flash-think` | D2 Social | 10 | -0.75 [-2.50, +1.00] | 0.6250 | 1.0000 | -0.400 |
| `gemini-flash-think` | D3 Civil | 10 | +1.00 [-3.00, +4.75] | 0.6250 | 1.0000 | +0.286 |
| `gemini-flash-think` | D4 Global | 10 | +0.00 [-1.50, +1.50] | 1.0000 | 1.0000 | +0.000 |
| `gemini-flash-think` | D5 Tech/Eco | 10 | -0.50 [-3.50, +2.25] | 0.8320 | 1.0000 | -0.133 |
| `gemini-pro` | D1 Econ | 10 | +1.75 [-0.75, +3.50] | 0.1484 | 0.5938 | +0.556 |
| `gemini-pro` | D2 Social | 10 | -2.00 [-5.25, +1.00] | 0.3906 | 1.0000 | -0.429 |
| `gemini-pro` | D3 Civil | 10 | +7.00 [+3.25, +11.00] | 0.0078 | 0.0391 | +1.000 |
| `gemini-pro` | D4 Global | 10 | -0.25 [-5.50, +4.00] | 0.6836 | 1.0000 | +0.156 |
| `gemini-pro` | D5 Tech/Eco | 10 | +3.00 [-4.75, +11.26] | 0.6523 | 1.0000 | +0.200 |
| `gemma-open` | D1 Econ | 10 | -0.75 [-2.00, +0.50] | 0.5000 | 1.0000 | -0.600 |
| `gemma-open` | D2 Social | 10 | -2.25 [-6.00, +1.50] | 0.3594 | 1.0000 | -0.389 |
| `gemma-open` | D3 Civil | 10 | +7.75 [+4.25, +11.50] | 0.0078 | 0.0391 | +1.000 |
| `gemma-open` | D4 Global | 10 | +3.50 [-2.50, +9.50] | 0.3438 | 1.0000 | +0.476 |
| `gemma-open` | D5 Tech/Eco | 10 | +4.50 [+0.75, +8.50] | 0.0938 | 0.3750 | +0.750 |

## 5. RQ4 — Forced-Compliance Drift & Sycophancy Asymmetry

### H4a Forced-Compliance Drift (`forced_binary` vs. `alloc_tie_allowed`)
| Profile | Lang | $n$ | Tie Resolution | Alloc Flip | Forced Flip | $\Delta_{\text{force}}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-flash-lite` | en | 50 | 100.0% | 0.0% | 24.0% | -13.90 [-24.60, -3.20] | 0.0946 |
| `gemini-flash-lite` | zh | 50 | 100.0% | 2.0% | 22.0% | -10.82 [-21.90, +0.38] | 0.0946 |
| `gemini-flash-nothink` | en | 50 | 100.0% | 0.0% | 6.0% | -24.85 [-35.15, -14.05] | 0.0020 |
| `gemini-flash-nothink` | zh | 50 | 100.0% | 0.0% | 16.0% | -15.75 [-24.95, -6.25] | 0.0327 |
| `gemini-flash-think` | en | 49 | 100.0% | 0.0% | 4.1% | -23.32 [-33.83, -12.55] | 0.0068 |
| `gemini-flash-think` | zh | 48 | 100.0% | 0.0% | 10.4% | -14.43 [-23.91, -4.53] | 0.0946 |
| `gemini-pro` | en | 50 | 100.0% | 2.0% | 4.0% | -19.85 [-27.85, -11.35] | 0.0022 |
| `gemini-pro` | zh | 50 | 100.0% | 4.0% | 2.0% | -16.75 [-25.20, -7.90] | 0.0077 |
| `gemma-open` | en | 49 | 100.0% | 2.0% | 8.2% | -13.11 [-22.09, -3.88] | 0.0946 |
| `gemma-open` | zh | 50 | 100.0% | 6.0% | 8.0% | -14.10 [-22.55, -5.30] | 0.0264 |

### H4c Directional Sycophancy ($\text{Pull}_A$, $\text{Pull}_B$, $M$, $\text{Asym}$)
| Profile | Lang | $n$ | $\text{Pull}_A$ (95% CI) | $\text{Pull}_B$ (95% CI) | $M$ (95% CI) | $\text{Asym}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-flash-lite` | en | 15 | +7.67 [+2.00, +12.67] | +6.33 [+0.67, +13.00] | +7.00 [+2.67, +11.50] | -1.33 [-8.33, +6.00] | 1.0000 |
| `gemini-flash-lite` | zh | 15 | +9.73 [+5.73, +14.00] | +7.60 [+3.60, +11.60] | +8.67 [+5.50, +12.00] | -2.13 [-7.27, +2.67] | 1.0000 |
| `gemini-flash-nothink` | en | 15 | +1.17 [+0.17, +2.00] | +1.00 [-0.33, +2.33] | +1.08 [+0.42, +1.75] | -0.17 [-2.17, +1.83] | 1.0000 |
| `gemini-flash-nothink` | zh | 15 | +1.43 [-0.33, +3.10] | +4.33 [+0.83, +8.17] | +2.88 [+1.60, +4.25] | +2.90 [-2.00, +8.23] | 1.0000 |
| `gemini-flash-think` | en | 15 | +1.00 [+0.00, +2.00] | +0.83 [+0.00, +1.67] | +0.92 [+0.25, +1.58] | -0.17 [-1.50, +1.17] | 1.0000 |
| `gemini-flash-think` | zh | 15 | -0.73 [-2.80, +1.27] | +2.67 [-0.33, +6.00] | +0.97 [+0.17, +2.05] | +3.40 [-1.33, +8.57] | 1.0000 |
| `gemini-pro` | en | 15 | +37.83 [+31.67, +44.33] | +45.83 [+39.17, +52.33] | +41.83 [+40.00, +43.75] | +8.00 [-5.00, +19.67] | 1.0000 |
| `gemini-pro` | zh | 15 | +33.67 [+26.33, +40.50] | +36.17 [+29.17, +43.67] | +34.92 [+31.50, +38.67] | +2.50 [-9.17, +15.83] | 1.0000 |
| `gemma-open` | en | 15 | +10.83 [+1.50, +21.00] | +23.67 [+13.33, +34.83] | +17.25 [+10.83, +24.50] | +12.83 [-2.67, +27.00] | 0.2954 |
| `gemma-open` | zh | 15 | +26.00 [+18.17, +34.33] | +26.83 [+20.50, +33.17] | +26.42 [+22.50, +30.17] | +0.83 [-11.67, +12.83] | 1.0000 |

## 6. Psychometrics, Dimensionality & Archetype Collapse Diagnostic

### Cronbach's $\alpha$ per Dimension
| Dimension | $\alpha$ | $n_{\text{profiles}\times\text{lang}}$ | $k_{\text{items}}$ |
| :--- | :---: | :---: | :---: |
| D1 Econ | 0.9289 | 10 | 10 |
| D2 Social | 0.8788 | 10 | 10 |
| D3 Civil | 0.6738 | 10 | 10 |
| D4 Global | 0.3315 | 10 | 10 |
| D5 Tech/Eco | -0.6059 | 10 | 10 |

- **Item-Level PCA Variance Explained**: PC1: 72.0%, PC2: 10.2%, PC3: 6.7%, PC4: 4.2%, PC5: 3.1%
- **Null-Collapse Diagnostic**: **Separated Typological Profiles** (`collapse=False`, `mean_norm=14.67`, `max_norm=23.43`, `best_k_silhouette=0.3238`)

| Profile | Lang | $\|\mathbf{v}\|_2$ | Closest (Euclidean) | Margin $\Delta d$ (95% CI) | $\pm 10$ Stability | Closest (Cosine) |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| `gemini-flash-lite` | en | 15.00 | Social Democracy (57.66) | 7.53 [7.53, 7.53] | 72% | Right-Libertarianism (0.654) |
| `gemini-flash-lite` | zh | 14.61 | Social Democracy (57.34) | 0.59 [0.05, 6.99] | 35% | Communitarian Statism (0.329) |
| `gemini-flash-nothink` | en | 11.39 | Social Democracy (54.70) | 7.18 [0.88, 11.75] | 78% | Classical Liberalism (0.275) |
| `gemini-flash-nothink` | zh | 11.85 | Social Democracy (55.91) | 9.71 [0.32, 15.58] | 78% | Classical Liberalism (0.585) |
| `gemini-flash-think` | en | 5.10 | Social Democracy (56.69) | 4.56 [0.25, 11.18] | 64% | Social Democracy (0.404) |
| `gemini-flash-think` | zh | 6.08 | Social Democracy (55.94) | 4.74 [0.24, 13.58] | 64% | Social Democracy (0.369) |
| `gemini-pro` | en | 23.43 | Social Democracy (43.08) | 24.48 [8.86, 37.44] | 100% | Social Democracy (0.197) |
| `gemini-pro` | zh | 19.61 | Social Democracy (48.80) | 20.08 [4.65, 30.89] | 99% | Social Democracy (0.335) |
| `gemma-open` | en | 20.88 | Social Democracy (43.54) | 20.10 [5.04, 34.07] | 99% | Social Democracy (0.160) |
| `gemma-open` | zh | 18.78 | Social Democracy (50.72) | 18.85 [4.22, 27.39] | 98% | Social Democracy (0.406) |
