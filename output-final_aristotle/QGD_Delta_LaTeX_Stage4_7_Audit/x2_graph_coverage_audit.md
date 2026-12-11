# QGD-Delta — Stage 4.7 X2 Graph-Level Coverage Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X2 Graph Coverage Data

### Source File

`analysis/QML/results/qml_external.json` — `sets.X2ALL` section (lines 162-313)

### X2 Graph Coverage Data for All Six Models

| Model | n_cert | n_wrong | graph_coverage | graph_coverage_cp | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|-------------------|---------------|--------------|
| B0 | 180 | 2 | 0.0 | [0.0, 0.975] | 1 | 946 |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | [0.0, 0.975] | 1 | 946 |
| B5MF (Mean-Field) | 403 | 8 | 0.0 | [0.0, 0.975] | 1 | 946 |
| B5WL (WL) | 552 | 1 | 0.0 | [0.0, 0.975] | 1 | 946 |
| B4 (Morgan fingerprint) | 535 | 1 | 0.0 | [0.0, 0.975] | 1 | 946 |
| B3 (Gradient Boosting) | 531 | 0 | 0.0 | [0.0, 0.975] | 1 | 946 |

**Source:** `analysis/QML/results/qml_external.json`, lines 164-312

---

## B. Graph Coverage Calculation Analysis

### Source File

`analysis/S1/scripts/s1_qm9.py` — `evaluate()` function (lines 184-283)

### How graph_coverage is Computed

From `s1_qm9.py` lines 238-248:

```python
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
gc = int(gcov.sum())
m = dict(graph_coverage=dict(n=ng, x=gc, est=gc / ng if ng else None, ...)
```

where:
- `ginv` = graph index for each edge in the test set
- `~cov` = edges where `|bc[i] - bc[k]| > sigma * qGM` (bond-corrected error difference exceeds the scaled bound)
- `gcov[graph_id] = True` if graph_id has ZERO edges with `|bc[i] - bc[k]| > sigma * qGM`
- `gc` = number of graphs with ZERO such edges
- `graph_coverage = gc / ng`

### Interpretation

**Important:** `graph_coverage` as computed in `evaluate()` does NOT measure "fraction of graphs where all certified edges are correct." Instead:

- `cov = st <= dt` where `st = |bc[i] - bc[k]|` (difference in bond-corrected errors) and `dt = sigma * qGM` (scaled bound)
- `~cov` means `|bc[i] - bc[k]| > sigma * qGM` — the bond-corrected error difference exceeds the bound
- `gcov[graph_id] = True` if graph has ZERO edges with `|bc[i] - bc[k]| > sigma * qGM`
- `graph_coverage = fraction of graphs where NO edge has `|bc[i] - bc[k]| > sigma * qGM`

This is different from "fraction of graphs where all certified edges are correct." An edge can have `|bc[i] - bc[k]| > sigma * qGM` without being certified (if `|dhat| <= sigma * qGM`), and vice versa.

### X2 Graph Coverage = 0.0 for ALL Models

| Model | n_cert | n_wrong | graph_coverage | Explanation |
|-------|--------|---------|----------------|-------------|
| B0 | 180 | 2 | 0.0 | Single graph with 946 edges; at least one edge has `|bc[i] - bc[k]| > sigma * qGM` |
| QGD-Δ | 211 | 1 | 0.0 | Same reason |
| B5MF | 403 | 8 | 0.0 | Same reason |
| B5WL | 552 | 1 | 0.0 | Same reason |
| B4 | 535 | 1 | 0.0 | Same reason |
| B3 | 531 | 0 | 0.0 | Same reason — even with 0 wrong certificates |

### Why graph_coverage=0.0 for ALL Models

With a single graph containing 946 edges, it is virtually certain that at least one edge has `|bc[i] - bc[k]| > sigma * qGM`. Therefore `gcov[graph_0] = False`, `gc = 0`, and `graph_coverage = 0/1 = 0.0` for ALL models regardless of how many incorrect certificates they produce.

### Critical Distinction

| Metric | What it measures | X2 value |
|--------|-----------------|----------|
| `n_wrong` | Number of certified edges where `|dhat| > sigma*qGM` AND sign is wrong | B3: 0, B0: 2, Q1: 1 |
| `graph_coverage` | Fraction of graphs where NO edge has `|bc[i] - bc[k]| > sigma*qGM` | All models: 0.0 |
| `graphs_any_wrong_cert` | Number of graphs with at least one incorrect certificate | B0: 1, Q1: 1, B5MF: 1, B5WL: 1, B4: 1, B3: 0 |

From `qml_external.json` X2ALL:
- B3 has `n_wrong: 0` but `graph_coverage: 0.0` — proves graph_coverage does NOT measure certificate correctness
- B0 has `n_wrong: 2` and `graph_coverage: 0.0` — same graph_coverage despite wrong certificates

### Source Code Evidence

From `analysis/S1/scripts/s1_qm9.py` lines 241-242:
```python
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
```

From `analysis/QML/scripts/qml_external.py` lines 176-177:
```python
dd = rec["sig"][te] * rec["qGM"]; dh = rec["dhat"][te]; dr = rec["dref"][te]
cert = np.abs(dh) > dd
```

The `cert` variable uses `dhat` (model-predicted gap), while `gcov` uses `bc` difference (`s = np.abs(bc[I] - bc[K])` in `evaluate()`). These are different quantities.

---

## C. Conformal Validity Assessment for X2

### Can Conformal Validity Be Claimed for X2?

**NO.** The conformal split-conformal guarantee requires:

1. **Exchangeability between CAL and TEST graphs:** X2 has only 1 graph (C8H8), so there is no separate CAL graph to calibrate against. The calibration is done on QM9 CAL graphs (143 graphs from QM9 TEST partition), not on X2 graphs.

2. **Same distribution for CAL and TEST:** X2 (C8H8, 8 heavy atoms) is drawn from a different chemical space than QM9 (≤9 heavy atoms, C/H/N/O/F). The exchangeability assumption does not hold between QM9 calibration graphs and the single X2 graph.

3. **Multiple graphs for coverage estimation:** With only 1 test graph, graph coverage is either 0.0 or 1.0, providing no meaningful statistical estimate.

### What the X2 Results Actually Show

| Metric | Interpretation |
|--------|---------------|
| `n_cert` (certified pairs) | Number of pairs where `|dhat| > sigma * qGM` |
| `n_wrong` | Number of certified edges where sign is wrong OR dref == 0 |
| `graph_coverage: 0.0` | At least one edge in the single graph has `|bc[i] - bc[k]| > sigma * qGM` — does NOT indicate incorrect certificates |
| `graphs_any_wrong_cert: 1` (for B0, Q1, B5MF, B5WL, B4) | One graph has at least one incorrect certificate — trivially true for a single graph with any wrong certificates |
| `graphs_any_wrong_cert: 0` (for B3) | The single graph has zero incorrect certificates — B3 is the only model with 0 wrong certificates on X2 |

---

## D. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| X2 has 1 graph, 946 pairs | VERIFIED | `qml_external.json` lines 164-165 |
| All models have graph_coverage=0.0 on X2 | VERIFIED | `qml_external.json` lines 169-312 |
| graph_coverage=0.0 means "all models fail conformal validity" | CONTRADICTED | graph_coverage measures `|bc[i] - bc[k]| > sigma*qGM` per graph, not certificate correctness. B3 has 0 wrong certificates but graph_coverage=0.0 |
| B3 has 0 wrong certificates on X2 | VERIFIED | `qml_external.json` line 219: `"n_wrong": 0` |
| Conformal validity guarantee applies to X2 | NOT SUPPORTED | X2 is a single graph from a different chemical domain; no separate CAL graphs for X2; exchangeability with QM9 calibration graphs does not hold |
| graph_coverage measures certificate correctness | CONTRADICTED | graph_coverage measures `|bc[i] - bc[k]| > sigma*qGM` per graph, not whether certified edges are correct |
