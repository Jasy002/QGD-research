# QGD-Delta — Stage 4.8.1: Dataset Join Independent Verification

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Audit type:** READ-ONLY source-level verification
**Date:** 2026-11-15

---

## A. Source Files Examined

| File | Path | Role | Status |
|------|------|------|--------|
| Dataset join script | `analysis/E0/scripts/prep_qm9.py` | Join operation implementation | Read-only |
| Data provenance audit | `analysis/STAGE1_AUDIT/results/a0_data_provenance.json` | Independent provenance verification | Read-only |
| Joined data | `analysis/E0/data/qm9_molecules.csv` | Output of join operation | Read-only |
| Manuscript | `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` | §3.1 Dataset section | Read-only |

---

## B. Join Operation Details

### Source Code: `analysis/E0/scripts/prep_qm9.py`

| Line | Code | Meaning |
|------|------|---------|
| 13 | `MXC, G4DIR = sys.argv[1], sys.argv[2]` | Read MultiXC-QM9 and QM9-G4(MP2) directories |
| 16 | `d = pd.read_csv(MXC)` | Read MultiXC-QM9 molecules |
| 17 | `g = pd.read_csv(G4DIR + "/result.csv")` | Read QM9-G4(MP2) results |
| 18 | `a = pd.read_csv(G4DIR + "/atomization.csv")` | Read QM9-G4(MP2) atomization |
| 19 | `g = g[...].merge(a[...], on="index")` | Merge G4(MP2) result + atomization on index |
| 20 | `d = d.merge(g, on="index", how="inner")` | **INNER JOIN** MultiXC-QM9 with G4(MP2) on index |

### Row Counts from `analysis/STAGE1_AUDIT/results/a0_data_provenance.json`

| Metric | Value | Source | Status |
|--------|-------|--------|--------|
| `n_multixc_rows` | 133,055 | Line 4 | VERIFIED |
| `n_g4mp2_rows` | 133,858 | Line 5 | VERIFIED |
| `n_inner_join` | 133,055 | Line 6 | VERIFIED |
| `n_committed` | 133,055 | Line 7 | VERIFIED |
| `rows_dropped_by_join` | 0 | Line 19 | VERIFIED |
| `committed_all_found_in_rebuild` | true | Line 8 | VERIFIED |

### Join Analysis

| Metric | Value | Calculation |
|--------|-------|-------------|
| MultiXC-QM9 input rows | 133,055 | `a0_data_provenance.json` line 4 |
| QM9-G4(MP2) input rows | 133,858 | `a0_data_provenance.json` line 5 |
| Inner join output rows | 133,055 | `a0_data_provenance.json` line 6 |
| MultiXC-QM9 rows dropped | 0 | 133,055 − 133,055 = 0 | VERIFIED |
| QM9-G4(MP2)-only rows excluded | 803 | 133,858 − 133,055 = 803 | VERIFIED |
| Join type | inner join | `prep_qm9.py` line 20: `how="inner"` | VERIFIED |
| Join key | `index` (QM9 molecular index) | `prep_qm9.py` lines 19-20 | VERIFIED |

---

## C. Index Uniqueness Verification

The join is performed on the `index` column. The provenance audit does not explicitly state whether `index` is unique in each input. However:

1. `analysis/E0/scripts/prep_qm9.py` line 16: `d = pd.read_csv(MXC)` — MultiXC-QM9 molecules are read from a CSV file.
2. Line 17-18: `g = pd.read_csv(G4DIR + "/result.csv")` and `a = pd.read_csv(G4DIR + "/atomization.csv")` — G4(MP2) data read from two CSV files.
3. Line 19: `g = g[...].merge(a[...], on="index")` — QM9-G4(MP2) results merged with atomization on `index`.
4. Line 20: `d = d.merge(g, on="index", how="inner")` — MultiXC-QM9 merged with G4(MP2) on `index`.

If `index` is not unique in either MultiXC-QM9 or QM9-G4(MP2), an inner join could produce duplicate rows. However:
- `n_inner_join = 133,055` equals `n_multixc_rows = 133,055`, suggesting no rows were duplicated in the join.
- `n_committed = 133,055` confirms the output has the same number of rows as MultiXC-QM9.

**UNRESOLVED:** Without inspecting the actual input CSV files, we cannot confirm that `index` is unique in each input. However, the join output row count matching MultiXC-QM9 row count suggests no duplication occurred.

---

## D. Current Manuscript Wording

### Source File: `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`

| Location | Text | Lines |
|----------|------|-------|
| §3.1 Dataset | "MultiXC-QM9 [15] was inner-joined with the QM9-G4(MP2) data [13] on the QM9 index, giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no molecule dropped**)." | Lines 140-148 |
| Table 1 | Same information in tabular form (no "no molecule dropped" phrase) | Lines 673-692 |

### Problem with Current Wording

The phrase **"no molecule dropped"** (line 142) is potentially misleading:

1. **No MultiXC-QM9 rows were dropped:** True — 133,055 MultiXC-QM9 rows all found matches in G4(MP2) data (`rows_dropped_by_join: 0` in `a0_data_provenance.json`).
2. **No QM9-G4(MP2) rows were dropped:** False — 803 QM9-G4(MP2)-only rows (133,858 − 133,055 = 803) had no MultiXC-QM9 match and were excluded by the inner join.

The phrase "no molecule dropped" without qualification could be read as "no molecules from either dataset were dropped," which is incorrect. 803 QM9-G4(MP2)-only molecules were excluded.

### Source Code Verification

From `analysis/E0/scripts/prep_qm9.py` line 20:
```python
d = d.merge(g, on="index", how="inner")
```

The `how="inner"` explicitly performs an inner join, which keeps only rows with matching keys in both datasets. Since MultiXC-QM9 has 133,055 rows and QM9-G4(MP2) has 133,858 rows, the inner join produces 133,055 rows — meaning 803 QM9-G4(MP2)-only rows are excluded.

### Source Code Verification from `a0_data_provenance.json`:

```json
{
  "n_multixc_rows": 133055,
  "n_g4mp2_rows": 133858,
  "n_inner_join": 133055,
  "rows_dropped_by_join": 0,
  ...
}
```

The `rows_dropped_by_join: 0` refers to rows dropped from the **MultiXC-QM9** side (the left side of the inner join), not from the QM9-G4(MP2) side.

---

## E. Recommended Wording

### Option 1: Precise (Recommended)

> "MultiXC-QM9 [15] was inner-joined with the QM9-G4(MP2) data [13] on the QM9 index, giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no MultiXC-QM9 rows dropped**; 803 QM9-G4(MP2)-only molecules had no MultiXC-QM9 match and were excluded)."

### Option 2: Concise

> "MultiXC-QM9 [15] was inner-joined with the QM9-G4(MP2) data [13] on the QM9 index, giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**inner join retained all 133,055 MultiXC-QM9 rows**; 803 G4(MP2)-only molecules had no match)."

### Option 3: Minimal change

> "MultiXC-QM9 [15] was inner-joined with the QM9-G4(MP2) data [13] on the QM9 index, giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no MultiXC-QM9 rows dropped by the inner join**)."

---

## E. Summary Status Table

| Claim | Status | Evidence |
|-------|--------|----------|
| 133,055 MultiXC-QM9 rows input | VERIFIED | `a0_data_provenance.json` line 4: `n_multixc_rows: 133055` |
| 133,858 QM9-G4(MP2) rows input | VERIFIED | `a0_data_provenance.json` line 5: `n_g4mp2_rows: 133858` |
| 133,055 inner join output rows | VERIFIED | `a0_data_provenance.json` line 6: `n_inner_join: 133055` |
| 0 MultiXC-QM9 rows dropped | VERIFIED | `a0_data_provenance.json` line 19: `rows_dropped_by_join: 0` |
| 803 QM9-G4(MP2)-only rows excluded | VERIFIED | 133,858 − 133,055 = 803 |
| Inner join on QM9 index | VERIFIED | `prep_qm9.py` line 20: `how="inner"` |

---

## E. Summary Status Table — All Findings

| # | Finding | Status | Evidence |
|---|---------|--------|----------|
| 1 | 133,055 MultiXC-QM9 rows input | VERIFIED | `a0_data_provenance.json` line 4: `n_multixc_rows: 133055` |
| 2 | 133,858 QM9-G4(MP2) rows input | VERIFIED | `a0_data_provenance.json` line 5: `n_g4mp2_rows: 133858` |
| 3 | 133,055 inner join output rows | VERIFIED | `a0_data_provenance.json` line 6: `n_inner_join: 133055` |
| 4 | 0 MultiXC-QM9 rows dropped | VERIFIED | `a0_data_provenance.json` line 19: `rows_dropped_by_join: 0` |
| 5 | 803 QM9-G4(MP2)-only rows excluded | VERIFIED | 133,858 − 133,055 = 803 |
| 6 | "no molecule dropped" accurate for MultiXC-QM9 | VERIFIED | 0 rows dropped from MultiXC-QM9 side |
| 7 | "no molecule dropped" inaccurate for QM9-G4(MP2) | CONTRADICTED | 803 QM9-G4(MP2)-only rows excluded |
| 8 | Inner join on QM9 index | VERIFIED | `prep_qm9.py` line 20: `how="inner"` |

---

## E. Recommended Correction

**Location:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`, line 142

**Current text:**
> "giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no molecule dropped**)."

**Recommended replacement:**
> "giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no MultiXC-QM9 rows dropped**; 803 QM9-G4(MP2)-only molecules had no MultiXC-QM9 match and were excluded)."

Or more concisely:
> "giving 133,055 molecules containing C, H, N, O and F with 1–9 heavy atoms (**no MultiXC-QM9 rows dropped by the inner join**)."

---
