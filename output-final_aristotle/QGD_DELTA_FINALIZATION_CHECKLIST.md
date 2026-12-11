# QGD_DELTA_FINALIZATION_CHECKLIST

**Date:** 2026-11-04  
**Document:** `QGD_DELTA_FINAL_MANUSCRIPT_CANDIDATE.docx`  
**Status:** Locked candidate — for scientific content review only. NOT a claim of journal acceptance or submission readiness.

---

## 1. Scientific Positioning

| Item | Status | Evidence |
|---|---|---|
| Positioned as empirical evaluation / negative quantum-attribution study | Complete | Abstract states "no evidence of a quantum-specific contribution"; classical baselines remain preferable |
| No quantum advantage claim | Complete | Abstract and Discussion explicitly state no quantum-specific contribution |
| No equivalence claim | Complete | "The non-significant difference from MF is not evidence of equivalence" |
| No classical superiority claim | Complete | Classical baselines noted as higher-certified but with caveats (B4 under-coverage, B3 data asymmetry) |
| No training-draw robustness claim | Complete | Only 5/20 draws above B0 under validation-loss; explicitly labeled NOT robust |
| Frozen +65 result framed as specific to evaluation | Complete | "conditional on one training subsample and one split" |

---

## 2. Reference Formatting and Metadata

| Item | Status | Evidence |
|---|---|---|
| 23 DOIs standardized to https://doi.org/ | Complete | `REFERENCE_AUDIT.csv` updated; manuscript references updated |
| Holm (1979) DOI added | Complete | `https://doi.org/10.2307/4615733` (via CiNii; Crossref 404 discrepancy noted) |
| arXiv-only references (4) flagged | Complete | Bowles, Thanasilp, Djellabi, Beaulieu remain arXiv-only |
| Beaulieu author-list decision flagged | Complete | "Anh Pham missing per arXiv record — AUTHOR DECISION REQUIRED" |
| Supplementary outline entry removed | Complete | Verified absent from reference list (refs 1-30 only) |

---

## 3. Reproducibility Documentation

| Item | Status | Evidence |
|---|---|---|
| Software versions listed | Complete | Python 3.11.14, numpy 2.4.6, scipy 1.17.1, pandas 3.0.6, scikit-learn 1.9.1, rdkit 2026.3.6 |
| Execution command | Complete | `scripts/reproduce_main_result.py` (294 automated checks, all pass) |
| Data/code availability | Complete | Upstream QM9/MultiXC-QM9 not bundled (licensing constraints); public sources listed |
| Supplementary material inventory | Complete | Reproducibility package path, source code path, generated outputs listed |
| Reproducibility class tags | Complete | [A]/[B]/[C]/[D] tags on all scientific claims |

---

## 4. Author Declarations

| Item | Status | Evidence |
|---|---|---|
| Author contributions | Placeholder | "[Author names] — placeholder; all authors must confirm" |
| Competing interests | Placeholder | "[Option A: ... / Option B: ...]" |
| Funding | Placeholder | "[Option A: No funding... / Option B: ...]" |
| Data availability | Complete with placeholder link | Public access link to be confirmed |
| Quantum disclaimer | Complete | Preserved verbatim |

---

## 5. Cross-Reference Verification

| Item | Status | Evidence |
|---|---|---|
| Table references (Table 1-5) | Complete | All match actual tables in document |
| Figure references | Complete | All figure references removed (no figures in document) |
| Equation numbering | Complete | Equations 1-5 in §6.8 conformal certification |
| Citation numbers | Complete | References 1-30 sequential, no gaps |
| DOI links | Complete | 23 verified DOIs as https://doi.org/ |

---

## 6. Scientific Numbers Consistency

| Number | Value | Source | Status |
|---|---|---|---|
| B0 certified pairs | 287 | `data/results/main_results.json`; independently recomputed | ✅ |
| QGD-Δ certified pairs | 352 | `data/results/main_results.json`; independently recomputed | ✅ |
| QGD-Δ wrong certificates | 0 | `data/results/main_results.json` | ✅ |
| B0 wrong certificates | 2 | `data/results/main_results.json` | ✅ |
| Q1 − B0 difference | +65 | `main_results.json`; independently recomputed | ✅ |
| Holm-adjusted p | 4.39 × 10⁻⁶ | `exact_signflip.json`; independently recomputed | ✅ |
| Bootstrap CI | [39, 92] | `main_results.json`; independently recomputed | ✅ |
| Calibration bootstrap CI | [−25, 244] | `controls.json`; frac_le_0 = 0.1405 | ✅ |
| Mean-field certified pairs | 358 | `controls.json`; independently recomputed | ✅ |
| Q1 − MF difference | −6 | `controls.json`; p = 0.622 | ✅ |
| Stage-2 MSE-CV mean | 257.5 ± 40.3 | `stage2_summary.json`; stored | ✅ |
| Stage-2 PD-CV mean | 382.9 ± 25.8 | `stage2_summary.json`; stored | ✅ |
| Finite-shot Setup A mean | 242.9 ± 26.0 | `finite_shot_setupA.json`; independently checked | ✅ |
| Finite-shot Setup B mean (1000 shots) | 19.15 ± 7.8 | `finite_shot_setupB.json`; independently checked | ✅ |

---

## 7. Author-Dependent Blockers (Do Not Block Content Freeze)

| Item | Status | Resolution Required |
|---|---|---|
| Author names, affiliations, order | Placeholder | Author confirmation required |
| Author contribution roles | Placeholder | All 13 items need confirmation |
| Competing interests | Placeholder | Option A or B to be selected |
| Funding | Placeholder | Option A or B to be selected |
| Data access link | Placeholder | Public access link or arrangement to be confirmed |
| Beaulieu author list (Anh Pham) | Placeholder | Author decision required |
| Four arXiv-only references | Flagged | Authors to confirm journal versions or retain as preprints |
| Journal guidelines | Not verified | Publisher page inaccessible during audit |

---

## 8. Externally-Dependent Blockers

| Item | Status |
|---|---|
| Journal selection | Not made (journal-neutral document) |
| Journal-specific formatting | Not applied |
| Journal-specific DOI/reference requirements | Not verified (publisher pages inaccessible) |
| APC amount | Not known |

---

## 9. Scientific Content Freeze Status

**READY FOR SCIENTIFIC CONTENT FREEZE** with the following caveats:

- All numerical results verified against reproducible package
- All claims classified by reproducibility tier ([A]/[B]/[C]/[D])
- All negative findings preserved
- No unsupported claims added
- Author-dependent placeholders clearly marked
- Externally-dependent items (journal selection, guidelines) not applied

**NOT ready for submission** — author confirmations, funding declarations, competing interests, and journal selection are still required.

---

**Report saved to:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_DELTA_FINALIZATION_CHECKLIST.md`
