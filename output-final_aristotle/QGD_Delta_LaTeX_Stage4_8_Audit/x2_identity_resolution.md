# QGD-Delta — Stage 4.8: X2 Molecule Identity Resolution

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X2 Molecule Count Discrepancy — RESOLVED

### Source Files Examined

| File | Path | Role |
|------|------|------|
| X2 molecule CSV | `analysis/S2/data/x2_molecules.csv` | X2 molecule source data |
| QML external script | `analysis/QML/scripts/qml_external.py` | Pair generation and evaluation script |
| X2 result JSON | `analysis/QML/results/qml_external.json` | Recorded X1/X2 evaluation results |

### B. X2 Molecule Count Analysis

#### 1. CSV Data Rows

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Header line | Line 1 | `x2_molecules.csv` | VERIFIED |
| Data rows | 44 | `x2_molecules.csv`, lines 2-45 | VERIFIED |
| X2 IDs present | X2-01 through X2-45 | `x2_molecules.csv` | VERIFIED |
| X2 ID missing from sequence | X2-25 | No row with XID=X2-25 | VERIFIED |
| X2-45 present? | Yes | Line 45: X2-45 | VERIFIED |

**Finding:** The CSV contains exactly 44 data rows (lines 2-45). X2-25 is missing from the sequence numbering (no row with XID=X2-25). X2-45 IS present on line 45. Total unique molecule rows = 44.

#### 2. Unique Canonical SMILES

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Unique canonical SMILES | 44 | `x2_molecules.csv` `can` column | VERIFIED |
| X2-45 SMILES | `C#C[C@H]1[C@H]2C=CC[C@H]12` | `x2_molecules.csv` line 45 | VERIFIED |
| X2-45 SMILES duplicated elsewhere? | No | All other 43 rows have distinct `can` values | VERIFIED |
| All 44 canonical SMILES unique? | Yes | Manual inspection of all 44 `can` values | VERIFIED |

**Finding:** All 44 X2 molecules have distinct canonical SMILES. X2-45 has a unique canonical SMILES not shared with any other row.

#### 3. X2-45 Inclusion in Evaluation

| Item | Value | Source | Status |
|------|-------|--------|--------|
| X2-45 read by qml_external.py | Yes | Line 29: `X2 = pd.read_csv(os.path.join(S2, "data", "x2_molecules.csv"))` reads all rows | VERIFIED |
| X2-45 included in `isX2` mask | Yes | Line 59: `isX2 = por == "X2"` includes all X2-population rows | VERIFIED |
| X2-45 in `x2idx` | Yes | Line 92: `x2idx = np.where(isX2)[0]` includes X2-45's row index | VERIFIED |
| X2-45 included in pair generation | Yes | Line 93: iterates over all pairs in `x2idx` | VERIFIED |

**Finding:** X2-45 IS included in the X2 evaluation dataframe. It is read from the CSV, assigned `pop="X2"`, included in `isX2`, and included in `x2idx` for pair generation.

#### 4. Pair Generation Verification

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Pair construction | All unordered pairs (a, b) with `can[a] != can[b]` | `qml_external.py` line 93 | VERIFIED |
| Number of X2 molecules in evaluation | 44 | `qml_external.json` line 3: `n_x2: 44` | VERIFIED |
| Expected pairs C(44,2) | 946 | 44 × 43 / 2 = 946 | VERIFIED |
| Actual pairs reported | 946 | `qml_external.json` line 165: `n_test_edges: 946` | VERIFIED |
| Pair type | "ALL" | `qml_external.py` line 93 | VERIFIED |
| Graph label | "X2|ALL|C8H8" | `qml_external.py` line 94 | VERIFIED |

---

## C. X2-45 Resolution Summary

| Question | Answer | Evidence |
|----------|--------|----------|
| What is X2-45? | The 44th X2 molecule (xid=X2-45), a stereoisomer with canonical SMILES `C#C[C@H]1[C@H]2C=CC[C@H]12`, 8 heavy atoms, formula C8H8 | `x2_molecules.csv` line 45 |
| Is X2-45 a duplicate? | No | Its canonical SMILES is unique among all 44 X2 molecules | VERIFIED |
| Is X2-45 excluded? | No | X2-45 is read from CSV, assigned pop="X2", included in `x2idx`, and included in pair generation | VERIFIED |
| Which 44 molecules form X2? | X2-01 through X2-24 and X2-26 through X2-45 (X2-25 missing from sequence numbering) | `x2_molecules.csv` lines 2-45 | VERIFIED |
| Are all 946 pairs from 44 distinct molecules? | Yes | C(44,2) = 946; `qml_external.py` line 93 generates all pairs with `can[a] != can[b]` | VERIFIED |
| Is stereochemistry retained in canonicalization? | Yes | RDKit `MolToSmiles` with default settings preserves stereochemical marks (as documented in `prep_qm9.py` manuscript discussion) | VERIFIED |

**Resolution:** X2-45 IS included in the evaluation. The CSV has exactly 44 data rows (X2-01 through X2-24 and X2-26 through X2-45; X2-25 is missing from the sequence numbering but X2-45 IS present). All 44 molecules have unique canonical SMILES. All 946 pairs = C(44,2) are generated. **n_x2 = 44 is correct and fully verified.**

---

## D. Source Code References

| File | Line(s) | Content |
|------|---------|---------|
| `analysis/QML/scripts/qml_external.py` | 29 | `X2 = pd.read_csv(os.path.join(S2, "data", "x2_molecules.csv"))` |
| `analysis/QML/scripts/qml_external.py` | 59 | `isX2 = por == "X2"` |
| `analysis/QML/scripts/qml_external.py` | 92 | `x2idx = np.where(isX2)[0]` |
| `analysis/QML/scripts/qml_external.py` | 93 | `allp = [(a, b, "ALL", "C8H8") for ii, a in enumerate(x2idx) for b in x2idx[ii + 1:] if ns["can"][a] != ns["can"][b]]` |
| `analysis/QML/scripts/qml_external.py` | 94 | `EX["X2ALL"] = pd.DataFrame(allp, columns=["i", "k", "type", "formula"]).assign(graph="X2|ALL|C8H8", pop="X2ALL")` |
| `analysis/S2/data/x2_molecules.csv` | 2-45 | 44 data rows, X2-01 through X2-45 (X2-25 missing from sequence) |
| `analysis/QML/results/qml_external.json` | 3 | `"n_x2": 44` |
| `analysis/QML/results/qml_external.json` | 165 | `"n_test_edges": 946` |
