# Decision memo - which paper goes to Q1 first (Q1-001)

**Date:** 2026-12-11
**Status:** Recommendation recorded; final sign-off by the authors.
**Evidence base:** `SCIENTIFIC_CONTRIBUTION_ASSESSMENT.md`, `FINAL_EVIDENCE_VERDICT.md`, `END_TO_END_REPRODUCIBILITY_AUDIT.md`,
`Q1_AUDIT.md`, `REFINED_RESEARCH_PROPOSAL.md`.

## Options

| Option | Paper | Readiness | Risk |
|---|---|---|---|
| **A** | QGD-Delta matched-control empirical study (negative attribution result) | Experiments done, manuscript drafted, numbers verified | Must be positioned as a methods/negative-result paper; reviewers may want a positive result |
| **B** | DRQR formal decision theory | Lean corpus complete through Stage 5, theorem map maintained | Zero experimental evidence; needs an algorithm-level lower bound and bandit-literature positioning |
| **C** | Calibrated Quantum Necessity proposal | Proposal only (2026-12-08) | Requires new experiments and external resources; not Q1-ready now |

## Recommendation

**Submit A first.** Reasons:

1. It is the only line with completed experiments and a verified evidence chain.
2. The negative attribution result is honest, defensible and useful: QGD-Delta 352 vs mean-field 358 (p = 0.62),
   interaction-off 418, classical learners 505-615. It prevents overclaiming and offers an evaluation template.
3. All remaining blockers for A are administrative or statistical-hardening tasks (references, declarations,
   nested resampling), not new science.

B becomes the second paper once it has a lower bound or an explicit upper-bound-only scope. C waits on funding
and experiments.

## Required author decisions

- [ ] Confirm Option A as the first submission.
- [ ] Confirm the canonical manuscript file: `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md` (source of truth),
      regenerated to `02_FINAL_MANUSCRIPT.docx`.
- [ ] Resolve the title wording ("Ordering" vs "Ranking").
