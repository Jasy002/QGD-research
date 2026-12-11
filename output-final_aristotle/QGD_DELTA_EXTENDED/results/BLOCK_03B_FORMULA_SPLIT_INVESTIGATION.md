# QGD-Delta Reference Manual — Block 03B: Formula-Level Split Independence and Calibration Leakage Investigation

**Date:** 2026-11-04  
**Scope:** Read-only forensic investigation. No source files modified.  
**Manuscripts inspected:** `QGD_Delta_Final/02_FINAL_MANUSCRIPT.docx` (canonical candidate), `QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx` (original)  
**Reproducibility package:** `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`

---

## Executive Summary

This investigation examined whether the QGD-Delta manuscript's citation–bibliography reconciliation exhibits formula-level leakage — i.e., whether formula groups (chemical formulas) appear in both training/calibration and test splits, potentially allowing information leakage between training and evaluation data.

**Principal Finding:** The certification pipeline uses a formula-level **disjoint** split computed by `portion(f)` in `s1_qm9.py`. No formula appears in more than one split. **No formula-level leakage exists in the certification pipeline.**

However, a separate `split` column in `qm9_molecules.csv` shows formula overlap between test and calibration splits (297 shared formulas). This CSV column is **not used** by the certification pipeline and does not affect results.

---

## 1. Sources Inspected

| Source | Path | Role |
|--------|------|------|
| QM9 molecules | `C:\AristotleProjects\drug000_full\output-final_aristotle\analysis\E0\data\qm9_molecules.csv` | 133,055 molecules with `split` column (test=75,670; cal=57,385; **no train column**) |
| QGD-Delta Final Manuscript | `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx` | Canonical manuscript candidate |
| Original Manuscript | `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Manuscript\02_FINAL_MANUSCRIPT.docx` | Original manuscript |
| S1 Script | `C:\AristotleProjects\drug000_full\output-final_aristotle\analysis\S1\scripts\s1_qm9.py` | Computes `portion(f)` formula-level disjoint split |
| QML Common | `C:\AristotleProjects\drug000_full\output-final_aristotle\analysis\QML\scripts\qml_common.py` | Loads `frozen_b0.load()` which calls `s1_qm9.py` |
| Citation Module | `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Reproducibility\src\citation.py` | Certification evaluation using `por` from `qml_common.setup()` |
| QGD Module | `C:\AristotleProjects\drug000_full\output-final_aristotle\analysis\QML\scripts\qgd.py` | Quantum graph-dynamics feature computation |

---

## 2. Split Systems Found

### 2.1 `qm9_molecules.csv` Split Column

The CSV file contains a `split` column with only two values:
- **cal**: 57,385 molecules
- **test**: 75,670 molecules

**No `train` split exists** in this file. The split is at the **molecule level**, not formula level.

**Formula overlap:** 297 formula groups appear in **both** `test` and `cal` splits. This means the same molecular formula can appear in both test and calibration splits under this column — **formula-level overlap exists in this column**.

### 2.2 `s1_qm9.py` `portion(f)` Split

The `s1_qm9.py` script computes its own split using:

```python
def portion(f):
    b = hashlib.sha256(f"{SEED}|S1|{f}".encode()).digest()[0] % 8
    return "TRAIN" if b < 2 else "CAL" if b < 5 else "TEST"
```

Results:
| Split | Molecules | Formula Groups |
|-------|-----------|----------------|
| TRAIN | 34,610 | 127 |
| CAL | 52,532 | 219 |
| TEST | 45,913 | 271 |
| **Total** | **133,055** | **617** |

**Zero formula overlap** — every formula appears in exactly one split. This is a **formula-level disjoint split**.

---

## 3. Certification Pipeline Uses `portion(f)`, Not CSV Split

### Source Code Trace

1. **`frozen_b0.load()`** (`QGD_Delta_Reproducibility/src/qgd_delta/py`, line ~17): Executes `s1_qm9.py` lines 1–457 verbatim, obtaining `d`, `por`, `form`, `E` (edge table)

2. **`qml_common.setup()`** (`analysis/QML/scripts/qml_common.py`):
   ```python
   ns = frozen_b0.load()
   E, por, form = ns["EDGES"], ns["por"], ns["form"]
   P1 = E.type.values == "P1"
   m_tr = P1 & (E["pop"].values == "mainTRAIN")
   m_ca = P1 & (E["pop"].values == "mainCAL")
   m_te = P1 & (E["pop"].values == "mainTEST")
   ```

3. **`certification.py`** uses these masks for training (`m_tr`), calibration (`m_ca`), and test (`m_te`) — all derived from `por`, which comes from `portion(f)` in `s1_qm9.py`.

### Conclusion

**The certification pipeline uses `portion(f)`, which is formula-level disjoint. No formula-level leakage exists in the certification pipeline.**

---

## 6. Leakage Assessment

| Potential Leakage Type | Status | Evidence |
|------------------------|--------|----------|
| Formula-level leakage in certification | **Absent** | `portion(f)` produces formula-disjoint split; every formula in exactly one split |
| Sample-level leakage | **Absent** | Each molecule appears in exactly one split under `portion(f)` |
| Cross-split information flow via `por` | **Absent** | `por` computed solely from formula hash, deterministic, no cross-split dependence |
| CSV split column leakage | **Not applicable** | CSV split column not used by certification pipeline |

**Note:** The `qm9_molecules.csv` split column shows formula overlap (297 shared formulas between test and cal), but this column is **not used** by the certification pipeline. It appears to be from a different process or an earlier version of the data pipeline.

---

## 7. Assessment: Formula-Level Overlap Expected?

**No.** Under the `portion(f)` split used by certification:
- Every formula is assigned to exactly one split
- No formula appears in both train/cal and test
- This is by design: `portion(f)` is deterministic based on formula hash

The `qm9_molecules.csv` split column's formula overlap (297 formulas in both test and cal) does **not** indicate leakage because that split column is not used by the certification pipeline.

---

## 8. Formula-Grouped Split Experiment Feasibility

**Feasible from bundled data.** The `qm9_molecules.csv` contains:
- 133,055 molecules
- 617 unique formulas
- Split column with `test` and `cal` values
- Per-molecule formula and split assignments

A formula-grouped split experiment can be performed using existing data without modifying manuscripts or reference files. The existing `portion(f)` function provides the canonical disjoint split.

---

## 9. Proposed Experimental Protocol for Formula-Grouped Evaluation

If a formula-grouped evaluation is desired, the following protocol can be implemented using existing data:

1. **Split by formula:** Use `portion(f)` from `s1_qm9.py` (already formula-disjoint)
2. **Train/cal/test assignment:** Use `portion(f)` assignments (TRAIN/CAL/TEST)
3. **Calibration:** Fit `sigma` on TRAIN molecules only
4. **Evaluation:** Evaluate on TEST molecules only
5. **No cross-contamination:** Ensure no formula appears in both train/cal and test sets

This is **already the existing protocol** used by `s1_qm9.py` and the certification pipeline. No new experiment is needed — the existing pipeline already implements formula-grouped evaluation correctly.

---

## 9. Conclusion

**No formula-level leakage exists in the QGD-Delta certification pipeline.** The pipeline uses `portion(f)` from `s1_qm9.py`, which produces a formula-level disjoint split (TRAIN=34,610; CAL=52,532; TEST=45,913; 617 formulas total; zero overlap).

The `qm9_molecules.csv` `split` column shows formula overlap (297 shared formulas between test and cal), but this column is **not used** by the certification pipeline and should not be confused with the actual split used for certification.

**Recommendation:** Document the distinction between the CSV's split column and `portion(f)` to prevent future confusion. No changes to manuscript or reference files are needed.