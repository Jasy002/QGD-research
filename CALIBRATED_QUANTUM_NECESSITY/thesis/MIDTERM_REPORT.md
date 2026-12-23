# Midterm Thesis Progress Report

## Calibrated Quantum Necessity: A Decision-Level Frontier for Molecular Energy Ordering

**Author:** Jasmine Sultana (Roll VU/PG/100/25/40/05-IIIS-0010) · **Guide:** `[TBD]` · **Department/Institute:** Department of Computer Science, Vidyasagar University
**Stage:** MTech midterm (Stage 1 of the refined research proposal)
**Companion artefacts:** `../PROTOCOL.md` (frozen protocol) ·
`../docs/G0_POSITIONING_DOSSIER.md` · `../census/` (dataset, scripts, results) ·
`../../output-final_aristotle/RequestProject/AdvantageEligibility.lean` ·
`../GATE_LOG.md`

> Front-matter fields above are placeholders from `../INPUTS.md`; they are the
> only author-supplied items outstanding. No scientific value in this report
> depends on them.

---

## Abstract

Molecular screening decisions depend on the *sign* of an energy gap, not on
chemical accuracy of the energies themselves. A cheap method settles a decision
only when its error bound is smaller than the decision margin; otherwise an
expensive reference calculation must be invoked. This thesis replaces the
baseline-relative question "does a quantum method beat a weak classical
baseline?" with the state-of-the-art (SOTA)-relative question: **is there any
molecular energy-ordering decision that a quantum estimator can certify at a
calibrated error level while the best available classical method cannot?**

Stage 1 (this midterm) (i) formalizes the *advantage-eligible set*
`A* = {d : 2·b̂ < |g_d| ≤ 2·b_d^SOTA}`, proving the identification
band `A*_lo ⊆ A* ⊆ A*_hi` with sharpness counterexamples, monotonicity in both
error floors, and the floor-ordering necessity `b̂ < b_d^SOTA`; and
(ii) runs a calibrated census of the eligible fraction `phi` on the pilot
Track-A population (20 molecular decisions with exact FCI/cc-pVDZ reference
gaps, classical CASCI(k_Q) quantum-model answers, and computed classical
comparators), under a protocol frozen before the census computation.

**Result.** The quantum (CASCI(k_Q)) floor is far above the classical floors
(full-sample cov0.95: quantum 6.65 kcal/mol vs NEVPT2 2.16, CCSD(T) 2.75).
Under the primary analysis (leave-one-out conformal floors, coverage 0.95,
NEVPT2 comparator) and every pre-registered sensitivity (coverage 0.90,
CCSD(T) comparator, 200 nested resplits, family leave-one-out),
**A*_lo = A* = A*_hi = ∅ (0/20), phi_lo = phi_hi = 0 with two-sided 95%
Clopper–Pearson upper bound 0.168** (one-sided upper bound 0.139). By the
formal floor-ordering theorem, SOTA-relative quantum advantage is excluded
in this population by the floor ordering alone. Leave-one-out quantum-floor
coverage is 0.95 (95% CP interval [0.75, 1.00]), but family transfer is
asymmetric (hydride→diatomic 1.00, diatomic→hydride 0.64 at cov0.90), so the
floor is *empirically* calibrated per population, not distribution-free.
Stage 1 therefore concludes with a SOTA-relative boundary result, exactly
the outcome the proposal identifies as publishable when Gate S0 fires.
Aim 3 (hardware superiority demonstration) is not attempted: no quantum
hardware resource is available (Gate S1).

**Keywords:** quantum computational chemistry; decision-level certification;
split conformal prediction; active-space error floor; matched controls;
formal decision theory; best-arm identification.

---

## 1. Introduction and problem statement

### 1.1 Decisions, not energies

In computational chemistry screening — isomer ordering, spin-state ordering,
top-k candidate selection — the downstream action depends on the sign or
rank of an energy gap `g_d = E_i − E_k`, not on the energies themselves to
chemical accuracy. A calculation is needed only when the cheaper method's
uncertainty could change that sign. Two error sources must be kept separate
(proposal §6, pilot Part IX):

- **Statistical/precision error** (e.g. finite-shot phase estimation), which
  more shots reduce; and
- **Systematic/model error** (e.g. active-space truncation: exact solution of
  a CASCI(k) Hamiltonian still differs from the full FCI answer), which more
  shots *never* reduce.

### 1.2 Research questions (proposal §0)

- **RQ1 (screen, always feasible).** Using published/computed SOTA classical
  results and a calibrated quantum active-space error floor, what fraction of
  decisions are *advantage-eligible* — certifiable by quantum but not by SOTA
  classical at the same error guarantee — with confidence intervals?
- **RQ2 (formal).** Can the advantage-eligible set be characterized exactly,
  with monotonicity in both error floors and sharpness counterexamples?
- **RQ3 (gated).** Only if RQ1 is positive *and* external quantum resources
  exist: does quantum refinement beat SOTA classical at equal error (lower
  cost) or equal cost (lower error) under full cost accounting?

Both RQ1 outcomes are publishable (proposal §0): a positive eligible fraction
motivates RQ3; an empty fraction is a stronger boundary statement than any
weak-baseline comparison.

### 1.3 Why a new estimand is needed

Prior project work established (i) a QGD-Δ matched-control study with *no*
quantum-specific gain over its mean-field control (352 vs 358 certified
pairs, p = 0.62; classical learners 505–615), (ii) a machine-checked (supplementary verification)
decision-layer theory (DRQR) with a bias-floor impossibility, and (iii) a
QPE-floor pilot finding 0/20 quantum-only decisions with the quantum floor
≈3× the classical floors. None of these compares against *best-available*
classical methods at the decision level with a calibrated floor and
confidence intervals. That gap is this thesis.

---

## 2. Literature survey and positioning (proposal §4; Gate G0)

Full dossier: `../docs/G0_POSITIONING_DOSSIER.md`; rigorous review:
`../docs/LITERATURE_REVIEW.md` (14 logged queries, 517 arXiv hits screened
top-10, 38 seeds bibliographically verified 37/38, **30 full texts
targeted-read** with per-source evidence tiers and locators). G0 status
remains **PROVISIONAL** only for Scholar/Scopus/WoS/patents (not searched)
and three bandit-proceedings full texts (META tier, used for existence
only — no quantitative claim in this report depends on a META source).

| Prior work | Establishes | Does not establish (supplied here) |
|---|---|---|
| Lee et al. 2023 (Nat Commun) | No evidence found for exponential quantum advantage in ground-state energies | Decision-level, SOTA-relative eligible set with calibrated floor + CIs |
| Chan 2024 | Classification of advantage avenues | Finite-sample floor calibration; SOTA-relative estimand |
| Goings et al. 2022 (P450 Cpd I) | Single-system boundary: 0.02 kcal/mol gap unresolvable; "precision cannot beat model error" | Multi-decision census; formal identification band |
| Legeza/Hosseini/Oh 2026; Bowles 2024 | Moving classical boundary (DMRG/iQCC); QML benchmarking pitfalls | One error guarantee applied to both quantum floor and SOTA bound |
| Danaci 2026; Matsuura & Johri 2026 | QML advantage requires quantum data / matched-baseline wins | Unrestricted-SOTA comparator (here, not a matched baseline) |

**Honest novelty statement.** New formal object and formulation (the
interval-identified advantage-eligible set vs SOTA) plus a calibrated census;
algorithmic novelty low; no new statistical theorem claimed. Prohibited
wording: "first", "novel method", "quantum advantage achieved", "outperforms
SOTA", "validated on hardware" (proposal §4).

---

## 3. Formal model (proposal §6)

- **Decisions** `D = {d}`; signed reference gap `g_d`, margin `m_d = |g_d|`.
  Correctness = `sign(estimate) = sign(g_d)`, relative to the stated
  reference (here frozen-core FCI/cc-pVDZ for Track A).
- **Quantum floor** `b̂`: split-conformal bound on active-space model error
  `e_d = |g_d^AS − g_d|` (ideal QPE returns the exact active-space answer —
  favourable to the quantum side, since those orbitals are themselves a
  large classical computation).
- **SOTA bound** `b_d^SOTA`: best-available classical method's error bound
  for the same decision (primary comparator NEVPT2(k_C); sensitivity CCSD(T)).
- **Advantage-eligible set** `A* = {d : 2·b̂ < m_d ≤ 2·b_d^SOTA}`.
- **Identification band** (only `ĝ_d`, a classical estimate of the signed
  gap with bound `b_d^est`, is observable):
  `A*_lo = {d : 2b̂ < |ĝ_d| − b^est_d, |ĝ_d| + b^est_d ≤ 2·b_d^SOTA}`,
  `A*_hi = {d : 2b̂ < |ĝ_d| + b^est_d, |ĝ_d| − b^est_d ≤ 2·b_d^SOTA}`.
- **Assumptions A1–A7** (proposal §6.2) are labelled, not proved:
  reference-relativity, exchangeability of calibration/deployment decisions,
  validity/comparability of SOTA bounds, sub-Gaussian shot model, anytime
  stopping risk budget, no cross-decision cancellation assumed.

### 3.1 The SES screening algorithm (proposal §6.4, offline form)

```
Input : decisions D; quantum calibration errors; SOTA bounds {bS_d};
        estimation bounds {best_d}; delta; resource flag R
Output: per-decision states; phi_lo, phi_hi with intervals; gate verdicts
1. CALIBRATE  bhat_d <- ceil((n+1)(1-delta))-th smallest |quantum error|
              (leave-one-out in the Track-A census; Protocol §3)
2. FORM BANDS A*_lo, A*_hi from the classical estimates gS_d
3.CHECK P7   if bhat >= bS_d for all d: A* = empty by theorem; report phi
              upper bounds and stop (expected Stage-1 path)
4. CERTIFY    (only if step 3 passes somewhere) refine sure candidates by
              QPE until |gQ_hat| > bhat + sqrt(kappa*c/N) with sign agreement;
              else UNRESOLVED  [pilot adaptive-QPE emulation; vacuous here]
5. AUDIT      empirical coverage, nested resplits, sensitivity to the
              comparator and coverage level; log deviations
6. GATE       phi_lo lower bound > 0 and R = true -> prepare Aim 3;
              otherwise conclude with the Stage-1 boundary result
```

Steps 1–3 and 5–6 are implemented in `census/scripts/census.py`; step 4 is
the pilot's adaptive-QPE emulation (separate scripts) and is vacuous in the
census because step 3 already empties the set. DRQR-S (prior decision theory) is the
related allocation algorithm under biased multi-fidelity evidence, not the
SES screen itself.

---

## 4. Aim 1 — Formal theory (proposal \u00a78.1 WP1; Gate G1)

All results are per-decision: floors may depend on d (bhat_d, bS_d, best_d), and every
argument is pointwise, so the population (set) forms follow by quantification over d.
Proofs are given in full conventional mathematical form below. Independent mechanized
verification of these statements (Lean 4 development, CI build and axiom audit) is
recorded in the supplementary code and `../GATE_LOG.md` (Gate G1 PASS); it is a check on
the proofs, not a substitute for them.

**Theorem 1 (Band inclusions).** *If |gh_d \u2212 g_d| \u2264 best_d for every decision, then
A*_lo \u2286 A* \u2286 A*_hi, where A* = {d : 2bhat_d < m_d \u2264 2bS_d} and A*_lo, A*_hi are as in \u00a73.*
*Proof.* By the reverse triangle inequality,
||gh_d| \u2212 |g_d|| \u2264 |gh_d \u2212 g_d| \u2264 best_d, so |gh_d| \u2212 best_d \u2264 m_d \u2264 |gh_d| + best_d.
If d \u2208 A*_lo then 2bhat_d < |gh_d| \u2212 best_d \u2264 m_d and m_d \u2264 |gh_d| + best_d \u2264 2bS_d, so
d \u2208 A*. If d \u2208 A* then 2bhat_d < m_d \u2264 |gh_d| + best_d and
|gh_d| \u2212 best_d \u2264 m_d \u2264 2bS_d, so d \u2208 A*_hi. \u220e

**Proposition 2 (Sharpness and tightness).** *Both inclusions in Theorem 1 can be strict,
and all three sets coincide when best_d = 0 and gh_d = g_d.*
*Proof.* Lower strictness: g = 10, gh = 9, best = 1, bhat = 4, bS = 6 gives
8 < 10 \u2264 12 (eligible) but 8 < 9 \u2212 1 fails (not surely eligible), while the possibly
conditions hold. Upper strictness: g = 7, gh = 10, best = 3, bhat = 4, bS = 6 gives
possibly eligible (8 < 13, 10 \u2212 3 \u2264 12) but not eligible (8 < 7 fails), with
|gh \u2212 g| \u2264 best in both cases. At best = 0, gh = g the three defining conditions are
identical, so A*_lo = A* = A*_hi. Hence no inclusion can be strengthened without extra
assumptions. \u220e

**Theorem 3 (Monotonicity and ladder nesting).** *A* is decreasing in bhat and increasing
in bS_d. Consequently, for a ladder of classical bounds bS^(k) with
bS^(k)_d \u2264 bS^(k+1)_d for all d, A*(bS^(k)) \u2286 A*(bS^(k+1)) for all k, and by induction
A*(bS^(j)) \u2286 A*(bS^(k)) whenever j \u2264 k.*
*Proof.* Both defining inequalities are monotone in their respective bound; set inclusion is
pointwise. Ladder nesting is one-step monotonicity iterated along the chain. \u220e

**Theorem 4 (Floor ordering).** *If d \u2208 A* then bhat_d < bS_d. Hence if bS_d \u2264 bhat_d for
every d, then A* = \u2205, regardless of shot count or estimator quality.*
*Proof.* d \u2208 A* gives 2bhat_d < m_d \u2264 2bS_d, whence bhat_d < bS_d; the emptiness
statement is the contrapositive over the population. \u220e

**Corollary 5.** *A* \u2260 \u2205 implies exists d with bhat_d < bS_d.* *Proof.* Contrapositive of
Theorem 4. \u220e

**Theorem 6 (SES stop-rule necessity).** *Let gq be the quantum-model value, gh an estimate
with |gh \u2212 gq| \u2264 w (shot radius w \u2265 0 in the bound). If the stop rule
bhat + w < |gh| fires, then bhat < |gq|. Contrapositively, if |gq| \u2264 bhat the stop rule
never fires, for any w: shot refinement shrinks w but cannot beat the floor.*
*Proof.* |gh| \u2212 |gq| \u2264 |gh \u2212 gq| \u2264 w (reverse triangle), so
bhat + w < |gh| \u2264 |gq| + w, giving bhat < |gq|. \u220e

**Proposition 7 (Pair decisions are top-1 decisions).** *For two candidates with score
intervals [lo_i, hi_i] (scores \u03bc_i = \u2212E_i), candidate 0 is decision-relevant
(ambiguous: neither certifiably top-1 nor certifiably not top-1) iff
lo_0 < hi_1 and lo_1 \u2264 hi_0. Hence the pair ordering is settled iff
hi_1 \u2264 lo_0 (0 certainly first) or hi_0 < lo_1 (0 certainly second); boundary ties
remain ambiguous.*
*Proof.* With only one other candidate, "certifiably top-1" fails iff some compatible
score vector puts candidate 1 strictly above 0, i.e. iff lo_0 < hi_1; "certifiably not
top-1" holds iff hi_0 < lo_1. Ambiguity is the conjunction of the two failures, giving
the stated inequalities; negating gives the settled form. \u220e

**Cited classical results (used by statement, with hypotheses).**
(i) *Bias-floor converse:* if |gq| \u2264 bhat then admissible truths of both signs exist
within the floor, so no procedure can certify the sign for all admissible truths at
that level (endpoint witnesses gq \u00b1 bhat). (ii) *Split-conformal coverage:* under
exchangeability, the ceil((n+1)(1\u2212\u03b4))-th smallest calibration score gives marginal
coverage \u2265 1\u2212\u03b4; group-conditional (Mondrian) validity requires per-group calibration.
(iii) *DRQR-S cost bound:* under a homogeneous fidelity ladder and the good coverage
event, each candidate costs at most B_0 + 4\u00b7levelCost with three-state anytime
soundness (prior DRQR theory, Ch. 3 references). (iv) *Shift impossibility:* without
exchangeability (or a bounded density ratio), distribution-free coverage can collapse
to zero, and the Bonferroni bound is tight. Exchangeability/calibration validity is
assumed by (ii) and tested empirically in Aim 2.

*Verification note.* These statements and proofs were independently mechanized
(supplementary Lean development; CI build and axiom audit in `../GATE_LOG.md`, Gate G1
PASS). The mechanization checks the arguments above; the mathematical content of this
chapter is self-contained without it.

---

## 5. Aim 2 — Calibrated census: methodology (proposal §7.2, §8.2–8.3)

Frozen in `../PROTOCOL.md` before census computation (deviation logged
there: leave-one-out floors instead of a single split, because n = 20 at
δ = 0.05 would give an infinite split floor).

- **Primary population:** Track A — 20 small-molecule decisions (spin-state,
  barrier, competing-state) with exact frozen-core FCI/cc-pVDZ gaps,
  CASCI(k_Q) quantum answers (k_Q = 2·k_C orbitals), and computed classical
  gaps (HF/MP2/CCSD(T)/NEVPT2(k_C)), all reused frozen from the pilot
  (`census/data/census_trackA.csv`, SHA-256 manifest in `census/data/`).
  Basis-set error is excluded by construction (same-basis FCI truth) — a
  stated limitation.
- **Secondary (no φ):** SSE17 (17 transition-metal spin-state decisions,
  published reference + 11 method deviations) and Track C (3 published case
  studies). They have no quantum-active-space errors, hence cannot enter φ;
  reported only for classical-floor context (`census/data/census_*_secondary.csv`).
- **Primary analysis:** LOO conformal floors (coverage 0.95) for quantum and
  NEVPT2; per-decision flags; φ_lo/φ_hi with two-sided 95%
  Clopper–Pearson intervals (bootstrap supplementary); nested resplits and
  family leave-one-out as labelled exploratory analyses. Stdlib-only,
  seeded (20261221) scripts: `census/scripts/build_dataset.py`,
  `census.py`, `make_figures.py`.

---

## 6. Preliminary work and census results

### 6.1 Preliminary evidence (proposal §5 assets)

- **QGD-Δ matched-control study:** pipeline gain over its baseline (+65
  certified pairs, Holm p = 4.4×10⁻⁶) with *no* quantum-specific attribution
  (mean-field 358 vs 352, p = 0.62; classical learners exceed both). Motivates
  comparing against strong classical methods, not weak baselines.
- **DRQR decision theory:** decision-relevance = ambiguity, bias-floor
  impossibility, anytime soundness, per-candidate cost bounds — all
  machine-checked in the existing corpus (supplementary verification; Chapter 4 reuses these statements).
- **QPE-floor pilot (Track A/B/C):** adaptive QPE settles 14/20, classical
  ladder settles 16/20, **quantum-only = 0/20 in the main analysis and in
  49/54 sensitivity variants**; enlarging the active space does not lower the
  typical model error (median |err| 1.84 → 2.05 → 2.83 for k_C/k_M/k_Q),
  while a classical NEVPT2 correction on the smaller space achieves median
  0.88 kcal/mol. Kill criteria KC2/KC3/KC6 fired in the pilot.

### 6.2 Census results (Stage-1 primary, Track A)

Full-sample conformal floors (kcal/mol; pilot cross-check values reproduced
exactly by `census.py` assertions):

| Method | cov 0.90 floor | cov 0.95 floor |
|---|---|---|
| CASCI(k_Q) (quantum model) | 5.31 | 6.65 |
| NEVPT2(k_C) (SOTA comparator) | 1.79 | 2.16 |
| CCSD(T) (sensitivity) | 1.45 | 2.75 |

![Floors](../census/figures/fig_floors.svg)

| Analysis | A*_lo | A* | A*_hi | φ_lo (95% CP) |
|---|---|---|---|---|
| **Primary** LOO cov0.95, NEVPT2 (n=20) | **0** | **0** | **0** | 0.000 [0, 0.168] |
| Sensitivity cov0.90, NEVPT2 | 0 | 0 | 0 | 0.000 [0, 0.168] |
| Sensitivity cov0.95, CCSD(T) (n=19) | 0 | 0 | 0 | 0.000 [0, 0.176] |
| 200 nested resplits (cov0.90) | 0 in all reps | 0 | 0 in all reps | mean eval coverage 0.933 |
| Family leave-one-out (×4) | 0 | 0 | 0 | — |
| Mondrian exploratory (per-superfamily LOO cov0.90 floors) | 0 | 0 | 0 | hydride/hydride coverage 0.909, diatomic 1.000 |
| SSE17 secondary (classical only, n=17) | — | — | — | no φ (no quantum errors); cov0.90 floors CCSD(T) 3.50, CASPT2 7.30 kcal/mol; margins 3.0–74.5 |
| Quantum-model sensitivity (CASSCF_C / CASSCF_M / NEVPT2_Q quantum floors) | 0 | 0 | 0 | n=20/20/11; even NEVPT2-corrected quantum model empty |
| Floor scaling (bhat × λ, λ ∈ {0.25…2}) | 0 | 0 | 0 | even λ=0.25 (floor 1.66) empty: no margins in (1.13, 6.02) gap band |

![Margins vs floors](../census/figures/fig_margins_decisions.svg)

- **Coverage (H2).** LOO quantum-floor coverage 0.95 at cov0.95
  (CP95 [0.75, 1.00] — the proposal's "lower bound ≥ 0.95" criterion is
  unattainable at n = 20 even at 20/20, logged in the protocol).
  Family transfer at cov0.90 is asymmetric: hydride→diatomic 1.00
  (floor 6.65), diatomic→hydride **0.64** (floor 4.94). The floor is
  therefore population-specific; no distribution-free claim is made (Gate G2:
  partial — see §7).
- **Eligibility (H5/S0).** `phi_lo = phi_hi = 0`. One-sided 95% upper bound
  0.139 at n = 20 (proposal's <5% stop threshold needs n ≥ 59 — recorded as
  a sample-size limitation, not hidden). Mechanistically, P7 already
  forces emptiness whenever the (uniform) `bS ≤ bhat`, which holds here by
  a factor ≈3; the census confirms no per-decision loophole (even the
  possibly-eligible band A*_hi is empty in every analysis).
- **Shot-precision budget (exploratory, pilot emulation integrated).**
  Census ε_needed per energy (cov0.95 floors) classifies 7/20 decisions
  floor-limited vs the pilot's 6/20 at cov0.90 — the extra case is D11,
  whose pilot certification rests on favourable model error (Part IX).
  Mean |Δε| vs pilot ε_required is 0.61 kcal/mol (coverage-level effect,
  not a discrepancy); emulated P(certified)/P(wrong vs FCI) per decision
  are in `census_results.json:epsilon_budget_exploratory`.
- **Robustness of the floor itself (exploratory).** Bootstrap of the 20
  quantum errors puts the cov0.95 floor at median 6.65 [2.5%, 97.5%] =
  [4.95, 6.65]; LOO floors range [5.31, 6.65] (single-decision influence
  bounded). Scaling the primary floor down to ×0.25 still yields an empty
  eligible set, because Track-A margins have a gap between 1.13 and
  6.02 kcal/mol — the boundary conclusion is not a knife-edge artifact
  of the floor estimate.
- **Ideal-sampling probe (exploratory, hunt2).** Emulating quantum determinant
  sampling from exact CASCI(k_Q) probabilities on D09/D10 (BH, AlH): top-200
  subspace + Epstein-Nesbet PT2 recovers exact CASCI gaps to <=0.013 kcal/mol
  per state (shot-sampled 20k: <=0.086), yet gap errors vs FCI remain
  -4.93/-3.60 kcal/mol against NEVPT2_C +0.54/-0.45 and CCSD(T) +0.14/-0.08.
  Sampling within the active space is not the bottleneck; the outside-space
  correlation floor is (`journal/hunt2/README.md`, `sqd_probe_results.json`).
- **Band validity (empirical check of H1 assumptions).**
  `A*_lo ⊆ A* ⊆ A*_hi` verified per decision in all analyses.

### 6.3 Interpretation

In this population, every decision the classical ladder cannot settle is
also one the quantum floor cannot settle, because the binding constraint is
missing dynamic correlation outside the active space, not shot precision.
Adding a classical dynamic-correlation correction (NEVPT2 on quantum
RDMs) would move the floor to the classical correction — at which point the
quantum device no longer sets the decision boundary (pilot Part IX). The
Stage-1 contribution is the formal SOTA-relative boundary (Ch. 4) plus this
calibrated census: a reusable template that separates "beats a baseline"
from "could matter against the best classical method," with exact
interval estimates either way.

---

## 7. Gates, risks, and discussion (proposal §9, §12)

| Gate | Criterion | Midterm verdict (evidence in `../GATE_LOG.md`) |
|---|---|---|
| G0 prior art | No direct precedent; full-text review | **PROVISIONAL** — dossier done; Scholar/Scopus/WoS/patents + 5 full-text reads outstanding |
| G1 formal | T1–T7 build, no `sorry`, axiom audit | See GATE_LOG (CI run recorded there) |
| G2 calibration | Coverage ≥ nominal under resplits | **PARTIAL** — LOO coverage 0.95; diatomic→hydride transfer 0.64; Mondrian bands underpowered at n=20 |
| S0 eligibility | Lower 95% bound on φ_lo > 0 | **FIRES (negative)** — φ_lo = 0, upper bounds reported; Stage 2 (Aim 3) stopped |
| S1 resources | QPU/HPC access for Aim 3 | **FAIL by design** — no resource assumed (§11); resource-requirement note instead |
| S2 superiority | H4 ratio < 1 excluding 1 | Not attempted (S0/S1) |

**Risks carried forward** (proposal §12): SOTA bounds comparability
(mitigated by derivation logging + sensitivity); hand-picked Track-A set
(exchangeability unproven — family diagnostics reported); small n (bounds,
not point claims); P2/P3 proof risk (retired by the mechanized verification);
compute ceiling respected (≤14 orbitals, frozen pilot states reused,
stdlib census).

---

## 8. Remaining work and schedule (proposal §10, adapted)

| Milestone | Status at midterm | Remaining |
|---|---|---|
| M1 Positioning dossier (G0) | Provisional dossier written | 5 full-text reads; Scholar/Scopus/WoS/patent search via institute library |
| M2 Protocol frozen | **Done** (`PROTOCOL.md`, commit-timestamped) | — |
| M3 Formal theory + verification (G1) | Proofs written; mechanized check green (GATE_LOG) | Keep verification green |
| M4 Frozen dataset | **Done** v1 (Track A primary; SSE17/Track C secondary) | Expand toward ≤60 decisions *only* where quantum active-space answers are computable/published; log derivations |
| M5 Census (G2, S0) | **Done on Track A** (primary + sensitivities) | Re-run unchanged protocol on any expanded population; Mondrian analysis if n allows |
| M6 Eligibility outcome / resource note | Boundary result established; S1 note in §7 | One-page Aim-3 resource-requirement note as standalone artefact |
| M7 Manuscript + package | This midterm report (draft) | Final-period: journal-format manuscript from this report, self-contained reproduction package, institute template applied |

### 8.1 Next direction: beyond the active-space floor

The negative Stage-1 result is a pivot, not an endpoint. Theorem 4 (Ch. 4) proves
eligibility requires bhat < bSOTA; active-space QPE fails this inequality
structurally, because its floor is the missing dynamic correlation that classical
perturbation theory handles better. The formulated next direction searches where
the inequality can hold:

- **Extended SES screen (theory).** Decompose a full-Hamiltonian QPE floor as
  b_QPE = b_basis + b_stat + b_alg (no truncation term) and add a cost inequality
  (classical exact treatment infeasible; quantum cost competitive). The Stage-1
  band/monotonicity/floor-ordering arguments carry over verbatim with the extended
  floor definition.
- **Literature/resource census.** Extract (margin, classical bound + cost,
  quantum cost estimate) per problem from the Bellonzi/von Burg/Goings problem
  sets and apply the extended screen; report candidate classes or confined
  emptiness over that scope.
- **Hybrid calibration.** On small TM selectivity/spin decisions where exact
  active-space answers are classically computable, calibrate SQD-TCC-style
  correction floors versus CASPT2 floors at equal active space (emulated; the
  Lin et al. regime where CASCI is infeasible at production sizes).
- **Gate.** Hardware demonstration only if a class passes the extended screen
  and the hybrid calibration. Kill criteria, pre-registered: empty screen over
  the extracted literature scope, or correction floor >= CASPT2 floor at equal
  active space, stops the line with a boundary publication.

**Hunt v1 (2026-12-21, `../journal/hunt/HUNT.md` + `hunt_candidates.csv`).**
Applying the extended screen to 11 literature decision classes with printed
margins/bounds: SSE17 adiabatic spin gaps A1/A7/A8/A9 (margins 3.0-4.2,
bS = CCSD(T) cov0.90 floor 3.50) pass the inequality only under a
statistical-only full-QPE floor (2*1.26 < margin <= 7.0); A2 (margin 6.9)
also passes with a +basis floor of 2.5; none pass once basis error reaches
3.5 or the cost gate (full-Hamiltonian QPE at TM-complex size) is applied.
Cpd I doublet-quartet (margin 0.02, DMRG Table V bound 0.3) and Ti
selectivity (sign agreed by all methods; SQD spread 6.35 kcal/mol vs
TCC(T) 1.73 over 20-30 orbitals) fail eligibility; Bellonzi/von Burg/Fe4S4
rows are INSUFFICIENT-DATA in main texts (supplement extraction is hunt v2).
The advantage region is therefore located mathematically (TM adiabatic spin
gaps, basis-error-sensitive) but is not yet practical at any screened cost.

**Route X quantum-data probe (hunt2, 2026-12-23).** In the quantum-native
data regime a genuine separation is measurable: estimating GHZ fidelity to
+/-0.05 needs a constant 2,654 coherent swap-test copies (n-independent;
1 copy at F=1) versus Pauli-shadow samples growing from 10,037 (n=4) to
251,388 (n=12) for GHZ- unknowns — a 95x ratio at n=12, Cirq-validated
(swap acceptance 0.492 vs theory 0.5). Coherent advantage exists where the
data itself is quantum; it does not transfer to classical molecular data
with active-space floors (hunt1). Scope tightening (DFE comparison): for this
known-target task, optimal direct fidelity estimation ties the coherent test
exactly (Var = 1-F^2 both), so the 95x figure is scoped to the uniform-shadow
baseline; separations against any measure-first strategy require
unknown-state learning tasks (Danaci et al.). See `../journal/hunt2/README.md`.

Candidate classes where bhat < bSOTA is not ruled out a priori: large-active-space
TM spin-state gaps past classical exact reach, catalytic-cycle intermediate
orderings at full-Hamiltonian QPE scale, and frontier instances (Fe4S4-class)
where classical cost is bond-dimension-bound. Quantum-data tasks (Danaci et al.)
are a distinct regime and are not claimed here.

**Facilities (§11):** Stage 1 needs only a modest machine (≤8 cores, ≤16 GB);
all computation here reused frozen pilot outputs. No QPU/HPC is assumed or
requested in Stage 1.

**Data management (§13):** protocol timestamped before census computation;
frozen CSVs with SHA-256 manifest; seeded stdlib scripts regenerate every
table/figure; historical pilot values labelled; no pooling across setups;
deviations logged in `PROTOCOL.md` §9. AI-assisted support disclosed here;
all scientific claims trace to stored evidence files cited per chapter.

---

## References (proposal §15; verification status in G0 dossier)

1. Lee S. et al. *Nat Commun* 14, 1952 (2023). · 2. Chan G. K.-L. arXiv:2407.11235 (2024).
3. Goings et al. arXiv:2202.01244 (PNAS 2022). · 4. Legeza et al. arXiv:2603.28648; Hosseini Jenab et al. arXiv:2603.08883; Oh et al. arXiv:2604.26813 (2026).
5. Bowles J. et al. arXiv:2403.07059 (2024). · 6. Danaci O. et al. arXiv:2605.21346 (2026).
7. Matsuura S. & Johri S. arXiv:2609.03220 (2026). · 8. Hafid A. et al. arXiv:2504.12893 (2025).
9. Project documents: `REPORT.md`; `STAGE2.md`; `STAGE3.md`;
`analysis/BREAKTHROUGH/BREAKTHROUGH_RESEARCH_BLUEPRINT.md`;
`analysis/PILOT_QPE_FLOOR/PILOT_REPORT.md`;
`analysis/FINAL_BOTTLENECK_DISCOVERY/FINAL_DECISION.md`; `THEOREM_MAP.md`;
`../PROTOCOL.md`; `../census/results/census_results.json`.

*Quantum disclaimer (carried from project canon): the quantum features/answers
in Stage 1 are computed exactly on a classical computer (emulated ideal QPE
on active-space Hamiltonians); no quantum hardware experiment was performed
and no claim of quantum computational advantage is made.*
