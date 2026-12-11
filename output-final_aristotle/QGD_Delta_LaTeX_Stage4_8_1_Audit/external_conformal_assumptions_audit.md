# QGD-Delta — Stage 4.8.1: External Conformal Assumptions Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X1 and X2 Conformal Assumptions

### Source File: `analysis/QML/scripts/qml_external.py`

Lines 170-175 show how external evaluations are performed:

```python
q = EDGES[(EDGES["pop"].isin(["mainTRAIN", "mainCAL"])) & (EDGES.type == "P1")]
E = pd.concat([q, FEX[key]], ignore_index=True)
tr = E["pop"].values == "mainTRAIN"
ca = E["pop"].values == "mainCAL"
te = E["pop"].values == key
OUT["sets"][key] = {}
for nm in ("B0", "Q1", "B3", "B4", "B5MF", "B5WL"):
    o, rec = ns["evaluate"](E, bc_ext - gq(nm), tr, ca, te, por == "CAL", full=False)
```

Key observations:
- **CAL graphs come from QM9 main CAL P1 edges** (`q = EDGES[(EDGES["pop"].isin(["mainTRAIN", "mainCAL"])) & (EDGES.type == "P1")]`)
- **TEST graphs come from X1 or X2** (`te = E["pop"].values == key`)
- The conformal quantile `qGM` is computed from QM9 CAL graphs, not from X1 or X2 graphs

### X1 Conformal Assessment

| Requirement | X1 Status | Reason |
|-------------|-----------|--------|
| Separate CAL graphs for X1 | NO | QM9 CAL graphs used (143 graphs from QM9) |
| Exchangeability between QM9 CAL and X1 TEST | NOT JUSTIFIED | X1 molecules have 10-14 heavy atoms, QM9 has ≤9 heavy atoms; different chemical domain |
| Multiple TEST graphs for coverage | YES | X1 has 40 graphs |
| Meaningful graph coverage interval | YES | CP interval computed for n=40 graphs |

**Assessment:** X1 results should be presented as **external empirical evaluation**, not as formal conformal validation. The graph_coverage values on X1 are descriptive statistics for that external set, not formal conformal validity.

### X2 Conformal Assessment

| Requirement | X2 Status | Reason |
|-------------|-----------|----------|
| Separate CAL graphs for X2 | NO | QM9 CAL graphs used (143 graphs) |
| Exchangeability between QM9 CAL and X2 TEST | NOT JUSTIFIED | X2 (C8H8) is from different chemical domain than QM9 |
| Multiple TEST graphs for coverage | NO | X2 has exactly 1 graph |
| Meaningful graph coverage interval | NO | With n=1 graph, coverage is either 0.0 or 1.0 |

**Assessment:** X2 results should be presented as **external empirical evaluation**, not as formal conformal validation.

---

## B. X2 Conformal Interpretation

### Source File: `analysis/QML/results/qml_external.json`

| Model | n_cert | n_wrong | graph_coverage | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|---------------|--------------|
| B0 | 180 | 2 | 0.0 | 1 | 946 |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | 1 | 946 |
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

**graph_coverage=0.0 does NOT mean conformal validity fails.** It means at least one edge in the single X2 graph has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$. This can happen even when all certificates are correct (as with B3, which has 0 wrong certificates).

### Critical Conclusion

**X2 results should be presented as external empirical evaluation, not as formal conformal validation.** The conformal guarantee requires:
1. CAL and TEST graphs from the same exchangeable distribution
2. Multiple TEST graphs for meaningful coverage estimation
3. CAL graphs from the same population as TEST graphs

None of these conditions hold for X2:
- CAL graphs are from QM9 (≤9 heavy atoms), X2 is C8H8 (8 heavy atoms, different chemical space)
- Only 1 TEST graph exists
- No X2-specific calibration was performed

---

## E. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| X2 has 1 graph, 946 pairs | VERIFIED | `qml_external.json` lines 164-165 |
| All models have graph_coverage=0.0 on X2 | VERIFIED | `qml_external.json` lines 169-312 |
| graph_coverage=0.0 means "invalid certificates" | CONTRADICTED | B3 has 0 wrong certificates but graph_coverage=0.0 |
| graph_coverage measures $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$ | VERIFIED | `s1_qm9.py` lines 238-242 |
| Conformal guarantee applies to X2 | NOT SUPPORTED | Single graph, different chemical domain, no X2 CAL graphs |
| X2 results are external empirical evaluation | SUPPORTED | `qml_external.py` docstring line 1: "External evaluation (X1: PDS 10-14 heavy atoms, G4(MP2); X2: C8H8, W1-F12)" |
