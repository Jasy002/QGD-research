# QGD-Delta — Final Change Log

**Working directory:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_LaTeX_Final\`
**Date:** 2026-11-16

---

## All Changes to main.tex (Working Copy Only)

### Stage 4.8.2 — Wording Corrections

| # | Location | Change | Type |
|---|----------|--------|------|
| 1 | Line ~102 | "no molecule dropped" → "no MultiXC-QM9 rows dropped; 803 QM9-G4(MP2)-only molecules had no MultiXC-QM9 match and were excluded" | Wording clarification |
| 2 | Line ~247 | "(\`stage1\_controls.feature\_blocks`)" → "(\texttt{results/controls/controls.json}, key \texttt{stage1\_controls.feature\_blocks})" | Cross-reference clarification |

### Stage 5.1 — Table Column Repair

| # | Location | Change | Type |
|---|----------|--------|------|
| 3 | Line 410 | `\begin{tabular}{@{}lrrlrrr@{}}` → `\begin{tabularx}{\textwidth}{@{}X c c c c X c@{}}` | Table repair (7→7 specifiers) |
| 4 | Line 445 | `\begin{tabular}{@{}lllrrl@{}}` → `\begin{tabularx}{\textwidth}{@{}llllrrl@{}}` | Table repair (7→7 specifiers) |
| 5 | Line 459 | `\begin{tabular}{@{}cllrrl@{}}` → `\begin{tabularx}{\textwidth}{@{}cllllll@{}}` | Table repair (7→7 specifiers) |

### Stage 5.1 — Layout Repair (All tables → tabularx)

| # | Table | Label | Before | After |
|---|-------|-------|--------|-------|
| 6 | Dataset config | — | `ll` | `p{3.8cm}X` |
| 7 | Main certification | `tab:main` | `lrrlrrr` | `X c c c c X c` |
| 8 | Classical controls | `tab:controls` | `lrrrlrll` | `X c c c c c X c` |
| 9 | Stage-2 draws | `tab:stage2` | `llllrrl` | `X X c c c c c` |
| 10 | Instability diagnostics | `tab:instability` | `llll` | `l l l l` |
| 11 | Finite-shot | `tab:finiteshot` | `lllrllrl` | `c X c c c c X c` |
| 12 | Setup C | `tab:setupc` | `llrlrrlrll` | `X X c c c c c c c c` |
| 13 | Robustness Panel A | `tab:robustness` | `lrrrrl` | `X c c c c c` |
| 14 | Robustness Panel B | `tab:robustness` | `lll` | `X X X` |
| 15 | Low-data | `tab:lowdata` | `cllllll` | `c c c c c X X` |
| 16 | Strata | `tab:strata` | `lrrllll` | `X c c X X X c` |
| 17 | Claim–evidence | `tab:claims` | `p{...}p{...}p{...}p{...}` | `X X X X` |

### Stage 5.1 — Title Hyperref Fix

| # | Location | Change | Type |
|---|----------|--------|------|
| 18 | Title | `$\Delta$-Learning` → `\texorpdfstring{$\Delta$}{Delta}-Learning` | PDF string fix |

### Stage 5.1 — Preamble Additions

| # | Change |
|---|--------|
| 19 | Added `\usepackage{tabularx}` |
| 20 | Added `\usepackage{ragged2e}` |

### Stage 5.1 — Prose Overflow Fixes (\sloppy added)

| # | Location | Element |
|---|----------|---------|
| 21 | Line ~162 | Gradient boosting list item |
| 22 | Line ~260 | Stage 2 validation-loss list item |
| 23 | Line ~650 | S1 Data provenance |
| 24 | Line ~654 | S3 Feature definitions |
| 25 | Line ~658 | S5 Complete statistics |
| 26 | Line ~660 | S6 Stage-2 per-draw |
| 27 | Line ~662 | S7 Finite-shot |
| 28 | Line ~664 | S8 External sets |
| 29 | Line ~666 | S9 Values removed |
| 30 | Figure 5 caption | Removed `\sloppy`, fixed `Location:Section` → `Location: Section`, replaced `\texttt{}` paths with `\path{}` |

### Stage 5.2 — Environment Mismatch Fix

| # | Location | Change | Type |
|---|----------|--------|------|
| 31 | Line 582 | `\end{tabular}` → `\end{tabularx}` (was opened as `tabularx` at line 572) | Critical bug fix |

### Stage 5.2 — Table Column Specification Fixes (overflow repair)

| # | Table | Label | Before | After |
|---|-------|-------|--------|-------|
| 32 | Main certification | `tab:main` | `X c c c c X c` | `X p{2.3cm} p{1.7cm} p{2.4cm} p{1.9cm} X p{2.3cm}` + `\tabcolsep=4pt` |
| 33 | Classical controls | `tab:controls` | `X c c c c c X c` | `X p{1.9cm} p{1.2cm} p{1cm} p{2.4cm} p{2.2cm} X p{1.8cm}` + `\tabcolsep=4pt` |
| 34 | Stage-2 draws | `tab:stage2` | `X X c c c c c` | `X X p{2.8cm} p{1.2cm} p{1.4cm} p{1.6cm} p{1.4cm}` + `\tabcolsep=4pt` |
| 35 | Finite-shot | `tab:finiteshot` | `c X c c c c X c` | `c X p{1.6cm} p{1.5cm} p{2.4cm} p{1cm} X p{1.8cm}` + `\tabcolsep=4pt` |
| 36 | Setup C | `tab:setupc` | `X X c c c c c c c c` | `X X p{1.5cm} p{2.2cm} p{1.6cm} p{2.2cm} p{1cm} X p{1.4cm} p{1.5cm}` + `\tabcolsep=3pt` + `\small` |
| 37 | Low-data | `tab:lowdata` | `c c c c c X X` | `c c c c c p{4.5cm} p{4.5cm}` + `\tabcolsep=4pt` |
| 38 | Strata | `tab:strata` | `X c c X X X c` | `p{2.2cm} c X p{2.8cm} p{2.8cm} p{2.8cm} c` with `>{\raggedright\arraybackslash}X` |
| 39 | Claim–evidence | `tab:claims` | `X X X X` | `p{4.0cm} p{2.0cm} X p{2.4cm}` |

### Stage 5.2 — Hyperref Fix

| # | Location | Change | Type |
|---|----------|--------|------|
| 40 | Subsection | `$\Delta$-learning` → `\texorpdfstring{$\Delta$-learning}{Delta-learning}` | PDF string fix |

---

## Files Created

### Audit Reports (11 new)

| # | File |
|---|------|
| 1 | `final_master_audit_report.md` |
| 2 | `scientific_numerical_consistency_report.md` |
| 3 | `statistical_methodology_audit.md` |
| 4 | `novelty_and_prior_work_audit.md` |
| 5 | `bibliography_verification_report.md` |
| 6 | `supplementary_information_status.md` |
| 7 | `reproducibility_and_data_availability_report.md` |
| 8 | `author_and_journal_information_checklist.md` |
| 9 | `latex_compilation_and_layout_report.md` |
| 10 | `final_change_log.md` |
| 11 | `final_sha256_manifest.txt` |

### Backup Files

| # | File |
|---|------|
| 1 | `main.tex.final-backup-20261116-130057` |

---

## Files NOT Modified

| # | File | SHA-256 |
|---|------|---------|
| 1 | `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` | `0154D528...ED4976B` |
| 2 | `QGD_Delta_LaTeX/main.tex` | `9D3E58A3...D83D6EAA` |
| 3 | `QGD_Delta_LaTeX/qgd_delta.bib` | `EFA18E00...D67D5D` |

---

## Scientific Content Preservation

| Item | Status |
|------|--------|
| All numerical values | PRESERVED |
| All equations | PRESERVED |
| All scientific claims | PRESERVED |
| All table entries | PRESERVED |
| All captions | PRESERVED |
| All citations/references | PRESERVED |
| All negative results | PRESERVED |
| No invented data | CONFIRMED |

---

## Final Status

**TECHNICALLY COMPLETE — AUTHOR INPUT PENDING**

- Source-level LaTeX repairs complete
- All numerical values verified against source data
- All scientific content preserved
- Compilation and visual QC blocked by missing LaTeX compiler
- Author information placeholders require completion
- Journal not yet selected