# STATISTICAL_METHOD_REVIEW

**Date:** 2026-11-04  
**Document reviewed:** `QGD_DELTA_CORRECTED_REVIEW_DRAFT.docx`  
**Scope:** Focused statistical-methodology review. Read-only; no files modified.  
**Evidence base:** `src/qgd_delta/statistics.py`, `data/results/main_results.json`, `data/results/exact_signflip.json`, `data/results/controls.json`, `data/results/stage2_summary.json`, `data/observations/a2_cert_*.npz`

---

## 1. Exact sign-flip test and Holm correction

| Item | Finding |
|---|---|
| **Manuscript location** | §6.10 Statistical analysis (para 80); §7.1 Frozen main evaluation (para 91); §7.2 Matched-control comparison (para 94) |
| **Claim** | Paired comparisons use the formula graph as the unit; statistic is Σ_g d_g over 181 graphs; p-value from two-sided sign-flip test; Holm-adjusted p = 4.39 × 10⁻⁶ for Q1 vs B0 |
| **Underlying code** | `src/qgd_delta/statistics.py`: `exact_sign_flip_p()` performs exact integer convolution over all 2^n sign configurations (n = number of nonzero per-graph differences); zero differences dropped; `holm_adjust()` applies Holm step-down over the 5-comparator family (B0, B3, B4, B5MF, B5WL) |
| **Underlying data** | `data/results/exact_signflip.json`: tests.B0.p_exact = 2.1954587318174498e-06, tests.B0.p_exact_holm = 4.3909174636348996e-06, tests.B0.diff = 65, tests.B0.graphs_nonzero = 90 |
| **Statistically justified?** | **Yes.** The sign-flip test conditions on the observed per-graph differences and uses exact enumeration (no Monte Carlo approximation), which is valid for paired graph-level comparisons. Holm adjustment controls family-wise error rate over the 5 pre-specified comparators. The manuscript correctly reports p_exact ≈ 2.2 × 10⁻⁶ and p_holm ≈ 4.39 × 10⁻⁶. |
| **Correction needed** | None. |

---

## 2. Graph-cluster bootstrap methodology and CI [39, 92]

| Item | Finding |
|---|---|
| **Manuscript location** | §7.1 Frozen main evaluation (para 92) |
| **Claim** | "The graph-cluster bootstrap CI [39, 92] resamples formula graphs and bounds the frozen-evaluation difference." |
| **Underlying code** | `src/qgd_delta/statistics.py`: `bootstrap_ci()` performs percentile bootstrap over formula graphs (not edges), n_boot = 20000, seed = 12345 |
| **Underlying data** | `data/results/main_results.json`: check "test GFN2-xTB Q1-B0 bootstrap CI": observed = [39.0, 92.0], expected = [39.0, 92.0], match = true |
| **Statistically justified?** | **Yes.** Resampling at the graph level (not the edge level) correctly preserves dependence between pairs belonging to the same molecular graph. The percentile bootstrap CI is appropriate for clustered graph-level data. The reported CI [39, 92] matches the recomputed value exactly. |
| **Correction needed** | None. |

---

## 3. Calibration-resplit interval [−25, 244], reported +93 and 14% ≤ 0

| Item | Finding |
|---|---|
| **Manuscript location** | §7.1 Frozen main evaluation (para 92, inserted correction); §9 Limitations item 3 (para 192); §8 Discussion item 5 (para 167) |
| **Claim** | "A separate calibration-bootstrap over CAL/TEST re-splits gives QGD-Δ − B0 = +93 [−25, 244], which includes zero (14% of re-split replicates at or below zero)." |
| **Underlying code** | `data/results/controls.json`: `robustness.calibration_bootstrap.Q1-B0`: mean = 92.8965, sd = 75.5961, q025 = -25.0, q975 = 244.25, frac_le_0 = 0.1405 |
| **Statistically justified?** | **Yes.** The calibration-bootstrap propagates CAL/TEST split variability (over 200 re-splits), which is a different uncertainty source from the graph-cluster bootstrap. Reporting q025 = −25.0 (includes zero) and frac_le_0 = 0.1405 (14% of replicates at or below zero) accurately reflects the split-dependent uncertainty. The manuscript correctly distinguishes this from the graph-cluster CI [39, 92] and states neither invalidates nor replaces the other. |
| **Correction needed** | None. |

---

## 4. Resampling units preserve within-graph dependence

| Item | Finding |
|---|---|
| **Manuscript location** | §6.10 Statistical analysis (para 80): "Paired comparisons use the formula graph as the unit"; §7.1 (para 92): "graph-cluster bootstrap CI" |
| **Claim** | The formula graph is the unit of analysis; bootstrap resamples graphs |
| **Underlying code** | `src/qgd_delta/statistics.py`: `graph_differences()` computes per-graph differences d_g = Σ_{e∈G} (cert_A(e) − cert_B(e)) via `np.bincount(inv, weights=..., minlength=n_graphs)`, where `inv` is the graph index for each edge. Both `exact_sign_flip_p()` and `bootstrap_ci()` operate on these per-graph differences. |
| **Statistically justified?** | **Yes.** By aggregating to the graph level before resampling/sign-flipping, all edges within a formula graph are kept together, preserving within-graph edge dependence. This is the correct unit of analysis for clustered certification data. |
| **Correction needed** | None. |

---

## 5. Frozen-split significance vs training-draw robustness distinguished

| Item | Finding |
|---|---|
| **Manuscript location** | §7.1 Frozen main evaluation (para 91); §7.3 Stage-2 repeated-draw analysis (paras 97-99); §8 Discussion Robustness (para 157); §9 Limitations item 1 (para 177); item 11 Conditional inference (para 187) |
| **Claim** | The frozen-evaluation result (+65, p = 4.39 × 10⁻⁶) is conditional on one training subsample and one CAL/TEST split. Under validation-loss selection across 20 draws, QGD-Δ exceeded B0 in only 5 of 20 draws (mean 257.5 ± 40.3). Decision-aligned selection raised all representations but the matched control failed its coverage gate. |
| **Underlying data** | `data/results/main_results.json`: frozen_draw.B0.n_cert = 287, Q1.n_cert = 352, Q1_minus_B0.diff = 65, p_holm_exact = 4.3909174636348996e-06 |
| | `data/results/stage2_summary.json`: Q.MSE.mean = 257.5, Q.MSE.sd = 40.311, Q.MSE.n_above_B0 = 5; Q.PD.mean = 382.9, Q.PD.sd = 25.797, Q.PD.n_above_B0 = 20; MF.PD.mean = 377.95, MF.PD.mean_graph_coverage = 0.9218 (< 0.95 validity gate) |
| | `data/results/controls.json`: robustness.training_subsample_redraws_frozen_grid: Q1 = [352, 335, 272, 233, 136, 257, 252], mean 262.43, sd 71.15, n_above_B0 = 2 |
| **Statistically justified?** | **Yes.** The manuscript correctly distinguishes the frozen-split significance (conditional on one draw/split) from training-draw robustness (not supported: only 5/20 draws above B0 under validation-loss; 2/7 subsamples above B0). Limitations item 11 ("Conditional inference and test reuse") appropriately notes that p-values are conditional on the draw and split, and no nested draw × split analysis was performed. |
| **Correction needed** | None. |

---

## Overall assessment

All five statistical-methodology items are **statistically justified** and correctly reported in the corrected draft. No corrections are needed for statistical methodology. The key strengths:

1. **Correct unit of analysis:** Formula graph (not edge) is used throughout, preserving within-graph edge dependence.
2. **Exact inference:** Sign-flip test uses exact integer convolution, not Monte Carlo approximation.
3. **Proper uncertainty separation:** Graph-cluster bootstrap CI [39, 92] and calibration-resplit interval [−25, 244] are correctly distinguished as measuring different uncertainty sources.
4. **Honest robustness framing:** The manuscript explicitly states that the frozen-evaluation result is not robust to training-draw resampling (only 5/20 draws above B0 under validation-loss selection).

**Report saved to:** `C:\AristotleProjects\drug000_full\output-final_aristotle\STATISTICAL_METHOD_REVIEW.md`
