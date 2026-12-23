# CQN Stage-1 protocol (frozen before census computation)

**Status:** FROZEN at this commit. The git commit timestamp is the external
timestamp. Any later change must be logged in §9 (Deviations) with date+reason;
results computed under a changed rule are labelled exploratory.
**Source proposal:** `output-final_aristotle/REFINED_RESEARCH_PROPOSAL.md`
(§6 model, §7 hypotheses/stats plan, §8 work packages, §9 gates, Appendix B).
**Honest disclosure:** the PILOT_QPE_FLOOR outcomes (summary level) were known
to the author before this freeze. This is therefore a *re-analysis protocol
for the census estimands*, not a pristine pre-registration. The census
(`A*_lo/A*/A*_hi`, `phi_lo/phi_hi` under the floors below) had not been
computed at freeze time.

## 1. Claims and negations

| ID | Claim | Negation / failure action |
|---|---|---|
| H1 (formal) | `A*_lo ⊆ A* ⊆ A*_hi`, both inclusions sharp | Lean build fails -> narrow claim (Gate G1) |
| H3 (formal) | `A*` monotone in both floors; eligibility implies `bhat < bS` (P7) | As H1 |
| H2 (statistical) | Calibrated floor coverage ≥ 1−δ | Report coverage + CP interval; Gate G2 downgrades "calibrated" wording |
| H5 (primary statistical) | `phi_lo > 0` (surely-eligible decisions exist) | Report upper bound; Gate S0 fires, publish boundary result |
| H6 (exploratory) | Mondrian per-family-band coverage ≥ 1−δ | Exploratory only; n too small for confirmatory claim |
| H4 (gated) | Quantum beats SOTA at equal error/cost | **Not attempted in Stage 1** (Gate S1: no QPU/HPC resource) |

## 2. Endpoint and estimands (primary)

- **Unit:** one molecular decision (Track A id D01–D20).
- **True margin:** `m_d = |g_d|`, `g_d` = frozen-core FCI/cc-pVDZ signed gap
  (pilot Track A, computed earlier; reused frozen, not recomputed here).
- **Quantum estimate:** CASCI(k_Q) signed gap (exact active-space answer);
  error `eQ_d = |gQ_d − g_d|`.
- **SOTA classical comparator (primary):** NEVPT2(k_C) signed gap;
  error `eS_d = |gS_d − g_d|`. Sensitivity: CCSD(T) (D08 missing there).
- **Floors (primary, δ = 0.05):** leave-one-out split-conformal per decision,
  pilot rule `ceil((n+1)(1−δ))`-th smallest |error| of the *other* 19:
  `bhat_d` from quantum errors, `bS_d` from comparator errors,
  estimation bound `best_d := bS_d`.
- **Flags per decision:**
  - `A*`: `2·bhat_d < m_d ≤ 2·bS_d`
  - `A*_lo`: `2·bhat_d < |gS_d| − best_d` and `|gS_d| + best_d ≤ 2·bS_d`
  - `A*_hi`: `2·bhat_d < |gS_d| + best_d` and `|gS_d| − best_d ≤ 2·bS_d`
- **Estimands:** `phi_lo = |A*_lo|/20`, `phi_hi = |A*_hi|/20`, each with a
  two-sided 95% Clopper–Pearson interval (primary) and a 20,000-resample
  decision-bootstrap percentile interval (supplementary, seed 20261221).
- **H5 test:** exact sign-flip degenerates when all flags are 0 (p = 1 by
  convention, reported as such); the CP upper bound is the operative S0
  quantity. Holm over {H2, H5} has no effect at these degenerate values and
  is reported for completeness.

## 3. Deviation from proposal §8.3 (logged at freeze, before computation)

Proposal specifies a single split-conformal calibration set (n ≤ 30–50)
with held-out decisions. With only 20 Track-A decisions, a 10/10 split at
δ = 0.05 gives `ceil(11·0.95) = 11 > 10`, i.e. an infinite floor (pilot
`conformal_floor` convention). **Primary analysis therefore uses
leave-one-out floors** (each decision held out of its own floor), matching
the pilot's Track-A floor methodology. Random-split analyses are
exploratory (see §5). This deviation is a direct consequence of the
available n and is not chosen after seeing census outcomes.

## 4. Population, exclusions, no pooling

- Primary population: Track A, 20 decisions (ids in
  `census/data/census_trackA.csv`). No zero-gap exclusions arise.
- SSE17 (17) and Track C (3) have **no quantum-active-space errors**, so they
  cannot enter φ. They are reported secondarily (classical floors/margins
  vs the Track-A quantum floor, explicitly cross-population).
- Distinct finite-shot setups from earlier stages are never pooled (§7.2.7).
- Decisions are a curated, non-random set: exchangeability is an assumption
  (A2/A4), tested only via family-transfer diagnostics, not established.

## 5. Exploratory analyses (labelled, not confirmatory)

1. Coverage 0.90 floors (pilot-comparable) instead of 0.95.
2. Comparator = CCSD(T) instead of NEVPT2(k_C) (n = 19, D08 excluded).
3. 200 stratified nested resplits (15 calibration / 5 evaluation, strata =
   hydride families XH2+XH vs diatomic A2+AB, seed 20261221), coverage-0.90
   floors; distributions of coverage and φ flags.
4. Family leave-one-out (drop XH2 / XH / A2 / AB).
5. Full-sample (non-LOO) floors — leakage-labelled sensitivity only.

## 6. Gates (proposal §9)

G0 prior art (dossier in `docs/G0_POSITIONING_DOSSIER.md`, expected
PROVISIONAL: Scholar/Scopus/WoS/patents not searched) → G1 Lean build in CI
(`.github/workflows/cqn-lean.yml`) → G2 calibration coverage → S0
eligibility (`phi_lo` lower bound + upper-bound size) → S1 resources (no
resource available: Aim 3 not attempted, resource note only).
Stop rule: no new direction invented after a gate fires.

Note on H2's proposal criterion (CP lower bound ≥ 0.95): at n = 20 even
20/20 coverage gives a 95% CP lower bound of 0.831, so the criterion as
written is unattainable in this population. It is retained verbatim;
coverage is reported with its interval and Gate G2 is assessed on the
point coverage + transfer diagnostics, with the mismatch logged here.

## 7. Reproducibility

Stdlib-only Python census (`census/scripts/census.py`, seeded). Frozen
inputs extracted from `analysis/PILOT_QPE_FLOOR/results/pilot_numbers.json`
by `census/scripts/build_dataset.py`; SHA-256 manifest in `census/data/`.
Rerunning both scripts must reproduce byte-identical outputs.

## 8. Seeds

Master seed 20261221 (bootstrap, resplits). No other randomness.

## 9. Deviations log

- 2026-12-21 (at freeze): LOO primary floors instead of single split
  (§3 above). No census outcomes had been computed at this point.
- 2026-12-21 (enhancement, same day): SSE17 secondary classical-floor
  recomputation and Mondrian (per-superfamily) cov0.90 analysis added as
  **exploratory/secondary** analyses after primary results were known.
  Primary estimands, floors, and flags are unchanged; nothing exploratory
  is promoted to confirmatory.
- 2026-12-21 (technical enhancement batch, exploratory): quantum-model
  sensitivity (CASSCF_C/M floors, NEVPT2_Q subset), calibration-floor
  bootstrap, and floor-scaling (x lambda) sensitivity added. Primary
  analysis unchanged; all additions labelled exploratory.
- 2026-12-21 (Tier-1/T6 batch, exploratory): pilot QPE-emulation epsilon
  budget integrated (eps_needed at cov0.95 LOO floors vs pilot cov0.90
  eps_required + emulated certification/wrong rates). Primary unchanged.
- 2026-12-21 (I/O portability, no numerical change): census scripts now write
  outputs with explicit `encoding="utf-8"` and `newline="\n"` (and census.py
  reconfigures stdout to UTF-8 for console printing). Before the fix,
  `Path.write_text` used the platform default (cp1252 on Windows), which
  crashed on `⊆` in tables.md, and translated line endings to CRLF. All
  computed values, floors and flags are unchanged; this only makes reruns
  byte-identical across platforms. The previously observed one-ULP
  difference in the stored `mean_abs_diff_eps_vs_pilot_cov90` is removed by
  using `math.fsum` (compensated summation, more accurate); no other value
  changes (see `Q1_PREP_PLAN.md` §6).
