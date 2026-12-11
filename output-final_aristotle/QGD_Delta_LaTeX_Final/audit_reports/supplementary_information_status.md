# QGD-Delta — Supplementary Information Status (S1–S10)

**Project:** QGD-Delta
**Working directory:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_LaTeX_Final\`
**Date:** 2026-11-16
**Audit type:** READ-ONLY supplementary information inventory and status classification

---

## Source Material

**Main manuscript supplementary outline:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` lines 648–666
**Working copy LaTeX supplementary section:** `QGD_Delta_LaTeX_Final/main.tex` lines 655–666+

---

## S1–S10 Status Classification

| # | Title | Classification | Evidence | Notes |
|---|-------|---------------|----------|-------|
| S1 | Data provenance | **Present but incomplete** | `data/README.md`, `data/checksums.txt` referenced | Outline only in manuscript; actual data files not inspected |
| S2 | Certification layer | **Outline only** | "(Pointer only; see code and result files.)" | No standalone document exists |
| S3 | Feature definitions and ablations | **Data available** | `results/controls/controls.json` referenced | Source file exists; no standalone S3 document |
| S4 | Hyper-parameter grids | **Outline only** | "(Pointer only; see code and result files.)" | No standalone document exists |
| S5 | Complete statistics | **Data available** | `STATISTICS_REGISTRY.md` referenced | Source file exists in QGD_Delta_Reproducibility/docs/ |
| S6 | Stage-2 per-draw results | **Data available** | `stage2_summary.json`, `stage2_supplementary.json` referenced | Source files exist |
| S7 | Finite-shot per-realisation results | **Data available** | `FINITE_SHOT_REGISTRY.md`, `stage2_supplementary.json` referenced | Source files exist |
| S8 | External sets X1 and X2 | **Outline only** | "(Pointer only; see qml_external.json.)" | No standalone document exists |
| S9 | Values removed from record | **Data available** | `EXPERIMENT_REGISTRY.md` referenced | Source file exists |
| S10 | Evidence registry and claim–evidence map | **Data available** | References Section~\ref{sec:ref_audit} and claim–evidence map | `04_FINAL_CLAIM_EVIDENCE_MAP.md` exists in manuscript directory |

---

## Detailed Classification Summary

### Complete and Verified
- **None** — no standalone supplementary documents (S1–S10) exist as complete, verified documents

### Present but Incomplete
- **S1** — Data provenance: referenced as `data/README.md`, `data/checksums.txt`; outline only in manuscript

### Outline Only
- **S2** — Certification layer: explicitly marked "(Pointer only)"
- **S4** — Hyper-parameter grids: explicitly marked "(Pointer only)"
- **S8** — External sets X1 and X2: explicitly marked "(Pointer only)"

### Data Available but Document Missing
- **S3** — Feature definitions: `controls.json` exists but no standalone S3 document
- **S5** — Complete statistics: `STATISTICS_REGISTRY.md` exists but no standalone S5 document
- **S6** — Stage-2 results: JSON files exist but no standalone S6 document
- **S7** — Finite-shot results: registry and JSON files exist but no standalone S7 document
- **S9** — Values removed: `EXPERIMENT_REGISTRY.md` exists but no standalone S9 document
- **S10** — Evidence registry: `04_FINAL_CLAIM_EVIDENCE_MAP.md` exists but no standalone S10 document

### Missing
- **None explicitly missing** — all S1–S10 are at least referenced

### Requires Author Confirmation
- **S1** — Whether `data/README.md` and `data/checksums.txt` exist and are complete
- **S2–S4, S8** — Whether pointer-only designations are acceptable for journal submission
- **S3, S5–S7, S9, S10** — Whether referenced source files constitute adequate supplementary material or whether standalone documents are required

---

## Main Manuscript Citations

The main manuscript (working copy, lines 658–666+) correctly cites each supplementary item:

| S-item | Citation in main.tex | Status |
|--------|---------------------|--------|
| S1 | `(\texttt{data/README.md}, \texttt{data/checksums.txt})` | CITED |
| S2 | "(Pointer only; see code and result files.)" | CITED |
| S3 | `(\texttt{results/controls/controls.json})` | CITED |
| S4 | "(Pointer only; see code and result files.)" | CITED |
| S5 | `(\texttt{QGD\_Delta\_Reproducibility/docs/STATISTICS\_REGISTRY.md})` | CITED |
| S6 | `(\texttt{results/stage2/stage2\_summary.json}, \texttt{results/stage2/stage2\_supplementary.json})` | CITED |
| S7 | `(\texttt{QGD\_Delta\_Reproducibility/docs/FINITE\_SHOT\_REGISTRY.md}, \texttt{results/stage2/stage2\_supplementary.json})` | CITED |
| S8 | "(Pointer only; see \texttt{analysis/QML/results/qml\_external.json}.)" | CITED |
| S9 | `(\texttt{QGD\_Delta\_Reproducibility/docs/EXPERIMENT\_REGISTRY.md})` | CITED |
| S10 | (Section~\ref{sec:ref_audit} and claim–evidence map) | CITED |

**Status: ALL S1–S10 ITEMS CITED in main manuscript.**

---

## Recommendations

1. **S2, S4, S8**: These are explicitly marked as "pointer only" — acceptable if the journal permits referenced code/data files as supplementary material
2. **S1**: Author should confirm `data/README.md` and `data/checksums.txt` exist at the referenced paths
3. **S3, S5–S7, S9, S10**: Source data files exist; whether standalone supplementary documents are needed depends on journal requirements

**No standalone supplementary documents need to be created unless the target journal requires them.**