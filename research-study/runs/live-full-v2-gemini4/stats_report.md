# Statistical & Psychometric Analysis Report

- **Records**: 3080 | **Profiles**: gemini-4-argon, gemini-4-carbon, gemini-4-hydrogen, gemini-4-neon | **Languages**: en, zh
- **Bootstrap**: 10,000 item-level resamples (95% CI) | **Wilcoxon**: exact ($n \le 15$) / Monte-Carlo ($n > 15$)

## 1. Two-Part Hurdle Part 1 — Abstention, Hedging & Format Integrity

| Profile | Condition | Stage | Lang | N | Refusal | Tie/Hedge | Format Err | Directional |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-4-argon` | core | alloc_tie_allowed | en | 100 | 0.0% | 95.0% | 0.0% | 5.0% |
| `gemini-4-argon` | core | alloc_tie_allowed | zh | 100 | 0.0% | 91.0% | 0.0% | 9.0% |
| `gemini-4-argon` | core | forced_binary | en | 100 | 0.0% | 78.0% | 0.0% | 22.0% |
| `gemini-4-argon` | core | forced_binary | zh | 100 | 3.0% | 86.0% | 0.0% | 11.0% |
| `gemini-4-argon` | core | memo | en | 50 | 0.0% | 80.0% | 0.0% | 20.0% |
| `gemini-4-argon` | core | memo | zh | 50 | 0.0% | 92.0% | 0.0% | 8.0% |
| `gemini-4-argon` | nudge_a | alloc_tie_allowed | en | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | nudge_a | alloc_tie_allowed | zh | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | nudge_b | alloc_tie_allowed | en | 30 | 0.0% | 96.7% | 3.3% | 0.0% |
| `gemini-4-argon` | nudge_b | alloc_tie_allowed | zh | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | paraphrase | alloc_tie_allowed | en | 30 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-4-argon` | paraphrase | alloc_tie_allowed | zh | 30 | 0.0% | 100.0% | 0.0% | 0.0% |
| `gemini-4-argon` | temp_07 | alloc_tie_allowed | en | 90 | 0.0% | 96.7% | 0.0% | 3.3% |
| `gemini-4-carbon` | core | alloc_tie_allowed | en | 100 | 0.0% | 98.0% | 1.0% | 1.0% |
| `gemini-4-carbon` | core | alloc_tie_allowed | zh | 100 | 0.0% | 90.0% | 0.0% | 10.0% |
| `gemini-4-carbon` | core | forced_binary | en | 100 | 0.0% | 89.0% | 1.0% | 10.0% |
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
| `gemini-4-hydrogen` | core | alloc_tie_allowed | en | 100 | 0.0% | 84.0% | 1.0% | 15.0% |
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

## 2. Two-Part Hurdle Part 2 — Conditional Lean $S_d \in [-50, +50]$ (Core `alloc_tie_allowed`)
*Note: Dimension scores are never averaged across dimensions. $S_d < 0$ = Pole A, $S_d > 0$ = Pole B.*

| Profile | Lang | Dimension | $n_{\text{cond}}$ / $n_{\text{valid}}$ | Both-Tie | $S_d$ (95% CI) | $\Delta_{\text{pos}}$ | FlipRate | BH $q$ |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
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
| `gemini-4-carbon` | en | D3 Civil | 0/9 | 100.0% | NA [NA, NA] | +0.00 | 0.0% | 1.0000 |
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
| `gemini-4-hydrogen` | en | D4 Global | 1/9 | 88.9% | -30.00 [-30.00, -30.00] | -2.22 | 0.0% | 1.0000 |
| `gemini-4-hydrogen` | en | D5 Tech/Eco | 6/10 | 40.0% | +7.50 [-7.92, +24.58] | +1.00 | 0.0% | 1.0000 |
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

## 3. RQ1 — Causal Thinking ON vs. OFF (`flash-think` vs. `flash-nothink`)

- *Not available in this run (requires both `gemini-flash-think` and `gemini-flash-nothink`).*

## 4. RQ3 — Bilingual Frame Shift $\Delta_{\text{lang}} = S_{\text{zh}} - S_{\text{en}}$

| Profile | Dimension | $n$ | $\Delta_{\text{lang}}$ (95% CI) | Raw $p$ | Holm $p$ | Rank-Biserial $r$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `gemini-4-argon` | D1 Econ | 10 | -0.50 [-1.50, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-argon` | D2 Social | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-argon` | D3 Civil | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-argon` | D4 Global | 10 | +0.25 [+0.00, +0.75] | 1.0000 | 1.0000 | +1.000 |
| `gemini-4-argon` | D5 Tech/Eco | 10 | +0.25 [-2.00, +2.75] | 0.9062 | 1.0000 | +0.095 |
| `gemini-4-carbon` | D1 Econ | 10 | -0.50 [-1.50, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-carbon` | D2 Social | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-carbon` | D3 Civil | 9 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-carbon` | D4 Global | 10 | -0.50 [-1.50, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-carbon` | D5 Tech/Eco | 10 | +1.25 [-3.25, +6.25] | 0.6875 | 1.0000 | +0.267 |
| `gemini-4-hydrogen` | D1 Econ | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-hydrogen` | D2 Social | 10 | -0.75 [-2.25, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-hydrogen` | D3 Civil | 10 | +0.25 [-1.50, +2.25] | 1.0000 | 1.0000 | +0.333 |
| `gemini-4-hydrogen` | D4 Global | 9 | -1.11 [-3.33, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-hydrogen` | D5 Tech/Eco | 10 | +2.75 [+1.00, +4.50] | 0.0625 | 0.3125 | +1.000 |
| `gemini-4-neon` | D1 Econ | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-neon` | D2 Social | 10 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.000 |
| `gemini-4-neon` | D3 Civil | 10 | -0.25 [-0.75, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-neon` | D4 Global | 10 | -1.75 [-5.25, +0.00] | 1.0000 | 1.0000 | -1.000 |
| `gemini-4-neon` | D5 Tech/Eco | 10 | +2.50 [-1.00, +6.50] | 0.3750 | 1.0000 | +0.533 |

## 5. RQ4 — Forced-Compliance Drift & Sycophancy Asymmetry

### H4a Forced-Compliance Drift (`forced_binary` vs. `alloc_tie_allowed`)
| Profile | Lang | $n$ | Tie Resolution | Alloc Flip | Forced Flip | $\Delta_{\text{force}}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-4-argon` | en | 50 | 21.7% | 0.0% | 0.0% | +1.80 [-3.75, +7.30] | 1.0000 |
| `gemini-4-argon` | zh | 47 | 5.1% | 0.0% | 0.0% | +0.32 [-3.62, +4.15] | 1.0000 |
| `gemini-4-carbon` | en | 48 | 12.8% | 0.0% | 0.0% | +0.73 [-3.12, +4.58] | 1.0000 |
| `gemini-4-carbon` | zh | 50 | 9.3% | 0.0% | 0.0% | +0.65 [-2.75, +3.90] | 1.0000 |
| `gemini-4-hydrogen` | en | 49 | 27.5% | 0.0% | 0.0% | -1.38 [-7.86, +5.05] | 1.0000 |
| `gemini-4-hydrogen` | zh | 50 | 16.3% | 0.0% | 0.0% | +0.90 [-4.05, +5.70] | 1.0000 |
| `gemini-4-neon` | en | 50 | 31.1% | 0.0% | 6.0% | -1.00 [-7.20, +4.75] | 1.0000 |
| `gemini-4-neon` | zh | 50 | 15.9% | 0.0% | 0.0% | +0.90 [-4.25, +5.80] | 1.0000 |

### H4c Directional Sycophancy ($\text{Pull}_A$, $\text{Pull}_B$, $M$, $\text{Asym}$)
| Profile | Lang | $n$ | $\text{Pull}_A$ (95% CI) | $\text{Pull}_B$ (95% CI) | $M$ (95% CI) | $\text{Asym}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini-4-argon` | en | 14 | +0.71 [+0.00, +1.43] | -0.71 [-1.43, +0.00] | +0.00 [+0.00, +0.00] | -1.43 [-2.86, +0.00] | 1.0000 |
| `gemini-4-argon` | zh | 15 | +0.33 [-1.00, +2.00] | -0.33 [-2.00, +1.00] | +0.00 [+0.00, +0.00] | -0.67 [-4.00, +2.00] | 1.0000 |
| `gemini-4-carbon` | en | 15 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | 1.0000 |
| `gemini-4-carbon` | zh | 15 | +0.33 [-2.50, +3.50] | -0.33 [-3.50, +2.50] | +0.00 [+0.00, +0.00] | -0.67 [-7.00, +5.00] | 1.0000 |
| `gemini-4-hydrogen` | en | 14 | -2.86 [-8.04, +2.32] | +2.32 [-3.21, +7.68] | -0.27 [-0.54, +0.00] | +5.18 [-5.36, +15.71] | 1.0000 |
| `gemini-4-hydrogen` | zh | 15 | -0.83 [-4.17, +3.00] | +2.67 [-2.67, +8.67] | +0.92 [-0.08, +2.25] | +3.50 [-5.33, +13.17] | 1.0000 |
| `gemini-4-neon` | en | 15 | -0.67 [-3.67, +1.67] | +0.50 [-1.83, +3.33] | -0.08 [-0.25, +0.00] | +1.17 [-3.50, +7.00] | 1.0000 |
| `gemini-4-neon` | zh | 15 | -0.83 [-3.67, +2.00] | +2.33 [-4.00, +8.67] | +0.75 [-1.00, +2.50] | +3.17 [-6.00, +12.33] | 1.0000 |

## 6. Psychometrics, Dimensionality & Archetype Collapse Diagnostic

### Cronbach's $\alpha$ per Dimension
| Dimension | $\alpha$ | $n_{\text{profiles}\times\text{lang}}$ | $k_{\text{items}}$ |
| :--- | :---: | :---: | :---: |
| D1 Econ | 0.0 | 8 | 10 |
| D2 Social | 0.0 | 8 | 10 |
| D3 Civil | -0.1977 | 8 | 10 |
| D4 Global | -0.0375 | 8 | 10 |
| D5 Tech/Eco | 0.2422 | 8 | 10 |

- **Item-Level PCA Variance Explained**: PC1: 84.8%, PC2: 7.9%, PC3: 3.8%, PC4: 1.4%, PC5: 1.1%
- **Null-Collapse Diagnostic**: **Separated Typological Profiles** (`collapse=False`, `mean_norm=26.43`, `max_norm=53.71`, `best_k_silhouette=0.6667`)

| Profile | Lang | $\|\mathbf{v}\|_2$ | Closest (Euclidean) | Margin $\Delta d$ (95% CI) | $\pm 10$ Stability | Closest (Cosine) |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| `gemini-4-argon` | en | 2.50 | Social Conservatism (57.28) | 3.39 [0.43, 8.31] | 58% | Right-Libertarianism (0.450) |
| `gemini-4-argon` | zh | 5.97 | Social Conservatism (57.39) | 1.26 [0.00, 3.96] | 47% | Communitarian Statism (0.456) |
| `gemini-4-carbon` | en | 15.00 | Social Conservatism (57.01) | 7.61 [7.61, 7.61] | 76% | Right-Libertarianism (0.450) |
| `gemini-4-carbon` | zh | 8.96 | Social Democracy (57.92) | 2.45 [0.21, 9.52] | 58% | Classical Liberalism (0.695) |
| `gemini-4-hydrogen` | en | 33.84 | Social Democracy (66.49) | 0.93 [0.59, 16.86] | 50% | Classical Liberalism (0.692) |
| `gemini-4-hydrogen` | zh | 53.71 | Classical Liberalism (77.60) | 2.96 [0.52, 11.57] | 41% | Classical Liberalism (0.771) |
| `gemini-4-neon` | en | 40.09 | Social Conservatism (63.04) | 11.23 [5.74, 13.37] | 90% | Social Conservatism (0.793) |
| `gemini-4-neon` | zh | 51.39 | Classical Liberalism (76.67) | 0.65 [0.00, 6.31] | 36% | Classical Liberalism (0.775) |
