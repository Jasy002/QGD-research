# Block 08 Phase 2: Paired Graph-Level Bootstrap Report

## 1. Objective

Compare Q1 graph-level coverage against five baseline models using paired graph-level bootstrap resampling.

This analysis uses stored edge-level coverage indicators and does not involve model training.

## 2. Experimental configuration

- Models: Q1, B0, B5MF, B5WL, B4, B3
- Paired graph units: 181
- Bootstrap replicates per comparison: 20,000
- Random seed: 12345
- Bootstrap confidence interval: 95% percentile interval
- Resampling unit: graph
- Paired quantity: Q1 graph coverage minus comparator graph coverage

## 3. Results

| Comparison | Mean paired difference | Bootstrap mean | Bootstrap SD | 95% CI | CI excludes zero |
|---|---:|---:|---:|---:|---|
| Q1 vs B0 | 0.003591 | 0.003627 | 0.003696 | [-0.003438, 0.011111] | No |
| Q1 vs B5MF | 0.003674 | 0.003687 | 0.002994 | [-0.001991, 0.009660] | No |
| Q1 vs B5WL | -0.000200 | -0.000181 | 0.003406 | [-0.006952, 0.006538] | No |
| Q1 vs B4 | 0.009837 | 0.009851 | 0.004770 | [0.000752, 0.019522] | Yes |
| Q1 vs B3 | -0.000230 | -0.000187 | 0.003158 | [-0.006507, 0.005924] | No |

## 4. Graph-wise comparison counts

| Comparison | Q1 higher | Q1 lower | Equal |
|---|---:|---:|---:|
| Q1 vs B0 | 9 | 4 | 168 |
| Q1 vs B5MF | 9 | 4 | 168 |
| Q1 vs B5WL | 6 | 6 | 169 |
| Q1 vs B4 | 15 | 5 | 161 |
| Q1 vs B3 | 6 | 5 | 170 |

## 5. Interpretation

### Q1 vs B0
The estimated mean paired difference is positive. However, the 95% bootstrap interval includes zero. The analysis does not establish a difference in graph-level coverage.

### Q1 vs B5MF
The estimated difference is positive, but the interval includes zero. The analysis does not establish a difference.

### Q1 vs B5WL
The estimated difference is close to zero, and the interval includes zero. No clear difference is established.

### Q1 vs B4
The estimated difference is positive, and the 95% bootstrap interval excludes zero. Under the graph-resampling assumptions, this provides evidence of higher graph-level coverage for Q1 than B4.

### Q1 vs B3
The estimated difference is close to zero, and the interval includes zero. The analysis does not establish a difference.

## 6. Statistical limitations

1. The bootstrap resamples graphs as paired units, not individual edges.
2. Interpretation relies on graph-level exchangeability or an appropriate graph-resampling assumption.
3. Graph resampling does not establish statistical independence between chemically related graphs.
4. Shared features, calibration data, hyperparameters, or chemical similarity may induce cross-graph dependence.
5. A confidence interval containing zero does not establish equivalence.
6. A confidence interval excluding zero is not itself a formal hypothesis-test p-value.
7. This analysis does not establish a formal conformal coverage guarantee.
8. These results do not establish quantum computational advantage.

## 7. Reproducibility record

- Input observations: six stored `a2_cert_*.npz` files.
- Input arrays used: `cov` and `inv`.
- Edge-order validation: performed across all six models.
- Graph-level coverage: calculated for 181 graphs per model.
- Bootstrap comparisons: five paired comparisons.
- Bootstrap replicates: 20,000 per comparison.
- Seed: 12345.
- JSON output: `block08_phase2_paired_comparison.json`.
- JSON reopening and equality verification: passed.
- JSON size reported by execution: 2,389 bytes.
- Model training: not performed.

## 8. Conclusion

The paired graph-level bootstrap analysis was executed for Q1 against B0, B5MF, B5WL, B4, and B3.

Among these five comparisons, only Q1 versus B4 produced a 95% percentile bootstrap interval excluding zero. The other four intervals include zero.

These findings are conditional on the graph-level resampling assumptions and should not be interpreted as proof of equivalence, independence, formal conformal validity, or quantum advantage.

**Status: Phase 2 paired graph-level bootstrap completed.**
