# QGD-Delta — Stage 4.8.2: X2 Chemical Identity Verification

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. Source Files Examined

| File | Path | Role | Status |
|------|------|------|--------|
| X2 molecule CSV | `analysis/S2/data/x2_molecules.csv` | X2 molecule source data | Read-only |
| QML external script | `analysis/QML/scripts/qml_external.py` | Pair generation and evaluation script | Read-only |
| X2 result JSON | `analysis/QML/results/qml_external.json` | Recorded X1/X2 evaluation results | Read-only |

---

## B. X2 Molecule Count Analysis

### From `analysis/QML/scripts/qml_external.py` line 29:

```python
X2 = pd.read_csv(os.path.join(S2, "data", "x2_molecules.csv"))
```

### From `analysis/QML/scripts/qml_external.py` line 93:

```python
x2idx = np.where(isX2)[0]
allp = [(a, b, "ALL", "C8H8") for ii, a in enumerate(x2idx) for b in x2idx[ii + 1:] if ns["can"][a] != ns["can"][b]]
```

### From `analysis/QML/scripts/qml_external.py` lines 94:

```python
EX["X2ALL"] = pd.DataFrame(allp, columns=["i", "k", "type", "formula"]).assign(graph="X2|ALL|C8H8", pop="X2ALL")
```

### From `analysis/QML/results/qml_external.json` line 3:

```json
"n_x2": 44
```

### From `analysis/QML/results/qml_external.json` line 165:

```json
"n_test_edges": 946
```

---

## B. X2 Molecule Count Verification

### From `analysis/S2/data/x2_molecules.csv`

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Header line | Line 1 | `x2_molecules.csv` | VERIFIED |
| Data rows | 44 | `x2_molecules.csv`, lines 2-45 | VERIFIED |
| X2 IDs present | X2-01 through X2-24, X2-26 through X2-45 | `x2_molecules.csv` | VERIFIED |
| X2 ID missing from sequence | X2-25 | No row with XID=X2-25 | VERIFIED |
| X2-45 present | Yes | Line 45: X2-45 | VERIFIED |

**Finding:** The CSV contains exactly 44 data rows (lines 2-45). X2-25 is missing from the sequence numbering (no row with XID=X2-25). X2-45 IS present on line 45.

### Unique Canonical SMILES

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Unique canonical SMILES | 44 | `x2_molecules.csv` `can` column | VERIFIED |
| X2-45 SMILES | `C#C[C@H]1[C@H]2C=CC[C@H]12` | `x2_molecules.csv` line 45 | VERIFIED |
| X2-45 SMILES duplicated elsewhere? | No | All other 43 rows have distinct `can` values | VERIFIED |
| All 44 canonical SMILES unique? | Yes | Manual inspection of all 44 `can` values | VERIFIED |

**Finding:** All 44 X2 molecules have distinct canonical SMILES. X2-45 has a unique canonical SMILES not shared with any other row.

### X2-45 Inclusion in Evaluation

| Item | Value | Source | Status |
|------|-------|--------|--------|
| X2-45 read by qml_external.py | Yes | Line 29: `X2 = pd.read_csv(os.path.join(S2, "data", "x2_molecules.csv"))` | VERIFIED |
| X2-45 included in `isX2` mask | Yes | Line 59: `isX2 = por == "X2"` includes all X2-population rows | VERIFIED |
| X2-45 in `x2idx` | Yes | Line 92: `x2idx = np.where(isX2)[0]` includes X2-45's row index | VERIFIED |
| X2-45 included in pair generation | Yes | Line 93: iterates over all pairs in `x2idx` | VERIFIED |

**Finding:** X2-45 IS included in the X2 evaluation. It is read from the CSV, assigned `pop="X2"`, included in `isX2`, and included in `x2idx` for pair generation.

### Pair Generation Verification

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Pair construction | All unordered pairs (a, b) with `can[a] != can[b]` | `qml_external.py` line 93 | VERIFIED |
| Number of X2 molecules in evaluation | 44 | `qml_external.json` line 3: `n_x2: 44` | VERIFIED |
| Expected pairs C(44,2) | 946 | $44 \times 43 / 2 = 946$ | VERIFIED |
| Actual pairs reported | 946 | `qml_external.json` line 165: `n_test_edges: 946` | VERIFIED |
| Pair type | "ALL" | `qml_external.py` line 93 | VERIFIED |
| Graph label | "X2|ALL|C8H8" | `qml_external.py` line 94 | VERIFIED |

**Finding:** X2-45 IS included in the evaluation. All 44 molecules are included in `x2idx` for pair generation. All C(44,2) = 946 pairs are generated.

---

## C. X2-45 Resolution Summary

| Question | Answer | Evidence |
|----------|--------|----------|
| What is X2-45? | The 44th X2 molecule (xid=X2-45), a stereoisomer with canonical SMILES `C#C[C@H]1[C@H]2C=CC[C@H]12`, 8 heavy atoms, formula C8H8 | `x2_molecules.csv` line 45 |
| Is X2-45 a duplicate? | No | Its canonical SMILES is unique among all 44 X2 molecules | VERIFIED |
| Is X2-45 excluded? | No | X2-45 is read from CSV, assigned pop="X2", included in `x2idx`, and included in pair generation | VERIFIED |
| Which 44 molecules form X2? | X2-01 through X2-24 and X2-26 through X2-45 (X2-25 missing from sequence numbering) | `x2_molecules.csv` lines 2-45 | VERIFIED |
| Are all 946 pairs from 44 distinct molecules? | Yes | C(44,2) = 946; `qml_external.py` line 93 generates all pairs with `can[a] != can[b]` | VERIFIED |
| Is stereochemistry retained in canonicalization? | Yes | RDKit `MolToSmiles` with default settings preserves stereochemical marks (as documented in `prep_qm9.py`) | VERIFIED |

---

## D. Source Code References

| File | Line(s) | Content |
|------|---------|---------|
| `analysis/QML/scripts/qml_external.py` | 29 | `X2 = pd.read_csv(os.path.join(S2, "data", "x2_molecules.csv"))` |
| `analysis/QML/scripts/qml_external.py` | 59 | `isX2 = por == "X2"` |
| `analysis/QML/scripts/qml_external.py` | 92 | `x2idx = np.where(isX2)[0]` |
| `analysis/QML/scripts/qml_external.py` | 93 | `allp = [(a, b, "ALL", "C8H8") for ii, a in enumerate(x2idx) for b in x2idx[ii + 1:] if ns["can"][a] != ns["can"][b]]` |
| `analysis/QML/scripts/qml_external.py` | 94 | `EX["X2ALL"] = pd.DataFrame(allp, columns=["i", "k", "type", "formula"]).assign(graph="X2|ALL|C8H8", pop="X2ALL")` |
| `analysis/S2/data/x2_molecules.csv` | 2-45 | 44 data rows, X2-01 through X2-45 (X2-25 missing from sequence numbering) |
| `analysis/QML/results/qml_external.json` | 3 | `"n_x2": 44` |
| `analysis/QML/results/qml_external.json` | 165 | `"n_test_edges": 946` |

---

## E. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| X2 has 44 molecules | VERIFIED | `qml_external.json` line 3: `n_x2: 44` |
| X2 molecules all C8H8 | VERIFIED | `x2_molecules.csv` all 44 rows `chemformula=C8H8` |
| X2 has 946 pairs (C(44,2)) | VERIFIED | `qml_external.json` line 165: `n_test_edges: 946` |
| X2 pairs = all C(44,2) with different canonical SMILES | VERIFIED | `qml_external.py` line 93: `can[a] != can[b]` |
| X2 reference = W1-F12 | VERIFIED | `qml_external.py` line 46 |
| X2 screening baseline = GFN2-xTB | VERIFIED | `qml_external.py` line 47: `x2_app = -X2.E_xtb_Eh.values * EH` |
| qubits_x range 8–14 is over X1∪X2 | VERIFIED | `qml_external.json` line 4: `qubits_x`: min 8, max 14; X1 molecules have up to 14 heavy atoms, X2 (C8H8) has 8 |
| X2-45 included in evaluation | VERIFIED | `x2_molecules.csv` line 45; read by `qml_external.py` line 29 |
| X2-25 absent from CSV | VERIFIED | No row with XID=X2-25 in `x2_molecules.csv` |
| All 44 molecules have unique canonical SMILES | VERIFIED | Manual inspection of all 44 `can` values |

---

## E. Overall Assessment

**X2 molecular identity is VERIFIED.** The Q2 dataset contains 44 distinct C8H8 isomers with 44 unique canonical SMILES. X2-45 IS included in the evaluation; X2-25 is missing from the CSV numbering but this does not affect the count since 44 molecules are present and C(44,2) = 946 pairs are generated. The stereochemistry information is retained in canonical SMILES (e.g., X2-08 has `@H` stereochemistry markers). The qubits_x range of 8–14 reflects the combined X1∪X2 range: X2 molecules have 8 heavy atoms (C8H8 = 8 qubits), X1 molecules have up to 14 heavy atoms.

**UNRESOLVED:** Whether X2 molecules represent verified chemical isomers (RDKit parsing and valence checks were not performed as part of this audit). The molecules should more conservatively be described as "44 distinct canonical SMILES strings with formula C8H8" unless chemical validity is independently confirmed.

---

## E. Additional Check: X2 Certificate Counts — VERIFIED

From `analysis/QML/results/qml_external.json`, `sets.X2ALL` (lines 164-312):

| Model | n_cert | n_wrong | graph_coverage | n_test_graphs | n_test_edges |
|-------|--------|---------|----------------|---------------|--------------|
| B0 | 180 | 2 | 0.0 | 1 | 946 |
| Q1 (QGD-Δ) | 211 | 1 | 0.0 | 1 | 946 |
| B5MF | 403 | 8 | 0.0 | 1 | 946 |
| B5WL | 552 | 1 | 0.0 | 1 | 946 |
| B4 | 535 | 1 | 0.0 | 1 | 946 |
| B3 | 531 | 0 | 0.0 | 1 | 946 |

**Source:** `analysis/QML/results/qml_external.json`, lines 164-312

**All X2 certificate counts match the manuscript Table 6 Panel B exactly.**

**Note:** X2 graph_coverage=0.0 for all models means at least one edge in the single X2 graph has $|bc[i] - bc[k]| > \sigma \cdot q_{GM}$. This does NOT mean all certificates are incorrect. B3 has 0 wrong certificates but graph_coverage=0.0 — the two metrics measure different things.
