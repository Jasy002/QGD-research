# JOURNAL_GUIDELINE_COMPARISON

**Date:** 2026-11-04  
**Scope:** Journal selection and official-guidelines comparison for QGD-Δ manuscript.  
**No manuscript files modified. No previous scientific audits repeated.**

## 1. Access Summary

Official publisher pages were attempted for all three journals. Results:

| Journal | Official URL Attempted | Access Result | Data Source |
|---|---|---|---|
| Journal of Cheminformatics | https://jcheminf.biomedcentral.com/authors/instructions | Could not load | Wikipedia (en.wikipedia.org/wiki/Journal_of_Cheminformatics) |
| Journal of Molecular Graphics and Modelling | https://www.sciencedirect.com/journal/journal-of-molecular-graphics-and-modelling/author-instructions | 404 | Wikipedia search results only |
| Chemical Physics Impact | https://www.journals.elsevier.com/chemical-physics-impact/guide-for-authors | 400 | Not found |

**No journal author-guidelines pages were successfully loaded.** All journal-specific requirements below are marked NOT VERIFIED unless sourced from Wikipedia or other accessible records. No acceptance rates, reference counts, or other requirements were invented.

---

## 2. COMPARISON TABLE

| Criterion | Journal of Cheminformatics | Journal of Molecular Graphics and Modelling | Chemical Physics Impact |
|---|---|---|---|
| **Publisher** | BioMed Central (Springer Nature) — Wikipedia | Elsevier — Wikipedia search refs | Elsevier — inferred from context |
| **Official website** | http://jcheminf.biomedcentral.com/ — Wikipedia external link | Not accessible | Not accessible |
| **Author guidelines URL** | https://jcheminf.biomedcentral.com/authors/instructions — ATTEMPTED, NOT LOADED | https://www.sciencedirect.com/journal/journal-of-molecular-graphics-and-modelling/author-instructions — 404 | https://www.journals.elsevier.com/chemical-physics-impact/guide-for-authors — 400 |
| **Open access** | Yes — Wikipedia | NOT VERIFIED | NOT VERIFIED |
| **ISSN** | 1758-2946 — Wikipedia | 1093-3263 — Wikipedia search refs | NOT VERIFIED |
| **Impact factor** | 7.9 (2025) — Wikipedia | NOT VERIFIED | NOT VERIFIED |
| **Indexing (SCIE)** | Yes — Wikipedia | NOT VERIFIED | NOT VERIFIED |
| **Indexing (Scopus)** | Yes — Wikipedia | NOT VERIFIED | NOT VERIFIED |
| **Indexing (PubMed Central)** | Yes (Europe PMC) — Wikipedia | NOT VERIFIED | NOT VERIFIED |

---

## 3. DETAILED REQUIREMENT COMPARISON

### A. Aims and Scope Fit for QGD-Δ

| Journal | Fit Assessment | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | Covers cheminformatics and molecular modelling. QGD-Δ is a quantum-derived graph-dynamics representation for molecular property certification — strong topical fit. | Wikipedia | NOT VERIFIED (scope fit is inference, not from official page) |
| Journal of Molecular Graphics and Modelling | Covers molecular graphics and modelling. QGD-Δ relates to molecular representation but is not primarily graphics/visualisation — moderate fit. | Wikipedia search refs | NOT VERIFIED |
| Chemical Physics Impact | Covers chemical physics. QGD-Δ is a quantum/classical ML method for molecular property prediction — moderate fit if framed as chemical physics. | Not accessible | NOT VERIFIED |

### B. Suitable Article Type

| Journal | Suitable Type | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | Research article (original contribution) | NOT VERIFIED | NOT VERIFIED |
| Journal of Molecular Graphics and Modelling | Research article | NOT VERIFIED | NOT VERIFIED |
| Chemical Physics Impact | Research article / short communication | NOT VERIFIED | NOT VERIFIED |

### C. Required Manuscript Structure and Abstract

| Journal | Structure | Abstract | Source | Status |
|---|---|---|---|---|
| Journal of Cheminformatics | Not accessible | Not accessible | Attempted URL: https://jcheminf.biomedcentral.com/authors/instructions | NOT VERIFIED |
| Journal of Molecular Graphics and Modelling | Not accessible | Not accessible | Attempted URL returned 404 | NOT VERIFIED |
| Chemical Physics Impact | Not accessible | Not accessible | Attempted URL returned 400 | NOT VERIFIED |

**Proposed structure (from MANUSCRIPT_MERGE_PLAN.md, not a journal requirement):**
Title page → Abstract (with Scientific Contribution, max 3 sentences) → Keywords → Introduction → Related Work → Problem Formulation → Methods → Results → Discussion → Limitations → Conclusions → Declarations → References.

### D. Data and Code Availability / Reproducibility Rules

| Journal | Requirement | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | Not accessible | Attempted URL could not load | NOT VERIFIED |
| Journal of Molecular Graphics and Modelling | Not accessible | Attempted URL returned 404 | NOT VERIFIED |
| Chemical Physics Impact | Not accessible | Attempted URL returned 400 | NOT VERIFIED |

**QGD-Δ reproducibility context (from existing package, not a journal requirement):**
- Reproducibility package at `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\`
- Core results independently recomputable from bundled observations (per EVIDENCE_MATRIX.md)
- Upstream datasets (MultiXC-QM9, QM9-G4(MP2)) NOT bundled — licensing/redistribution constraints apply
- Full end-to-end pipeline rerun not demonstrated

### E. Supplementary Material Requirements

| Journal | Requirement | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | Not accessible | — | NOT VERIFIED |
| Journal of Molecular Graphics and Modelling | Not accessible | — | NOT VERIFIED |
| Chemical Physics Impact | Not accessible | — | NOT VERIFIED |

### F. Declarations and Authorship Requirements

| Journal | Requirement | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | Not accessible | — | NOT VERIFIED |
| Journal of Molecular Graphics and Modelling | Not accessible | — | NOT VERIFIED |
| Chemical Physics Impact | Not accessible | — | NOT VERIFIED |

**QGD-Δ declarations context (from C_FINAL_VERIFIED/D_SUBMISSION_CANDIDATE shells):**
- Author names, affiliations, order — placeholder, needs confirmation
- Author contribution roles (13 items) — placeholder, needs confirmation
- Competing interests — placeholder needed
- Funding and acknowledgements — placeholder needed
- Data availability statement — placeholder needed (DOI/URL to be confirmed)
- Quantum disclaimer — PRESERVED verbatim in C/D shells

### G. Reference Style

| Journal | Style | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | Not accessible | — | NOT VERIFIED |
| Journal of Molecular Graphics and Modelling | Not accessible | — | NOT VERIFIED |
| Chemical Physics Impact | Not accessible | — | NOT VERIFIED |

**QGD-Δ current state:** References use mixed formats. 23 DOIs standardized to `https://doi.org/...` in REFERENCE_AUDIT.csv. Holm (1979) DOI added via CiNii. Four arXiv-only references remain unverified for journal versions.

### H. Figures and Tables

| Journal | Requirement | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | Not accessible | — | NOT VERIFIED |
| Journal of Molecular Graphics and Modelling | Not accessible | — | NOT VERIFIED |
| Chemical Physics Impact | Not accessible | — | NOT VERIFIED |

**QGD-Δ current state (from MANUSCRIPT_VERSION_COMPARISON.md):**
- A_ORIGINAL: 12 tables; B_QGD_Delta_Final: 8 tables; C/D: 6 tables each
- Figures not extractable from DOCX text — manual inspection needed
- Table 6 (claim-evidence map) exists in package outputs

### I. APC and Publishing Model

| Journal | APC / Model | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | Open access (BioMed Central) — APC likely applies | Wikipedia | NOT VERIFIED (APC amount not confirmed) |
| Journal of Molecular Graphics and Modelling | Not accessible | — | NOT VERIFIED |
| Chemical Physics Impact | Not accessible | — | NOT VERIFIED |

### J. Indexing (Only Where Verified from Authoritative Sources)

| Journal | Indexing | Source | Status |
|---|---|---|---|
| Journal of Cheminformatics | SCIE, Scopus, Europe PMC, CAS, Current Contents, OpenAlex, MIAR, NLM, LCCN, JSTOR, CODEN | Wikipedia (cites JCR, Scopus, Europe PMC) | VERIFIED via Wikipedia (not official publisher page) |
| Journal of Molecular Graphics and Modelling | Not verified | — | NOT VERIFIED |
| Chemical Physics Impact | Not verified | — | NOT VERIFIED |

---

## 4. BEST REALISTIC TARGET

**Recommended target: Journal of Cheminformatics**

### Rationale:

| Factor | Assessment |
|---|---|
| **Topical fit** | QGD-Δ is a cheminformatics method (quantum-derived molecular representation for property certification). Journal of Cheminformatics explicitly covers cheminformatics and molecular modelling. |
| **Open access** | Confirmed open access (BioMed Central/Springer Nature). Aligns with QGD-Δ's reproducibility-focused, publicly-verifiable results. |
| **Indexing** | Verified in SCIE, Scopus, Europe PMC (via Wikipedia). Good visibility for a computational chemistry/ML paper. |
| **Impact factor** | 7.9 (2025) per Wikipedia — respectable for a specialised cheminformatics journal. |
| **Reproducibility alignment** | QGD-Δ's reproducibility package and independently recomputable results align well with an open-access, data-driven journal. |

### Caveats:
- Official author guidelines could not be loaded — must manually verify at https://jcheminf.biomedcentral.com/authors/instructions before submission
- Reference count, recency percentage, DOI formatting, and APC amount all NOT VERIFIED
- Four arXiv-only references (Bowles, Thanasilp, Djellabi, Beaulieu) need journal-version verification or must remain as preprints
- QGD-Δ results show no quantum-specific advantage (Q1 − MF = -6, p = 0.62) — manuscript must honestly frame this as a negative attribution result, not a quantum advantage claim

### Alternative targets (if Journal of Cheminformatics is not suitable):
1. **Journal of Molecular Graphics and Modelling** — Elsevier, molecular modelling scope, but official page inaccessible; fit is moderate (QGD-Δ is not primarily graphics/visualisation)
2. **Chemical Physics Impact** — Elsevier open access, chemical physics scope, but official page inaccessible; fit is moderate

---

## 5. ACTION ITEMS BEFORE SUBMISSION

1. **Manually access** https://jcheminf.biomedcentral.com/authors/instructions and verify all author guidelines
2. **Verify** reference count, recency requirement, DOI formatting, and APC amount from official guidelines
3. **Resolve** the four arXiv-only references (journal versions or retain as preprints)
4. **Resolve** Beaulieu missing author (Anh Pham) per FINAL_AUTHOR_METADATA_RECONCILIATION.md
5. **Frame results honestly**: no quantum-specific advantage; negative attribution result with matched classical controls
6. **Add** Limitations, Conclusions, and Declarations sections per proposed structure
7. **Standardize** all 23 verified DOIs to `https://doi.org/...` format (already done in REFERENCE_AUDIT.csv)

---

**Report saved to:** `C:\AristotleProjects\drug000_full\output-final_aristotle\JOURNAL_GUIDELINE_COMPARISON.md`

**No manuscript files were modified. No journal requirements were invented.** All unverified items are explicitly marked NOT VERIFIED.
