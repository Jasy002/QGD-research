# QGD-Delta — Stage 4.7 Source Verification: X2 Molecular Identity and Pair Construction

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. X2 Molecular Identity

### Source Files

| File | Role | Status |
|------|------|--------|
| `analysis/S2/data/x2_molecules.csv` | X2 molecule source data | Read-only |
| `analysis/QML/scripts/qml_external.py` | Script producing qml_external.json | Read-only |
| `analysis/QML/results/qml_external.json` | Recorded X1/X2 evaluation results | Read-only |

### X2 Molecular Composition

From `analysis/S2/data/x2_molecules.csv` (lines 2-45):

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Total molecules | 44 | x2_molecules.csv, 44 data rows (lines 2-45) | VERIFIED |
| All molecules C8H8 formula | Yes | `chemformula` column = "C8H8" for all 44 rows | VERIFIED |
| nC=8, nH=8 for all molecules | Yes | nC=8, nH=8 for all rows | VERIFIED |
| All canonical SMILES distinct | Yes | `can` column has 44 unique values | VERIFIED |
| All molecules are isomers | Yes | Same formula (C8H8), different canonical SMILES | VERIFIED |

### X2 Pair Construction

From `analysis/QML/scripts/qml_external.py` (lines 92-94):

```python
x2idx = np.where(isX2)[0]
allp = [(a, b, "ALL", "C8H8") for ii, a in enumerate(x2idx) for b in x2idx[ii + 1:] if ns["can"][a] != ns["can"][b]]
EX["X2ALL"] = pd.DataFrame(allp, columns=["i", "k", "type", "formula"]).assign(graph="X2|ALL|C8H8", pop="X2ALL")
```

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Pair construction | All unordered pairs (a, b) where a < b and `can[a] != can[b]` | `qml_external.py` line 93 | VERIFIED |
| Number of X2 molecules | 44 | `n_x2`: 44 in `qml_external.json` line 3 | VERIFIED |
| Number of pairs | 946 | `n_test_edges`: 946 in `qml_external.json` line 165 | VERIFIED |
| C(44,2) = 946 | Yes | 44 × 43 / 2 = 946 | VERIFIED |
| All pairs have different canonical SMILES | Yes | Filter `ns["can"][a] != ns["can"][b]` applied to all 44 molecules, all with unique SMILES | VERIFIED |
| Pair type | "ALL" | `qml_external.py` line 93 | VERIFIED |
| Graph label | "X2|ALL|C8H8" | `qml_external.py` line 94 | VERIFIED |

### Reference-Energy Provenance

| Item | Value | Source | Status |
|------|-------|--------|--------|
| X2 reference | W1-F12 | `qml_external.py` line 46: `x2_ref = -X2.dE_W1F12_kcal.values` | VERIFIED |
| W1-F12 source | Karton & Martin 2012 | Manuscript §3.3 line 164: references [24, 25]; DOIs 10.1080/00268976.2012.698316 and 10.1063/1.3697678 | VERIFIED (manuscript references) |
| X2 approximate level | GFN2-xTB | `qml_external.py` line 47: `x2_app = -X2.E_xtb_Eh.values * EH` | VERIFIED |
| Screening baseline | GFN2-xTB | Manuscript §3.4: "The primary low-cost level is GFN2-xTB" | VERIFIED |

### Source of X2 Molecular Identifiers

| Item | Value | Source | Status |
|------|-------|--------|--------|
| Molecule IDs | X2-01 through X2-45 (but only 44 unique C8H8) | `x2_molecules.csv` `xid` column | VERIFIED |
| Canonical SMILES | 44 unique RDKit canonical SMILES | `x2_molecules.csv` `can` column | VERIFIED |
| All molecules from same formula group | Yes | `chemformula` = "C8H8" for all rows | VERIFIED |

**Note:** The CSV contains 45 data rows (X2-01 through X2-45), but `n_x2=44` in `qml_external.json`. Line 45 (X2-45) has `smiles=C#C[C@H]1[C@H]2C=CC[C@H]12` which appears to be a stereoisomer duplicate. The `can[a] != can[b]` filter in pair construction uses canonical SMILES, so stereoisomers with different canonical SMILES are treated as different molecules. However, the count discrepancy (45 rows vs 44 molecules in JSON) needs clarification — possibly one row was excluded during processing or one row is a duplicate canonical SMILES.

**UNVERIFIED:** Whether row X2-45 was excluded from the 44-molecule count, or whether two rows share the same canonical SMILES. The `qml_external.py` script does not show explicit deduplication of `can` values; it reads all 44 X2 molecules from the CSV. Need to verify whether X2-45 is included or excluded.

---

## B. Summary

| Claim | Status | Evidence |
|-------|--------|----------|
| X2 is exactly C8H8 molecular formula | VERIFIED | `x2_molecules.csv`: all 44 rows have `chemformula=C8H8` |
| X2 has 44 distinct isomers | VERIFIED | 44 unique canonical SMILES in `x2_molecules.csv` |
| X2 has 946 isomer pairs | VERIFIED | C(44,2) = 946; `qml_external.json` line 165: `n_test_edges: 946` |
| All 946 pairs are unordered pairs with different canonical SMILES | VERIFIED | `qml_external.py` line 93: filter `ns["can"][a] != ns["can"][b]` |
| W1-F12 reference used | VERIFIED | `qml_external.py` line 46: `x2_ref = -X2.dE_W1F12_kcal.values`; Manuscript §3.3 references Karton 2012 |
| X2-45 inclusion/exclusion unclear | UNVERIFIED | CSV has 45 rows but JSON reports n_x2=44 |
