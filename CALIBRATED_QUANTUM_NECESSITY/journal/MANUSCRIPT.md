# Calibrated Quantum Necessity: A Decision-Level Frontier for Molecular Energy Ordering

Jasmine Sultana · [co-authors TBD] · Department of Computer Science, Vidyasagar University · Corresponding author: [email TBD] · ORCID: [TBD]

## Abstract

Whether a quantum estimator can settle a molecular ordering that the best classical methods cannot is usually argued at the level of energies and asymptotic scaling. We recast the question at the level of decisions. For a signed energy gap with margin |g|, calibrated quantum floor bhat, and state-of-the-art classical bound bS, a decision is advantage-eligible exactly when 2bhat < |g| <= 2bS. We formalize this set, prove an identification band from classical estimates with sharpness counterexamples, monotonicity in both floors, and a floor-ordering theorem: eligibility requires bhat < bS, failing which the eligible set is empty regardless of shot count. We then estimate the eligible fraction on a calibrated census of 20 molecular decisions with exact FCI reference gaps, exact active-space (CASCI) quantum-model gaps, and computed classical comparators under a frozen protocol. The quantum floor (6.65 kcal/mol at 95% coverage) exceeds classical floors (2.16–2.75 kcal/mol) by about threefold; the eligible set and its identification band are empty under the primary analysis and all sensitivities (phi = 0, 95% upper bound 0.168). Leave-one-out floor coverage is 0.95 but fails to transfer across molecular families (0.64), delimiting calibration claims. In this population, decisions classical methods cannot settle are also those the quantum floor cannot settle. The formalization and census template are reusable whenever a decision class with bhat < bS is proposed.

**Keywords:** quantum computational chemistry; decision-level certification; conformal prediction; active-space error floor; best-arm identification; formal decision theory

## 1 Introduction

Molecular screening decisions — isomer ordering, spin-state ordering, top-k selection — depend on the sign of an energy gap, not on chemical accuracy in the energies themselves. An expensive reference calculation is needed only when a cheaper method's uncertainty could change that sign. Two error sources must be separated: statistical precision error, which more shots reduce, and systematic model error (for example active-space truncation: the exact answer inside an active space still differs from the full answer), which more shots never reduce.

This paper asks a state-of-the-art (SOTA)-relative question: *is there any molecular energy-ordering decision a quantum estimator can certify at a calibrated error level while the best available classical method cannot?* Three sub-questions follow. (RQ1, screen) What fraction of decisions are advantage-eligible, with confidence intervals? (RQ2, formal) Can the eligible set be characterized exactly, with monotonicity and sharpness? (RQ3, gated) Only if RQ1 is positive and quantum hardware resources exist, does quantum refinement beat SOTA at equal error or equal cost? Stage 1 of the underlying proposal addresses RQ1–RQ2; RQ3 is gated off here (no hardware resource is assumed).

Contributions: (i) a formal advantage-eligible set with an interval-identified band, proved, including sharpness counterexamples, monotonicity, and a floor-ordering necessity theorem (§3–4); (ii) a frozen-protocol calibrated census estimating the eligible fraction on 20 decisions with exact reference gaps (§5–6); (iii) a SOTA-relative boundary result: the eligible set is empty in this population because the quantum floor exceeds classical floors by about threefold, so eligibility fails by the floor-ordering theorem before any counting.

## 2 Related work

### 2.1 Advantage evidence at the energy level

Lee et al. (2023) reviewed evidence for exponential quantum advantage in ground-state quantum chemistry and found none: the structure that makes state preparation feasible also empowers classical heuristics, whose practical scaling they assess numerically. Chan (2024) classifies advantage avenues and conjectures classical-heuristic cost scaling. Both are energy-level analyses; neither asks which *decisions* need quantum resources.

### 2.2 Resource estimates and the dynamic-correlation floor

Fault-tolerant resource studies (von Burg et al., 2021; Bellonzi et al., 2024; Elfving et al., 2020) estimate QPE costs at a uniform per-energy accuracy target (typically 1 kcal/mol), with qubitization query laws from Low and Chuang (2019) and early-fault-tolerant certification by Wang et al. (2023). Dynamic correlation outside the active space is repeatedly flagged as the unbudgeted term: Goings et al. (2022) show a P450 spin decision (0.02 kcal/mol gap) that NEVPT2 cannot resolve and environment modelling can flip; Lin et al. (2026) show sample-based diagonalization alone does not converge a selectivity relative energy within feasible active spaces, while a classical tailored-coupled-cluster correction does; Ollitrault et al. (2025) reduce QPE Hamiltonian norms by basis optimisation (up to 80% in λ) without changing the per-energy framing. None calibrates a per-decision floor against a classical bound at the same guarantee.

### 2.3 Benchmarking discipline and regimes

Bowles et al. (2024) show, across 12 QML models and 160 datasets, that out-of-the-box classical models outperform quantum classifiers and that removing entanglement often does not hurt — benchmark conclusions are design-sensitive. Cerezo et al. (2022) identify trainability and data-encoding costs as binding constraints. Two regimes must not be conflated with ours: quantum-*data* advantage (Danaci et al., 2026: coherent processing beats measure-first at 30–40 noisy qubits for quantum-state inputs) and sampling hardness (Hafid et al., 2025: worst-case UCJ sampling hardness under polynomial-hierarchy assumptions), neither of which concerns classical molecular inputs with computable references. Dequantization results (Tang, 2019) supply the methodological template: match input-access and budget assumptions on both sides.

### 2.4 Conformal statistics, selection, and risk control

Split conformal prediction (Angelopoulos and Bates, 2022; Lei et al., 2018) gives finite-sample marginal coverage under exchangeability, with calibration-size and Mondrian effects. Weighted conformal prediction (Gibbs et al., 2021) handles covariate shift only with a known/estimated likelihood ratio. Conformal risk control (Angelopoulos et al., 2023) controls expected monotone losses. Conformal selection (Jin and Candès, 2023) controls false selections under screening. These tools delimit our claims: marginal coverage is not per-family coverage, and selection on predicted values invalidates naive intervals — both observed empirically below.

### 2.5 Best-arm identification and multi-fidelity allocation

Fixed-confidence best-arm identification has distribution-dependent lower bounds (Kaufmann et al., 2016), gap-based algorithms for subset selection (Kalyanakrishnan et al., 2012, LUCB; Gabillon et al., 2012, UGapE), and — for multi-fidelity bandits with unbiased fidelities — a tight instance-dependent lower bound with a matching algorithm (Poiani et al., 2024). Our scope is deliberately narrower: an upper-bound-only decision layer under *biased* multi-fidelity evidence (every fidelity has a bias floor), with an exact decision-relevance characterization (mechanized verification supplementary). Algorithmic novelty is low (LUCB-like synchronized allocation); the claimed novelty is the SOTA-relative estimand, its identification band, and the calibrated census.

## 3 Formal model

### 3.1 Objects

A decision d has signed reference gap g_d (reference: frozen-core FCI/cc-pVDZ in the census), margin m_d = |g_d|. The quantum model value is the exact active-space gap g_d^AS; its systematic floor bhat bounds |g_d^AS − g_d| on a calibration event. The SOTA classical bound bS_d bounds the best classical estimator's gap error at the same coverage level. A classical estimate with bound best_d satisfies |ĝ_d − g_d| ≤ best_d on its coverage event. Assumptions (exchangeability of calibration/deployment decisions, validity and comparability of SOTA bounds, sub-Gaussian shot model, anytime risk budgeting, no cross-decision cancellation) are labelled A1–A7 in the underlying proposal and retained as hypotheses of every theorem.

### 3.2 Eligible set and identification band

Decision d is *advantage-eligible* when 2·bhat < m_d ≤ 2·bS_d: the quantum floor certifies the sign, the classical bound does not. Since g_d is unobserved, eligibility is identified only up to

- A*_lo (surely eligible): 2bhat < |ĝ_d| − best_d and |ĝ_d| + best_d ≤ 2bS_d
- A*_hi (possibly eligible): 2bhat < |ĝ_d| + best_d and |ĝ_d| − best_d ≤ 2bS_d

Theorems (§4): A*_lo ⊆ A* ⊆ A*_hi under |ĝ_d − g_d| ≤ best_d; both inclusions are strict in general (sharpness witnesses) and collapse at best_d = 0; eligibility is monotone in both floors; eligibility implies bhat < bS_d, so if bS_d ≤ bhat for all d then A* = ∅.

### 3.3 Screening algorithm (SES, offline form)

1. CALIBRATE floors by split conformal prediction (leave-one-out in the census; see §5).
2. FORM the band A*_lo/A*_hi from classical estimates.
3. CHECK P7: if bhat ≥ bS_d everywhere, A* is empty by theorem; report φ upper bounds and stop.
4. CERTIFY (only where step 3 passes): refine by QPE until the statistical radius is below the excess margin with sign agreement; else UNRESOLVED. (Vacuous in the census; pilot emulation only.)
5. AUDIT coverage, nested resplits, and sensitivities; log deviations.
6. GATE: proceed to a hardware superiority test only if the φ_lo lower bound exceeds 0 and resources exist.

## 4 Formal results

All results are per-decision (floors may depend on d); population forms follow by
quantification. Proofs are fully mathematical; independent mechanized verification
is recorded in the supplementary code.

**Theorem 1 (Band inclusions).** *If |gh_d \u2212 g_d| \u2264 best_d for every d, then
A*_lo \u2286 A* \u2286 A*_hi.*
*Proof.* The reverse triangle inequality gives
||gh_d| \u2212 |g_d|| \u2264 |gh_d \u2212 g_d| \u2264 best_d, i.e.
|gh_d| \u2212 best_d \u2264 m_d \u2264 |gh_d| + best_d. Substituting in the definitions of
A*_lo, A*, A*_hi (\u00a73.2) yields both inclusions. \u220e

**Proposition 2 (Sharpness).** *Both inclusions can be strict; all three sets coincide
when best_d = 0 and gh_d = g_d.*
*Proof.* Lower: (g, gh, best, bhat, bS) = (10, 9, 1, 4, 6) is eligible
(8 < 10 \u2264 12) but not surely eligible (8 < 9 \u2212 1 fails). Upper:
(7, 10, 3, 4, 6) is possibly eligible (8 < 13, 10 \u2212 3 \u2264 12) but not eligible
(8 < 7 fails). Both satisfy |gh \u2212 g| \u2264 best. At best = 0 with gh = g the three
conditions are identical. \u220e

**Theorem 3 (Monotonicity, ladder nesting, floor ordering).** *(a) A* is decreasing in
bhat and increasing in bS_d; eligible sets nest along any pointwise-nondecreasing
ladder of classical bounds. (b) If d \u2208 A* then bhat_d < bS_d; hence if
bS_d \u2264 bhat_d for all d then A* = \u2205.*
*Proof.* (a) Both defining inequalities are pointwise monotone in their bound; nesting
is iteration. (b) 2bhat_d < m_d \u2264 2bS_d gives bhat_d < bS_d; emptiness is the
contrapositive. \u220e

**Theorem 4 (Stop-rule necessity).** *Let gq be the quantum-model value and gh an
estimate with |gh \u2212 gq| \u2264 w. If bhat + w < |gh| (the SES stop rule fires) then
bhat < |gq|; if |gq| \u2264 bhat the stop rule never fires for any w.*
*Proof.* |gh| \u2212 |gq| \u2264 |gh \u2212 gq| \u2264 w, so bhat + w < |gh| \u2264 |gq| + w. \u220e

**Proposition 5 (Pair = top-1 reduction).** *For two candidates with score intervals
[lo_i, hi_i] (scores \u03bc_i = \u2212E_i), candidate 0 is ambiguous —
neither certifiably top-1 nor certifiably not top-1 — iff
lo_0 < hi_1 and lo_1 \u2264 hi_0. The pair ordering is settled iff
hi_1 \u2264 lo_0 or hi_0 < lo_1; boundary ties remain ambiguous.*
*Proof.* With one other candidate, certifiably-top-1 fails iff lo_0 < hi_1 and
certifiably-not-top-1 holds iff hi_0 < lo_1; ambiguity is the conjunction of the
failures of both certificates. \u220e

**Cited classical results (by statement).** Bias-floor converse (endpoint witnesses:
if |gq| \u2264 bhat, both signs are admissible within the floor); split-conformal marginal
coverage under exchangeability and its Mondrian refinement (Angelopoulos and Bates,
2022; Lei et al., 2018; Gibbs et al., 2021); the DRQR-S cost bound under homogeneous
ladders (prior decision-relevance theory); and impossibility of distribution-free
coverage without exchangeability. Exchangeability remains a hypothesis throughout
and is tested empirically in \u00a75\u20136.

*Verification.* These statements were independently mechanized and CI-checked
(supplementary code; standard axioms only). The proofs above are self-contained.

## 5 Census methodology

**Protocol.** Frozen before census computation (`PROTOCOL.md`, commit-timestamped), with deviations logged there. Primary deviation from the proposal: leave-one-out (LOO) conformal floors instead of a single split, because at n = 20 a 10/10 split at δ = 0.05 yields an infinite split floor (the ceil((n+1)(1−δ))-th order statistic exceeds the calibration size). Pilot outcomes were known at freeze time; the census is therefore a re-analysis protocol for the new estimands, disclosed as such.

**Primary population (Track A, n = 20).** Small-molecule spin-state, barrier, and competing-state decisions with frozen-core FCI/cc-pVDZ signed gaps (truth), CASCI(k_Q) active-space gaps (quantum model; k_Q = 2·k_C reactive orbitals), and computed classical gaps (NEVPT2(k_C) primary comparator; CCSD(T) sensitivity; D08 lacks CCSD(T)). Basis-set error is excluded by construction (same-basis truth) — a stated limitation. Floors per decision are LOO conformal quantiles at coverage 0.95 (sensitivity 0.90) of the other 19 absolute errors; best_d := bS_d. Flags follow §3.2; φ_lo/φ_hi carry two-sided 95% Clopper–Pearson intervals (bootstrap supplementary, seed fixed). Exploratory analyses: 200 stratified nested resplits (15/5, cov0.90), family leave-one-out, Mondrian per-superfamily floors, and full-sample floor sensitivities.

**Secondary populations.** SSE17 (17 transition-metal spin-state decisions, Radoń et al., 2024) and three published case studies have no quantum active-space errors and cannot enter φ; SSE17 classical floors are recomputed from published signed deviations as cross-population context only.

## 6 Results

Full-sample conformal floors (kcal/mol; cov0.90 values reproduce the pilot's stored floors exactly):

| Method | cov 0.90 | cov 0.95 |
|---|---|---|
| CASCI(k_Q) (quantum model) | 5.31 | 6.65 |
| NEVPT2(k_C) (SOTA comparator) | 1.79 | 2.16 |
| CCSD(T) (sensitivity) | 1.45 | 2.75 |

![Figure 1: Full-sample conformal floors](../census/figures/fig_floors.svg)

| Analysis | A*_lo | A* | A*_hi |
|---|---|---|---|
| Primary LOO cov0.95 NEVPT2 (n=20) | 0 | 0 | 0 |
| cov0.90 NEVPT2 | 0 | 0 | 0 |
| cov0.95 CCSD(T) (n=19) | 0 | 0 | 0 |
| 200 nested resplits (cov0.90) | 0 always | 0 | 0 always |
| Family leave-one-out (×4) | 0 | 0 | 0 |
| Mondrian cov0.90 (exploratory) | 0 | 0 | 0 |
| Quantum-model sensitivity (CASSCF_C/M, NEVPT2_Q floors) | 0 | 0 | 0 |
| Floor scaling ×λ ∈ {0.25,…,2} on bhat | 0 | 0 | 0 |

φ_lo = φ_hi = 0 with two-sided 95% CP upper bound 0.168 (one-sided 0.139). Eligibility fails by floor ordering alone (2·bhat ≈ 13.3 > 2·bS ≈ 4.3 at cov0.95 full-sample), and the possibly-eligible band is empty as well — no per-decision loophole exists in any analysis.

![Figure 2: Margins vs floors](../census/figures/fig_margins_decisions.svg)

**Coverage (H2).** LOO quantum-floor coverage is 0.95 at cov0.95 (CP95 [0.75, 1.00]; the proposal's "lower bound ≥ 0.95" criterion is unattainable at n = 20 and is reported as such). Family transfer at cov0.90 is asymmetric: hydride→diatomic 1.000 (floor 6.65), diatomic→hydride 0.636 (floor 4.94); nested-resplit mean coverage 0.933. Mondrian per-superfamily coverage is 0.909 (hydride) and 1.000 (diatomic) at cov0.90, still with φ = 0. The floor is therefore empirically calibrated per population, not distribution-free.

**Ideal-sampling probe (exploratory).** Emulating quantum determinant sampling
from exact active-space probabilities on two census decisions (BH, AlH),
top-200 subspace diagonalization plus Epstein-Nesbet PT2 correction recovers
the exact active-space gaps to within 0.02 kcal/mol, while both remain
3.6-4.9 kcal/mol from FCI against classical errors of 0.08-0.54 kcal/mol
(`journal/hunt2/`). Sampling and subspace truncation are therefore not the
binding terms; the outside-active-space floor is.

**Secondary (SSE17).** Classical cov0.90 floors from published deviations: CCSD(T) 3.50, CASPT2 7.30 kcal/mol (max |deviation| for CCSD(T) also 3.50); margins 3.0–74.5 kcal/mol. No φ is computed (no quantum errors); the smallest-margin decisions are unresolved by every classical method, consistent with the pilot analysis.

## 7 Discussion

The census result strengthens the pilot's energy-level NO-GO into a decision-level, SOTA-relative statement with exact bounds. Mechanistically, the binding constraint is missing dynamic correlation outside the active space: enlarging the active space did not reduce typical model error in the pilot (median |error| 1.84 → 2.83 kcal/mol from k_C to k_Q), while a classical NEVPT2 correction on the smaller space achieves median 0.88 kcal/mol. Once such a correction is added to a quantum answer, the floor is set by the classical correction and the quantum device no longer sets the decision boundary (cf. Lin et al., 2026, where SQD alone is non-converged and SQD-TCC(T) is not).

What would change the answer? A decision class with bhat < bS at the same guarantee: active spaces beyond classical reach (past current DMRG/iQCC frontiers; Legeza et al., 2026; Hosseini et al., 2026) with margins above 2·bhat while classical bounds remain large — and a dynamic-correlation treatment that does not itself become the classical floor. No such class is characterized in the searched literature; identifying one, or proving none exists in a stated population, is the natural Stage-2 problem. A complementary quantum-data probe (supplementary) measures the analogous separation where data are quantum states: coherent swap-test fidelity estimation is n-independent (2,654 copies at +/-0.05) while single-copy Pauli shadows grow from 10k (n=4) to 251k (n=12) copies — a 95x ratio at n=12 against the uniform-shadow baseline (optimal direct fidelity estimation ties the coherent test for this known-target task; `journal/hunt2/`). The present formalization makes that search well-posed: any candidate class must first exhibit the floor ordering.

## 8 Limitations

1. **Population.** Track A is curated and small (n = 20), not a random sample of molecular decisions; exchangeability is assumed and diagnostically violated across families. φ bounds are population-scoped.
2. **Calibration design.** LOO floors are a deviation forced by n = 20 (protocol §3); a clean calibration/evaluation split requires the expanded census (target n ≥ 59).
3. **Reference scope.** Same-basis FCI truth excludes basis-set error from all floors; SSE17 context suggests conclusions are robust in direction, not in exact values.
4. **SOTA comparator.** Computed NEVPT2/CCSD(T) on Track A, not per-decision published SOTA bounds (DMRG/CASPT2 literature values); derivation-rule sensitivity is reported, full literature-bound sourcing is remaining work.
5. **Literature scope (G0 provisional).** Scholar/Scopus/WoS/patents not searched; novelty claims are scoped to arXiv/OpenAlex/Crossref/Europe PMC as of the review date.
6. **No hardware claim.** Quantum answers are exact classical active-space solutions (emulated ideal QPE); no device experiment was performed and no quantum computational advantage is claimed.

## 9 Conclusion

We formalized advantage eligibility for molecular decisions, proved its identification band and floor-ordering necessity, and estimated its prevalence on a calibrated census under a frozen protocol. The eligible set is empty in the tested population — by theorem, because the quantum floor exceeds SOTA classical floors — with exact upper bounds and full sensitivity analyses. The contribution is the formal object, the census template, and the boundary result: a reusable, falsifiable screen that any future quantum-advantage proposal for molecular decisions must pass against best classical methods, not weak baselines.

## Declarations

- **Competing interests:** [AUTHORS TO CONFIRM]
- **Funding:** [AUTHORS TO CONFIRM]
- **Author contributions:** [AUTHORS TO ASSIGN — CRediT roles]
- **Data availability:** Pilot Track-A/SSE17/Track-C inputs are in the project repository (SSE17: CC BY 3.0, Radoń et al., 2024); census datasets with SHA-256 manifest in the companion repository. Archive DOI: [TO BE MINTED — Zenodo, see SUPPLEMENTARY.md]
- **Code availability:** Lean formalization (`AdvantageEligibility.lean`, CI-verified), stdlib census scripts, and figure builders in the companion repository under [LICENCE TBD by authors]; branch `thesis/cqn-midterm`, https://github.com/Jasy002/QGD-research
- **AI-use statement:** [AUTHORS TO CONFIRM wording — AI-assisted computational/editorial support was used; all scientific claims are traceable to stored evidence]

## References (key entries; full BibTeX in references.bib)

Angelopoulos & Bates (2022) Gentle introduction to conformal prediction. · Angelopoulos et al. (2023) Conformal risk control. · Bellonzi et al. (2024) Feasibility of accelerating homogeneous catalyst discovery. · Bowles et al. (2024) Better than classical? Benchmarking QML. · Cao et al. (2019) Quantum chemistry in the age of quantum computing. · Castaldo & Reiher (2026) Utility-scale quantum computational chemistry. · Cerezo et al. (2022) Challenges and opportunities in QML. · Chan (2024) Quantum chemistry, classical heuristics, and quantum advantage. · Danaci et al. (2026) Evidence of QML advantage with tens of noisy qubits. · Elfving et al. (2020) How will quantum computers provide industrially relevant advantage. · Gibbs et al. (2021) Conformal prediction under covariate shift. · Goings et al. (2022) P450 electronic structure assessment. · Hafid et al. (2025) Hardness of sampling quantum chemistry circuits. · Hosseini Jenab et al. (2026) Parallel iQCC. · Jin & Candès (2023) Selection by prediction with conformal p-values. · Kaufmann et al. (2016) Complexity of best-arm identification. · Lee et al. (2023) Evidence for exponential quantum advantage. · Legeza et al. (2026) Hunting for quantum advantage (Fe₄S₄ DMRG). · Lei et al. (2018) Distribution-free predictive inference. · Lin et al. (2026) SQD-TCC metallocene selectivity. · Low & Chuang (2019) Hamiltonian simulation by qubitization. · Matsuura & Johri (2026) Discretization-aware fine-tuning. · Oh et al. (2026) Classical simulation of free-fermionic dynamics with magic. · Ollitrault et al. (2025) QPE runtime via basis optimisation. · Poiani et al. (2024) Optimal multi-fidelity best-arm identification. · Radoń et al. (2024) SSE17 benchmark. · Reiher (2021) Molecule-specific UQ. · Russo et al. (2020) Robust phase estimation for energy differences. · Simm & Reiher (2016) Systematic error estimation. · Tang (2019) Quantum-inspired classical recommendation. · von Burg et al. (2021) Quantum computing enhanced catalysis. · Wang et al. (2023) Early fault-tolerant GSEE certification.
