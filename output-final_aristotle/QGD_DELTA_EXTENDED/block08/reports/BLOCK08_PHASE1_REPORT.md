# QGD-Delta Block 08 Phase 1: Formula-Level Certification Analysis

**Date:** 2026-11-08

**Project:** QGD-Delta Extended Research

**Block:** 08

**Phase:** 1

**Status:** Computational analysis complete

**Source Data:** `C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2/data/observations/a2_cert_*.npz`

## Objective

Evaluate the paired per-formula-graph certification-count difference between QGD-Delta (Q1) and B0 using existing stored observations.

## Step 1: Input Validation

| Field | Value |
|-------|-------|
| Q1 observation file | `C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2/data/observations/a2_cert_Q1.npz` |
| B0 observation file | `C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2/data/observations/a2_cert_B0.npz` |
| Edge ordering verified (i, k, graph, inv) | True |
| Q1 cert array is bool | True |
| B0 cert array is bool | True |
| Graph ID range | [0, 180] |
| Unique graph IDs | 181 |
| Total edges | 1534 |

## Step 2: Per-Graph Certification Counts

| Metric | Value |
|--------|-------|
| Q1 total certified pairs | 352 |
| B0 total certified pairs | 287 |
| Total difference (Q1 - B0) | 65 |
| Mean paired graph-level difference | 0.35911602209944754 |
| Median paired graph-level difference | 0.0 |
| Standard deviation of differences | 0.9878637405014021 |
| Graphs where Q1 has more certificates | 67 |
| Graphs where Q1 has fewer certificates | 23 |
| Graphs with equal certificates | 91 |

Total difference verified: sum of per-graph differences equals difference of totals: True

Historical total difference reported: +65

Recomputed total difference: 65

Matches reported +65: True

## Step 3: Graph-Level Bootstrap

| Metric | Value |
|--------|-------|
| Number of bootstrap replicates | 20000 |
| Random seed | 12345 |
| Bootstrap mean of differences | 0.35984944751381215 |
| Bootstrap standard error | 0.07359742313774031 |
| Bootstrap 95% CI lower | 0.2154696132596685 |
| Bootstrap 95% CI upper | 0.5027624309392266 |
| CI excludes 0 | True |

Method: Percentile bootstrap resampling over 181 graph-level units.
Each bootstrap replicate resamples graph indices with replacement and computes the mean paired difference across the resampled graphs.

## Step 4: Statistical Interpretation

| Quantity | Value |
|----------|-------|
| Total certificate difference (Q1 - B0) | 65 |
| Mean paired graph-level difference | 0.35911602209944754 |
| Mean difference * 181 | 65.02130286009235 |
| Bootstrap 95% CI for mean difference | [0.2154696132596685, 0.5027624309392266] |

Limitations:
  - Graph-level exchangeability assumption: bootstrap assumes graphs are exchangeable resampling units.
  - Does not account for cross-graph dependence through shared features or calibration data.
  - No formal conformal coverage guarantee.
  - Bootstrap CI is not a p-value.
  - No claim of quantum advantage.
  - No claim of statistical independence between graphs.

## Output Files

| File | Path |
|------|------|
| JSON results | C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED/block08/results/block08_phase1_formula_counts.json |
| Markdown report | C:/AristotleProjects/drug000_full/output-final_aristotle/QGD_DELTA_EXTENDED/block08/reports/BLOCK08_PHASE1_REPORT.md |

## Source Data

| File | Path |
|------|------|
| Q1 observations | C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2/data/observations/a2_cert_Q1.npz |
| B0 observations | C:/tmp/qgd_delta_authenticated_package/QGD_DELTA_REPRODUCIBLE_V2/data/observations/a2_cert_B0.npz |
| Edge CSV | C:/Users/Jasmine/OneDrive/Desktop/output-final_aristotle/analysis/S1/results/s1_qm9_final_edges.csv.gz |
