# QGD-Delta — Block 08 Completion Summary

**Project:** QGD-Delta  
**Block:** 08 — Graph-Level Statistical Analysis  
**Status:** Analysis and documentation completed  
**Date:** 8 November 2026

---

## 1. Executive Summary

Block 08 investigated graph-level certificate-count differences and graph-level coverage differences between Q1 and five baseline models.

Two phases were completed:

- Phase 1: Paired graph-level certificate-count comparison.
- Phase 2: Paired graph-level coverage comparison using bootstrap resampling.

Both analyses used stored observations. No model training was performed.

## 2. Phase 1 — Certificate-Count Comparison

### Results

| Metric | Result |
|---|---:|
| Graphs | 181 |
| Q1 certificates | 352 |
| B0 certificates | 287 |
| Total difference (Q1 − B0) | +65 |
| Mean paired graph difference | 0.3591 |
| Median paired difference | 0 |
| Standard deviation | 0.9879 |
| Graphs Q1 higher | 67 |
| Graphs Q1 lower | 23 |
| Graphs equal | 91 |

### Paired graph bootstrap

- Replicates: 20,000
- Seed: 12345
- Bootstrap mean: 0.3598
- Bootstrap standard error: 0.0736
- 95% percentile CI: [0.2155, 0.5028]

The interval excludes zero under the graph-resampling procedure.

### Phase 1 interpretation

Q1 produced 65 more certificates than B0 in the stored observations. The paired graph-bootstrap interval for the mean graph-level difference was positive.

This is evidence of a positive difference under the stated graph-resampling assumptions.

## 3. Phase 2 — Graph-Level Coverage

### Method

For each model, graph-level coverage was calculated as the mean of the stored Boolean `cov` indicators for edges belonging to each graph, using the `inv` graph index.

The analysis used:

- 181 paired graph units.
- Six stored observation files.
- Five comparisons against Q1.
- 20,000 bootstrap replicates per comparison.
- Random seed 12345.
- Paired resampling of graph-level differences.

Edge ordering was checked across the six observation files.

### Results

| Comparison | Mean difference (Q1 − baseline) | Bootstrap mean | Bootstrap SD | 95% CI | Excludes zero |
|---|---:|---:|---:|---:|---|
| Q1 vs B0 | 0.003591 | 0.003627 | 0.003696 | [-0.003438, 0.011111] | No |
| Q1 vs B5MF | 0.003674 | 0.003687 | 0.002994 | [-0.001991, 0.009660] | No |
| Q1 vs B5WL | -0.000200 | -0.000181 | 0.003406 | [-0.006952, 0.006538] | No |
| Q1 vs B4 | 0.009837 | 0.009851 | 0.004770 | [0.000752, 0.019522] | Yes |
| Q1 vs B3 | -0.000230 | -0.000187 | 0.003158 | [-0.006507, 0.005924] | No |

### Graph-wise comparison counts

| Comparison | Q1 higher | Q1 lower | Equal |
|---|---:|---:|---:|
| Q1 vs B0 | 9 | 4 | 168 |
| Q1 vs B5MF | 9 | 4 | 168 |
| Q1 vs B5WL | 6 | 6 | 169 |
| Q1 vs B4 | 15 | 5 | 161 |
| Q1 vs B3 | 6 | 5 | 170 |

### Phase 2 interpretation

Only the Q1 versus B4 paired graph-bootstrap interval excludes zero.

The other four intervals include zero. These results do not establish equivalence between models.

## 4. Combined Interpretation

The two phases measure different outcomes:

- Phase 1 measures the number of certified edges per graph.
- Phase 2 measures the proportion of covered edges within each graph.

These are distinct estimands and must not be conflated.

The Phase 1 positive certificate-count difference against B0 does not imply a corresponding statistically established coverage difference.

The Phase 2 result against B4 indicates a positive difference in graph-level coverage under the stated resampling assumptions.

No broad superiority claim over all classical baselines is supported by these analyses.

## 5. Statistical Limitations

1. Bootstrap resampling treats graphs as the resampling units.
2. Interpretation relies on graph-level exchangeability or an appropriate graph-resampling assumption.
3. Resampling does not establish statistical independence between chemically related graphs.
4. Shared features, calibration data, hyperparameters and chemical similarity may induce cross-graph dependence.
5. A confidence interval containing zero does not establish equivalence.
6. A bootstrap confidence interval excluding zero is not itself a formal hypothesis-test p-value.
7. No formal conformal coverage guarantee is established by this analysis.
8. These results do not demonstrate quantum computational advantage.
9. The conclusions are based on stored observations, not independent full model retraining.

## 6. Reproducibility Record

### Phase 1

- Report: `reports/BLOCK08_PHASE1_REPORT.md`
- Results: `results/block08_phase1_formula_counts.json`
- Report size previously recorded: 3,691 bytes.
- Results JSON size: 1,381 bytes.

### Phase 2

- Report: `reports/BLOCK08_PHASE2_PAIRED_BOOTSTRAP_REPORT.md`
- Results: `results/block08_phase2_paired_comparison.json`
- Report size: 3,966 bytes.
- Results JSON size: 2,389 bytes.
- JSON reopening and equality verification: passed.

### Input data

Six stored observation files:

- `a2_cert_Q1.npz`
- `a2_cert_B0.npz`
- `a2_cert_B5MF.npz`
- `a2_cert_B5WL.npz`
- `a2_cert_B4.npz`
- `a2_cert_B3.npz`

Arrays used for Phase 2: `cov` and `inv`.

Model training and full end-to-end retraining were not performed.

## 7. Final Conclusion

Block 08 completed its two planned graph-level analyses using stored observations.

Phase 1 found a positive Q1 certificate-count difference against B0, with a positive paired graph-bootstrap interval.

Phase 2 found that only the Q1 versus B4 graph-level coverage comparison had a 95% percentile bootstrap interval excluding zero.

All conclusions remain conditional on the graph-level resampling assumptions and the limitations of the stored-observation analysis.

**Final status: Block 08 analysis and documentation completed.**

This status does not imply that the entire QGD-Delta project has achieved full independent reproducibility, formal conformal validity, or demonstrated quantum advantage.
