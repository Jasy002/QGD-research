# QGD-Delta — Stage 4.8: X1 External Evaluation Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X1 External Evaluation Data

### Source File

`analysis/QML/results/qml_external.json` — `sets.X1A` section (lines 10-161)

### X1 Table: Certified Pairs, Incorrect Certificates, Graph Coverage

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

## B. X1 Dataset Configuration

### Source File: `analysis/QML/scripts/qml_external.py`

| Item | Value | Source Location | Status |
|------|-------|-----------------|--------|
| X2 molecule file | `analysis/S2/data/x2_molecules.csv` | Line 29 | VERIFIED |
| X1 molecule file | `analysis/S2/data/x1_molecules.csv` | Line 28 | VERIFIED |
| X1 molecules | 191 | `qml_external.json` line 2: `n_x1: 191` | VERIFIED |
| X2 molecules | 44 | `qml_external.json` line 3: `n_x2: 44` | VERIFIED |
| X1 qubit range | 10-14 | Traceability repair C-3; X1 molecules have 10-14 heavy atoms, 1 qubit/heavy atom | VERIFIED |
| X2 qubit range | 8 (C8H8) | `x2_molecules.csv`: all 44 molecules have nC+nH=8 | VERIFIED |

### X1 Molecule Composition

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Total X1 molecules | 191 | `qml_external.json` line 2 | VERIFIED |
| X1 heavy atom range | 10-14 | Traceability repair C-3; `qml_external.py` docstring: "X1: PDS 10-14 heavy atoms" | VERIFIED |
| X1 graph count | 40 | `qml_external.json` line 12: `n_test_graphs: 40` | VERIFIED |
| X1 pair count | 79 | `qml_external.json` line 13: `n_test_edges: 79` | VERIFIED |

---

## C. Graph Coverage Interpretation for X1

### Definition

From `analysis/S1/scripts/s1_qm9.py` lines 241-242:
```python
gcov = np.bincount(ginv, weights=(~cov).astype(float), minlength=ng) == 0
gc = int(gcov.sum())
```
where `cov = st <= dt` and `st = |bc[i] - bc[k]|` (bond-corrected error difference), `dt = sigma * qGM` (scaled bound).

**graph_coverage = fraction of TEST graphs where ALL edges have |bc[i] - bc[k]| <= sigma * qGM**

### X1 Graph Coverage Values — Interpretation

| Model | graph_coverage | Interpretation | n_cert | n_wrong |
|-------|----------------|----------------|---------|---------|
| QGD-Δ (Q1) | 0.95 | 38/40 graphs have all edges within bound | 3 | 0 |
| Mean-Field (B5MF) | 0.75 | 30/40 graphs have all edges within bound | 17 | 2 |
| Gradient Boosting (B3) | 0.925 | 37/40 graphs have all edges within bound | 11 | 0 |
| WL (B5WL) | 0.95 | 38/40 graphs have all edges within bound | 8 | 0 |
| Morgan fingerprint (B4) | 0.95 | 38/40 graphs have all edges within bound | 7 | 0 |
| B0 | 0.95 | 38/40 graphs have all edges within bound | 4 | 0 |

### Is graph_coverage=0.95 "good"?

**graph_coverage = 0.95 means 38 out of 40 X1 graphs have ALL edges within the conformal bound.** This is a per-graph metric where a single edge exceeding the bound causes the entire graph to fail.

**Important:** graph_coverage=0.95 does NOT mean 95% of certificates are correct. It means 95% of graphs have all edges within the conformal bound. A graph can have all edges within bound but still have incorrect certificates if some certified edges have wrong signs (though in QGD-Δ's case on X1, all 3 certified edges are correct).

---

## C. Conformal Validity Statement — DO NOT CLAIM

| Claim | Status | Reason |
|-------|--------|--------|
| "X1 graph_coverage=0.95 demonstrates conformal validity" | NOT SUPPORTED | X1 has only 40 graphs; split-conformal guarantee uses CAL graphs from QM9, not X1 |
| "graph_coverage=0.95 means 95% of X1 certificates are correct" | CONTRADICTED | graph_coverage measures edge-level bound compliance per graph, not certificate correctness |
| "X1 results validate the conformal guarantee externally" | NOT SUPPORTED | X1 uses the same CAL graphs from QM9; not an independent conformal validation |

### Correct Interpretation

The X1 graph_coverage values measure the fraction of X1 graphs where all edges satisfy the conformal bound. They are descriptive statistics for the X1 external set, not formal conformal validity guarantees.

---

## D. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| X1 has 40 graphs, 79 pairs | VERIFIED | `qml_external.json` lines 12-13 |
| X1 heavy atom range 10-14 | VERIFIED | Traceability repair C-3; X1 molecules have 10-14 heavy atoms |
| All 6 models have graph_coverage values on X1 | VERIFIED | `qml_external.json` lines 11-161 |
| MF graph_coverage=0.75 on X1 | VERIFIED | `qml_external.json` line 114 |
| QGD-Δ graph_coverage=0.95 on X1 | VERIFIED | `qml_external.json` line 42 |
| graph_coverage measures certificate correctness | CONTRADICTED | `s1_qm9.py` lines 238-242: measures `|bc[i] - bc[k]| <= sigma * qGM` per graph |
| Conformal guarantee applies to X1 | NOT SUPPORTED | X1 uses QM9 CAL graphs; exchangeability with X1 molecules not established |
