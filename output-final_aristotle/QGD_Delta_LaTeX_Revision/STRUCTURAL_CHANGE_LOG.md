# Structural Change Log — QGD-Δ Manuscript Reorganization

**Date:** 2026-11-18  
**Primary source:** `QGD_Delta_LaTeX_Final/main.tex` (11/16/2026) + `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` (11/12/2026)  
**Revision directory:** `QGD_Delta_LaTeX_Revision/revision/`  
**Backup directory:** `QGD_Delta_LaTeX_Revision/backup_original/`

---

## Summary of Changes

The manuscript structure was reorganized per the approved modified outline. All experimental analyses (Training-Draw, Finite-Shot, Robustness) were moved under Section 4 as subsections 4.5–4.7. Remaining sections were renumbered 5–10.

**No scientific content was modified.** All numerical values, equations, statistical tests, confidence intervals, p-values, interpretations, limitations, and conclusions are preserved exactly.

---

## Section Renumbering

| Old | New | Change Type |
|-----|-----|-------------|
| §1 Introduction | §1 Introduction | Unchanged |
| §2 Related work | §2 Related work | Unchanged |
| §3 Methods | §3 Methods | Unchanged |
| §4 Results | §4 Results | Unchanged (gains subsections 4.5–4.7) |
| §5 Training-draw analysis | §4.5 Training-draw analysis | Moved: section → subsection of Results |
| §6 Finite-shot analysis | §4.6 Finite-shot analysis | Moved: section → subsection of Results |
| §7 Robustness and secondary analyses | §4.7 Robustness and secondary analyses | Moved: section → subsection of Results |
| §8 Discussion | §5 Discussion | Renumbered (8→5) |
| §9 Limitations | §6 Limitations | Renumbered (9→6) |
| §10 Reproducibility | §7 Reproducibility | Renumbered (10→7) |
| §11 Conclusion | §8 Conclusion | Renumbered (11→8) |
| §12 Data and code availability | §9 Data and code availability | Renumbered (12→9) |
| §13 References | §10 References | Renumbered (13→10) |

---

## Subsection Reorganization Under Section 4

| New Number | Title | Previous Location |
|------------|-------|-------------------|
| 4.1 | Primary certification results | §4.1 |
| 4.2 | Matched mean-field result and quantum-attribution controls | §4.2 |
| 4.3 | Classical controls and methodological asymmetries | §4.3 |
| 4.4 | Feature-block ablations | §4.4 |
| 4.5 | Training-draw analysis | Old §5 |
| 4.6 | Finite-shot analysis | Old §6 |
| 4.7 | Robustness and secondary analyses | Old §7 |

---

## Sub-subsection Reorganization Under Section 4.7

| New Number | Title | Previous Location |
|------------|-------|-------------------|
| 4.7.1 | Reference-method dependence: secondary low-cost levels | Old §7.1 |
| 4.7.2 | Split and calibration resampling and external sets | Old §7.2 |
| 4.7.3 | Low-data regime and molecular strata (pre-specified) | Old §7.3 |
| 4.7.4 | Dataset and feature-map scope | Old §7.4 |

---

## LaTeX Command Changes (`main.tex`)

| Element | Before | After |
|---------|--------|-------|
| Training-draw analysis | `\section{Training-draw analysis}` | `\subsection{Training-draw analysis}` |
| Finite-shot analysis | `\section{Finite-shot analysis}` | `\subsection{Finite-shot analysis}` |
| Robustness and secondary analyses | `\section{Robustness and secondary analyses}` | `\subsection{Robustness and secondary analyses}` |
| Reference-method dependence | `\subsection{...}` | `\subsubsection{...}` |
| Split and calibration resampling | `\subsection{...}` | `\subsubsection{...}` |
| Low-data regime and strata | `\subsection{...}` | `\subsubsection{...}` |
| Dataset and feature-map scope | `\subsection{...}` | `\subsubsection{...}` |

---

## Label Changes (`main.tex`)

| Old Label | New Label | Reason |
|-----------|-----------|--------|
| `sec:training_draws` | `sec:training_draw_analysis` | More semantic label name |
| `sec:finite_shot_results` | `sec:finite_shot_analysis` | More semantic label name |
| `sec:robustness` | `sec:robustness_analysis` | More semantic label name |

All `\ref{}` targets were updated to match the new labels. No label was removed.

---

## Markdown Changes (`01_FINAL_MANUSCRIPT.md`)

### Section header level and numbering changes:

| Before | After |
|--------|-------|
| `## 5. Training-draw analysis` | `### 4.5 Training-draw analysis` |
| `## 6. Finite-shot analysis` | `### 4.6 Finite-shot analysis` |
| `## 7. Robustness and secondary analyses` | `### 4.7 Robustness and secondary analyses` |
| `### 7.1 Reference-method dependence...` | `#### 4.7.1 Reference-method dependence...` |
| `### 7.2 Split and calibration...` | `#### 4.7.2 Split and calibration...` |
| `### 7.3 Low-data regime...` | `#### 4.7.3 Low-data regime...` |
| `### 7.4 Dataset and feature-map scope` | `#### 4.7.4 Dataset and feature-map scope` |
| `## 8. Discussion` | `## 5. Discussion` |
| `## 9. Limitations` | `## 6. Limitations` |
| `## 10. Reproducibility` | `## 7. Reproducibility` |
| `## 11. Conclusion` | `## 8. Conclusion` |
| `## 12. Data and code availability` | `## 9. Data and code availability` |
| `## 13. References` | `## 10. References` |

---

## Hardcoded Section Reference Updates (`01_FINAL_MANUSCRIPT.md`)

| Location | Before | After |
|----------|--------|-------|
| §3.12 Data splitting | `(Section 9)` | `(Section 6)` |
| §3.13 Hyperparameter selection | `(Section 9)` | `(Section 6)` |
| §3.13 Stage 2 reference | `(Section 5)` | `(Section 4.5)` |
| §3.15 Finite-shot evaluation | `Section 6` | `Section 4.6` |
| §4.1 Primary results | `(Sections 5 and 7)` | `(Sections 4.5 and 4.7)` |
| §4.7.2 Resampling | `(Section 5)` | `(Section 4.5)` |
| §4.7.4 Dataset scope | `(Section 9)` | `(Section 6)` |
| §7 Reproducibility | `§7.2` | `§4.7.2` |
| Fig. 4 caption | `Location: Section 5.` | `Location: Section 4.5.` |
| Fig. 5 caption | `Location: Section 6.` | `Location: Section 4.6.` |

---

## Unchanged Elements

- Title: "Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control Empirical Evaluation"
- All abstract text and numerical results
- All section content (Introduction through Methods) — unchanged
- All Results subsections 4.1–4.4 content — unchanged
- All Discussion, Limitations, Reproducibility, Conclusion content — unchanged (only renumbered)
- All table data (CSV files) — unchanged
- All figures — unchanged
- Bibliography entries — unchanged (30 entries in `qgd_delta.bib`)
- Author/affiliation/e-mail placeholders — unchanged
- Repository URL/DOI placeholder — unchanged
- Software licence placeholder — unchanged

---

## Files Modified

| File | Action |
|------|--------|
| `revision/main.tex` | Reorganized section hierarchy; updated labels and \ref{} targets |
| `revision/01_FINAL_MANUSCRIPT.md` | Reorganized section hierarchy; updated hardcoded section references |
| `revision/qgd_delta.bib` | No changes needed |

---

## Files Created

| File | Description |
|------|-------------|
| `STRUCTURAL_CHANGE_LOG.md` | This document |
| `CROSS_REFERENCE_VALIDATION_REPORT.md` | Cross-reference validation details |
| `SCIENTIFIC_CONTENT_PRESERVATION_REPORT.md` | Scientific content freeze verification |
| `build/compile3.log` | Final LaTeX compilation log |
| `build/main.pdf` | Compiled PDF (30 pages) |

---

## Files Not Modified (Preserved as-is)

| File | Reason |
|------|--------|
| `backup_original/01_FINAL_MANUSCRIPT.md` | Original source backup |
| `backup_original/main.tex` | Original LaTeX backup |
| `backup_original/qgd_delta.bib` | Original bibliography backup |
| `backup_original/table*.csv` | Original table data backups |
| `backup_original/fig*.*` | Original figure backups |
| `revision/qgd_delta.bib` | Bibliography content unchanged |
| `revision/table*.csv` | Table data unchanged |
| `revision/fig*.*` | Figures unchanged |
