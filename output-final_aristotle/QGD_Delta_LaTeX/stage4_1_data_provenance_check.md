# QGD-Delta — Stage 4.1 Data Provenance Check (133,055 Molecule Count)

**Status:** READ-ONLY audit — no dataset files modified  
**Date:** 2026-11-15

---

## Join Operation Source Code

**File:** `analysis/E0/scripts/prep_qm9.py` (last modified 10/4/2026)

**Relevant code (lines 16-20):**
```python
d = pd.read_csv(MXC)                           # MultiXC-QM9 molecules_qm9.csv
g = pd.read_csv(G4DIR + "/result.csv")         # QM9-G4(MP2) result.csv
a = pd.read_csv(G4DIR + "/atomization.csv")     # QM9-G4(MP2) atomization.csv
g = g[["index", "Zero-point correction"]].merge(a[["index", "G4MP2", ...]], on="index")
d = d.merge(g, on="index", how="inner")        # Inner join on QM9 index
```

**Join key:** `index` (QM9 molecular index)  
**Join type:** Inner join (`how="inner"`)  
**Input 1:** MultiXC-QM9 molecules_qm9.csv (figshare article 20936530)  
**Input 2:** QM9-G4(MP2) data_publication (figshare DOI 10.6084/m9.figshare.7951892)

---

## Row Count Evidence

**Source:** `analysis/STAGE1_AUDIT/results/a0_data_provenance.json` (SHA-256: AC0F48A17D9CF57FE22FE8C8497969A55909C641CE907F9E543BFE33B3588BE8)

| Metric | Value | Source |
|--------|-------|--------|
| `n_multixc_rows` | 133,055 | a0_data_provenance.json |
| `n_g4mp2_rows` | 133,858 | a0_data_provenance.json |
| `n_inner_join` | 133,055 | a0_data_provenance.json |
| `n_committed` | 133,055 | a0_data_provenance.json |
| `rows_dropped_by_join` | 0 | a0_data_provenance.json |
| `committed_all_found_in_rebuild` | true | a0_data_provenance.json |
| `multixc_md5_matches_figshare` | true | a0_data_provenance.json |
| `multixc_csv_md5` | 6696711db58a450f17bb4d3071be54e0 | a0_data_provenance.json |

---

## Data Manifest Verification

**File:** `QGD_Delta_Reproducibility/data/data_manifest.csv` (SHA-256: E5AF51C98E49D9354F155E7958E78377D6B0DBA5F389DFF56ADCD0ACDD6F43F1)

**Entry for qm9_molecules.csv:**
```
analysis/E0/data/qm9_molecules.csv,48109010,3b0729673bdb2dbbbcd7253c2f2cd5505d75d1867ec484f8b79f4439335d4fba,
"per-molecule QM9 table: SMILES, formula, electronic G4(MP2) reference AE,
approximate-level errors (GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP)",
analysis/E0/scripts/prep_qm9.py from MultiXC-QM9 (figshare 20936530) +
QM9-G4(MP2) (figshare 7951892),
derived from public CC-BY data; see data/README.md
```

**Computed SHA-256 of qm9_molecules.csv:** `3b0729673bdb2dbbbcd7253c2f2cd5505d75d1867ec484f8b79f4439335d4fba`  
**Manifest SHA-256:** `3b0729673bdb2dbbbcd7253c2f2cd5505d75d1867ec484f8b79f4439335d4fba`  
**Match:** YES

---

## Data File Details

**File:** `analysis/E0/data/qm9_molecules.csv`  
**Size:** 48,109,010 bytes  
**SHA-256:** `3b0729673bdb2dbbbcd7253c2f2cd5505d75d1867ec484f8b79f4439335d4fba`  
**Row count (including header):** Cannot be directly counted via available tools (PowerShell limitation), but provenance JSON confirms 133,055 data rows

---

## Provenance Assessment

### 133,055 Count Verification

The count of 133,055 is **verified** as the result of the project's inner join operation:

1. MultiXC-QM9 input: 133,055 rows (matches figshare MD5)
2. QM9-G4(MP2) input: 133,858 rows
3. Inner join on `index`: 133,055 output rows
4. Rows dropped by join: 0
5. Committed file: 133,055 rows
6. All committed rows found in rebuild: true

**Interpretation:** All 133,055 MultiXC-QM9 rows found matches in G4(MP2) data. 803 QM9-G4(MP2) rows (133,858 − 133,055) did not have MultiXC-QM9 matches and were excluded by the inner join. The committed file contains exactly the joined result with no additional drops.

### "No Molecule Dropped" Claim Assessment

**Manuscript wording** (01_FINAL_MANUSCRIPT.md, §3.1):
> "MultiXC-QM9 was inner-joined with the QM9-G4(MP2) data on the QM9 index, giving 133,055 molecules containing C, H, N, O and F with 1--9 heavy atoms (no molecule dropped)."

**Assessment:** The phrase "no molecule dropped" is **accurate** with respect to the MultiXC-QM9 input (0 rows dropped by the inner join). However, it should be understood as "no MultiXC-QM9 molecules were dropped" — 803 G4(MP2)-only molecules were on the other side of the join but are not represented in the output. The count 133,055 refers to molecules from the join, not to the total unique molecules across both input datasets.

### Duplicate Handling

The provenance JSON shows `formula_agreement: 1.0`, indicating formula consistency across the join. The script does not include explicit duplicate removal beyond the inner join itself. RDKit canonical SMILES are generated per molecule (line 54: `can=Chem.MolToSmiles(m)`).

---

## Conclusion

The 133,055 molecule count is **evidence-supported**:
- Verified by `a0_data_provenance.json` (independent audit result)
- Confirmed by SHA-256 match in `data_manifest.csv`
- Join key (`index`) and join type (inner) are documented in source code
- 0 rows dropped by join
- All committed rows verified in rebuild

**No modifications to dataset files were made or are recommended.**