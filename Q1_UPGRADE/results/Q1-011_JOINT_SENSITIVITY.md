# Q1-011 - Nested draw x split sensitivity

**Date:** 2026-12-11
**Status:** PARTIAL - exact p-values PASS; both stored CAL/TEST sensitivity analyses reconciled; the joint
draw x split interval is an approximation (stored moments only), because an exact joint resampling needs
the full Stage-2 pipeline.
**Script:** `Q1_UPGRADE/scripts/q1_011_joint_sensitivity.py`
**Raw output:** `Q1_UPGRADE/results/q1_011_joint_sensitivity.json`

## 1. Exact sign-flip p-values, recomputed from the per-edge records

Exact integer convolution over graph-level differences (zero differences dropped), two-sided.

| Comparison | diff | non-zero graphs | p (recomputed) | p (stored) | Match |
|---|---|---|---|---|---|
| Q1 - B0 | +65 | 90 | 2.1954587318174498e-06 | 2.1954587318174498e-06 | **exact** |
| Q1 - B5MF | -6 | 61 | 0.6224108401708023 | 0.6224108401708023 | **exact** |

## 2. Reconciliation of the two stored CAL/TEST analyses

They are different estimands and were previously easy to confuse:

| Analysis | Script | Estimand | Reps | Q1-B0 mean | sd | 95% interval | frac <= 0 |
|---|---|---|---|---|---|---|---|
| Calibration resampling | `analysis/STAGE1_AUDIT/scripts/a3_statistics.py` | CAL graphs bootstrapped **with replacement**, TEST fixed, q recomputed | 2,000 | 92.90 | 75.60 | [-25.00, 244.25] | 0.1405 |
| CAL/TEST repartition | `analysis/STAGE1_AUDIT/scripts/a3b_resplit.py` | 324 non-TRAIN graphs **re-partitioned** 143 CAL / 181 evaluation | 200 | 125.20 | 59.04 | [16.75, 229.18] | 0.01 negative |

**Why they differ.** The first holds the evaluation set fixed and resamples calibration graphs with
replacement - it measures calibration-sample uncertainty. The second redraws the whole CAL/TEST allocation, so
the evaluation set (and the counts being differenced) changes every replicate - it measures split-allocation
variability, and its mean is not comparable to the frozen +65 point estimate.

**Manuscript implication:** name them distinctly (e.g. "calibration bootstrap" vs "CAL/TEST repartition") and
report both. The current manuscript quotes [-25, 244] as "calibration bootstrap", which is correct for its
definition, while [16.75, 229.18] appears only indirectly through coverage means.

## 3. Joint draw x split sensitivity (approximation)

Method: calibration-resampling distribution approximated as Normal from its stored moments (mean 92.90,
sd 75.60), added to the empirical training-draw deviation of the Q1 count from the frozen 352 (B0 fixed at 287).
Assumptions: draw and split effects independent; normal approximation for the calibration component; only
summary moments are stored, not the 2,000 replicates.

| Scenario | Draw mean diff | Draw sd | Joint mean | Joint sd | Joint 95% interval | Joint frac <= 0 |
|---|---|---|---|---|---|---|
| 7 subsample redraws (frozen grid) | -24.6 | 71.1 | +3.5 | 100.1 | [-199.4, 192.7] | 0.476 |
| 20 draws, MSE-CV (primary selection) | -29.5 | 40.3 | -1.4 | 85.1 | [-169.2, 164.5] | 0.504 |
| 20 draws, PD-CV (decision-aligned) | +95.9 | 25.8 | +123.9 | 79.6 | [-32.1, 280.3] | 0.059 |
| Calibration only (reference) | 0.0 | 0.0 | +92.9 | 75.5 | [-54.9, 241.2] | 0.108 (normal) / 0.1405 (stored empirical) |

**Reading.** Under the primary (validation-loss) selection, joint draw + split uncertainty puts the Q1-B0
difference at about zero (half of replicates <= 0). The decision-aligned scenario looks better but that
comparison is invalidated by the mean-field coverage gate (0.9218 < 0.95). The normal approximation is
imperfect: it gives 10.8% <= 0 for the calibration-only case against the stored empirical 14.05% (the stored
distribution is skewed).

## 4. Verdict and limits

- Exact p-value: **PASS** - independently reconfirmed.
- Reconciliation: **DONE** - the two analyses are now distinguished with their script, estimand and numbers.
- Joint CI: **APPROXIMATE** - exact joint resampling requires re-running Stage 2 with nested draw x split
  replications (the pipeline and `features_s2.npz` exist, but this is a multi-hour compute job; see Q1-017).
- Conclusion for the manuscript: the +65 frozen result is **not robust** to joint draw + calibration
  uncertainty under validation-loss selection; say so explicitly.
