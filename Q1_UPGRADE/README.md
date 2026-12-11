# Q1_UPGRADE - plan to raise the research to Q1-journal standard

**Created:** 2026-12-11
**Scope:** planning documents only. This folder changes no experiment, manuscript, code, result file or seed.
**Source of evidence:** the audits already committed in this repository (`SUBMISSION_READINESS_CHECKLIST.md`,
`FINAL_EVIDENCE_VERDICT.md`, `END_TO_END_REPRODUCIBILITY_AUDIT.md`, `CLAIM_EVIDENCE_MATRIX.md`,
`SCIENTIFIC_CONTRIBUTION_ASSESSMENT.md`, `SCIENTIFIC_QUALITY_REVIEW.md`, `STATISTICAL_METHOD_REVIEW.md`,
`QGD_Delta_Traceability/`, `THEOREM_MAP.md`).

## Why this folder exists

The project is scientifically honest and heavily self-audited, but it is not yet at Q1-journal standard.
The gap diagnosis, taken from the repository's own reports:

| Q1 criterion | Current state (evidence) | Gap to close |
|---|---|---|
| Novelty / contribution | Quantum-specific gain not supported: QGD-Delta 352 vs mean-field 358 (p = 0.62), interaction-off 418, classical learners 505-615. The manuscript is still framed around QGD-Delta as the headline. | Reposition around the matched-control evaluation template + negative attribution, or lead with the DRQR theory line. |
| Rigor | Certification rule never recomputed from `dhat`/`bound`/threshold; p-values conditional on one draw and one split; calibration bootstrap +93 [-25, 244] includes zero; no equivalence margin for the mean-field comparison; B4 under-coverage 0.906; B3 uses 4.33x more training data. | Close the Class-A gap, add draw x split sensitivity, fix or qualify every comparison. |
| Reproducibility | Headline counts and exact p-values are Class A; most aggregates are Class C (stored-output verified). The V2 package is not self-contained (`data/`, `tests/`, `outputs/logs/` empty; absolute `C:\tmp\...` paths). No archive DOI. Upstream QM9/MultiXC-QM9 data not bundled. | Self-contained package, Zenodo DOI, data-availability statement. |
| Significance | Honest negative result, but 4+ manuscript variants with no canonical one. | Pick one paper, sharpen the claim, consolidate. |
| Clarity / compliance | NOT SUBMISSION-READY: 12/30 references from 2021-2026, 0/23 DOIs in `https://doi.org/` form, 7 references without DOI, 9 entries never cited, author placeholders, title "Ordering" vs "Ranking" unresolved, no licence. | Full reference, author and format repair. |
| Formal theory | Lean corpus builds without `sorry` (verified by grep; `lake build` not run here), but DRQR has zero experimental validation and no algorithm-level lower bound. | Keep out of the empirical paper, or finish as a separate theory paper. |

## Documents

| File | Content |
|---|---|
| `PLAN.md` | The 6-phase roadmap with milestones and acceptance criteria. |
| `TASKBOARD.md` | Prioritized, executable task list (ID, phase, dependency, done-criteria). |
| `GATES.md` | Definition of Q1-ready: seven gates with the evidence required to pass each. |
| `VENUE_STRATEGY.md` | Candidate venues, requirements matrix, decision criteria. |
| `EVIDENCE_HARDENING.md` | Statistical and reproducibility work items (Phase 1 detail). |
| `MANUSCRIPT_REVISION.md` | Consolidation, the five quality-review fixes, references, author declarations, figures. |
| `RISK_REGISTER.md` | Scientific, statistical, compliance and timeline risks with mitigations. |

## Status

Execution started 2026-12-11:

- **Q1-010 PASS** - certification rule recomputed from stored per-edge inputs: 12 files, 0 mismatches
  (`results/Q1-010_CERT_RECOMPUTE.md`). Gate G3 now passes.
- **Q1-001** - decision memo committed (`DECISION_MEMO.md`); Paper A recommended, author sign-off pending.
- **Q1-002** - canonical manuscript nominated (`QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`); superseded notices
  deferred to Q1-020.
