# Equivalence framing for the mean-field comparison (Q1-012)

**Date:** 2026-12-11
**Status:** Author decision required - recommendation recorded.
**Evidence:** Q1 - MF = -6, exact p = 0.6224108401708023, graph-cluster bootstrap 95% CI [-26, 14]
(`FINAL_EVIDENCE_VERDICT.md`, `STATISTICAL_METHOD_REVIEW.md`, Q1-011 recomputation).

## The issue

A non-significant difference is not evidence of equivalence. No equivalence margin is defined for the **frozen**
Q1 − MF comparison, so the only defensible current wording is:

> "No statistically discernible difference under the exact sign-flip test (p = 0.622); equivalence was not
> established."

## Option 1 - lock the non-equivalence wording (recommended)

- Change nothing scientific; remove any residual "equivalent"/"matches" phrasing that could be read as an
  equivalence claim.
- Cost: none. Risk: a reviewer may ask "could you have detected a meaningful difference?" - answer with a
  sensitivity statement: the CI [-26, 14] excludes differences larger than ~26 pairs in either direction, i.e.
  the data exclude a QGD advantage over MF larger than about 7% of Q1's 352 certificates.

## Option 2 - pre-specify a margin and run a proper equivalence test

- A smallest effect of interest must be chosen **before** looking at the CI. Certified-pair units are
  decision-level, so a domain-justified margin is needed (for example: "a difference of 30 pairs, ~8.5% of the
  frozen Q1 count, would be practically meaningful").
- With the stored CI [-26, 14]: TOST at margin 30 would pass (both bounds inside +/-30); at margin 20 it would
  fail on the lower bound (-26 < -20). The choice of margin thus flips the conclusion - which is exactly why it
  cannot be chosen after seeing the data.
- Requires: a written justification of the margin, an equivalence analysis on the same per-graph differences,
  and a statement in the abstract/results.

## Recommendation

Lock Option 1. If the authors want an equivalence claim, they must supply a justified margin first; I will then
run TOST on the stored per-graph differences and report it. Until then, no equivalence wording.

## Author decisions

- [ ] Option 1 or Option 2?
- [ ] If Option 2: what is the justified margin?
