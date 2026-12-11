# QGD-Delta — Stage 4.7 X1 Coverage Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X1 Graph Coverage Data

### Source File

`analysis/QML/results/qml_external.json` — `sets.X1A` section (lines 10-161)

### X1 Graph Coverage for All Six Models

| Model | n_cert | n_wrong | graph_coverage | graph_coverage_cp | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|-------------------|---------------|--------------|
| B0 | 4 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| Q1 (QGD-Δ) | 3 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B5MF (Mean-Field) | 17 | 2 | 0.75 | [0.5880, 0.8731] | 40 | 79 |
| B5WL (WL) | 8 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B4 (Morgan fingerprint) | 7 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B3 (Gradient Boosting) | 11 | 0 | 0.925 | [0.7961, 0.9843] | 40 | 79 |

**Source:** `analysis/QML/results/qml_external.json`, lines 10-161

---

## B. Models with Coverage Below 0.95

| Model | graph_coverage | Below 0.95? | n_wrong | n_cert |
|-------|----------------|-------------|---------|--------|
| B0 | 0.95 | No (exactly 0.95) | 0 | 4 |
| QGD-Δ (Q1) | 0.95 | No (exactly 0.95) | 0 | 3 |
| Mean-Field (B5MF) | 0.75 | **YES** | 2 | 17 |
| WL (B5WL) | 0.95 | No (exactly 0.95) | 0 | 8 |
| Morgan fingerprint (B4) | 0.95 | No (exactly 0.95) | 0 | 7 |
| Gradient Boosting (B3) | 0.925 | **YES** | 0 | 11 |

### Models with Coverage Below 0.95

1. **Mean-Field (B5MF): 0.75** — clearly below 0.95
2. **Gradient Boosting (B3): 0.925** — below 0.95

### Models at Exactly 0.95

| Model | graph_coverage |
|-------|----------------|
| B0 | 0.95 |
| QGD-Δ (Q1) | 0.95 |
| WL (B5WL) | 0.95 |
| Morgan fingerprint (B4) | 0.95 |

---

## B. How X1 Graph Coverage is Computed

### Source File

`analysis/S1/scripts/s1_qm9.py` — `evaluate()` function (lines 184-283)

### Calculation Method

From `s1_qm9.py` lines 241-242:
```python
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
gc = int(gcov.sum())
m = dict(graph_coverage=dict(n=ng, x=gc, est=gc / ng if ng else None, ...)
```

where:
- `ginv` = graph index for each edge in the test set
- `~cov` = edges where `|bc[i] - bc[k]| > sigma * qGM` (bond-corrected error difference exceeds the scaled bound)
- `gcov[graph_id] = True` if graph has ZERO edges with `|bc[i] - bc[k]| > sigma * qGM`
- `gc` = number of graphs with ZERO such edges
- `graph_coverage = gc / ng` = fraction of graphs where NO edge has `|bc[i] - bc[k]| > sigma * qGM`

**Important:** `graph_coverage` measures whether ALL edges in a graph have `|bc[i] - bc[k]| <= sigma * qGM`. It does NOT measure whether all certified edges are correct. An edge can exceed the bound without being certified (if `|dhat| <= sigma * qGM`).

---

## C. X1 Coverage Interpretation

### Mean-Field (B5MF): graph_coverage=0.75

- 40 graphs, 30 graphs have all edges within bound (0.75 × 40 = 30)
- 10 graphs have at least one edge with `|bc[i] - bc[k]| > sigma * qGM`
- n_cert=17, n_wrong=2: 17 certified edges, 2 incorrect
- The 17 incorrect certificates are NOT the same as the 10 graphs exceeding the bound — different metrics

### Gradient Boosting (B3): graph_coverage=0.925

- 40 graphs, 37 graphs have all edges within bound (0.925 × 40 = 37)
- 3 graphs have at least one edge with `|bc[i] - bc[k]| > sigma * qGM`
- n_cert=11, n_wrong=0: 11 certified edges, 0 incorrect

### QGD-Δ (Q1): graph_coverage=0.95

- 40 graphs, 38 graphs have all edges within bound (0.95 × 40 = 38)
- 2 graphs have at least one edge with `|bc[i] - bc[k]| > sigma * qGM`
- n_cert=3, n_wrong=0: 3 certified edges, 0 incorrect

---

## C. Critical Distinction: graph_coverage vs. Certificate Correctness

| Model | graph_coverage | n_cert | n_wrong | Interpretation |
|-------|----------------|--------|---------|----------------|
| QGD-Δ | 0.95 | 3 | 0 | 38/40 graphs have all edges within bound; 3 certified edges, all correct |
| Mean-Field | 0.75 | 17 | 2 | 30/40 graphs have all edges within bound; 17 certified edges, 2 incorrect |
| Gradient Boosting | 0.925 | 11 | 0 | 37/40 graphs have all edges within bound; 11 certified edges, all correct |

**Key insight:** `graph_coverage` measures `|bc[i] - bc[k]| > sigma * qGM` per edge (bond-corrected error difference), NOT whether certified edges are correct (`|dhat| > sigma * qGM` AND sign is wrong). These are different conditions:

- `cov = |bc[i] - bc[k]| <= sigma * qGM` (used for graph_coverage)
- `cert = |dhat| > sigma * qGM` (used for certification)

An edge can have `|bc[i] - bc[k]| > sigma * qGM` (failing graph_coverage) but NOT be certified (if `|dhat| <= sigma * qGM`). Conversely, an edge can be certified (|dhat| > sigma * qGM) but have `|bc[i] - bc[k]| <= sigma * qGM` (passing graph_coverage).

---

## D. Source Code Verification

### From `analysis/S1/scripts/s1_qm9.py` lines 189-242:

```python
s = np.abs(bc[I] - bc[K])           # |bond-corrected error difference|
...
sigma = np.exp(PHI @ theta); r = s / sig   # scale model
...
Rg_cal = graph_max(r[ca], G[ca])    # graph-maximum normalized residual
...
qGM = conf_quantile(Rg_cal.values, a)   # 137th order statistic
...
dt, st, dh, dr = dd[te], s[te], dhat[te], dref[te]
cov = st <= dt                        # |bc[i]-bc[k]| <= sigma*qGM
...
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
gc = int(gcov.sum())
m = dict(graph_coverage=dict(n=ng, x=gc, est=gc / ng ...))
```

### From `analysis/QML/scripts/qml_external.py` lines 176-177:
```python
dd = rec["sig"][te] * rec["qGM"]; dh = rec["dhat"][te]; dr = rec["dref"][te]
cert = np.abs(dh) > dd   # |dhat| > sigma * qGM
```

### Conclusion

`graph_coverage` on X1 measures whether ALL edges in each graph have `|bc[i] - bc[k]| <= sigma * qGM`. It does NOT measure whether all certified edges are correct. Models with graph_coverage=0.95 (QGD-Δ, WL, fingerprint) have 38/40 graphs where all edges satisfy the bound; models with graph_coverage=0.75 (MF) or 0.925 (GB) have fewer graphs meeting this criterion. However, `n_wrong` (incorrect certificates) is a separate metric: QGD-Δ has 0 wrong certificates on X1 despite graph_coverage=0.95, while MF has 2 wrong certificates despite graph_coverage=0.75.

---

## E. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| X1 has 40 graphs, 79 pairs | VERIFIED | `qml_external.json` lines 12-13 |
| Mean-Field graph_coverage=0.75 on X1 | VERIFIED | `qml_external.json` line 114 |
| QGD-Δ graph_coverage=0.95 on X1 | VERIFIED | `qml_external.json` line 42 |
| Gradient Boosting graph_coverage=0.925 on X1 | VERIFIED | `qml_external.json` line 67 |
| graph_coverage measures certificate correctness | CONTRADICTED | graph_coverage measures `|bc[i] - bc[k]| > sigma*qGM` per graph; QGD-Δ has graph_coverage=0.95 with 0 wrong certificates, MF has graph_coverage=0.75 with 2 wrong certificates |
| graph_coverage=0.95 means all certified edges are correct | CONTRADICTED | QGD-Δ has graph_coverage=0.95 (38/40 graphs within bound) but only 3 certified edges, all correct — the 2 graphs exceeding the bound may have no certified edges at all |
