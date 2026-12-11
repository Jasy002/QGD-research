# FINAL AUTHOR METADATA RECONCILIATION REPORT

**Date:** 2026-10-24  
**Scope:** Reference metadata reconciliation for Djellabi et al. (manuscript ref 18, arXiv:2509.09421) and Beaulieu et al. (manuscript ref 19, arXiv:2412.06758).  
**Status:** Complete  
**Canonical manuscript:** QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx  
**Source of truth:** Official arXiv records (arXiv.org API and webpage)

---

## 1. DJELLABI et al. — Ref 18 — arXiv:2509.09421

### 1.1 Manuscript Bibliography Entry (Reference 18)
```
18. Djellabi M., Hecker M., Acheche S. Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian. Preprint (2025). arXiv:2509.09421.
```

### 1.2 Official arXiv Record (arXiv:2509.09421)
- **Title:** Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian
- **Authors:** Mehdi Djellabi, Matthias Hecker, Shaheen Acheche
- **Submitted:** 2025-09-11
- **arXiv ID:** 2509.09421
- **Source:** https://arxiv.org/abs/2509.09421

### 1.3 Comparison Result: MATCH — No Correction Needed

| Field | Manuscript Entry | arXiv Official Record | Match |
|-------|-----------------|----------------------|-------|
| Title | Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian | Attributed-graphs kernel implementation using local detuning of neutral-atoms Rydberg Hamiltonian | ✓ |
| Authors | Djellabi M., Hecker M., Acheche S. | Mehdi Djellabi, Matthias Hecker, Shaheen Acheche | ✓ |
| Year | 2025 | 2025 | ✓ |
| arXiv ID | arXiv:2509.09421 | arXiv:2509.09421 | ✓ |

**Conclusion:** Manuscript reference 18 correctly identifies the arXiv:2509.09421 publication with correct author names, year, title, and identifier. **No correction needed.**

---

## 2. BEAULIEU et al. — Ref 19 — arXiv:2412.06758

### 2.1 Manuscript Bibliography Entry (Reference 19)
```
19. Beaulieu D., Kornjaca M., Krunic Z., Stivaktakis M., Ehmer T., Wang S. et al. Robust Quantum Reservoir Computing for Molecular Property Prediction. Preprint (2024). arXiv:2412.06758.
```

### 2.2 Official arXiv Record (arXiv:2412.06758)
- **Title:** Robust Quantum Reservoir Computing for Molecular Property Prediction
- **Authors:** Daniel Beaulieu, Milan Kornjaca, Zoran Krunic, Michael Stivaktakis, Thomas Ehmer, Sheng-Tao Wang, Anh Pham
- **Submitted:** 2024-12-09
- **arXiv ID:** 2412.06758
- **Source:** https://arxiv.org/abs/2412.06758

### 2.3 Comparison Result: AUTHOR LIST MISMATCH — AUTHOR DECISION REQUIRED

| Field | Manuscript Entry | arXiv Official Record | Status |
|-------|-----------------|----------------------|--------|
| Title | Robust Quantum Reservoir Computing for Molecular Property Prediction | Robust Quantum Reservoir Computing for Molecular Property Prediction | ✓ Match |
| Authors | Beaulieu D., Kornjaca M., Krunic Z., Stivaktakis M., Ehmer T., Wang S. **et al.** | Daniel Beaulieu, Milan Kornjaca, Zoran Krunic, Michael Stivaktakis, Thomas Ehmer, Sheng-Tao Wang, **Anh Pham** | ⚠️ **Missing author** |
| Year | 2024 | 2024 | ✓ |
| arXiv ID | arXiv:2412.06758 | arXiv:2412.06758 | ✓ |

**Discrepancy:** The manuscript lists only 6 named authors followed by "et al.", omitting **Anh Pham** who is the 7th author in the official arXiv record.

### 2.3 Correction Required

**Recommended correction:** Update reference 19 to include all authors as listed in the official arXiv record:

> Beaulieu D., Kornjaca M., Krunic Z., Stivaktakis M., Ehmer T., Wang S., Pham A. Robust Quantum Reservoir Computing for Molecular Property Prediction. Preprint (2024). arXiv:2412.06758.

Or if preserving "et al." style, ensure the et al. covers only omitted authors beyond those explicitly listed, but given the manuscript already lists 6 authors plus "et al." while arXiv has 7 total authors, **Anh Pham is omitted and should be included**.

---

## 3. Summary Table

| Reference | arXiv ID | Title Match | Author Match | Year Match | Status | Action Required |
|-----------|----------|-------------|--------------|------------|--------|-----------------|
| Ref 18: Djellabi | 2509.09421 | ✓ Exact | ✓ Djellabi M., Hecker M., Acheche S. | ✓ 2025 | ✅ CONFIRMED | None |
| Ref 19: Beaulieu | 2412.06758 | ✓ Exact | ❌ Missing: Anh Pham | ✓ 2024 | ⚠️ AUTHOR DECISION REQUIRED | Add Anh Pham to author list |

---

## 4. Conclusion

- **Djellabi et al. (Ref 18):** Citation is correct and matches the official arXiv record exactly. No changes needed.
- **Beaulieu et al. (Ref 19):** Citation is incomplete — author **Anh Pham** is missing from the manuscript's author list. The manuscript uses "et al." but omits an author who should be listed explicitly. **AUTHOR DECISION REQUIRED** on whether to expand the author list to include all 7 authors from the official arXiv record.

**No files were modified.** This is a read-only metadata reconciliation report. Any changes to the manuscript bibliography require author confirmation before implementation.
