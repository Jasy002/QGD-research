# END_TO_END_REPRODUCIBILITY_AUDIT

**Date:** 2026-11-04  
**Scope:** Read-only end-to-end scientific result reproducibility audit. No project files modified.  
**Package root:** `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`  
**Manuscript root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`

## Classification Legend

| Code | Meaning |
|---|---|
| **A** — Independently reproduced | Recomputed from available inputs using the actual pipeline code (`certification.py`, `statistics.py`, `finite_shot_analysis.py`, `reproduce_all.py`) |
| **B** — Independently checked | Recomputed from saved intermediate data (per-run arrays, per_draw lists), but not the full pipeline |
| **C** — Stored-output verified | Consistent with saved JSON/CSV outputs, but not independently recomputed |
| **D** — Not reproducible | Required inputs, code, or configuration unavailable |

---

## 1. FROZEN EVALUATION (GFN2-xTB, single draw seed 20260929)

### 1.1 QGD-Δ (Q1) = 352 certificates, 0 wrong

| Attribute | Value |
|---|---|
| Classification | **A** — Independently reproduced |
| Source file | `data/observations/a2_cert_Q1.npz` |
| Code path | `src/qgd_delta/certification.py` — `recompute_decisions()`, `summarize()` |
| Command | `scripts/reproduce_all.py` — `certification.summarize(certification.load_observations("Q1"))` |
| Recomputed value | n_cert = 352, n_wrong = 0 |
| Stored value | `data/results/main_results.json`: `models.Q1.GFN2-xTB.n_cert` = 352, `n_wrong` = 0 |
| Corroborating file | `data/results/controls.json`: `frozen_draw.Q1.n_cert` = 352 |
| Indicator verification | `cert_exact_match` = true, `wrong_exact_match` = true, `cov_exact_match` = true (in `outputs/recomputed/core_recomputation.json`) |
| Reproducibility | Fully reproducible from bundled npz observations |
| Limitations | Upstream QM9/G4(MP2) reference data not bundled; bound construction not re-derived |

### 1.2 B0 = 287 certificates, 2 wrong

| Attribute | Value |
|---|---|
| Classification | **A** — Independently reproduced |
| Source file | `data/observations/a2_cert_B0.npz` |
| Code path | `src/qgd_delta/certification.py` — `recompute_decisions()`, `summarize()` |
| Command | `scripts/reproduce_all.py` — expected = `{"B0": (287, 2), ...}` |
| Recomputed value | n_cert = 287, n_wrong = 2 |
| Stored value | `main_results.json`: `models.B0.GFN2-xTB.n_cert` = 287, `n_wrong` = 2 |
| Corroborating file | `controls.json`: `frozen_draw.B0.n_cert` = 287, `n_wrong` = 2 |
| Indicator verification | All exact matches true, 0 mismatches |
| Reproducibility | Fully reproducible |
| Limitations | Same as QGD-Δ above |

### 1.3 B5MF (mean-field) = 358 certificates, 0 wrong

| Attribute | Value |
|---|---|
| Classification | **A** — Independently reproduced |
| Source file | `data/observations/a2_cert_B5MF.npz` |
| Code path | `src/qgd_delta/certification.py` |
| Recomputed value | n_cert = 358, n_wrong = 0 |
| Stored value | `main_results.json`: `models.B5MF.GFN2-xTB.n_cert` = 358 |
| Indicator verification | `cert_exact_match` = true |
| Reproducibility | Fully reproducible |

### 1.4 Q1 − B0 = +65 certificates

| Attribute | Value |
|---|---|
| Classification | **A** — Independently reproduced |
| Source file | `data/observations/a2_cert_Q1.npz`, `a2_cert_B0.npz` |
| Code path | `src/qgd_delta/statistics.py` — `graph_differences()` |
| Recomputed value | diff = 65 (352 − 287) |
| Stored value | `main_results.json`: check "test GFN2-xTB Q1-B0 diff": observed=65, expected=65.0, match=true |
| Corroborating file | `exact_signflip.json`: `tests.B0.diff` = 65 |
| Controls corroboration | `controls.json`: `frozen_draw.B0.Q1_minus_model.diff` = 65 |
| Reproducibility | Fully reproducible |
| Limitations | Single frozen draw; not robust across training subsamples (see Section 6) |

---

## 2. STATISTICAL TESTING

### 2.1 Raw exact sign-flip p-value (Q1 vs B0)

| Attribute | Value |
|---|---|
| Classification | **A** — Independently reproduced |
| Source file | `data/observations/a2_cert_Q1.npz`, `a2_cert_B0.npz` |
| Code path | `src/qgd_delta/statistics.py` — `exact_sign_flip_p()` |
| Command | `scripts/reproduce_all.py` — `statistics.compare_models()` |
| Recomputed value | p_exact = 2.1954587318174498e-06 |
| Stored value | `main_results.json`: check "exact raw p Q1-B0": observed=2.2e-06, match=true (tol=5e-08) |
| Corroborating file | `exact_signflip.json`: `tests.B0.p_exact` = 2.1954587318174498e-06 |
| Method | Exact integer convolution over all 2^n sign configurations (n=90 nonzero graphs) |
| Reproducibility | Fully reproducible; no Monte Carlo approximation |
| Limitations | Family-wise error not corrected (see Holm below) |

### 2.2 Holm-adjusted p-value (Q1 vs B0)

| Attribute | Value |
|---|---|
| Classification | **A** — Independently reproduced |
| Source file | `data/observations/a2_cert_Q1.npz`, all comparator npz files |
| Code path | `src/qgd_delta/statistics.py` — `holm_adjust()` |
| Recomputed value | p_holm_exact = 4.3909174636348996e-06 |
| Stored value | `main_results.json`: check "exact Holm p Q1-B0": observed=4.39e-06, match=true (tol=5e-09) |
| Corroborating file | `exact_signflip.json`: `tests.B0.p_exact_holm` = 4.3909174636348996e-06 |
| Family | B0, B3, B4, B5MF, B5WL (5 comparators) |
| Method | Holm step-down over exact p-values |
| Reproducibility | Fully reproducible |

### 2.3 Historical Monte-Carlo p-value (p = 0.0005)

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified (historical, not current) |
| Source file | `data/results/exact_signflip.json` |
| Data location | `historical_mc.reported_in_abstract` = 0.0005; `historical_mc.holm_floor_first_of_5` = 0.0004999500049995 |
| Method | 10^4 Monte-Carlo sign-flip permutations (floor 1/10001; Holm floor 5/10001) |
| Status | **Historical — not a current verified result** |
| Note | The exact Holm p-value (4.39e-6) should be used, not the MC floor (0.0005). The MC floor is a coarse approximation (5/10001 ≈ 0.0005). |

### 2.4 Bootstrap confidence intervals (Q1 vs B0)

| Attribute | Value |
|---|---|
| Classification | **A** — Independently reproduced |
| Source file | `data/observations/a2_cert_Q1.npz`, `a2_cert_B0.npz` |
| Code path | `src/qgd_delta/statistics.py` — `bootstrap_ci()` |
| Recomputed value | CI [39.0, 92.0] |
| Stored value | `main_results.json`: check "test GFN2-xTB Q1-B0 bootstrap CI": observed=[39.0, 92.0], match=true |
| Method | Percentile bootstrap over formula graphs, n_boot=20000, seed=12345 |
| Corroborating file | `controls.json`: `robustness.calibration_bootstrap.Q1-B0` — q025=-25.0, q975=244.25, frac_le_0=0.1405 |
| Contradiction | The graph-level bootstrap CI [39, 92] does NOT include zero, but the calibration bootstrap (resampling CAL/TEST splits) has q025 = -25.0, q975 = 244.25, which DOES include zero, and frac_le_0 = 0.1405 (14% of bootstrap replicates ≤ 0). This is a notable qualification on the robustness of the +65 difference. |
| Limitations | Graph-level bootstrap resamples graphs, not training draws |

### 2.5 Multiple-comparison procedures (all 5 comparators)

| Comparator | diff | p_exact | p_holm_exact | Classification |
|---|---|---|---|---|
| B0 | +65 | 2.20e-06 | 4.39e-06 | **A** |
| B3 | −263 | 6.10e-36 | 3.05e-35 | **A** |
| B4 | −153 | 6.92e-21 | 2.07e-20 | **A** |
| B5MF | −6 | 0.6224 | 0.6224 | **A** |
| B5WL | −171 | 3.15e-24 | 1.26e-23 | **A** |

All p-values recomputed by `statistics.compare_models()` in `reproduce_all.py`. All match stored values in `main_results.json` and `exact_signflip.json`.

---

## 3. STAGE-2 MSE-CV AND DECISION-ALIGNED RESULTS

### 3.1 Stage-2 validation-loss (MSE-CV): Q1 mean 257.5 ± 40.3, 5/20 draws above B0

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `data/results/stage2_summary.json` |
| Data location | `representations.Q.MSE.mean` = 257.5, `Q.MSE.sd` = 40.311288741492746, `Q.MSE.n_above_B0` = 5 |
| Per-draw counts | [223, 250, 315, 245, 315, 259, 287, 241, 263, 257, 243, 187, 301, 224, 282, 249, 303, 308, 173, 225] |
| Recomputation | Mean and sd stored in JSON; not recomputed from per_draw arrays by package code (`load_data.get_q2_mse_per_draw()` returns list but no mean/sd recomputation function) |
| Independence | **Not independently recomputed** — values read from stored summary |
| Consistency | Mean 257.5 < B0 (287); only 5/20 draws above B0 |
| Implications | Improvement over B0 is NOT robust under validation-loss model selection |

### 3.2 Stage-2 decision-aligned (PD-CV): Q1 mean 382.9 ± 25.8, 20/20 draws above B0

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `data/results/stage2_summary.json` |
| Data location | `representations.Q.PD.mean` = 382.9, `Q.PD.sd` = 25.79657259976094, `Q.PD.n_above_B0` = 20 |
| Per-draw counts | [391, 388, 369, 416, 381, 365, 400, 420, 396, 382, 405, 366, 423, 371, 329, 359, 372, 341, 369, 415] |
| MF PD-CV | mean = 377.95, sd = 58.65, n_above_B0 = 20 |
| Coverage gate | MF PD mean graph coverage = 0.9218 (< 0.95 nominal) — **FAILS coverage gate** |
| Validity gate | `validity_gate_recorded` = false for MF PD, U0 MSE/PD, ND24 MSE/PD |
| Recomputation | Not recomputed from per_draw arrays by package code |
| Implications | Decision-aligned selection raises all representations above B0, but MF also rises above its coverage gate, invalidating the comparison |

### 3.3 Stage-2 Q1 vs MF contrast (PD)

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Data location | `stage2_summary.Q_PD_minus_MSE.per_draw`, mean = 125.4 |
| CI | [103.89875, 146.85125] (from `instability.H6_sd_pd_over_sd_mse.ci95_mean_change`) |
| Wilcoxon p | 8.84e-05 |
| Instability | `instability_Q.D1_sd_fix_over_sd_mse.ratio` = 0.9055, CI [0.728, 1.029] — includes 1 |
| Grid edge rate | Q PD: 0.95 (95% of draws on grid edge) — indicates selection instability |

---

## 4. CALIBRATION AND CONFORMAL RESULTS

### 4.1 CAL graphs n = 143

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `data/results/main_results.json` |
| Data location | `dataset.CAL.n_p1_graphs` = 143; every model entry has `n_cal_graphs` = 143 |
| Checks | "CAL formula graphs: observed=143, expected=143, match=true" |
| Conformal rank | 137 (= ⌈(143+1)(1−0.05)⌉ = 137th smallest CAL score) |
| Stored value | Every model entry has `conformal_rank` = 137 |
| Reproducibility | Value read from stored metadata; not independently recomputed from raw CAL scores |

### 4.2 Conformal rank = 137

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `data/results/main_results.json` |
| Data location | `models.B0.GFN2-xTB.conformal_rank` = 137 (all models) |
| Method | q̂ = ⌈(n+1)(1−α)⌉ with n=143, α=0.05 |
| Reproducibility | Not independently recomputed from CAL score distribution |

---

## 5. FINITE-SHOT EXPERIMENTS

### 5.1 Setup A (trained AND deployed on 1,000-shot features)

| Attribute | Value |
|---|---|
| Classification | **B** — Independently checked from saved per-run arrays |
| Source file | `data/results/finite_shot_setupA.json` |
| Code path | `src/qgd_delta/load_data.py` — `get_setup_a_recomputed()`; `src/qgd_delta/finite_shot_analysis.py` — `setup_a_results()` |
| Command | `scripts/reproduce_all.py` — `finite_shot_analysis.finite_shot_table()` |
| Shots | 1000 |
| Realisations | 10 |
| Per-run certs | [252, 248, 224, 196, 220, 281, 225, 257, 256, 270] |
| Recomputed mean | 242.9 (stored: 242.9) ✓ |
| Recomputed sd | 25.963 (stored: 26.0, rounded) |
| Wrong certificates | 6 total (0.2% pooled rate) |
| n_below_B0 | 10/10 (all below B0 = 287) |
| Historical note | `historical_unseeded_single_draw` = 246 (NOT a current verified result — single unseeded historical draw) |
| Reproducibility | Recomputed from stored per-run arrays; raw shot-estimated features not bundled |

### 5.2 Setup B (trained on EXACT features, deployed on shot features)

#### 5.2.1 Setup B, 1,000 shots

| Attribute | Value |
|---|---|
| Classification | **B** — Independently checked from saved per-run arrays |
| Source file | `data/results/finite_shot_setupB.json` |
| Shots | 1000 |
| Realisations | 20 |
| Per-run certs | [32, 26, 12, 18, 18, 16, 24, 29, 34, 3, 27, 16, 24, 13, 17, 18, 17, 11, 17, 11] |
| Recomputed mean | 19.15 (stored: 19.1, round-half-to-even) |
| Recomputed sd | 7.81 (stored: 7.8) |
| Wrong certificates | 58 total (15.1% pooled rate) |
| n_below_B0 | 20/20 |
| Noiseless reference | 352 (through same code path) |

#### 5.2.2 Setup B, 10,000 shots

| Attribute | Value |
|---|---|
| Classification | **B** — Independently checked from saved per-run arrays |
| Source file | `data/results/finite_shot_setupB.json` |
| Shots | 10000 |
| Realisations | 10 |
| Per-run certs | [37, 46, 28, 35, 74, 28, 48, 21, 51, 31] |
| Recomputed mean | 39.9 (stored: 39.9) |
| Recomputed sd | 15.42 (stored: 15.4) |
| Wrong certificates | 24 total (6.0% pooled rate) |
| n_below_B0 | 10/10 |

### 5.3 Finite-shot summary

| Setup | Mean | SD | Wrong rate | Below B0 | Conclusion |
|---|---|---|---|---|---|
| A (1000 shots) | 242.9 | 26.0 | 0.2% | 10/10 | Below B0 |
| B (1000 shots) | 19.15 | 7.8 | 15.1% | 20/20 | Far below B0 |
| B (10000 shots) | 39.9 | 15.4 | 6.0% | 10/10 | Below B0 |

**All finite-shot setups fall below B0 (287).** Quantum-specific advantage is NOT supported under finite-shot conditions.

---

## 6. TRAINING REDRAW AND STRATUM-WISE ANALYSES

### 6.1 Training subsample redraws (frozen grid, 7 subsamples)

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `data/results/controls.json` |
| Data location | `robustness.training_subsample_redraws_frozen_grid` |
| Subsamples | [frozen, audit seed 1, audit seed 2, audit seed 3, audit seed 4, audit seed 5, audit seed 6] |
| Q1 certs | [352, 335, 272, 233, 136, 257, 252] |
| Q1 mean | 262.43, sd 71.15, min 136, max 352, n_above_B0 = 2 |
| MF certs | [358, 319, 316, 328, 376, 366, 200] |
| MF mean | 323.29, sd 59.30, min 200, max 376, n_above_B0 = 6 |
| Q1 − MF | mean −60.86, n_positive = 2 |
| Reproducibility | Stored values; not recomputed from raw pipeline |
| Implications | High variability across training subsamples; Q1 above B0 in only 2/7 subsamples |

### 6.2 Calibration-test resplits (200 splits)

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `data/results/controls.json` |
| Data location | `robustness.calibration_test_resplits_200` |
| Q1 | cert_mean = 380.10, cert_sd = 36.96, frac_splits_any_wrong = 0.48 |
| B0 | cert_mean = 254.90, cert_sd = 52.97, frac_splits_any_wrong = 0.515 |
| Reproducibility | Stored summary; full resplit pipeline not bundled |

### 6.3 Stratum-wise analysis (Table 10 equivalent)

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `outputs/tables/table5_stratum_wise.csv` |
| Strata | CH only, CHN, CHO, CHNO, F-containing, All formula elements |
| Key finding | At stratum level, QGD-Δ does NOT outperform mean-field (Q − MF CIs include zero or are negative for all strata) |
| Only exception | "All formula elements" row shows QGD-Δ > B0 in frozen evaluation (352 vs 287), but this is the aggregate, not stratum-specific |

### 6.4 Tables 8–10 from Manuscript A

| Table | Classification | Status |
|---|---|---|
| Table 8 (Analysis | Result | Note) | **C** — Exists in manuscript A only; not in reproducibility package |
| Table 9 (Training molecules n | Selection | QGD-Δ mean | MF mean | C11 mean | Q − MF CI | Q − C11 CI) | **C** — Exists in manuscript A only; not in package |
| Table 10 (Stratum | TEST pairs | Mean certificates | Q − MF CI | Q − C11 | C11+Q − C11 | Supported regime) | **C** — Equivalent exists as `table5_stratum_wise.csv` in package |

**Note:** Tables 8–10 exist only in manuscript A (QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx). They are not present in the reproducibility package outputs. Their numerical content cannot be independently verified from bundled data.

---

## 7. CLASSICAL BASELINE COMPARISONS

### 7.1 Frozen evaluation baselines (all recomputed, Classification A)

| Model | n_cert | n_wrong | Graph coverage | Q1 − Model | p_holm_exact | Classification |
|---|---|---|---|---|---|---|
| QGD-Δ (Q1) | 352 | 0 | 0.961 | — | — | A |
| Mean-field (B5MF) | 358 | 0 | 0.928 | −6 | 0.6224 | A |
| WL kernel (B5WL) | 523 | 0 | 0.961 | −171 | 1.26e-23 | A |
| Fingerprint (B4) | 505 | 1 | 0.906 | −153 | 2.07e-20 | A |
| Gradient boosting (B3) | 615 | 0 | 0.956 | −263 | 3.05e-35 | A |
| B0 (original) | 287 | 2 | 0.934 | +65 | 4.39e-06 | A |

### 7.2 B4 under-coverage

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `data/results/controls.json` |
| Data location | `caveats.B4_undercoverage` |
| Graph coverage | 0.906 (below nominal 0.95) |
| CP upper limit | 0.944 (< 0.95) |
| Mean coverage over 200 resplits | 0.9524 |
| Implication | B4 results are not valid at nominal coverage; should be qualified |

### 7.3 B3 data asymmetry

| Attribute | Value |
|---|---|
| Classification | **C** — Stored-output verified |
| Source file | `data/results/controls.json` |
| Data location | `caveats.B3_data_budget` |
| n_train B3 | 34,610 |
| n_train kernel models | 8,000 |
| Ratio | 4.33× |
| Implication | B3 has ~4.3× more training data; comparison is not data-matched |

### 7.4 Quantum-specific contribution claims

| Claim | Status | Evidence | Classification |
|---|---|---|---|
| QGD-Δ > B0 (frozen) | SUPPORTED (frozen draw only) | 352 vs 287, p = 4.39e-6 | A |
| Robust to training draw | NOT SUPPORTED | 5/20 draws above B0 (MSE-CV); 2/7 subsamples above B0 | C |
| Outperforms classical baselines | NOT SUPPORTED | MF 358, WL 523, fingerprint 505, GB 615 all > Q1 352 | C |
| Attributable to quantum component | NOT SUPPORTED | Q1 − MF = −6 (p = 0.62); U0 (418) > Q1 (352) | A (counts) / C (claim) |
| Useful under finite shots | NOT SUPPORTED | All setups below B0 at 1,000 shots | B |
| Quantum computational advantage | NOT CLAIMED | N/A | N/A |

---

## 8. CONTRADICTIONS BETWEEN REPORTS, CODE, AND OUTPUTS

### 8.1 Documented contradiction (resolved)

| Report | Claim | Actual data | Resolution |
|---|---|---|---|
| `SCIENTIFIC_RECONCILIATION_REPORT.md` Section 1.1 | "frozen record B0 certificates: observed 287, expected 282, match true" | All checks show expected=287 | Transcription error; corrected in `B0_CERTIFICATE_FORENSIC_AUDIT.md` (RESOLVED) |

### 8.2 Bootstrap CI qualification

The graph-level bootstrap CI for Q1−B0 is [39, 92] (does not include zero), but the calibration bootstrap over CAL/TEST resplits has q025 = −25.0, q975 = 244.25 (includes zero), with frac_le_0 = 0.1405. This means 14% of calibration bootstrap replicates show Q1−B0 ≤ 0. This is a material qualification on the claim that the improvement is robust.

### 8.3 Decision-aligned selection validity

Decision-aligned (PD-CV) selection raises Q1 to 382.9 (20/20 above B0) but also raises MF to 377.95 with mean graph coverage 0.9218 (< 0.95). The validity gate is recorded as false. The comparison under decision-aligned selection is therefore invalid.

---

## 9. RESULT-BY-RESULT REPRODUCIBILITY TABLE

| # | Result | Value | Classification | File | Code | Reproducible? |
|---|---|---|---|---|---|---|
| 1.1 | QGD-Δ frozen n_cert | 352 | **A** | `a2_cert_Q1.npz` | `certification.py` | Yes |
| 1.2 | B0 frozen n_cert | 287 | **A** | `a2_cert_B0.npz` | `certification.py` | Yes |
| 1.3 | B5MF frozen n_cert | 358 | **A** | `a2_cert_B5MF.npz` | `certification.py` | Yes |
| 1.4 | Q1 − B0 diff | +65 | **A** | both npz | `statistics.py` | Yes |
| 2.1 | Raw p-value Q1-B0 | 2.20e-06 | **A** | both npz | `statistics.py` | Yes |
| 2.2 | Holm p-value Q1-B0 | 4.39e-06 | **A** | all npz | `statistics.py` | Yes |
| 2.3 | Bootstrap CI Q1-B0 | [39, 92] | **A** | both npz | `statistics.py` | Yes |
| 2.4 | Historical p = 0.0005 | 0.0005 | **C** (historical) | `exact_signflip.json` | N/A | N/A |
| 3.1 | Stage-2 MSE-CV mean | 257.5 | **C** | `stage2_summary.json` | None | No (stored only) |
| 3.2 | Stage-2 MSE-CV sd | 40.3 | **C** | `stage2_summary.json` | None | No |
| 3.3 | MSE-CV draws above B0 | 5/20 | **C** | `stage2_summary.json` | None | No |
| 3.4 | Stage-2 PD-CV mean | 382.9 | **C** | `stage2_summary.json` | None | No |
| 3.5 | PD-CV draws above B0 | 20/20 | **C** | `stage2_summary.json` | None | No |
| 3.6 | MF PD-CV coverage | 0.9218 (<0.95) | **C** | `stage2_summary.json` | None | No |
| 4.1 | CAL graphs n | 143 | **C** | `main_results.json` | None | No |
| 4.2 | Conformal rank | 137 | **C** | `main_results.json` | None | No |
| 5.1 | Setup A mean | 242.9 | **B** | `finite_shot_setupA.json` | `load_data.py` | Yes (from per-run arrays) |
| 5.2 | Setup A sd | 26.0 | **B** | `finite_shot_setupA.json` | `load_data.py` | Yes |
| 5.3 | Setup B 1000 mean | 19.15 | **B** | `finite_shot_setupB.json` | `load_data.py` | Yes |
| 5.4 | Setup B 1000 wrong rate | 15.1% | **B** | `finite_shot_setupB.json` | `load_data.py` | Yes |
| 5.5 | Setup B 10000 mean | 39.9 | **B** | `finite_shot_setupB.json` | `load_data.py` | Yes |
| 6.1 | Training redraws Q1 | [352,335,272,233,136,257,252] | **C** | `controls.json` | None | No |
| 6.2 | Stratum-wise results | All strata | **C** | `table5_stratum_wise.csv` | None | No |
| 6.3 | Tables 8–10 | Manuscript A only | **C** | `02_FINAL_MANUSCRIPT.docx` | None | No |
| 7.1 | MF frozen n_cert | 358 | **A** | `a2_cert_B5MF.npz` | `certification.py` | Yes |
| 7.2 | WL frozen n_cert | 523 | **A** | `a2_cert_B5WL.npz` | `certification.py` | Yes |
| 7.3 | Fingerprint n_cert | 505 | **A** | `a2_cert_B4.npz` | `certification.py` | Yes |
| 7.4 | Gradient boosting n_cert | 615 | **A** | `a2_cert_B3.npz` | `certification.py` | Yes |
| 7.5 | B4 under-coverage | 0.906 | **C** | `controls.json` | None | No |
| 7.6 | B3 data ratio | 4.33× | **C** | `controls.json` | None | No |

---

## 10. UNRESOLVED SCIENTIFIC RISKS

1. **No quantum-specific attribution:** Q1 − MF = −6 (p = 0.62). The improvement over B0 is largely absorbed by the mean-field approximation. Equivalence with MF was not established.

2. **Not robust to training draw:** Under validation-loss selection, only 5/20 draws exceed B0 (mean 257.5 < 287). Under 7 subsample redraws, Q1 exceeds B0 in only 2/7 cases.

3. **Decision-aligned selection invalidates comparison:** PD-CV raises MF above its coverage gate (0.922 < 0.95). Validity gate recorded as false.

4. **Calibration bootstrap includes zero:** Graph-level CI [39, 92] excludes zero, but calibration bootstrap over CAL/TEST splits has q025 = −25.0 (includes zero), frac_le_0 = 0.1405.

5. **Finite-shot disadvantage:** All three finite-shot setups fall below B0 at 1,000 shots. Wrong rates up to 15.1% (Setup B, 1000 shots).

6. **B4 under-coverage:** Graph coverage 0.906 < 0.95 nominal; CP upper limit 0.944 < 0.95.

7. **B3 data asymmetry:** B3 has 34,610 training molecules vs 8,000 for kernel models (4.33×). Comparison not data-matched.

8. **Upstream data not bundled:** QM9 and MultiXC-QM9 raw datasets not included due to licensing constraints. Full pipeline rerun impossible from bundled data alone.

9. **Historical p-value confusion:** Historical MC p = 0.0005 (floor-based) vs exact Holm p = 4.39e-6. The former should not be used as a current result.

10. **Tables 8–10 not verifiable:** Exist only in manuscript A DOCX; not in reproducibility package; numerical content cannot be independently confirmed.

---

## 11. MINIMUM ACTIONS REQUIRED BEFORE MANUSCRIPT CONSOLIDATION

1. **Correct the documentation error** in `SCIENTIFIC_RECONCILIATION_REPORT.md` Section 1.1: change "expected 282" to "expected 287" (already documented as RESOLVED in `B0_CERTIFICATE_FORENSIC_AUDIT.md`).

2. **Frame results honestly:** The manuscript must state that QGD-Δ's improvement over B0 is (a) limited to the frozen evaluation, (b) not robust to training-draw resampling, (c) not attributable to the quantum component (Q1 − MF = −6, p = 0.62), and (d) not supported under finite-shot conditions.

3. **Qualify B4 results:** Note B4 under-coverage (0.906 < 0.95) when citing fingerprint kernel comparisons.

4. **Qualify B3 comparison:** Note B3's 4.33× larger training data budget.

5. **Add Limitations section:** Include the calibration bootstrap qualification (frac_le_0 = 0.1405), grid-edge instability (0.95 for PD selection), and finite-shot disadvantage.

6. **Verify Journal of Cheminformatics author guidelines:** Official page https://jcheminf.biomedcentral.com/authors/instructions could not be accessed during this audit. Manual verification required for reference count, recency, DOI formatting, and APC requirements.

7. **Resolve arXiv-only references:** Bowles (2403.07059), Thanasilp (2208.11060), Djellabi (2509.09421), Beaulieu (2412.06758) remain preprints with no confirmed journal versions.

8. **Resolve Beaulieu author list:** arXiv:2412.06758 lists Anh Pham as 7th author; manuscript shows "et al." missing him — AUTHOR DECISION REQUIRED.

9. **Confirm Pedregosa (2011) canonical citation:** JMLR 12:2825–2830 (2011) from https://jmlr.org/papers/v12/pedregosa11a.html; no DOI verified/invented.

10. **Re-run reproduce_all.py after any changes:** Ensure `scripts/reproduce_all.py` still exits 0 and all 193 checks pass.

---

**Report saved to:** `C:\AristotleProjects\drug000_full\output-final_aristotle\END_TO_END_REPRODUCIBILITY_AUDIT.md`

**No project files were modified during this audit.**
