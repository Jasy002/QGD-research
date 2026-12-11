# QGD-Δ — final publication-grade paper blueprint

**Decision: PROCEED AFTER TARGETED CORRECTIONS** (see `10_FINAL_THESIS_AND_MANUSCRIPT_DECISION.md`).

This folder rebuilds the strongest honest paper that the existing QGD-Δ evidence supports. Scope of the work:
* No experiment was run.
* No model was fitted.
* No existing file was modified. This includes the QGD-Δ code and results, the Stage 1 and Stage 2 material, the
  abstract, the Lean files, the classical manuscript, `PILOT_QPE_FLOOR` and `FINAL_BOTTLENECK_DISCOVERY`.

The only computation was a read-only exact recomputation of the pre-specified sign-flip test from the committed
certificate vectors. It was needed to trace the brief's "≈ 4.4 × 10⁻⁶", which no project file recorded.

| File | Brief sections |
|---|---|
| `01_EVIDENCE_REGISTRY_AND_CONFLICTS.md` | 4–9 (source hierarchy, frozen / Stage 1 / Stage 2 evidence, conflict register K1–K18) |
| `02_POSITIONING_CONTRIBUTIONS_RQ_HYPOTHESES.md` | 2, 3, 11, 12, 14, 15 |
| `03_PAPER_ARCHITECTURE_INTRO_METHODS_MATH.md` | 16, 17, 18, 19 |
| `04_RESULTS_ATTRIBUTION_ROBUSTNESS_FIGURES_TABLES_DISCUSSION.md` | 20–22, 9, 24–28 |
| `05_CLAIM_LEDGER_AND_STRESS_TEST.md` | 13, 31 |
| `06_STATISTICS_AUDIT.md` | 23 |
| `07_REVIEWER2_AND_NOVELTY_AUDIT.md` | 30, 10, 29 |
| `08_REPRODUCIBILITY_AUDIT.md` | 32 |
| `09_ABSTRACT_ALIGNMENT.md` | 33 |
| `10_FINAL_THESIS_AND_MANUSCRIPT_DECISION.md` | 34, 35 |
| `scripts/exact_signflip_check.py` → `results/exact_signflip_check.json` | exact p-values (read-only) |

To rerun the check, from the repository root: `python3 analysis/QGD_FINAL_PAPER_BLUEPRINT/scripts/exact_signflip_check.py`
(numpy only; under 1 s).
