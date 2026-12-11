# QGD-Delta — Stage 4.8.2: External Conformal Assumptions Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X1 and X2 Calibration Pathway

### Source File: `analysis/QML/scripts/qml_external.py`

Lines 170-175 show how external evaluations are performed:

```python
q = EDGES[(EDGES["pop"].isin(["mainTRAIN", "mainCAL"])) & (EDGES.type == "P1")]
E = pd.concat([q, FEX[key]], ignore_index=True)
tr = E["pop"].values == "mainTRAIN"
ca = E["pop"].values == "mainCAL"
te = E["pop"].values == key
o, rec = ns["evaluate"](E, bc_ext - gq(nm), tr, ca, te, por == "CAL", full=False)
```

### Key Finding: No Separate X1 or X2 Calibration

The external evaluation uses QM9 CAL graphs as calibration graphs for BOTH X1 and X2 external sets. There is NO separate calibration derived from X1 or X2 data.

Source code evidence from `analysis/QML/scripts/qml_external.py` lines 170-175:
```python
q = EDGES[(EDGES["pop"].isin(["mainTRAIN", "mainCAL"])) & (EDGES.type == "P1")]
E = pd.concat([q, FEX[key]], ignore_index=True)
tr = E["pop"].values == "mainTRAIN"
ca = E["pop"].values == "mainCAL"
te = E["pop"].values == key
out, rec = ns["evaluate"](E, bc_ext - gq(nm), tr, ca, te, por == "CAL", full=False)
```

The CAL graphs come from QM9 main CAL P1 edges, **not** from X1 or X2 graphs. The TEST graphs are the external set (X1 or X2).

From `analysis/S1/scripts/s1_qm9.py` line 43-45:
```python
por_f = {f: ("TRAIN" if hb(f"{SEED}|S1|{f}")[0] % 8 < 2 else "CAL" if hb(f"{SEED}|S1|{f}")[0] % 8 < 5 else "TEST") for f in sorted(set(form))}
```

The formula-level split assigns QM9 formulas to TRAIN/CAL/TEST. X2 molecules are **not part of this split**; they are added externally in `qml_external.py`.

---

## B. X2 Conformal Validity Assessment

### Source Code: `analysis/S1/scripts/s1_qm9.py` — `evaluate()` function (lines 184-283)

The conformal guarantee requires:
1. **Exchangeability**: CAL graphs and TEST graphs must be exchangeable
2. **Same distribution**: CAL and TEST must come from the same distribution
3. **Multiple TEST graphs**: Required for meaningful coverage estimation

### X2 Does NOT Satisfy These Conditions

| Requirement | X2 Status | Reason |
|-------------|-----------|----------|
| Separate CAL graphs for X2 | NO | QM9 CAL graphs used (143 graphs) |
| Exchangeability between QM9 CAL and X2 TEST | NOT JUSTIFIED | X2 (C8H8) is from different chemical domain than QM9 (≤9 heavy atoms) |
| Multiple TEST graphs for coverage | NO | X2 has exactly 1 graph (single C8H8) |
| Meaningful graph coverage interval | NO | With n=1 graph, coverage is either 0.0 or 1.0 |

### Source Code Evidence

From `analysis/QML/scripts/qml_external.py` lines 170-175:
```python
q = EDGES[(EDGES["pop"].isin(["mainTRAIN", "mainCAL"])) & (EDGES.type == "P1")]
E = pd.concat([q, FEX[key]], ignore_index=True)
tr = E["pop"].values == "mainTRAIN"
ca = E["pop"].values == "mainCAL"
te = E["pop"].values == key
out, rec = ns["evaluate"](E, bc_ext - gq(nm), tr, ca, te, por == "CAL", full=False)
```

The CAL graphs come from QM9 main CAL P1 edges, **not** from X2. The TEST graphs are the external set (X1 or X2).

From `analysis/S1/scripts/s1_qm9.py` line 43-45:
```python
por_f = {f: ("TRAIN" if hb(f"{SEED}|S1|{f}")[0] % 8 < 2 else "CAL" if hb(f"{SEED}|S1|{f}")[0] % 8 < 5 else "TEST") for f in sorted(set(form))}
```

The formula-level split assigns QM9 formulas to TRAIN/CAL/TEST. X2 molecules are **not part of this split**; they are added externally in `qml_external.py`.

---

## C. X2 graph_coverage=0.0 — What It Actually Means

From `analysis/S1/scripts/s1_qm9.py` lines 238-248:
```python
dt, st, dh, dr = dd[te], s[te], dhat[te], dref[te]
cov = st <= dt                                       # |bc[i] - bc[k]| <= sigma * qGM
cert, wrong = cert_wrong(dh, dr, dt)                 # cert = |dhat| > sigma*qGM AND sign wrong
viol_cert = cert & ~cov                              # violated_cert = certified AND bound exceeded
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
gc = int(gcov.sum())
```

For X2 with 1 graph:
- `gcov[graph_0] = True` if ALL 946 edges have $|bc[i] - bc[k]| \le \sigma \cdot q_{GM}$
- `gcov[graph_0] = False` if **ANY** edge has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$
- `graph_coverage = gc / ng` where `ng = 1` (single graph)

Since all 6 models report graph_coverage=0.0, this means for ALL models, at least one edge in the single X2 graph has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$.

### This does NOT mean:
- All certificates are incorrect
- Conformal validity fails
- The model performs poorly

It simply means: in the single X2 graph, at least one edge has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$.

### Source Code Evidence from `analysis/QML/results/qml_external.json`

| Model | n_cert | n_wrong | graph_coverage | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|---------------|--------------|
| B0 | 180 | 2 | 0.0 | 1 | 946 |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | 1 | 946 |
| B5MF | 403 | 8 | 0.0 | 1 | 946 |
| B5WL | 552 | 1 | 0.0 | 1 | 946 |
| B4 | 535 | 1 | 0.0 | 1 | 946 |
| B3 | 531 | 0 | 0.0 | 1 | 946 |

**Source:** `analysis/QML/results/qml_external.json`, lines 164-312

### Critical Distinction

| Metric | What it actually measures | B3 (0 wrong) | B0 (2 wrong) |
|--------|-------------------------|--------------|--------------|
| `n_wrong` | Certified edges with wrong sign | 0 | 2 |
| `graph_coverage` | Graphs where NO edge has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$ | 0.0 | 0.0 |

**graph_coverage=0.0 does NOT mean certificate correctness fails.** It means at least one edge in the single X2 graph has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$. This can happen even when all certificates are correct (as with B3, which has 0 wrong certificates).

### Conformal Validity for X2 — NOT SUPPORTED

| Requirement | X2 Status | Reason |
|-------------|-----------|----------|
| Separate CAL graphs for X2 | NO | QM9 CAL graphs used (143 graphs) |
| Exchangeability between QM9 CAL and X2 TEST | NOT JUSTIFIED | X2 (C8H8) is from different chemical domain |
| Multiple TEST graphs for coverage | NO | X2 has exactly 1 graph (single C8H8) |
| Meaningful graph coverage interval | NO | With n=1 graph, coverage is either 0.0 or 1.0 |

**X2 results should be presented as external empirical evaluation, not as formal conformal validation.**

---

## E. Recommended Manuscript Wording

### Current Wording (§7.2, Table 6 Panel B)

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph"

### Recommended Wording

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single graph; graph-level bound coverage 0.0 for all models (single graph, at least one edge exceeds conformal bound per graph; not a conformal validity statement)"

Or more concisely:

> "External X2 (C8H8, single graph, W1-F12 reference): certificate counts as shown; graph-level bound coverage 0.0 for all models (single graph, not a conformal validity statement)."

---

## F. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| X2 has 1 graph, 946 pairs | VERIFIED | `qml_external.json` lines 164-165 |
| All models have graph_coverage=0.0 on X2 | VERIFIED | `qml_external.json` lines 169-312 |
| graph_coverage=0.0 means "invalid certificates" | CONTRADICTED | B3 has 0 wrong certificates but graph_coverage=0.0 |
| graph_coverage measures $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$ per graph | VERIFIED | `s1_qm9.py` lines 238-242 |
| Conformal guarantee applies to X2 | NOT SUPPORTED | Single graph, different chemical domain, no X2 CAL graphs |
| X2 results are external empirical evaluation | SUPPORTED | `qml_external.py` docstring line 1: "External evaluation (X1: PDS 10-14 heavy atoms, G4(MP2); X2: C8H8, W1-F12)" |
