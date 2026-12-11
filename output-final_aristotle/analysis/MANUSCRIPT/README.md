# Manuscript finalisation package — index of the 20 deliverables

Paradigm (frozen): *Calibrated Certification Graphs for decision-relevant molecular energy comparison.*
Frozen stages E0, E1, S1, S2, FINAL and EXTENSION were audited read-only and not modified.

| # | deliverable | file |
|---|---|---|
| 1 | Final audit report (A–X, severity, fixes; Phase 4 validation check) | `FINAL_AUDIT_REPORT.md` |
| 2 | Final claim ledger (C1–C15, FROZEN; amendments A1–A3 limitation-only) | `FINAL_CLAIM_LEDGER.md` |
| 3 | Final novelty statement (category C; safe vs forbidden) | `NOVELTY_STATEMENT.md` |
| 4 | Final literature positioning (17 close-paper rows, threat levels) | `LITERATURE_POSITIONING.md` (+ `literature/`) |
| 5 | Final statistical validity statement | `FINAL_STATUS.md` §1 |
| 6 | Final external-validation statement | `FINAL_STATUS.md` §2 |
| 7 | Final limitations | `FINAL_STATUS.md` §3 and `MANUSCRIPT.md` §13 |
| 8 | Final reproducibility checklist | `REPRODUCIBILITY_CHECKLIST.md` (+ `results/clean_clone_rerun.txt`, `requirements.txt`) |
| 9 | Final figure plan | `FIGURE_TABLE_PLAN.md` (figures in `figures/`) |
| 10 | Final table plan | `FIGURE_TABLE_PLAN.md` (Tables 1–5 in `MS_TABLES.md`; Table 6 in `MANUSCRIPT.md` §6) |
| 11 | Complete manuscript (abstract placeholder only) | `MANUSCRIPT.md` (architecture: `MANUSCRIPT_ARCHITECTURE.md`) |
| 12 | Supplementary-material plan | `SUPPLEMENTARY_PLAN.md` |
| 13–17 | Reviewer 1–4 and editor attacks | `REVIEWER_ATTACKS.md` |
| 18 | Final revision log | `REVISION_LOG.md` |
| 19 | Final pre-submission checklist | `PRESUBMISSION_CHECKLIST.md` (+ `results/presubmission_checks_output.txt`) |
| 20 | Final status / decision (**B**) | `FINAL_STATUS.md` §4 |

## Regenerating
```
python3 scripts/make_ms_figures_tables.py   # MS_TABLES.md, figures/, results/ms_numbers.json (byte-identical)
python3 scripts/build_references.py         # verifies every citation key and rewrites the References section
python3 scripts/presubmission_checks.py     # overclaim scan, number trace, abstract placeholder (exit 0 = pass)
python3 scripts/ms_literature.py            # literature search (network; results change with the indexes)
```

The abstract is intentionally not written: `[ABSTRACT TO BE GENERATED FROM USER-PROVIDED FORMAT]`.
