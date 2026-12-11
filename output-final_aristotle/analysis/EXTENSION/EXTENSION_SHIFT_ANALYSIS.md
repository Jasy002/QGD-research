# EXTENSION_SHIFT_ANALYSIS (gap G1)

Sources: `results/ext_results.json` (`info.B_w`, `info.B_tv`, `metrics`) and `EXTENSION_TABLES.md` Table 1.
P = law of QM9 calibration formula graphs (≤ 9 heavy atoms, C/H/N/O/F). Q = law of the deployment graphs.

## 1. What theory allows (EXTENSION_THEORY T1)

* An arbitrary shift gives no guarantee (`arbitrary_shift_impossible`).
* Covariate shift with a known likelihood ratio and support overlap gives weighted conformal validity
  (Tibshirani et al. 2019). A bounded ratio `w` gives coverage `≥ 1 − wα` (`density_ratio_transfer`).
* A TV ball `ρ` gives `≥ 1 − α − ρ` (frozen `coverage_transfer`). Calibrating at `α − ρ` restores `1 − α` for every
  `Q` in the ball.
* The candidate additive form `|b_i − b_j| ≤ d_cal(e) + Δ_shift(e)` is **valid only** as
  `d_cal(e) = σ̂_e q`, `Δ_shift(e) = σ̂_e ε` under a Lévy–Prokhorov coupling with parameters `(ε, ρ)`, and then only at
  level `1 − α − ρ` (`shift_coupling_coverage`; Aolaritei et al. 2025). `ε` and `ρ` are not identifiable from P-data.

## 2. What was tested (pre-registered components)

**B_w — graph-level weighted conformal with an estimated density ratio.** An L2 logistic classifier separates the
143 CAL graphs from the deployment graphs on 11 pre-listed graph covariates.

| deployment set | classifier training accuracy | effective CAL sample size (of 143) | median test-graph weight share | test graphs with finite threshold | certificates (A → B_w) | graph coverage (A → B_w) |
|---|---|---|---|---|---|---|
| QM9T | 0.583 | 128.9 | 0.0075 | 100 % | 287 → 233 | 0.934 → 0.956 |
| X1A | 1.000 | 10.2 | 0.992 | 0 % | 4 → 0 | 0.950 → 1.000 (vacuous) |
| X2G | 0.993 | 12.2 | 0.320 | 0 % | 1 → 0 | 0.000 → 1.000 (vacuous) |
| X3A | 1.000 | 63.2 | 1.000 | 0 % | 11 → 0 | 0.875 → 1.000 (vacuous) |

Interpretation.
* In distribution (QM9T), weighting is harmless: weights are close to uniform and coverage 0.956 is reached with 19 %
  fewer certificates than A.
* Under the actual shifts, the classifier separates perfectly. That is the empirical signature of **no support
  overlap**: every X1/X3 graph is larger than every calibration graph. The weighted quantile is then `+∞` and B_w
  abstains on everything.
* This is the correct behaviour of a valid method whose assumption fails, not a tuning problem. With a
  weaker-regularised classifier the weights would only become more extreme.

**B_tv — robust calibration for a TV ball of assumed radius ρ = 0.025.** The threshold rises from 7.70 to 10.37
(×1.35).

| set | certificates (A → B_tv) | wrong | graph coverage (A → B_tv) |
|---|---|---|---|
| QM9T | 287 → 153 | 2 → 0 | 0.934 → 0.983 |
| X1A | 4 → 3 | 0 → 0 | 0.950 → 0.950 |
| X3A | 11 → 10 | 0 → 0 | 0.875 → 0.875 |
| X2ALL (post hoc) | 180 → 125 | 2 → 2 | 0 → 0 (single graph) |

B_tv does **not** raise X3A coverage: the two uncovered X3 graphs (high-energy non-benzenoid C22 isomers) have
normalised scores far above any TV-robust threshold. On X2ALL the two wrong certificates (strained cage /
benzocyclopropene pairs; `EXTENSION_FAILURE_ANALYSIS.md`) survive. A TV radius of 0.025 is an assumption, and the
X3 failures show that the actual shift is larger or of a different kind.

## 3. Required shift, measured after the fact (descriptive only)

On X3A the frozen bound is violated in 2 of 16 graphs (3 edges). No certificate is wrong: on all 3 uncovered edges
the predicted order was still correct (`FINAL_RESULTS`). Descriptively, the point estimate of the miss rate
(2/16 = 0.125) would correspond to TV ≈ 0.075 above the nominal 0.05. The Clopper–Pearson interval for coverage,
[0.617, 0.984], is compatible with TV = 0, so the data can neither estimate nor bound the shift.

## 4. Verdict on G1

* **Distribution-free shift awareness: impossible** (proved).
* **Weighted conformal:** valid in principle and implemented. It is vacuous on the real shifts because support
  overlap fails, and it fails the pre-registered survival rule (needs X3A coverage ≥ 0.95 **and** ≥ 1 external
  certificate).
* **TV-robust calibration:** valid for an assumed radius, but it does not fix X3 coverage. It fails the rule.
* **Gap G1 remains open** as an empirical limitation. The honest formal statement is the conditional bound of
  T1b/T1c together with the impossibility T1a.
