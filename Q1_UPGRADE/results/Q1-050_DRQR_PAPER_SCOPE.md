# Q1-050 / Q1-051 / Q1-052 - DRQR theory paper: scope, positioning, experiments

**Date:** 2026-12-12
**Status:** decisions recorded (memo only; no paper draft exists yet).

## Q1-050 - Scope decision

Three options:

| Option | Content | Effort | Verdict |
|---|---|---|---|
| **A - Upper-bound-only formal note** (recommended) | DRQR-S cost upper bound (B₀ + 4·levelCost per candidate), anytime soundness from shots (Stage 5), decision-relevance characterization, bias-floor impossibility results. Explicitly no lower bound, no experiments. | weeks | **Recommended as the minimum viable paper** |
| B - Add an instance-dependent lower bound | Would make it a full theory paper. | months | Stretch |
| C - Add synthetic experiments | Simulate biased multi-fidelity oracles to check the bound and the impossibility results. | weeks | Stretch; see Q1-052 |

**Decision: Option A now, with C as a stretch.** The scope must be stated in the paper and in `THEOREM_MAP.md`
(a "Scope" line: upper bounds only, no lower bound, no chemistry experiment).

## Q1-051 - Positioning vs LUCB / racing / best-arm literature

The honest problem statement: **fixed-confidence top-k identification with multi-fidelity, biased oracles**
(bias floor b_ℓ plus sub-Gaussian shot noise), under box-shaped evidence.

| Prior line | What it establishes | What DRQR adds |
|---|---|---|
| LUCB / top-k identification (Kalyanakrishnan et al. 2012) | Sample complexity for top-k with unbiased bandit feedback | A bias floor per fidelity level, exact decision-relevance set, three-state output |
| Racing / successive elimination | Adaptive allocation with confidence bounds | Multi-fidelity levels with per-level bias and cost; certified stopping with a time-uniform guarantee |
| Multi-fidelity best-arm (Kandasamy et al. 2017) | Fidelity choice under budget | Exact minimal shot counts and cheapest-sufficient-level optimality in a bias-floored model |
| Quantum-aware allocation (Huang et al. 2022; Wang et al. 2023) | Quantum choices in statistical estimation | Applies to any biased noisy estimator; the "quantum" part is the bias-floor + shot model, not a quantum algorithm |

**Required honest statements:** the algorithm is LUCB-like; the quantum component is interchangeable with any
biased noisy estimator; the main contributions are the bias-floored multi-fidelity model, the decision layer,
and the impossibility results.
**Prohibited wording:** "first", "novel algorithm", "quantum advantage".

## Q1-052 - Experiments decision

- **No chemistry experiment.** It would need hardware or a full classical pipeline, and the empirical QGD-Δ paper already covers that space.
- **Recommended (optional) synthetic experiment:** simulate `μ + β_ℓ + noise` instances with known gaps, run DRQR-S, and check (a) the cost stays under B₀ + 4Φ per candidate, (b) near the bias floor the cost grows without bound (a known impossibility). Cheap and fully reproducible in pure numpy.
- Decision: do it only if the stretch scope (Option C) is taken; otherwise the paper stays purely formal.

## Guardrails

- This is a **separate paper** from the QGD-Δ empirical submission; the two must not be mixed.
- All claims must map to `THEOREM_MAP.md` declarations; no unformalised claim in the abstract.
