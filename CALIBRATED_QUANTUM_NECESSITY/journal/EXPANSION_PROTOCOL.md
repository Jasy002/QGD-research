# Expansion protocol v2 (confirmatory census) — frozen at this commit

Purpose: pre-register the confirmatory expansion of the Track-A pilot census
(primary results in `../census/`) *before* any expanded-cohort computation.
The pilot census remains labelled exploratory/re-analysis; nothing here is
retro-applied to it. Timestamp evidence = this commit on `thesis/cqn-midterm`.

## Inclusion tiers (per decision, all required for Tier 1)

- **Tier 1 (enters φ):** (i) signed reference gap from same-basis FCI or a
  stated high-level reference; (ii) quantum-model gap = exact active-space
  answer (CASCI/CASSCF/FCI-in-active-space) computed or published with
  active space recorded; (iii) SOTA classical comparator gap(s) from the
  same basis/protocol (computed NEVPT2/CCSD(T) or published values with
  derivation logged); (iv) family/group id recorded.
- **Tier 2 (secondary only):** classical floors/margins without a quantum
  active-space answer (e.g. SSE17). Never pooled into φ.

## Sources planned

1. New small-molecule decisions computed with the pilot pipeline
   (`analysis/PILOT_QPE_FLOOR/scripts/states.py` pattern: CASSCF geometries,
   frozen-core FCI in cc-pVDZ, ≤14-orbital reference) on a desktop/workstation
   (PySCF unavailable in the Termux environment — recorded constraint).
   Candidate families: additional diatomics/triatomics with feasible FCI
   (exact list frozen in an addendum *before* computing their gaps).
2. Literature-extracted Tier-1 tables only where (i)–(iii) are all printed
   with locators; vendor/preprint values flagged by tier.

## Design (confirmatory)

- Target **n ≥ 59 Tier-1 decisions** (0 events then gives one-sided 95%
  upper bound < 5%, the proposal's S0 threshold).
- **Independent split** (no LOO): stratified by family, calibration/evaluation
  frozen by seed in an addendum before gaps are computed; δ = 0.05 conformal
  floors from calibration only; evaluation decisions excluded from floor choice.
- SOTA bound derivation: per-method conformal floor on calibration errors
  (primary comparator pre-chosen per cohort in the addendum); sensitivity over
  comparators and coverage {0.90, 0.95}; no pooling across cohorts with
  different references/bases — report per-cohort φ and a stratified pooled φ.
- Mondrian per-family floors reported where calibration n ≥ 10 per family;
  otherwise exploratory.
- Gates unchanged (proposal §9 G1–S2). Stop rule unchanged.

## Deviations

Any deviation (source failures, compute limits) is appended here with date
and reason; affected analyses are relabelled exploratory.
