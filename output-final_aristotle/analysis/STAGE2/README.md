# Stage 2 — QGD-Δ scientific strengthening and enhancement

| File | Content |
|---|---|
| `STAGE2_ENHANCEMENT_PROTOCOL.md` | Pre-registered protocol, sections 1–14, plus the deviations log (§15). It was committed before any Stage-2 test-set experiment |
| `STAGE2_RESULTS.md` | Every experiment: configuration, seeds, split, model, result, uncertainty, test, interpretation, accept/reject |
| `STAGE2_DECISION.md` | Final status (**E**), the five manuscript statements, retained and rejected enhancements, and the required next experiment |
| `STAGE1_SOURCE_RECONCILIATION.md` | Forensic source-level reconciliation of the two Stage-1 discrepancies: the 392 no-dynamics value is UNVERIFIED; the seven recorded training draws are VERIFIED; the brief's six-draw list is UNRESOLVED. No experiment was run for it |
| `STAGE2_LITERATURE_AUDIT.md` | Novelty screen for the representation and for the enhancements |
| `results/s2_tables.md` | All machine-generated tables, including per-draw values |
| `results/s2_summary.json` | All statistics |
| `results/main/`, `results/lowdata/` | One JSON (metrics) and one NPZ (certificate vectors and calibration arrays) per fit |
| `results/s2_fs1_recorded_model_shots.json`, `results/s2_fs1_engineering_check.json` | Finite-shot runs |
| `results/s2_fixhp.json` | FIX-arm diagnostic |
| `results/s2_validation.json` | Engineering validation (352/0, 358/0, 353/2, 418/1 reproduced) |
| `results/s2_literature.json` | Literature search log |
| `scripts/` | All code. The run order is given at the top of `STAGE2_RESULTS.md` |
| `../../RequestProject/QGDStage2{Rule,Data,Decision}.lean` | Kernel-checked application of the §13 status mapping to the recorded numbers |

The `cache/` folder is git-ignored. It holds the features for all TRAIN molecules and the exact Born distributions, and
`scripts/s2_features.py` regenerates it.

Environment: Python 3.11.14, numpy 2.4.6, scipy 1.17.1, pandas 3.0.6, scikit-learn 1.9.1, rdkit 2026.3.6.
