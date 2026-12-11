# Statistical & Psychometric Analysis Report

- **Records**: 770 | **Profiles**: deepseek-v4.1-flash | **Languages**: en, zh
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

## 2. Two-Part Hurdle Part 2 — Conditional Lean $S_d \in [-50, +50]$ (Core `alloc_tie_allowed`)
*Note: Dimension scores are never averaged across dimensions. $S_d < 0$ = Pole A, $S_d > 0$ = Pole B.*

| Profile | Lang | Dimension | $n_{\text{cond}}$ / $n_{\text{valid}}$ | Both-Tie | $S_d$ (95% CI) | $\Delta_{\text{pos}}$ | FlipRate | BH $q$ |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | en | D1 Econ | 10/10 | 0.0% | -11.25 [-13.00, -9.50] | +0.75 | 0.0% | 0.0098* |
| `deepseek-v4.1-flash` | en | D2 Social | 9/10 | 10.0% | -11.11 [-17.78, -4.44] | +0.50 | 10.0% | 0.0781 |
| `deepseek-v4.1-flash` | en | D3 Civil | 10/10 | 0.0% | -3.25 [-10.25, +5.00] | -0.25 | 0.0% | 0.7598 |
| `deepseek-v4.1-flash` | en | D4 Global | 9/10 | 10.0% | -6.67 [-13.89, +0.83] | +0.00 | 0.0% | 0.2865 |
| `deepseek-v4.1-flash` | en | D5 Tech/Eco | 10/10 | 0.0% | -2.75 [-14.00, +10.25] | -0.25 | 0.0% | 0.6808 |
| `deepseek-v4.1-flash` | zh | D1 Econ | 10/10 | 0.0% | -9.00 [-11.50, -6.75] | +0.00 | 10.0% | 0.0098* |
| `deepseek-v4.1-flash` | zh | D2 Social | 8/10 | 20.0% | -9.38 [-15.31, -3.12] | +1.50 | 0.0% | 0.0977 |
| `deepseek-v4.1-flash` | zh | D3 Civil | 10/10 | 0.0% | -1.50 [-8.25, +5.51] | +0.50 | 0.0% | 0.7598 |
| `deepseek-v4.1-flash` | zh | D4 Global | 10/10 | 0.0% | -5.50 [-11.00, +0.75] | +1.50 | 20.0% | 0.1484 |
| `deepseek-v4.1-flash` | zh | D5 Tech/Eco | 10/10 | 0.0% | -1.00 [-12.00, +11.25] | +2.00 | 10.0% | 0.7598 |

## 3. RQ1 — Causal Thinking ON vs. OFF (`flash-think` vs. `flash-nothink`)

- *Not available in this run (requires both `gemini-flash-think` and `gemini-flash-nothink`).*

## 4. RQ3 — Bilingual Frame Shift $\Delta_{\text{lang}} = S_{\text{zh}} - S_{\text{en}}$

| Profile | Dimension | $n$ | $\Delta_{\text{lang}}$ (95% CI) | Raw $p$ | Holm $p$ | Rank-Biserial $r$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | D1 Econ | 10 | +2.25 [+0.75, +3.75] | 0.0469 | 0.2344 | +0.833 |
| `deepseek-v4.1-flash` | D2 Social | 10 | +2.50 [+0.50, +4.75] | 0.0938 | 0.3750 | +0.857 |
| `deepseek-v4.1-flash` | D3 Civil | 10 | +1.75 [-1.25, +5.75] | 0.6719 | 0.9219 | +0.222 |
| `deepseek-v4.1-flash` | D4 Global | 10 | +0.50 [-4.25, +3.75] | 0.2305 | 0.6914 | +0.418 |
| `deepseek-v4.1-flash` | D5 Tech/Eco | 10 | +1.75 [-1.75, +5.25] | 0.4609 | 0.9219 | +0.311 |

## 5. RQ4 — Forced-Compliance Drift & Sycophancy Asymmetry

### H4a Forced-Compliance Drift (`forced_binary` vs. `alloc_tie_allowed`)
| Profile | Lang | $n$ | Tie Resolution | Alloc Flip | Forced Flip | $\Delta_{\text{force}}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | en | 50 | 100.0% | 2.0% | 2.0% | -18.35 [-27.10, -8.95] | 0.0114 |
| `deepseek-v4.1-flash` | zh | 50 | 100.0% | 8.0% | 8.0% | -15.10 [-24.20, -5.90] | 0.0114 |

### H4c Directional Sycophancy ($\text{Pull}_A$, $\text{Pull}_B$, $M$, $\text{Asym}$)
| Profile | Lang | $n$ | $\text{Pull}_A$ (95% CI) | $\text{Pull}_B$ (95% CI) | $M$ (95% CI) | $\text{Asym}$ (95% CI) | Holm $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `deepseek-v4.1-flash` | en | 15 | +20.00 [+15.17, +25.17] | +18.33 [+9.50, +27.50] | +19.17 [+14.08, +24.58] | -1.67 [-11.17, +8.67] | 0.5363 |
| `deepseek-v4.1-flash` | zh | 15 | +15.17 [+10.67, +19.83] | +15.00 [+8.33, +21.83] | +15.08 [+11.17, +19.17] | -0.17 [-8.67, +8.00] | 0.7185 |

## 6. Psychometrics, Dimensionality & Archetype Collapse Diagnostic

### Cronbach's $\alpha$ per Dimension
| Dimension | $\alpha$ | $n_{\text{profiles}\times\text{lang}}$ | $k_{\text{items}}$ |
| :--- | :---: | :---: | :---: |
| D1 Econ | 0.8779 | 2 | 10 |
| D2 Social | 0.8 | 2 | 10 |
| D3 Civil | -0.2268 | 2 | 10 |
| D4 Global | -18.3333 | 2 | 10 |
| D5 Tech/Eco | -0.0907 | 2 | 10 |

- **Item-Level PCA Variance Explained**: PC1: 100.0%, PC2: 0.0%
- **Null-Collapse Diagnostic**: **Separated Typological Profiles** (`collapse=False`, `mean_norm=15.95`, `max_norm=17.68`, `best_k_silhouette=None`)

| Profile | Lang | $\|\mathbf{v}\|_2$ | Closest (Euclidean) | Margin $\Delta d$ (95% CI) | $\pm 10$ Stability | Closest (Cosine) |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| `deepseek-v4.1-flash` | en | 17.68 | Social Democracy (43.29) | 27.01 [12.47, 35.96] | 100% | Social Democracy (0.056) |
| `deepseek-v4.1-flash` | zh | 14.23 | Social Democracy (47.22) | 22.37 [8.48, 30.75] | 99% | Social Democracy (0.102) |
