# QGD-Delta — Stage 4.8: Graph Coverage Definition Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. Source Code Examination

### Source File

`analysis/S1/scripts/s1_qm9.py` — `evaluate()` function (lines 184-283)

### Graph Coverage Computation Code

**Lines 189-198** — Residual and scale computation:
```python
s = np.abs(bc[I] - bc[K])                    # |bond-corrected error difference| per edge
Eh = ref + bc
dhat = Eh[I] - Eh[K]; dref = ref[I] - ref[K] # predicted gap and reference gap
G = E.graph.values
if qfix is None:
    theta, *_ = np.linalg.lstsq(PHI[tr], np.log(s[tr] + 0.1), rcond=None)
else:
    theta = qfix[0]
sig = np.exp(PHI @ theta); r = s / sig       # normalized residuals per edge
Rg_cal = graph_max(r[ca], G[ca])             # graph-maximum score on CAL graphs
ncal = len(Rg_cal)
qGM = conf_quantile(Rg_cal.values, a)        # 137th order statistic (split-conformal quantile)
```

**Lines 238-248** — Graph coverage computation on TEST graphs:
```python
Gte = G[te]
cbg = ClusterBoot(Gte)
ug, ginv = np.unique(Gte, return_inverse=True)  # ginv maps each edge to its graph index
ng = len(ug)                                       # number of TEST graphs
methods = (("M0", np.full(len(s), 2 * B)), ("M0sim", np.full(len(s), 2 * BG)), ("PE", sig * qPE), ("CL", sig * qCL),
           ("BF", sig * qBF), ("GM", sig * qGM))
...
for name, dd in methods:
    dt, st, dh, dr = dd[te], s[te], dhat[te], dref[te]
    cov = st <= dt                                    # Boolean: |bc[i] - bc[k]| <= sigma * qGM per edge
    cert, wrong = cert_wrong(dh, dr, dt)              # Certification decision: |dhat| > sigma*qGM
    viol_cert = cert & ~cov                           # Certified AND gap exceeds bound
    gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
    gc = int(gcov.sum())
    m = dict(graph_coverage=dict(n=ng, x=gc, est=gc / ng if ng else None, ...))
```

### Mathematical Definition

The graph coverage metric is defined as:

$$\text{graph\_coverage} = \frac{1}{N_G} \sum_{j=1}^{N_G} \mathbb{I}\left(\forall e \in G_j : |b_c[i_e] - b_c[k_e]| \le \sigma_e \cdot q_{GM}\right)$$

where:
- $G_j$ = j-th TEST graph
- $N_G$ = total number of TEST graphs (1 for X2, 181 for QM9 TEST)
- $b_c[i] = \text{bond-corrected error of molecule } i$
- $\sigma_e = \exp(\hat{\theta}^T \psi_e)$ = scale model prediction for edge e
- $q_{GM} = \text{137th order statistic of graph-maximum residuals on CAL graphs}$

---

## B. What graph_coverage Measures — and What It Does NOT Measure

### What graph_coverage MEASURES

| Aspect | Definition |
|--------|------------|
| Edge condition | $|b_c[i] - bc[k]| \le \sigma \cdot q_{GM}$ (bond-corrected error difference within bound) |
| Graph condition | ALL edges in graph satisfy the above condition |
| Graph coverage | Fraction of TEST graphs where ALL edges satisfy the condition |

### What graph_coverage does NOT Measure

| Quantity | Definition | Relationship to graph_coverage |
|----------|------------|-------------------------------|
| Certificate correctness | $|\hat{d}| > \sigma \cdot q_{GM}$ AND sign is wrong | Independent — an edge can exceed bound without being certified |
| Certificate count | $|\{e : |\hat{d}| > \sigma \cdot q_{GM}\}|$ | Different threshold applied to different quantity |
| Incorrect certificates | $|\{e : \text{cert} \wedge \text{wrong}\}|$ | Different condition entirely |

### Critical Distinction

The manuscript's Table 6 Panel B reports `graph_coverage` values for X2 as 0.0 for ALL models. This means: for the single X2 graph (C8H8 with 946 edges), at least one edge has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$. It does NOT mean all certificates are wrong or that conformal validity fails.

Evidence from `qml_external.json` X2ALL:
- B3: `graph_coverage: 0.0` AND `n_wrong: 0` (zero incorrect certificates!) — proves graph_coverage does NOT measure incorrect certificates
- B0: `graph_coverage: 0.0` AND `n_wrong: 2` — same graph_coverage despite wrong certificates

---

## C. X2 Graph Coverage Values — VERIFIED

From `analysis/QML/results/qml_external.json` `sets.X2ALL` (lines 164-312):

| Model | n_cert | n_wrong | graph_coverage | graph_coverage_cp | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|-------------------|---------------|--------------|
| B0 | 180 | 2 | 0.0 | [0.0, 0.975] | 1 | 946 |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | [0.0, 0.975] | 1 | 946 |
| B5MF | 403 | 8 | 0.0 | [0.0, 0.975] | 1 | 946 |
| B5WL | 552 | 1 | 0.0 | [0.0, 0.975] | 1 | 946 |
| B4 | 535 | 1 | 0.0 | [0.0, 0.975] | 1 | 946 |
| B3 | 531 | 0 | 0.0 | [0.0, 0.975] | 1 | 946 |

**Source:** `analysis/QML/results/qml_external.json`, lines 164-312

---

## D. X1 Graph Coverage Values — VERIFIED

From `analysis/QML/results/qml_external.json` `sets.X1A` (lines 10-161):

| Model | n_cert | n_wrong | graph_coverage | graph_coverage_cp | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|-------------------|---------------|--------------|
| B0 | 4 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| Q1 (QGD-Δ) | 3 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B5MF | 17 | 2 | 0.75 | [0.5880, 0.8731] | 40 | 79 |
| B5WL | 8 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B4 | 7 | 0 | 0.95 | [0.8308, 0.9939] | 40 | 79 |
| B3 | 11 | 0 | 0.925 | [0.7961, 0.9843] | 40 | 79 |

**Source:** `analysis/QML/results/qml_external.json`, lines 10-161

---

## D. Models Below 0.95 Coverage — X1

| Model | graph_coverage | Below 0.95? | n_wrong | n_cert |
|-------|----------------|-------------|---------|--------|
| B0 | 0.95 | No (exactly 0.95) | 0 | 4 |
| QGD-Δ (Q1) | 0.95 | No (exactly 0.95) | 0 | 3 |
| Mean-Field (B5MF) | 0.75 | **YES** | 2 | 17 |
| WL (B5WL) | 0.95 | No (exactly 0.95) | 0 | 8 |
| Morgan fingerprint (B4) | 0.95 | No (exactly 0.95) | 0 | 7 |
| Gradient Boosting (B3) | 0.925 | **YES** | 0 | 11 |

---

## E. Conformal Validity for X2 — NOT SUPPORTED

| Requirement | X2 Status | Reason |
|-------------|-----------|--------|
| Separate CAL graphs for X2 | NO | X2 has 1 graph; CAL graphs are from QM9 (§3.12) |
| Exchangeability between CAL and TEST graphs | NOT JUSTIFIED | X2 (C8H8) is from different chemical domain than QM9 |
| Multiple TEST graphs for coverage estimation | NO | Only 1 graph (single C8H8) |
| Meaningful graph coverage interval | NO | CP interval [0.0, 0.975] is trivial with n=1 |

**Conclusion:** The formal split-conformal guarantee does NOT transfer to X2. X2 results should be presented as external empirical evaluation, not as formal conformal validation.

---

## E. Recommended Manuscript Terminology

| Current Term | Problem | Recommended Replacement |
|--------------|---------|-------------------------|
| "graph_coverage" (without qualification) | Ambiguous — sounds like fraction of graphs where all certificates are correct | "graph-level bound coverage" or "fraction of graphs with all edges within bound" |
| "graph coverage = 0.0" on X2 | Sounds like conformal validity fails | "no X2 graph has all edges within the conformal bound" |
| "graph coverage = 0.95" on X1 | Sounds like 95% of certificates are correct | "95% of X1 graphs have all edges within bound" |

### Replacement Wording for X2 Table 6 Panel B Row

**Current:** "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, ..."

**Recommended:** "External X2 (C8H8, single graph, W1-F12 reference) — graph-level bound coverage: 0.0 for all models (single graph, at least one edge exceeds bound per graph); certificate counts: B0 180/2, QGD-Δ 211/1, ..."

---

## F. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| graph_coverage measures certificate correctness | CONTRADICTED | `s1_qm9.py` lines 241-242: measures `|bc[i] - bc[k]| > sigma * qGM` per graph; B3 has 0 wrong certificates but graph_coverage=0.0 |
| graph_coverage measures edge-level bound coverage | VERIFIED | `s1_qm9.py` line 238: `cov = st <= dt` where `st = |bc[i] - bc[k]|` |
| graph_coverage is per-graph (all edges must satisfy bound) | VERIFIED | `s1_qm9.py` line 241: `np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0` |
| X2 graph_coverage=0.0 for all models | VERIFIED | `qml_external.json` lines 169-312 |
| Conformal guarantee applies to X2 | NOT SUPPORTED | Single graph, different chemical domain, no CAL graphs for X2 |
| X1 graph_coverage values match manuscript Table 6 | VERIFIED | `qml_external.json` lines 10-161 match manuscript Table 6 Panel B |
