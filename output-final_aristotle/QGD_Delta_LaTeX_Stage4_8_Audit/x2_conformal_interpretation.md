# QGD-Delta — Stage 4.8: X2 Conformal Interpretation Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X2 Calibration Pathway

### Source File: `analysis/QML/scripts/qml_external.py`

| Line | Code | Meaning |
|------|------|---------|
| 16 | `S2 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "S2"))` | Points to S2 directory |
| 17 | `S2J = json.load(open(os.path.join(S2, "results", "s2_final.json")))` | Loads S2 frozen results |
| 98 | `bc_ext, coef = ns["correct"](d["b_" + LV].values.astype(float), ns["BOND"], por == "TRAIN")` | Bond-correction fitted on QM9 TRAIN only |
| 170-175 | For each external set (X1A, X2ALL): CAL graphs from QM9 main CAL (`EDGES[(EDGES["pop"].isin(["mainTRAIN", "mainCAL"])) & (EDGES.type == "P1")]`), TEST graphs from external set | Calibration uses QM9 CAL graphs, NOT external set graphs |

### Key Finding: No Separate X2 Calibration

The external evaluation (line 170-175) uses:
- **TRAIN edges**: QM9 main TRAIN P1 edges
- **CAL graphs**: QM9 main CAL P1 graphs (not X2 graphs)
- **TEST graphs**: X2 graphs (single C8H8 graph)

There is **no separate X2 calibration set**. The conformal quantile `qGM` is computed from QM9 CAL graphs (143 graphs), not from any X2 calibration data.

---

## B. X2 Conformal Validity Assessment

### Source File: `analysis/S1/scripts/s1_qm9.py` — `evaluate()` function (lines 184-283)

The conformal guarantee requires:
1. **Exchangeability**: CAL graphs and TEST graphs must be exchangeable
2. **Same distribution**: CAL and TEST must come from the same distribution
3. **Sufficient CAL graphs**: Multiple CAL graphs needed for stable quantile estimation

### X2 Does NOT Satisfy These Conditions

| Requirement | X2 Status | Evidence |
|-------------|-----------|----------|
| Separate X2 calibration graphs | NO | QM9 CAL graphs used (143 graphs from QM9) |
| Exchangeability between QM9 CAL and X2 TEST | NOT JUSTIFIED | X2 (C8H8, 8 heavy atoms) is from different chemical domain than QM9 (≤9 heavy atoms, C/H/N/O/F) |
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
```

The CAL graphs come from QM9 main CAL P1 edges, NOT from X2. The TEST graphs are the external set (X1A or X2ALL).

From `analysis/S1/scripts/s1_qm9.py` line 43-45:
```python
por_f = {f: ("TRAIN" if hb(f"{SEED}|S1|{f}")[0] % 8 < 2 else "CAL" if hb(f"{SEED}|S1|{f}")[0] % 8 < 5 else "TEST") for f in sorted(set(form))}
```

The formula-level split assigns QM9 formulas to TRAIN/CAL/TEST. X2 molecules are NOT part of this split; they are added externally in `qml_external.py`.

---

## C. X2 graph_coverage=0.0 — What It Actually Means

From `analysis/S1/scripts/s1_qm9.py` lines 238-248:
```python
dt, st, dh, dr = dd[te], s[te], dhat[te], dref[te]
cov = st <= dt                                    # |bc[i] - bc[k]| <= sigma * qGM
cert, wrong = cert_wrong(dh, dr, dt)              # |dhat| > sigma * qGM AND sign wrong
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
```

For X2 with 1 graph:
- `gcov[0] = True` if ALL 946 edges have `|bc[i] - bc[k]| <= sigma * qGM`
- `gcov[0] = False` if ANY edge has `|bc[i] - bc[k]| > sigma * qGM`
- `graph_coverage = gc / ng` where `ng = 1` (single graph)

Since all 6 models report graph_coverage=0.0, this means for ALL models, at least one edge in the single X2 graph has `|bc[i] - bc[k]| > sigma * qGM`.

**This does NOT mean:**
- All certificates are incorrect
- Conformal validity fails
- The model performs poorly

It simply means: in the single X2 graph, at least one edge has a bond-corrected error difference exceeding the conformal bound.

### Certificate Correctness on X2 (from `qml_external.json`):

| Model | n_cert | n_wrong | graph_coverage | All certs correct? |
|-------|--------|---------|----------------|-------------------|
| B0 | 180 | 2 | 0.0 | No (2 wrong) |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | No (1 wrong) |
| B5MF | 403 | 8 | 0.0 | No (8 wrong) |
| B5WL | 552 | 1 | 0.0 | No (1 wrong) |
| B4 | 535 | 1 | 0.0 | No (1 wrong) |
| B3 | 531 | 0 | 0.0 | **Yes (0 wrong)** |

**Key insight:** B3 has 0 incorrect certificates but graph_coverage=0.0. This definitively proves graph_coverage does NOT measure certificate correctness.

---

## D. Recommended Manuscript Wording

### Current Wording (§7.2, Table 6 Panel B)

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph"

### Recommended Wording

> "External X2 (C8H8, single graph, W1-F12 reference) | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph; graph-level bound coverage 0.0 for all models (single graph, at least one edge exceeds conformal bound per graph; not a conformal validity statement)"

Or more concisely:

> "External X2 (C8H8, single graph, W1-F12 reference): certificate counts as shown; graph-level bound coverage 0.0 for all models (single graph, not a conformal validity statement)."

---

## E. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| X2 has 1 graph, 946 pairs | VERIFIED | `qml_external.json` lines 164-165 |
| All models have graph_coverage=0.0 on X2 | VERIFIED | `qml_external.json` lines 169-312 |
| graph_coverage=0.0 means conformal validity fails | CONTRADICTED | B3 has 0 wrong certificates but graph_coverage=0.0 |
| graph_coverage measures `|bc[i] - bc[k]| > sigma*qGM` per graph | VERIFIED | `s1_qm9.py` lines 238-242 |
| Conformal guarantee applies to X2 | NOT SUPPORTED | Single graph, different chemical domain, no X2 CAL graphs |
| X2 results are external empirical evaluation | SUPPORTED | `qml_external.py` docstring line 1: "External evaluation (X1: PDS 10-14 heavy atoms, G4(MP2); X2: C8H8, W1-F12)" |
