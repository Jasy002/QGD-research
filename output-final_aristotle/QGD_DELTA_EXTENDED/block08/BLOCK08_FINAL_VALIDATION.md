# QGD-Delta — Block 08 Final Validation Record

**Date:** 8 November 2026  
**Block:** 08 — Graph-Level Statistical Analysis  
**Status:** FINALIZED — Analysis and documentation milestone

---

## 1. Completion status

Block 08 Phase 1 and Phase 2 analyses and their documentation have been completed.

The independent consistency audit reported:

- Checks passed: 18
- Checks failed: 0
- Audit outcome: PASS

## 2. Final deliverables

| Deliverable | Location | Status |
|---|---|---|
| Phase 1 report | reports/BLOCK08_PHASE1_REPORT.md | Verified |
| Phase 1 results | results/block08_phase1_formula_counts.json | Verified |
| Phase 2 report | reports/BLOCK08_PHASE2_PAIRED_BOOTSTRAP_REPORT.md | Verified |
| Phase 2 results | results/block08_phase2_paired_comparison.json | Verified |
| Consolidated summary | BLOCK08_COMPLETION_SUMMARY.md | Created |
| Independent audit | BLOCK08_INDEPENDENT_AUDIT_REPORT.md | PASS |
| Final validation | BLOCK08_FINAL_VALIDATION.md | This record |

## 3. Principal findings

### Phase 1

- Q1 certificates: 352
- B0 certificates: 287
- Difference: +65
- Paired graph-bootstrap 95% CI: [0.2155, 0.5028]

### Phase 2

Paired graph-level coverage bootstrap:

- Graphs: 181
- Bootstrap replicates: 20,000 per comparison
- Seed: 12345

Only Q1 versus B4 produced a 95% percentile bootstrap interval excluding zero.

The other four comparison intervals included zero.

## 4. Reproducibility classification

The completed work is based on stored intermediate observation files.

The audit verified:
- Required output files exist.
- Both result JSON files parse.
- Expected numerical values are present.
- Phase 2 comparator-specific values match.
- Reports contain the expected numerical results.

The audit did not independently regenerate the original model predictions or rerun the complete research pipeline.

Therefore, this record establishes consistency of the saved Block 08 outputs, not full independent end-to-end reproducibility.

## 5. Scientific limitations

1. Graph-level bootstrap interpretation depends on graph-resampling assumptions.
2. Resampling does not establish statistical independence between chemically related graphs.
3. Shared features, calibration data, hyperparameters, or chemical similarity may induce dependence.
4. A confidence interval containing zero does not establish equivalence.
5. A bootstrap confidence interval is not itself a formal hypothesis-test p-value.
6. Formal conformal coverage validity has not been established by this analysis.
7. No quantum computational advantage has been demonstrated.
8. Full independent retraining was not performed.

## 6. Preservation and change control

The following files are designated as finalized Block 08 research outputs:

- Phase 1 report and JSON.
- Phase 2 report and JSON.
- Consolidated completion summary.
- Independent audit report.
- This final validation record.

Do not casually overwrite these files. Any future correction or extension should be documented as a new version with its reason and validation evidence.

The original QGD-Delta project and observation files must remain preserved.

## 7. Final decision

**BLOCK 08: FINALIZED**

This means the planned Block 08 analyses, saved-output consistency checks, and documentation milestone are complete.

It does not imply full independent retraining, formal statistical independence, formal conformal validity, or quantum computational advantage.

---

End of Block 08 final validation record.
