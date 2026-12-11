# QGD-Delta — Stage 4.9: LaTeX Table Column Repair Report

**Working copy:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_LaTeX_Final\main.tex`
**Objective:** Fix exactly three LaTeX table column-definition errors.

---

## Baseline Integrity (Before Editing)

| File | SHA-256 | Status |
|------|---------|--------|
| `main.tex` (working copy, before edit) | `EE64FA276F68562B4C12E7D64F177A4023A8C8B543AEA04E352397F128970C8A` | Baseline |
| Backup saved as: `main.tex.backup_table_repair` | — | Created |

**Original project file (`QGD_Delta_LaTeX/main.tex`) was NOT modified.** All edits are exclusively in `QGD_Delta_LaTeX_Final/main.tex`.

---

## Corrections Applied

### Correction 1 — Table 3: Classical controls (`tab:controls`)

| Item | Before | After |
|------|--------|-------|
| Line | 424 | 424 |
| Column declaration | `\begin{tabular}{@{}lrrlrlr@{}}` | `\begin{tabular}{@{}lrrrlrll@{}}` |
| Number of specifiers | 7 | 8 |
| Number of columns in header | 8 | 8 |
| Match | **MISMATCH** (7 specifiers, 8 columns) | **MATCH** (8 specifiers, 8 columns) |

Header cells (line 426): Model | Training molecules | Certified | Wrong | Graph coverage [95% CP] | Model − QGD-Δ | 95% CI (model − QGD-Δ) | Holm p (exact)

### Correction 2 — Table 4: Stage-2 repeated training-draw results (`tab:stage2`)

| Item | Before | After |
|------|--------|-------|
| Line | 445 | 445 |
| Column declaration | `\begin{tabular}{@{}lllrrl@{}}` | `\begin{tabular}{@{}llllrrl@{}}` |
| Number of specifiers | 6 | 7 |
| Number of columns in header | 7 | 7 |
| Match | **MISMATCH** (6 specifiers, 7 columns) | **MATCH** (7 specifiers, 7 columns) |

Header cells (line 447): Representation | Selection criterion | Certificates mean ± SD (20 draws) | Range | Draws above B0 (287) | Mean graph coverage | Coverage gate

### Correction 3 — Low-data table (`tab:lowdata`)

| Item | Before | After |
|------|--------|-------|
| Line | 552 | 552 |
| Column declaration | `\begin{tabular}{@{}cllrrl@{}}` | `\begin{tabular}{@{}cllllll@{}}` |
| Number of specifiers | 6 | 7 |
| Number of columns in header | 7 | 7 |
| Match | **MISMATCH** (6 specifiers, 7 columns) | **MATCH** (7 specifiers, 7 columns) |

Header cells (line 554): Training molecules n | Selection | QGD-Δ mean (SD) | Mean-field mean (SD) | C11 mean (SD) | Q − MF [95% CI] | Q − C11 [95% CI]

---

## Post-Edit Integrity (After Editing)

| File | SHA-256 | Status |
|------|---------|--------|
| `main.tex` (working copy, after edit) | `6DBECBE3E9A724D466AA82EC366ACD906CA08ECA50A4E9B37652658604F1511B` | Corrected |
| `QGD_Delta_LaTeX/main.tex` (original) | Unchanged | NOT MODIFIED |

**Verification results:**
- [x] Exactly three `tabular` column declarations were corrected.
- [x] All original table rows remain unchanged.
- [x] All numerical values remain unchanged.
- [x] Table 3 has 8 cells per row (matches 8 specifiers).
- [x] Table 4 has 7 cells per row (matches 7 specifiers).
- [x] Low-data table has 7 cells per row (matches 7 specifiers).
- [x] No old column-declaration patterns remain (`lrrlrlr`, `lllrrl`, `cllrrl` as standalone declarations).
- [x] No scientific content, equations, captions, references, or other manuscript sections were modified.

---

## Table Width / resizebox Assessment

| Requirement | Status |
|-------------|--------|
| `graphicx` package already loaded | VERIFIED (in preamble) |
| Duplicate package added | NO |
| resizebox wrapper applied | NO — not applied |

**resizebox was NOT applied.** The user instruction states: "Do not use resizebox unless required by the actual rendered width." Since no LaTeX compiler is available on this system and the PDF cannot be rendered, it is not possible to determine whether any of these tables exceed the text width. This determination must be made after compilation (Stage 5.0).

**Recommended post-compilation check:** After compiling with pdflatex, inspect the PDF for any tables that extend beyond the right margin or into the gutter. If a table exceeds `\textwidth`, wrap its `tabular` environment (between `\begin{table}` and `\end{table}`) as follows:

```latex
\resizebox{\textwidth}{!}{%
  \begin{tabular}{...}
    ...
  \end{tabular}
}
```

Close the wrapper with `}` immediately after `\end{tabular}`.

---

## End of Report

No compilation performed. No visual QC possible without a LaTeX installation.