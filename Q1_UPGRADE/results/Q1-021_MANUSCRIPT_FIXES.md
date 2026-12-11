# Q1-021 - Apply the five quality-review fixes to the canonical manuscript

**Date:** 2026-12-11
**Status:** PASS - the two issues still present in the canonical manuscript were fixed in the template and the
package rebuilt; the other three were verified already resolved.
**Source of the five issues:** `SCIENTIFIC_QUALITY_REVIEW.md` (raised against the 58 KB review draft, not the
canonical manuscript).
**Canonical manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` (generated from
`source/manuscript_template.md`).

## Per-issue status in the canonical manuscript

| # | Issue | Status found | Action |
|---|---|---|---|
| 1 | Abstract presents the decision-aligned result without the mean-field coverage-gate failure | **PRESENT** ("...a decision-aligned selection rule that raised the matched controls similarly") | Fixed in `manuscript_template.md`: now "...that rule also raised the mean-field control to 377.9 ± 58.6 with mean graph coverage 0.922, below the 0.95 validity gate, so the decision-aligned comparison is not valid." |
| 2 | Dangling / wrong table-figure references | **NOT PRESENT** - programmatic check: 16 captions, 16 referenced items, 0 dangling | None |
| 3 | Graph-cluster CI [39, 92] vs calibration bootstrap [-25, 244] not reconciled | **PRESENT** - §7.2 quoted the calibration bootstrap without reconciliation | Fixed in `manuscript_template.md` §7.2: added explanation that the graph-cluster bootstrap resamples graphs within the frozen TEST set, the calibration-graph bootstrap resamples CAL graphs with replacement, and the CAL/TEST re-splits propagate split-allocation uncertainty; none invalidates or replaces the others |
| 4 | Table 1/2 numbering mismatch in §7.1 | **NOT PRESENT** in the canonical - Table 2 is the main certification table and Figure 3 exists | None |
| 5 | Baseline p-values stated before the B4/B3 caveats | **Already addressed** - the caveats follow immediately as bulleted asymmetries (validity, training-data size, hyper-parameter grid) | None |

## Changes and verification

- Edited `QGD_Delta_Manuscript/source/manuscript_template.md` (2 edits, 8 additions / 3 deletions).
- Rebuilt with `QGD_Delta_Reproducibility/scripts/build_manuscript_package.py`:
  evidence registry **132 rows, 0 discrepancies**; 30 references in the list; abstract **353 -> 375 words**.
- `manuscript_consistency_audit.py`: **73 / 73 pass**; claim scan 18 qualified, 8 reviewed, 0 unreviewed.
- Verified in the regenerated `01_FINAL_MANUSCRIPT.md` **and** `02_FINAL_MANUSCRIPT.docx`: both new strings
  present, old "raised the matched controls similarly" wording absent.
- Regenerated text files were normalized to LF (the build writes CRLF on Windows); the audit provenance
  files keep their original CRLF so the committed diff stays minimal.

## Follow-ups created

- Abstract is now **375 words**; the primary venue (Quantum Machine Intelligence) allows **150-250**.
  Q1-022 (rewrite/shorten) is now mandatory before submission.
- Q1-025 remains open: the 9 uncited reference entries (3, 4, 5, 16, 17, 21, 22, 24, 25) were reconfirmed in
  the canonical manuscript.
