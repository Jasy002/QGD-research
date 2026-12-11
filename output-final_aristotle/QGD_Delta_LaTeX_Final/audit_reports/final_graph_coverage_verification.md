# QGD-Delta — Stage 4.8.2: Graph Coverage Corrected Definition

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

## A. Graph Coverage Mathematical Definition

### Source File

`analysis/S1/scripts/s1_qm9.py` — `evaluate()` function (lines 184-283)

### Source Code

**Lines 189-198 — Scale and residual computation:**
```python
s = np.abs(bc[I] - bc[K])                    # s = |bond-corrected error difference| per edge
Eh = ref + bc
dhat = Eh[I] - Eh[K]; dref = ref[I] - ref[K] # dhat = predicted gap, dref = reference gap
G = E.graph.values
if qfix is None:
    theta, *_ = np.linalg.lstsq(PHI[tr], np.log(s[tr] + 0.1), rcond=None)
else:
    theta = qfix[0]
sig = np.exp(PHI @ theta); r = s / sig       # r = s / sigma (normalized residuals)
Rg_cal = graph_max(r[ca], G[ca])             # graph-maximum score on CAL graphs
ncal = len(Rg_cal)
qGM = conf_quantile(Rg_cal.values, a)        # qGM = conformal quantile (137th order statistic)
```

**Lines 237-248 — Graph coverage computation on TEST graphs:**
```python
dt, st, dh, dr = dd[te], s[te], dhat[te], dref[te]
cov = st <= dt                               # cov = True if |bc[i] - bc[k]| <= sigma * qGM
cert, wrong = cert_wrong(dh, dr, dt)         # cert = |dhat| > sigma*qGM
viol_cert = cert & ~cov                      # violated_cert = certified AND bound exceeded
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
gc = int(gcov.sum())
```

**Lines 248-249 — Graph coverage storage:**
```python
m = dict(graph_coverage=dict(n=ng, x=gc, est=gc / ng if ng else None, ...)
```

### Exact Mathematical Definition

Let:
- $\mathcal{G} = \{G_1, G_2, \ldots, G_{n_G}\}$ be the set of $n_G$ test graphs
- For each edge $e = (i, k)$ in test graph $G_j$:
  - $bc[i] = \text{bond-corrected error of molecule } i$
  - $\sigma_e = \exp(\hat{\theta}^T \psi_e)$ = scale model prediction for edge $e$
  - $q_{GM}$ = conformal quantile (137th order statistic of graph-maximum residuals on CAL graphs)

**graph_coverage is defined as:**

$$\text{graph\_coverage} = \frac{1}{n_G} \sum_{j=1}^{n_G} \mathbb{I}\left(\forall e \in G_j: |bc[i_e] - bc[k_e]| \le \sigma_e \cdot q_{GM}\right)$$

In words: the fraction of TEST graphs where **every edge** has $|bc[i] - bc[k]| \le \sigma \cdot q_{GM}$.

### What graph_coverage DOES NOT measure:

| Metric | Definition | Relationship to graph_coverage |
|--------|------------|-------------------------------|
| Edge-level bound satisfaction | $|bc[i] - bc[k]| \le \sigma \cdot q_{GM}$ per edge | graph_coverage requires ALL edges in a graph to satisfy this |
| Certificate correctness | $|\hat{d}| > \sigma \cdot q_{GM}$ AND sign wrong | Independent — an edge can exceed bound without being certified |
| Certificate count | $|\{e : |\hat{d}| > \sigma \cdot q_{GM}\}|$ | Different threshold applied to different quantity |
| Incorrect certificates | $|\{e : \text{cert} \wedge \text{wrong}\}|$ | Different condition entirely |

**graph_coverage does NOT measure certificate correctness.** It measures graph-level bound satisfaction: the fraction of graphs where every edge has $|bc[i] - bc[k]| \le \sigma \cdot q_{GM}$.

---

## B. X2 Graph Coverage Values — VERIFIED

From `analysis/QML/results/qml_external.json`, `sets.X2ALL` (lines 164-312):

| Model | n_cert | n_wrong | graph_coverage | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|---------------|--------------|
| B0 | 180 | 2 | 0.0 | 1 | 946 |
| Q1 (QGD-$\Delta$) | 211 | 1 | 0.0 | 1 | 946 |
| B5MF | 403 | 8 | 0.0 | 1 | 946 |
| B5WL | 552 | 1 | 0.0 | 1 | 946 |
| B4 | 535 | 1 | 0.0 | 1 | 946 |
| B3 | 531 | 0 | 0.0 | 1 | 946 |

**Source:** `analysis/QML/results/qml_external.json`, lines 164-312

### Why graph_coverage=0.0 for ALL Models on X2

X2 consists of a single graph (C8H8) with 946 edges. With 946 edges in one graph, at least one edge has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$. Therefore:
- `gcov[graph_0] = False` (at least one edge exceeds bound)
- `gc = 0` (zero graphs satisfy condition)
- `graph_coverage = gc / ng = 0/1 = 0.0` for ALL models

### Critical Distinction

| Metric | What it measures | B3 (0 wrong) | B0 (2 wrong) |
|--------|-----------------|--------------|--------------|
| `n_wrong` | Certified edges with wrong sign | 0 | 2 |
| `graph_coverage` | Graphs where NO edge has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$ | 0.0 | 0.0 |

**graph_coverage=0.0 does NOT mean certificate correctness fails.** It means at least one edge in the single X2 graph has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$. This can happen even when all certificates are correct (as with B3, which has 0 wrong certificates).

### Conformal Validity for X2 — NOT SUPPORTED

| Requirement | X2 Status | Reason |
|-------------|-----------|----------|
| Separate CAL graphs for X2 | NO | QM9 CAL graphs used (143 graphs) |
| Exchangeability between QM9 CAL and X2 TEST | NOT JUSTIFIED | X2 (C8H8) is from different chemical domain |
| Multiple TEST graphs for coverage | NO | X2 has exactly 1 graph (single C8H8) |

**X2 results should be presented as external empirical evaluation, not as formal conformal validation.**

---

## C. X1 Graph Coverage Values — VERIFIED

From `analysis/QML/results/qml_external.json`, `sets.X1A` (lines 10-161):

| Model | n_cert | n_wrong | graph_coverage | graph_coverage_cp | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|-------------------|---------------|--------------|
| B0 | 4 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| Q1 (QGD-$\Delta$) | 3 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B5MF | 17 | 2 | 0.75 | [0.5880, 0.8731] | 40 | 79 |
| B5WL | 8 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B4 | 7 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B3 | 11 | 0 | 0.925 | [0.7961, 0.9843] | 40 | 79 |

**Source:** `analysis/QML/results/qml_external.json`, lines 10-161

### Models Below 0.95 Coverage on X1

| Model | graph_coverage | Below 0.95? | n_cert | n_wrong |
|-------|----------------|-------------|---------|---------|
| B0 | 0.95 | No (exactly 0.95) | 4 | 0 |
| QGD-$\Delta$ (Q1) | 0.95 | No (exactly 0.95) | 3 | 0 |
| Mean-Field (B5MF) | 0.75 | **YES** | 17 | 2 |
| WL (B5WL) | 0.95 | No (exactly 0.95) | 8 | 0 |
| Morgan fingerprint (B4) | 0.95 | No (exactly 0.95) | 7 | 0 |
| Gradient Boosting (B3) | 0.925 | **YES** | 11 | 0 |

---

## E. Conformal Validity Statement — DO NOT CLAIM

| Claim | Status | Reason |
|-------|--------|--------|
| "X1 graph_coverage=0.95 demonstrates conformal validity" | NOT SUPPORTED | X1 has only 40 graphs; split-conformal guarantee uses CAL graphs from QM9, not X1 |
| "graph_coverage=0.95 means 95% of X1 certificates are correct" | CONTRADICTED | graph_coverage measures edge-level bound compliance per graph, not certificate correctness |
| "X1 results validate the conformal guarantee externally" | NOT SUPPORTED | X1 uses QM9 CAL graphs; exchangeability with X1 molecules not established |

### Correct Interpretation

The X1 graph_coverage values measure the fraction of X1 graphs where all edges satisfy the conformal bound. They are descriptive statistics for the X1 external set, not formal conformal validity guarantees.

---

## H. Recommended Manuscript Wording

### Current Wording (§7.2, Table 6 Panel B)

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph"

### Recommended Wording

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single graph; graph-level bound coverage 0.0 for all models (single graph, at least one edge exceeds conformal bound per graph; not a conformal validity statement)"

Or more concisely:

> "External X2 (C8H8, single graph, W1-F12 reference): certificate counts as shown; graph-level bound coverage 0.0 for all models (single graph, not a conformal validity statement)."

---

## I. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| graph_coverage measures certificate correctness | CONTRADICTED | `s1_qm9.py` lines 238-242: measures $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$ per graph; B3 has 0 wrong certificates but graph_coverage=0.0 |
| graph_coverage measures edge-level bound coverage | VERIFIED | `s1_qm9.py` line 238: `cov = st <= dt` where `st = |bc[i] - bc[k]|$ |
| graph_coverage is per-graph (all edges must satisfy bound) | VERIFIED | `s1_qm9.py` line 241: `np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0` |
| X2 graph_coverage=0.0 for all models | VERIFIED | `qml_external.json` lines 169-312 |
| X1 graph_coverage values match manuscript Table 6 Panel B | VERIFIED | `qml_external.json` lines 10-161 match manuscript Table 6 Panel B |
| Conformal guarantee applies to X1 | NOT SUPPORTED | X1 uses QM9 CAL graphs; exchangeability with X1 molecules not established |
| Conformal guarantee applies to X2 | NOT SUPPORTED | X2 is a single graph from different chemical domain; no X2 CAL graphs |

---

## J. Recommended Manuscript Wording (Combined)

### Current Wording (§7.2, Table 6 Panel B)

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph"

### Recommended Wording

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single graph; graph-level bound coverage 0.0 for all models (single graph, at least one edge exceeds conformal bound per graph; not a conformal validity statement)"

Or more concisely:

> "External X2 (C8H8, single graph, W1-F12 reference): certificate counts as shown; graph-level bound coverage 0.0 for all models (single graph, not a conformal validity statement)."

---

## H. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| graph_coverage measures certificate correctness | CONTRADICTED | `s1_qm9.py` lines 238-242: measures $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$ per graph; B3 has 0 wrong certificates but graph_coverage=0.0 |
| graph_coverage measures edge-level bound coverage | VERIFIED | `s1_qm9.py` line 238: `cov = st <= dt` where `st = |bc[i] - bc[k]|$ |
| graph_coverage is per-graph (all edges must satisfy bound) | VERIFIED | `s1_qm9.py` line 241: `np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0` |
| X2 graph_coverage=0.0 for all models | VERIFIED | `qml_external.json` lines 169-312 |
| X1 graph_coverage values match manuscript Table 6 Panel B | VERIFIED | `qml_external.json` lines 10-161 match manuscript Table 6 Panel B |
| Conformal guarantee applies to X1 | NOT SUPPORTED | X1 uses QM9 CAL graphs; exchangeability with X1 molecules not established |
| Conformal guarantee applies to X2 | NOT SUPPORTED | X2 is a single graph from different chemical domain; no X2 CAL graphs |

---

## I. Recommended Manuscript Wording (Combined)

### Current Wording (§7.2, Table 6 Panel B)

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph"

### Recommended Wording

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single graph; graph-level bound coverage 0.0 for all models (single graph, at least one edge exceeds conformal bound per graph; not a conformal validity statement)"

Or more concisely:

> "External X2 (C8H8, single graph, W1-F12 reference): certificate counts as shown; graph-level bound coverage 0.0 for all models (single graph, not a conformal validity statement)."

---
