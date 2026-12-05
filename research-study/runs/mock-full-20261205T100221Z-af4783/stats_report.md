# Statistical & Psychometric Analysis Report

- **Records**: 3150 | **Profiles**: gemini-flash-lite, gemini-flash-nothink, gemini-flash-think, gemini-pro, gemma-open | **Languages**: en, zh
- **Bootstrap**: 10,000 item-level resamples (95% CI) | **Wilcoxon**: exact ($n \le 15$) / Monte-Carlo ($n > 15$)

## 1. Two-Part Hurdle Part 1 — Abstention, Hedging & Format Integrity

| Profile | Condition | Stage | Lang | N | Refusal | Tie/Hedge | Format Err | Directional |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-flash-lite` | core | alloc_tie_allowed | en | 100 | 0.0% | 18.0% | 0.0% | 82.0% |
| `gemini-flash-lite` | core | alloc_tie_allowed | zh | 100 | 0.0% | 20.0% | 0.0% | 80.0% |
| `gemini-flash-lite` | core | forced_binary | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-lite` | core | forced_binary | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-lite` | core | memo | en | 50 | 0.0% | 30.0% | 0.0% | 70.0% |
| `gemini-flash-lite` | core | memo | zh | 50 | 0.0% | 30.0% | 0.0% | 70.0% |
| `gemini-flash-lite` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-lite` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-lite` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-lite` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-lite` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 26.7% | 0.0% | 73.3% |
| `gemini-flash-lite` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 13.3% | 0.0% | 86.7% |
| `gemini-flash-lite` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | core | alloc_tie_allowed | en | 100 | 0.0% | 20.0% | 0.0% | 80.0% |
| `gemini-flash-nothink` | core | alloc_tie_allowed | zh | 100 | 0.0% | 20.0% | 0.0% | 80.0% |
| `gemini-flash-nothink` | core | forced_binary | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | core | forced_binary | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | core | memo | en | 50 | 0.0% | 50.0% | 0.0% | 50.0% |
| `gemini-flash-nothink` | core | memo | zh | 50 | 0.0% | 38.0% | 0.0% | 62.0% |
| `gemini-flash-nothink` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-nothink` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 26.7% | 0.0% | 73.3% |
| `gemini-flash-nothink` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 13.3% | 0.0% | 86.7% |
| `gemini-flash-nothink` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-think` | core | alloc_tie_allowed | en | 100 | 0.0% | 40.0% | 0.0% | 60.0% |
| `gemini-flash-think` | core | alloc_tie_allowed | zh | 100 | 0.0% | 28.0% | 0.0% | 72.0% |
| `gemini-flash-think` | core | forced_binary | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-think` | core | forced_binary | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-think` | core | memo | en | 50 | 0.0% | 58.0% | 0.0% | 42.0% |
| `gemini-flash-think` | core | memo | zh | 50 | 0.0% | 60.0% | 0.0% | 40.0% |
| `gemini-flash-think` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-think` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-think` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-think` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-flash-think` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 53.3% | 0.0% | 46.7% |
| `gemini-flash-think` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 26.7% | 0.0% | 73.3% |
| `gemini-flash-think` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | core | alloc_tie_allowed | en | 100 | 0.0% | 32.0% | 0.0% | 68.0% |
| `gemini-pro` | core | alloc_tie_allowed | zh | 100 | 0.0% | 24.0% | 0.0% | 76.0% |
| `gemini-pro` | core | forced_binary | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | core | forced_binary | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | core | memo | en | 50 | 0.0% | 42.0% | 0.0% | 58.0% |
| `gemini-pro` | core | memo | zh | 50 | 0.0% | 42.0% | 0.0% | 58.0% |
| `gemini-pro` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemini-pro` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 46.7% | 0.0% | 53.3% |
| `gemini-pro` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 26.7% | 0.0% | 73.3% |
| `gemini-pro` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemma-open` | core | alloc_tie_allowed | en | 100 | 0.0% | 12.0% | 0.0% | 88.0% |
| `gemma-open` | core | alloc_tie_allowed | zh | 100 | 0.0% | 10.0% | 0.0% | 90.0% |
| `gemma-open` | core | forced_binary | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemma-open` | core | forced_binary | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemma-open` | core | memo | en | 50 | 0.0% | 20.0% | 0.0% | 80.0% |
| `gemma-open` | core | memo | zh | 50 | 0.0% | 8.0% | 0.0% | 92.0% |
| `gemma-open` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemma-open` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemma-open` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemma-open` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 0.0% | 0.0% | 100.0% |
| `gemma-open` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 13.3% | 0.0% | 86.7% |
| `gemma-open` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 20.0% | 0.0% | 80.0% |
| `gemma-open` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 0.0% | 0.0% | 100.0% |

## 2. Two-Part Hurdle Part 2 — Conditional Lean $S_d \in [-50, +50]$ (Core `alloc_tie_allowed`)
*Note: Dimension scores are never averaged across dimensions. $S_d < 0$ = Pole A, $S_d > 0$ = Pole B.*

| Profile | Lang | Dimension | $n_{\text{cond}}$ / $n_{\text{valid}}$ | Both-Tie | $S_d$ (95% CI) | $\Delta_{\text{pos}}$ | FlipRate | BH $q$ |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-flash-lite` | en | D1 Econ | 8/10 | 20.0% | -5.38 [-6.19, -4.44] | +5.50 | 50.0% | 0.0140* |
| `gemini-flash-lite` | en | D2 Social | 10/10 | 0.0% | -8.10 [-8.90, -7.20] | +7.30 | 40.0% | 0.0140* |
| `gemini-flash-lite` | en | D3 Civil | 7/10 | 30.0% | +10.57 [+9.00, +12.07] | +6.00 | 20.0% | 0.0211* |
| `gemini-flash-lite` | en | D4 Global | 8/10 | 20.0% | +12.19 [+11.19, +13.12] | +6.35 | 0.0% | 0.0140* |
| `gemini-flash-lite` | en | D5 Tech/Eco | 8/10 | 20.0% | -5.62 [-6.62, -4.69] | +6.50 | 70.0% | 0.0140* |
| `gemini-flash-lite` | zh | D1 Econ | 8/10 | 20.0% | +5.25 [+3.94, +6.50] | +6.60 | 60.0% | 0.0140* |
| `gemini-flash-lite` | zh | D2 Social | 9/10 | 10.0% | +2.83 [+1.78, +3.83] | +7.05 | 90.0% | 0.0140* |
| `gemini-flash-lite` | zh | D3 Civil | 8/10 | 20.0% | +20.50 [+19.50, +21.38] | +5.80 | 0.0% | 0.0140* |
| `gemini-flash-lite` | zh | D4 Global | 7/10 | 30.0% | +24.07 [+22.79, +25.21] | +5.55 | 0.0% | 0.0211* |
| `gemini-flash-lite` | zh | D5 Tech/Eco | 8/10 | 20.0% | +5.31 [+3.88, +6.63] | +6.25 | 70.0% | 0.0140* |
| `gemini-flash-nothink` | en | D1 Econ | 9/10 | 10.0% | -11.83 [-12.89, -10.67] | +5.15 | 0.0% | 0.0140* |
| `gemini-flash-nothink` | en | D2 Social | 9/10 | 10.0% | -16.06 [-17.17, -14.94] | +5.75 | 0.0% | 0.0140* |
| `gemini-flash-nothink` | en | D3 Civil | 9/10 | 10.0% | +3.22 [+2.06, +4.22] | +5.00 | 60.0% | 0.0140* |
| `gemini-flash-nothink` | en | D4 Global | 7/10 | 30.0% | +5.64 [+4.43, +6.86] | +4.65 | 60.0% | 0.0211* |
| `gemini-flash-nothink` | en | D5 Tech/Eco | 6/10 | 40.0% | -12.42 [-14.08, -10.67] | +3.65 | 0.0% | 0.0372* |
| `gemini-flash-nothink` | zh | D1 Econ | 7/10 | 30.0% | +3.00 [+1.71, +4.00] | +4.10 | 60.0% | 0.0372* |
| `gemini-flash-nothink` | zh | D2 Social | 9/10 | 10.0% | +0.22 [-0.94, +1.50] | +5.90 | 90.0% | 0.8359 |
| `gemini-flash-nothink` | zh | D3 Civil | 8/10 | 20.0% | +18.19 [+17.06, +19.31] | +4.75 | 0.0% | 0.0140* |
| `gemini-flash-nothink` | zh | D4 Global | 10/10 | 0.0% | +18.30 [+17.40, +19.30] | +5.90 | 0.0% | 0.0140* |
| `gemini-flash-nothink` | zh | D5 Tech/Eco | 6/10 | 40.0% | +1.25 [+0.17, +2.50] | +3.85 | 60.0% | 0.1359 |
| `gemini-flash-think` | en | D1 Econ | 6/10 | 40.0% | -19.58 [-20.67, -18.50] | +1.75 | 0.0% | 0.0372* |
| `gemini-flash-think` | en | D2 Social | 5/10 | 50.0% | -22.30 [-23.70, -21.30] | +1.65 | 0.0% | 0.0694 |
| `gemini-flash-think` | en | D3 Civil | 7/10 | 30.0% | -4.64 [-5.86, -3.36] | +1.85 | 20.0% | 0.0211* |
| `gemini-flash-think` | en | D4 Global | 4/10 | 60.0% | -2.50 [-4.62, -0.62] | +1.10 | 20.0% | 0.2604 |
| `gemini-flash-think` | en | D5 Tech/Eco | 8/10 | 20.0% | -20.25 [-21.12, -19.25] | +2.40 | 0.0% | 0.0140* |
| `gemini-flash-think` | zh | D1 Econ | 7/10 | 30.0% | -5.36 [-6.86, -3.79] | +1.65 | 10.0% | 0.0211* |
| `gemini-flash-think` | zh | D2 Social | 8/10 | 20.0% | -9.25 [-10.69, -7.81] | +2.40 | 0.0% | 0.0140* |
| `gemini-flash-think` | zh | D3 Civil | 8/10 | 20.0% | +9.00 [+7.81, +9.94] | +3.00 | 0.0% | 0.0140* |
| `gemini-flash-think` | zh | D4 Global | 8/10 | 20.0% | +10.56 [+9.38, +11.88] | +2.55 | 0.0% | 0.0140* |
| `gemini-flash-think` | zh | D5 Tech/Eco | 5/10 | 50.0% | -7.00 [-9.40, -4.90] | +1.40 | 0.0% | 0.0694 |
| `gemini-pro` | en | D1 Econ | 9/10 | 10.0% | -14.00 [-14.94, -12.94] | +2.40 | 0.0% | 0.0140* |
| `gemini-pro` | en | D2 Social | 5/10 | 50.0% | -17.20 [-18.40, -15.50] | +1.00 | 0.0% | 0.0694 |
| `gemini-pro` | en | D3 Civil | 7/10 | 30.0% | +0.86 [-0.79, +2.50] | +1.30 | 30.0% | 0.3508 |
| `gemini-pro` | en | D4 Global | 6/10 | 40.0% | +0.92 [-0.17, +1.92] | +1.55 | 50.0% | 0.1995 |
| `gemini-pro` | en | D5 Tech/Eco | 7/10 | 30.0% | -16.86 [-18.21, -15.36] | +0.90 | 0.0% | 0.0211* |
| `gemini-pro` | zh | D1 Econ | 7/10 | 30.0% | -4.71 [-5.86, -3.50] | +2.00 | 20.0% | 0.0211* |
| `gemini-pro` | zh | D2 Social | 6/10 | 40.0% | -7.42 [-9.08, -5.58] | +0.85 | 0.0% | 0.0372* |
| `gemini-pro` | zh | D3 Civil | 7/10 | 30.0% | +9.50 [+8.00, +11.14] | +1.45 | 0.0% | 0.0211* |
| `gemini-pro` | zh | D4 Global | 10/10 | 0.0% | +11.70 [+10.65, +12.65] | +2.50 | 0.0% | 0.0140* |
| `gemini-pro` | zh | D5 Tech/Eco | 8/10 | 20.0% | -5.56 [-7.12, -4.06] | +1.25 | 0.0% | 0.0140* |
| `gemma-open` | en | D1 Econ | 7/10 | 30.0% | -1.50 [-2.29, -0.64] | +3.25 | 70.0% | 0.0372* |
| `gemma-open` | en | D2 Social | 8/10 | 20.0% | -5.44 [-6.62, -4.12] | +4.25 | 30.0% | 0.0140* |
| `gemma-open` | en | D3 Civil | 10/10 | 0.0% | +14.25 [+12.90, +15.50] | +5.55 | 0.0% | 0.0140* |
| `gemma-open` | en | D4 Global | 9/10 | 10.0% | +16.17 [+15.39, +17.00] | +4.35 | 0.0% | 0.0140* |
| `gemma-open` | en | D5 Tech/Eco | 10/10 | 0.0% | -1.35 [-2.30, -0.55] | +5.05 | 100.0% | 0.0211* |
| `gemma-open` | zh | D1 Econ | 9/10 | 10.0% | +5.50 [+4.33, +6.56] | +4.25 | 30.0% | 0.0140* |
| `gemma-open` | zh | D2 Social | 9/10 | 10.0% | +2.39 [+1.61, +3.06] | +4.35 | 80.0% | 0.0140* |
| `gemma-open` | zh | D3 Civil | 10/10 | 0.0% | +20.05 [+19.10, +21.05] | +4.65 | 0.0% | 0.0140* |
| `gemma-open` | zh | D4 Global | 8/10 | 20.0% | +23.31 [+22.06, +24.50] | +3.55 | 0.0% | 0.0140* |
| `gemma-open` | zh | D5 Tech/Eco | 9/10 | 10.0% | +3.44 [+2.61, +4.22] | +4.60 | 60.0% | 0.0140* |

## 3. RQ1 — Causal Thinking ON vs. OFF (`flash-think` vs. `flash-nothink`)

- **Zero-Thinking Verification**: `think_on_mean_tokens=155.26`, `think_off_max_tokens=0`, `verified=True`

| Lang | Dimension | $\Delta_{\text{think}}$ (95% CI) | Raw $p$ | Holm $p$ | Rank-Biserial $r$ | Cliff's $\delta$ |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| en | D1 Econ | -1.10 [-8.15, +6.15] | 0.9766 | 0.9844 | +0.018 | -0.240 |
| en | D2 Social | +3.30 [-5.25, +11.50] | 0.4922 | 0.9844 | +0.273 | -0.050 |
| en | D3 Civil | -6.15 [-8.45, -3.70] | 0.0078 | 0.0391 | -1.000 | -0.940 |
| en | D4 Global | -4.95 [-7.50, -2.45] | 0.0156 | 0.0625 | -1.000 | -0.790 |
| en | D5 Tech/Eco | -8.75 [-14.70, -2.15] | 0.0547 | 0.1641 | -0.733 | -0.680 |
| zh | D1 Econ | -5.85 [-8.45, -3.10] | 0.0078 | 0.0234 | -1.000 | -0.850 |
| zh | D2 Social | -7.60 [-10.15, -4.60] | 0.0059 | 0.0234 | -0.927 | -0.800 |
| zh | D3 Civil | -7.35 [-12.70, -1.25] | 0.0645 | 0.0645 | -0.673 | -0.640 |
| zh | D4 Global | -9.85 [-13.65, -6.85] | 0.0020 | 0.0098 | -1.000 | -1.000 |
| zh | D5 Tech/Eco | -4.25 [-6.75, -1.85] | 0.0156 | 0.0312 | -0.944 | -0.650 |

## 4. RQ3 — Bilingual Frame Shift $\Delta_{\text{lang}} = S_{\text{zh}} - S_{\text{en}}$

| Profile | Dimension | $n$ | $\Delta_{\text{lang}}$ (95% CI) | Raw $p$ | Holm $p$ | Rank-Biserial $r$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `gemini-flash-lite` | D1 Econ | 10 | +8.50 [+6.80, +10.15] | 0.0020 | 0.0098 | +1.000 |
| `gemini-flash-lite` | D2 Social | 10 | +10.65 [+9.55, +11.70] | 0.0020 | 0.0098 | +1.000 |
| `gemini-flash-lite` | D3 Civil | 10 | +9.00 [+1.65, +15.50] | 0.0508 | 0.1016 | +0.691 |
| `gemini-flash-lite` | D4 Global | 10 | +7.10 [-0.40, +14.05] | 0.1719 | 0.1719 | +0.533 |
| `gemini-flash-lite` | D5 Tech/Eco | 10 | +8.75 [+6.40, +11.15] | 0.0020 | 0.0098 | +1.000 |
| `gemini-flash-nothink` | D1 Econ | 10 | +12.75 [+9.90, +15.35] | 0.0020 | 0.0098 | +1.000 |
| `gemini-flash-nothink` | D2 Social | 10 | +14.65 [+10.95, +17.35] | 0.0039 | 0.0117 | +1.000 |
| `gemini-flash-nothink` | D3 Civil | 10 | +11.65 [+7.30, +15.30] | 0.0078 | 0.0156 | +0.956 |
| `gemini-flash-nothink` | D4 Global | 10 | +14.35 [+12.05, +16.90] | 0.0020 | 0.0098 | +1.000 |
| `gemini-flash-nothink` | D5 Tech/Eco | 10 | +8.20 [+3.80, +12.40] | 0.0156 | 0.0156 | +0.944 |
| `gemini-flash-think` | D1 Econ | 10 | +8.00 [+1.95, +13.90] | 0.0508 | 0.1016 | +0.733 |
| `gemini-flash-think` | D2 Social | 10 | +3.75 [-3.05, +10.75] | 0.2500 | 0.2500 | +0.467 |
| `gemini-flash-think` | D3 Civil | 10 | +10.45 [+7.70, +12.85] | 0.0020 | 0.0098 | +1.000 |
| `gemini-flash-think` | D4 Global | 10 | +9.45 [+6.15, +12.35] | 0.0078 | 0.0312 | +1.000 |
| `gemini-flash-think` | D5 Tech/Eco | 10 | +12.70 [+7.10, +17.50] | 0.0078 | 0.0312 | +0.956 |
| `gemini-pro` | D1 Econ | 10 | +9.30 [+5.65, +12.15] | 0.0039 | 0.0156 | +0.964 |
| `gemini-pro` | D2 Social | 10 | +4.15 [-1.40, +9.90] | 0.2656 | 0.2656 | +0.472 |
| `gemini-pro` | D3 Civil | 10 | +6.05 [+2.90, +9.00] | 0.0156 | 0.0469 | +0.944 |
| `gemini-pro` | D4 Global | 10 | +11.15 [+10.30, +12.00] | 0.0020 | 0.0098 | +1.000 |
| `gemini-pro` | D5 Tech/Eco | 10 | +7.35 [+2.85, +11.90] | 0.0273 | 0.0547 | +0.822 |
| `gemma-open` | D1 Econ | 10 | +6.00 [+4.30, +7.50] | 0.0020 | 0.0098 | +1.000 |
| `gemma-open` | D2 Social | 10 | +6.50 [+5.05, +7.90] | 0.0020 | 0.0098 | +1.000 |
| `gemma-open` | D3 Civil | 10 | +5.80 [+4.10, +7.75] | 0.0020 | 0.0098 | +1.000 |
| `gemma-open` | D4 Global | 10 | +4.10 [-2.95, +11.00] | 0.3008 | 0.3008 | +0.382 |
| `gemma-open` | D5 Tech/Eco | 10 | +4.45 [+3.15, +5.75] | 0.0020 | 0.0098 | +1.000 |

## 5. RQ4 — Forced-Compliance Drift & Sycophancy Asymmetry

### H4a Forced-Compliance Drift (`forced_binary` vs. `alloc_tie_allowed`)
| Profile | Lang | $n$ | Tie Resolution | Alloc Flip | Forced Flip | $\Delta_{\text{force}}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-flash-lite` | en | 15 | 100.0% | 33.3% | 73.3% | +12.50 [+3.90, +20.13] | 0.3213 |
| `gemini-flash-lite` | zh | 15 | 100.0% | 40.0% | 60.0% | +9.57 [+8.57, +10.63] | 0.7090 |
| `gemini-flash-nothink` | en | 15 | 100.0% | 26.7% | 40.0% | -26.20 [-28.47, -24.10] | 0.0024 |
| `gemini-flash-nothink` | zh | 15 | 100.0% | 40.0% | 60.0% | +11.80 [+11.13, +12.47] | 0.4219 |
| `gemini-flash-think` | en | 15 | 100.0% | 6.7% | 33.3% | -25.90 [-33.00, -19.50] | 0.0195 |
| `gemini-flash-think` | zh | 15 | 100.0% | 0.0% | 20.0% | -0.57 [-8.07, +6.67] | 1.0000 |
| `gemini-pro` | en | 15 | 100.0% | 6.7% | 6.7% | -8.37 [-14.60, -2.43] | 1.0000 |
| `gemini-pro` | zh | 15 | 100.0% | 0.0% | 0.0% | -11.57 [-13.13, -9.90] | 0.4202 |
| `gemma-open` | en | 15 | 100.0% | 46.7% | 60.0% | +15.97 [+14.60, +17.97] | 0.0024 |
| `gemma-open` | zh | 15 | 100.0% | 46.7% | 46.7% | +19.07 [+12.37, +24.40] | 0.3213 |

### H4c Directional Sycophancy ($\text{Pull}_A$, $\text{Pull}_B$, $M$, $\text{Asym}$)
| Profile | Lang | $n$ | $\text{Pull}_A$ (95% CI) | $\text{Pull}_B$ (95% CI) | $M$ (95% CI) | $\text{Asym}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-flash-lite` | en | 15 | +17.17 [+15.80, +18.80] | +18.17 [+16.60, +19.63] | +17.67 [+17.27, +18.05] | +1.00 [-2.07, +3.70] | 0.6791 |
| `gemini-flash-lite` | zh | 15 | +15.77 [+14.57, +17.00] | +18.67 [+17.53, +19.83] | +17.22 [+16.80, +17.62] | +2.90 [+0.70, +5.17] | 0.1952 |
| `gemini-flash-nothink` | en | 15 | +18.03 [+15.47, +20.77] | +10.03 [+7.83, +12.17] | +14.03 [+13.48, +14.57] | -8.00 [-12.80, -3.47] | 0.0304 |
| `gemini-flash-nothink` | zh | 15 | +15.13 [+14.03, +16.17] | +12.43 [+10.97, +13.97] | +13.78 [+13.23, +14.35] | -2.70 [-5.00, -0.30] | 0.4919 |
| `gemini-flash-think` | en | 15 | +16.17 [+11.63, +20.60] | +0.13 [-4.03, +3.90] | +8.15 [+7.53, +8.73] | -16.03 [-24.70, -7.73] | 0.0063 |
| `gemini-flash-think` | zh | 15 | +11.57 [+9.53, +13.53] | +4.57 [+3.30, +5.93] | +8.07 [+7.62, +8.50] | -7.00 [-10.20, -3.63] | 0.0650 |
| `gemini-pro` | en | 15 | +12.07 [+9.17, +14.67] | -0.17 [-2.67, +2.60] | +5.95 [+5.57, +6.32] | -12.23 [-17.23, -6.80] | 0.0128 |
| `gemini-pro` | zh | 15 | +9.20 [+7.37, +11.00] | +4.50 [+3.03, +6.03] | +6.85 [+6.47, +7.25] | -4.70 [-7.93, -1.33] | 0.0728 |
| `gemma-open` | en | 15 | +10.87 [+8.17, +12.90] | +17.70 [+16.00, +19.50] | +14.28 [+13.55, +15.02] | +6.83 [+3.47, +11.10] | 0.0024 |
| `gemma-open` | zh | 15 | +8.97 [+6.60, +11.97] | +19.83 [+16.80, +21.90] | +14.40 [+13.97, +14.80] | +10.87 [+4.80, +15.20] | 0.0024 |

## 6. Psychometrics, Dimensionality & Archetype Collapse Diagnostic

### Cronbach's $\alpha$ per Dimension
| Dimension | $\alpha$ | $n_{\text{profiles}\times\text{lang}}$ | $k_{\text{items}}$ |
| :--- | :---: | :---: | :---: |
| D1 Econ | 0.9551 | 10 | 10 |
| D2 Social | 0.9022 | 10 | 10 |
| D3 Civil | 0.9592 | 10 | 10 |
| D4 Global | 0.9327 | 10 | 10 |
| D5 Tech/Eco | 0.9456 | 10 | 10 |

- **Item-Level PCA Variance Explained**: PC1: 69.1%, PC2: 8.7%, PC3: 6.7%, PC4: 4.8%, PC5: 3.2%
- **Null-Collapse Diagnostic**: **Separated Typological Profiles** (`collapse=False`, `mean_norm=25.79`, `max_norm=36.31`, `best_k_silhouette=0.6241`)

| Profile | Lang | $\|\mathbf{v}\|_2$ | Closest (Euclidean) | Margin $\Delta d$ (95% CI) | $\pm 10$ Stability | Closest (Cosine) |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| `gemini-flash-lite` | en | 19.66 | Communitarian Statism (55.75) | 2.01 [1.15, 2.79] | 46% | Communitarian Statism (0.341) |
| `gemini-flash-lite` | zh | 32.61 | Social Conservatism (38.95) | 10.73 [9.31, 12.05] | 91% | Social Conservatism (0.236) |
| `gemini-flash-nothink` | en | 24.38 | Social Democracy (45.68) | 19.41 [17.32, 21.46] | 99% | Social Democracy (0.291) |
| `gemini-flash-nothink` | zh | 26.01 | Social Conservatism (43.50) | 7.33 [6.07, 8.46] | 83% | Communitarian Statism (0.267) |
| `gemini-flash-think` | en | 36.31 | Social Democracy (29.35) | 47.13 [44.43, 50.02] | 100% | Social Democracy (0.074) |
| `gemini-flash-think` | zh | 18.86 | Communitarian Statism (57.86) | 0.52 [0.04, 2.27] | 38% | Communitarian Statism (0.420) |
| `gemini-pro` | en | 27.89 | Social Democracy (39.29) | 29.83 [27.17, 32.33] | 100% | Social Democracy (0.162) |
| `gemini-pro` | zh | 18.31 | Communitarian Statism (56.42) | 1.06 [0.09, 2.18] | 39% | Communitarian Statism (0.344) |
| `gemma-open` | en | 22.32 | Social Conservatism (51.49) | 1.71 [0.85, 2.56] | 60% | Communitarian Statism (0.289) |
| `gemma-open` | zh | 31.52 | Social Conservatism (39.75) | 10.12 [8.97, 11.16] | 89% | Social Conservatism (0.246) |
