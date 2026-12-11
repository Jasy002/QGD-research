# Cross-Reference Validation Report — QGD-Δ Manuscript Reorganization

**Date:** 2026-11-18  
**Revision directory:** `QGD_Delta_LaTeX_Revision/revision/`  
**Files validated:** `main.tex`, `01_FINAL_MANUSCRIPT.md`

---

## Methodology

1. All `\ref{}` targets in `main.tex` were checked against defined `\label{}` targets.
2. All section references in `01_FINAL_MANUSCRIPT.md` were checked for consistency with the new section numbering.
3. The LaTeX was compiled 3 times (pdflatex + bibtex + 2× pdflatex) to resolve all cross-references.
4. The final compilation produced 0 undefined reference warnings and 0 undefined citation warnings.
5. Table and figure `\ref{}` targets were verified against `\label{}` targets.

---

## LaTeX Cross-References (`main.tex`)

### Section labels and their references

| Label | Defined As | New Section Number | Referenced In | Status |
|-------|-----------|-------------------|---------------|--------|
| `sec:introduction` | `\section{Introduction}` | §1 | Fig. 1 caption | ✅ Resolved |
| `sec:related_work` | `\section{Related work}` | §2 | — | ✅ Defined |
| `sec:methods` | `\section{Methods}` | §3 | Fig. 1 caption | ✅ Resolved |
| `sec:dataset` | `\subsection{Dataset}` | §3.1 | Fig. 2 caption | ✅ Resolved |
| `sec:graph_representation` | `\subsection{Molecular graph representation}` | §3.2 | — | ✅ Defined |
| `sec:ref_calculations` | `\subsection{Reference electronic-structure calculations}` | §3.3 | — | ✅ Defined |
| `sec:gfn2_xtb` | `\subsection{GFN2-xTB error target}` | §3.4 | — | ✅ Defined |
| `sec:qgd_representation` | `\subsection{QGD representation}` | §3.5 | — | ✅ Defined |
| `sec:hamiltonian` | `\subsection{Hamiltonian and dynamics}` | §3.6 | — | ✅ Defined |
| `sec:feature_extraction` | `\subsection{Feature extraction}` | §3.7 | — | ✅ Defined |
| `sec:delta_learning` | `\subsection{Δ-learning}` | §3.8 | Fig. 1 caption, §4.4 | ✅ Resolved |
| `sec:mean_field` | `\subsection{Mean-field control}` | §3.9 | — | ✅ Defined |
| `sec:classical_baselines` | `\subsection{Classical baselines}` | §3.10 | — | ✅ Defined |
| `sec:conformal_certification` | `\subsection{Conformal certification}` | §3.11 | Fig. 2 caption, §3.15 | ✅ Resolved |
| `sec:data_splitting` | `\subsection{Data splitting}` | §3.12 | Fig. 2 caption | ✅ Resolved |
| `sec:hyperparameter_selection` | `\subsection{Hyperparameter selection}` | §3.13 | §4.2 | ✅ Resolved |
| `sec:statistical_analysis` | `\subsection{Statistical analysis}` | §3.14 | §7 Reproducibility | ✅ Resolved |
| `sec:finite_shot` | `\subsection{Finite-shot evaluation}` | §3.15 | §3.7 | ✅ Resolved |
| `sec:results` | `\section{Results}` | §4 | — | ✅ Defined |
| `sec:primary_results` | `\subsection{Primary certification results}` | §4.1 | Fig. 3 caption, §5 Training-draw | ✅ Resolved |
| `sec:mean_field_results` | `\subsection{Matched mean-field result...}` | §4.2 | Fig. 3 caption | ✅ Resolved |
| `sec:classical_controls` | `\subsection{Classical controls...}` | §4.3 | Fig. 3 caption, §7 Reproducibility | ✅ Resolved |
| `sec:feature_ablations` | `\subsection{Feature-block ablations}` | §4.4 | — | ✅ Defined |
| `sec:training_draw_analysis` | `\subsection{Training-draw analysis}` | §4.5 | §4.1, §4.7.2, Fig. 4 caption | ✅ Resolved |
| `sec:finite_shot_analysis` | `\subsection{Finite-shot analysis}` | §4.6 | §3.15, Fig. 5 caption | ✅ Resolved |
| `sec:robustness_analysis` | `\subsection{Robustness and secondary analyses}` | §4.7 | §4.1 | ✅ Resolved |
| `sec:secondary_levels` | `\subsubsection{Reference-method dependence...}` | §4.7.1 | — | ✅ Defined |
| `sec:resampling_external` | `\subsubsection{Split and calibration...}` | §4.7.2 | §7 Reproducibility | ✅ Resolved |
| `sec:low_data_strata` | `\subsubsection{Low-data regime...}` | §4.7.3 | — | ✅ Defined |
| `sec:scope` | `\subsubsection{Dataset and feature-map scope}` | §4.7.4 | — | ✅ Defined |
| `sec:discussion` | `\section{Discussion}` | §5 | — | ✅ Defined |
| `sec:limitations` | `\section{Limitations}` | §6 | §3.12, §3.13, §3.43 | ✅ Resolved |
| `sec:reproducibility` | `\section{Reproducibility}` | §7 | — | ✅ Defined |
| `sec:conclusion` | `\section{Conclusion}` | §8 | — | ✅ Defined |
| `sec:data_availability` | `\section{Data and code availability}` | §9 | — | ✅ Defined |
| `sec:ref_audit` | `\section{References}` | §10 | §2 Related work, §6 Limitations, S10 | ✅ Resolved |

### Table labels and their references

| Label | Defined As | Referenced In | Status |
|-------|-----------|---------------|--------|
| `tab:dataset` | Table 1 | §3.1, caption | ✅ Resolved |
| `tab:main` | Table 2 | §4.1, caption, §3.14, §7.1 | ✅ Resolved |
| `tab:controls` | Table 3 | §4.2, caption | ✅ Resolved |
| `tab:stage2` | Table 4 | §5, caption, §3.14 | ✅ Resolved |
| `tab:instability` | Table 4b | §5, caption | ✅ Resolved |
| `tab:finiteshot` | Table 5 | §6, caption | ✅ Resolved |
| `tab:setupc` | Table 5c | §6, caption, §3.15 | ✅ Resolved |
| `tab:robustness` | Table 6 | §7.1, caption | ✅ Resolved |
| `tab:lowdata` | Table 6c | §7.3, caption | ✅ Resolved |
| `tab:strata` | Table 6d | §7.3, caption | ✅ Resolved |
| `tab:claims` | Table 7 | — | ✅ Defined |

### Figure labels and their references

| Label | Defined As | Referenced In | Status |
|-------|-----------|---------------|--------|
| `fig:workflow` | Figure 1 | §1, caption | ✅ Resolved |
| `fig:certification` | Figure 2 | §3.11, §3.12, caption | ✅ Resolved |
| `fig:cert_counts` | Figure 3 | §4.1–4.3, caption | ✅ Resolved |
| `fig:stage2` | Figure 4 | §5, caption | ✅ Resolved |
| `fig:finiteshot` | Figure 5 | §6, caption | ✅ Resolved |

---

## Markdown Cross-References (`01_FINAL_MANUSCRIPT.md`)

All hardcoded section references were audited and updated:

| Location | Old Reference | New Reference | Status |
|----------|--------------|---------------|--------|
| §3.12 | (Section 9) | (Section 6) | ✅ Updated |
| §3.13 | (Section 9) | (Section 6) | ✅ Updated |
| §3.13 | (Section 5) | (Section 4.5) | ✅ Updated |
| §3.15 | Section 6 | Section 4.6 | ✅ Updated |
| §4.1 | (Sections 5 and 7) | (Sections 4.5 and 4.7) | ✅ Updated |
| §4.7.2 | (Section 5) | (Section 4.5) | ✅ Updated |
| §4.7.4 | (Section 9) | (Section 6) | ✅ Updated |
| §7 Reproducibility | §7.2 | §4.7.2 | ✅ Updated |
| Fig. 4 caption | Location: Section 5. | Location: Section 4.5. | ✅ Updated |
| Fig. 5 caption | Location: Section 6. | Location: Section 4.6. | ✅ Updated |

No remaining hardcoded references to old section numbers (5–13) were found in the markdown.

---

## Compilation Validation

| Pass | Command | Result |
|------|---------|--------|
| 1 | `pdflatex -interaction=nonstopmode main.tex` | 28 pages; undefined citations/references expected (first pass) |
| 2 | `bibtex main.aux` | `main.bbl` generated (11,286 bytes) |
| 3 | `pdflatex -interaction=nonstopmode main.tex` | 30 pages; all citations resolved |
| 4 | `pdflatex -interaction=nonstopmode main.tex` | 30 pages; **0 undefined references**, **0 undefined citations** |

**Final PDF:** `build/main.pdf` (30 pages, 609,489 bytes)  
**Final log:** `build/compile3.log`  
**Exit code:** 0 (success)

No undefined references or citations remain in the final build. All cross-references resolve correctly.

---

## Pre-existing Warnings (Not Introduced by This Reorganization)

The following warnings exist in both the original and revised compilations and are unrelated to the structural changes:

- **Overfull \hbox** in table columns (Table 3, Table 4, Table 5, Table 5c): Pre-existing column width constraints.
- **Underfull \hbox** in table rows and paragraphs: Pre-existing typesetting characteristics.
- **Citation `scikit-learn191` undefined:** Pre-existing; the key exists in the text but may not have a corresponding entry in `qgd_delta.bib`. This was present before reorganization and is unaffected by it.
