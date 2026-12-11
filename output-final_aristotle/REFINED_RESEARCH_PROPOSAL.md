# RESEARCH PROPOSAL

## Calibrated Quantum Necessity: A Decision-Level Frontier for Molecular Energy Ordering

**Proposal type:** Individual research project proposal (hypothesis-driven; formal theory + benchmark screen + resource-gated demonstration).
**Principal Investigator:** [Author name to be completed], Independent Researcher. **Affiliation:** Independent / unaffiliated. **Contact:** [e-mail, ORCID, repository URL to be completed].
**Duration:** 16 weeks for the self-contained stage; contingent second stage only if all gates pass.
**Support requested:** self-funded; no external funding, no QPU time, no HPC allocation for stage 1.
**Document standard:** standard research-proposal form — single column, numbered sections, numbered specific aims, tabular work packages and milestones, explicit evaluation criteria, risk register, data-management and reproducibility plan.
**Theorem-level standard:** maintained — all new formal results in Lean 4; `lake build` with no `sorry`; standard axioms only; mapped in `THEOREM_MAP.md`.
**Date:** 2026-12-08. **Status:** proposal only — no experiment has been performed for this document.

---

## 0. PRIMARY RESEARCH QUESTION

> **Is there any molecular energy-ordering decision that a quantum estimator can certify at a calibrated error level while the best available classical method cannot — and, if such decisions exist, can quantum refinement beat that classical state of the art under a fair, pre-registered comparison?**

The question is deliberately split into a **decision** stage and a **resource-gated demonstration** stage:

- **RQ1 (screen, always feasible).** Using published state-of-the-art classical results and a calibrated quantum active-space error floor, what fraction of decisions are *advantage-eligible* — certifiable by quantum but not by SOTA classical at the same error guarantee — with confidence intervals?
- **RQ2 (formal).** Can the advantage-eligible set be characterized exactly, with monotonicity in both error floors and sharpness counterexamples?
- **RQ3 (gated).** Only if RQ1 is positive and external resources exist: does quantum refinement actually beat SOTA classical at equal error (lower cost) or equal cost (lower error), under full cost accounting?

Both outcomes of RQ1 are publishable: a positive fraction motivates RQ3; an empty fraction is a stronger boundary result than any claim based on a weak baseline. No advantage is asserted anywhere in this proposal as a premise.

---

## 1. Project Summary / Abstract

This project replaces a baseline-relative question with a state-of-the-art-relative one. Prior project work established that a quantum-derived feature map gave no quantum-specific advantage over matched classical controls, that a machine-checked decision-layer theory (DRQR) was correct but untested, and that the QPE-floor pilot settled 0/20 decisions quantum-only while the quantum error floor exceeded classical floors by a factor of roughly three. Reviews of the external literature (Lee et al. 2023; Chan 2024; 2026 dequantization and DMRG/iQCC results) independently indicate that quantum advantage in ground-state molecular energies has not been demonstrated and that the classical boundary keeps moving.

The refined project therefore asks whether **any** decision is advantage-eligible against the **best** classical method, rather than against a weak ladder. Stage 1 (self-contained) calibrates a quantum active-space error floor with split conformal prediction, assembles published SOTA classical results with their uncertainties, defines an interval-identified advantage-eligible set, and estimates its fraction with exact decision-level confidence intervals. In parallel, Lean 4 formalizes the characterization, monotonicity and sharpness of that set. Stage 2 is **resource-gated**: only if the eligible fraction is positive and fault-tolerant hardware or a near-term device programme becomes available will a superiority test against SOTA be designed and run, with full cost accounting. The default outcome is a rigorous, machine-checked boundary result. The contribution is a new formal object (the advantage-eligible decision set) plus a calibrated SOTA-relative census; no quantum advantage is claimed unless every gate passes.

---

## 2. Specific Aims

**Aim 1 — Formal model of advantage eligibility (theory; theorem level maintained).** Define the advantage-eligible set `A* = {d : 2b̂ < |g_d| ≤ 2b_d^SOTA}`, where `b̂` is the calibrated quantum floor and `b_d^SOTA` the published SOTA classical error bound. Prove in Lean 4: the interval-identified bounds `A*_lo ⊆ A* ⊆ A*_hi`; monotonicity of `A*` in `b̂` and `b_d^SOTA`; nesting under ladder refinement; and sharpness counterexamples showing neither inclusion can be strengthened without extra assumptions. Deliverable: `RequestProject/AdvantageEligibility.lean`, clean build, no `sorry`, standard axioms, `THEOREM_MAP.md` updated.

**Aim 2 — SOTA-relative calibrated census (primary empirical aim; self-contained).** Calibrate `b̂` by split conformal prediction on ≤ 50 published decisions; assemble published SOTA classical results and uncertainties from DMRG/CASPT2/NEVPT2/CCSD(T)/iQCC-class studies; construct `A*_lo` and `A*_hi`; estimate `φ*_lo`, `φ*_hi` with exact decision-group sign-flip tests, Clopper–Pearson intervals and decision-cluster bootstrap CIs under ≥ 200 nested CAL/TEST resplits. Verify floor coverage and pre-set the kill threshold. Deliverable: seeded result files, tables, self-contained reproduction package.

**Aim 3 — Gated SOTA-superiority demonstration (conditional).** Only if Aim 2 yields a positive lower confidence bound and an external resource becomes available: pre-register `H_SOTA` (quantum beats SOTA at equal error or equal cost) with full cost accounting (logical qubits, Toffoli gates, wall-clock, classical preprocessing, calibration, data acquisition) and run the paired comparison. If the resource gate fails, Aim 3 is reported as **not attempted**, with a documented resource requirement, and the project concludes with the Aim 1–2 boundary result.

**Hypothesis mapping.** Aim 1 → H1, H5, H7; Aim 2 → H2, H3, H6; Aim 3 → H4 (gated). The formal model, assumptions and algorithm are in §6; hypotheses and the fixed analysis plan in §7.

**Outcome statement.** Each aim has a priori success and failure criteria (§9). A negative Aim 2 is a completed project, not a failed one.

---

## 3. Significance and Background

Molecular screening decisions — isomer ordering, spin-state ordering, top-*k* membership — depend on the sign of a gap, not chemical accuracy in the energy itself. A certification procedure spends an expensive reference calculation only when a cheap method cannot settle the sign. This project's earlier work supplied a Lean-checked graph-level conformal guarantee, a QGD-Δ matched-control study showing no quantum-specific gain (mean-field 358 vs QGD-Δ 352, p = 0.62; interaction-off 418; classical learners 505–615), and a DRQR decision-layer theory that was never tested empirically. The QPE-floor pilot then found 0/20 quantum-only decisions, a quantum floor of 5.31 kcal/mol against classical floors of 1.45–1.79, and no benefit from enlarging the active space. The final bottleneck audit concluded that no new quantum project was justified under existing resources.

The scientific gap addressed here is not "does quantum beat a weak baseline?" but **"does any advantage exist against the best classical method?"** Existing boundary studies assess energy accuracy, method classes or single systems; none supplies an interval-identified, SOTA-relative advantage-eligible set with a distribution-free calibrated floor and confidence intervals. Because the quantum floor currently exceeds SOTA classical floors on the systems studied, the most likely outcome is an upper bound on advantage eligibility — which would be a decisive, generalizable statement rather than a null result.

---

## 4. Innovation and Prior-Art Positioning

| Prior work | Establishes | Not established there; supplied here |
|---|---|---|
| Lee et al., *Nat Commun* 14, 1952 (2023); arXiv:2208.02199 | Reviews evidence for exponential quantum advantage in ground-state energy estimation; none found | SOTA-relative, decision-level eligible set with calibrated floor and CIs |
| Chan, arXiv:2407.11235 (2024) | Classification of quantum-advantage avenues | Finite-sample floor calibration and SOTA-relative estimand |
| 2202.01244 (P450 Compound I) | Single system where 0.02 kcal/mol precision cannot beat model error | Multi-decision census; SOTA comparator; formal set characterization |
| Legeza et al. 2603.28648; Hosseini Jenab et al. 2603.08883; Oh et al. 2604.26813 (2026) | Classical DMRG/iQCC/dequantization push the boundary and should serve as references | Decision-level comparison against those references under one error guarantee |
| Bowles et al. 2403.07059 (2024) | QML benchmarking pitfalls | Decision-certification endpoint with matched controls |
| Danaci et al. 2605.21346 (2026) | QML advantage for quantum-data learning at 30–40 noisy qubits | Different task; shows near-term advantage requires quantum data, not classical molecular data |
| Matsuura & Johri 2609.03220 (2026) | QML exceeds a *matched* classical baseline at 10 qubits under discretization bottleneck (BBBP) | Here the comparator is unrestricted SOTA; matched-baseline wins are not SOTA wins |
| Hafid et al. 2504.12893 (2025) | UCJ circuits implement IQP → classically hard sampling | Sampling, not decision; requires fault-tolerant sampling hardware |
| Project assets: QGD-Δ, DRQR, EXTENSION, PILOT_QPE_FLOOR | Negative attribution; elementary decision theory; impossibility results; 0/20 quantum-only | SOTA-relative estimand; theory is tested; floor calibrated |

**Novelty classification (honest).** New formal object and formulation (class C–D on the project's scale); **algorithmic novelty: low**; no new statistical theorem claimed. Prohibited wording: "first", "novel method", "quantum advantage achieved", "outperforms SOTA", "validated on hardware".

### 4.1 Title clearance record

Checked 2026-12-08 against OpenAlex, arXiv and Crossref: exact phrases `"calibrated quantum necessity"`, `"decision-level quantum necessity"`, `"quantum necessity frontier"` returned **0 records** each in OpenAlex; arXiv returned one unrelated use of "quantum necessity" (arXiv:2505.08474, photonic QNN) and none for "calibrated necessity"; Crossref returned 0 for "calibrated quantum necessity molecular". The phrase combination in the title is unoccupied in the searched indexes. Limitation: Scholar/Scopus/WoS/patents were not searched; title uniqueness is not evidence of contribution novelty. Full-text prior-art kill test remains Gate G0 (§9).

---

## 5. Preliminary Work and Feasibility Evidence

The investigator already possesses: (i) a Lean corpus (`DecisionRelevance.lean`, `FidelityLadder.lean`, `Guarantee.lean`, `QDecisionBand.lean`, `ExtensionTheory.lean`, `Stage5Cost.lean`) building without `sorry`; (ii) QGD-Δ reproducibility code for exact sign-flip tests and cluster bootstraps plus cached QM9/MultiXC-QM9 features and predictions; (iii) PILOT_QPE_FLOOR scripts that emulate ideal QPE statistics from exact active-space spectra using only modest classical compute; (iv) a documented 0/20 quantum-only result with pre-registered kill criteria; (v) published SOTA values and resource estimates collected in the bottleneck audit. No new data source, hardware, or collaboration is assumed for Stage 1.

---

## 6. Proposed Model and Theoretical Framework

### 6.1 Objects, notation, and estimands

- **Decisions.** Fixed set `D = {d}`; true reference gap `g_d = E_i − E_k`, margin `m_d = |g_d|`. Correctness means `sign(ĝ_d) = sign(g_d)`. Reference is a stated electronic-structure level or fixed-basis FCI; no experimental claim.
- **Quantum floor.** Ideal QPE on active-space Hamiltonian `H_AS(θ)`; error `e_d(θ) = |g_d^{AS}(θ) − g_d|`; split-conformal bound `b̂` is the `⌈(n_cal+1)(1−δ)⌉`-th smallest calibration error.
- **SOTA classical comparator.** For each `d`, published best-available classical result with uncertainty; calibrated SOTA error bound `b_d^SOTA`. Where only a point estimate is published, a conservative bound is derived from the reported method error and its confidence interval; all derivations are logged.
- **Advantage-eligible set (unobservable target).**
  ```
  A* = { d ∈ D : 2 b̂ < m_d ≤ 2 b_d^SOTA }
  ```
  i.e., quantum can certify `d` at floor `b̂`, while SOTA classical cannot at its own error bound. `A* = ∅` means SOTA advantage is impossible in this population.
- **Operational identification band.** With classical estimate `ĝ_d` and combined estimation bound `b_d^est`:
  ```
  A*_lo = { d : 2b̂ < |ĝ_d| − b_d^est  and  |ĝ_d| + b_d^est ≤ 2 b_d^SOTA }   (surely eligible)
  A*_hi = { d : 2b̂ < |ĝ_d| + b_d^est  and  |ĝ_d| − b_d^est ≤ 2 b_d^SOTA }   (possibly eligible)
  ```
  with `A*_lo ⊆ A* ⊆ A*_hi` under valid bounds. Decisions in `A*_hi \ A*_lo` are **eligibility-indeterminate** and are not counted as evidence for either side.
- **Estimands.** `φ* = |A*|/|D|`, reported as bounds `φ*_lo = |A*_lo|/|D|` and `φ*_hi = |A*_hi|/|D|` with confidence intervals. Secondary: floor coverage, realized false-certification rate, cost ratio, floor ordering `b̂` vs `b_d^SOTA`.
- **Output states:** `SOTA_CERTIFIED`, `QUANTUM_CERTIFIED`, `ADVANTAGE_ELIGIBLE`, `ELIGIBILITY_INDETERMINATE`, `UNRESOLVED`.

### 6.2 Assumptions (declared before any run)

| ID | Assumption | Status / how checked |
|---|---|---|
| A1 | `g_d` is reference-relative (fixed level or fixed-basis FCI) | Definition; disclosed |
| A2 | Calibration and deployment decisions exchangeable, or within pre-specified bands | Design-based; Mondrian variant; resplit diagnostics |
| A3 | Published SOTA bounds are valid, conservative and comparable at stated δ | Source audit; conservative derivation; sensitivity over bounds |
| A4 | Calibration active-space errors exchangeable with deployment errors | Conformal assumption; support-overlap check |
| A5 | QPE eigenphase estimates sub-Gaussian with proxy `c/N`; `h = b̂ + √(κc/N)`, `κ = 2 log(2/δ)` | Standard Hoeffding; cited |
| A6 | Budget caps shots; stopping anytime with risk budgeted | Formal in T5 |
| A7 | No cross-decision error cancellation assumed | Deliberately conservative |

A1–A7 are assumptions, not theorems. Lean results are conditional on them; the empirical package tests A2–A4 where possible.

### 6.3 Derived propositions to be formalized

| ID | Proposition | Formal basis |
|---|---|---|
| P1 | A decision with `m_d ≤ 2b` cannot be certified at that floor by any number of shots | Reuse `QDecisionBand.lean`, `FidelityLadder.lean` |
| P2 | `A*_lo ⊆ A* ⊆ A*_hi`, with sharpness counterexamples | **New** (`AdvantageEligibility.lean`) |
| P3 | `A*` monotone decreasing in `b̂` and increasing in `b_d^SOTA`; nested under stronger SOTA methods | **New** (same file) |
| P4 | Split-conformal `b̂` coverage ≥ `1 − δ`; Mondrian per-band variant | Reuse `ExtensionTheory.lean` |
| P5 | Adaptive cost scaling `2κ/(m−b̂)` vs `4σ²/(m−b̂)²`; no constant-factor guarantee across levels | Reuse `Stage5Cost.lean`, `Stage3.lean` |
| P6 | Distribution-free validity under arbitrary shift impossible; Bonferroni tight | Reuse `ExtensionTheory.lean` |
| P7 | Necessary condition for SOTA advantage: exists `d` with `b̂ < b_d^SOTA`; if `b̂ ≥ b_d^SOTA` for all `d`, then `A* = ∅` | **New** (elementary corollary of P2/P3) |

### 6.4 Proposed algorithm (SOTA-Eligibility Screen, SES)

```
Input : decisions D; quantum calibration errors; published SOTA bounds {b_d^SOTA};
        δ; estimation bounds {b_d^est}; resource flag R.
Output: states per decision; φ*_lo, φ*_hi; cost; gate decisions.

1. CALIBRATE. b̂ ← ⌈(n_cal+1)(1−δ)⌉-th smallest calibration error.
2. FORM BANDS. For each d compute A*_lo, A*_hi from §6.1; report φ*_lo, φ*_hi.
3. CHECK P7. If b̂ ≥ b_d^SOTA for all d → A* = ∅: stop, publish boundary.
4. CERTIFY. For d ∈ A*_lo, refine by QPE until
       |ĝ_d^{QPE}| > b̂ + √(κc/N) and sign agrees; else UNRESOLVED.
5. AUDIT. Empirical coverage, false-certification rate, nested resplits,
   sensitivity to SOTA bound derivation; log every protocol deviation.
6. GATE. If φ*_lo lower CI > 0 and resource flag R = true → prepare Aim 3;
   otherwise conclude with Aim 1–2 result.
```

The novelty is the SOTA-relative estimand and its calibrated identification band, not the sampling rule. No advantage is built into the procedure.

### 6.5 Scope limits

No hardware execution in Stage 1; no advantage claim without Aim 3; no fault-tolerant gate counts beyond cited estimates; no generalization outside the calibrated population; no assumption that the classical boundary will not move.

---

## 7. Hypotheses and Operational Predictions

Aim 1 → H1, H3, H7; Aim 2 → H2, H5, H6; Aim 3 → H4 (gated). H1, H3 and H7 are formal; H2, H5, H6 and H4 are statistical, with H4 conditional on gates.

| ID | Hypothesis | Null | Estimand / test | Success criterion | Gate |
|---|---|---|---|---|---|
| H1 | Identification band `A*_lo ⊆ A* ⊆ A*_hi` valid and sharp | Inclusions fail under A1–A5 | Lean proof + two tightness counterexamples | Clean build; standard axioms | G1 |
| H2 | Calibrated floor coverage ≥ `1 − δ` | Coverage `< 1 − δ` | Clopper–Pearson lower CI on `n_cal` errors | Lower bound ≥ 0.95 | G2 |
| H3 | Floor ordering: exists `d` with `b̂ < b_d^SOTA` (P7) | `b̂ ≥ b_d^SOTA` for all `d` | Formal inequality + empirical sensitivity | Proved; empirical ordering confirmed | G1, S0 |
| H5 (primary) | `φ*_lo > 0`: surely advantage-eligible decisions exist | `φ*_lo = 0` | Exact decision-group sign-flip; bootstrap CI on `φ*_lo`, `φ*_hi` | Lower 95% bound > 0 | **S0** |
| H4 (gated superiority) | At equal error, `cost_Q < cost_SOTA`; or at equal cost, `err_Q < err_SOTA` | Both ≥ | Paired log cost/error-ratio sign-flip; full cost accounting | Ratio < 1 with CI excluding 1 | **S2** |
| H6 | Mondrian band coverage ≥ `1 − δ` within calibrated bands | Band coverage `< 1 − δ` | Per-band Clopper–Pearson intervals | All pre-specified bands pass | G2 |
| H7 | Shift impossibility and no constant-factor multi-level guarantee | Either fails | Formal counterexample / ratio-unbounded proof | Both formalized | G1, G4 |

### 7.1 Rationale and interpretation

- **H1/H3/H7** are the formal core. They define advantage eligibility as an exact, interval-identified object and prove the necessary floor-ordering condition. They are new statements specialised to this problem; the underlying mathematics is known.
- **H2** is the calibration gate: without it, `b̂` is heuristic and the word "calibrated" must be removed.
- **H5** is the primary empirical question and the decisive screen. A positive lower bound means SOTA advantage is *possible*, not achieved. A negative result means `A*` is empty and SOTA advantage is excluded in this population — a stronger statement than any baseline-relative finding.
- **H4** is the actual superiority test, and it is gated by both H5 and external resources. Failure of H4 does not contradict H5.
- **H7** prevents implying that precision can beat the floor or that a universal cost guarantee exists.

### 7.2 Statistical analysis plan (fixed before data inspection)

1. **Unit of analysis:** the decision, or molecular formula group where decisions share a molecule, preserving within-group dependence.
2. **Primary tests:** exact two-sided sign-flip enumeration for H5 and H4; Clopper–Pearson intervals for H2/H6; decision-cluster percentile bootstrap for `φ*_lo`, `φ*_hi` (≥ 20,000 resamples, fixed seed).
3. **Multiplicity:** Holm step-down over the primary statistical tests assessed in Stage 1 (H2, H5); H4 is tested in Stage 2 only if reached. H6 is exploratory.
4. **Sample size and power:** with ≤ 60 decisions only large effects are detectable. A non-significant H5 is reported as an upper confidence bound on `φ*_lo`, not as proof that `A*` is empty; if the upper bound is below 5%, Gate S0 fires.
5. **Pre-registered exclusions:** zero reference gaps; decisions outside the calibrated population; decisions used to choose `b̂`; SOTA results without a usable uncertainty statement.
6. **Robustness (labelled exploratory):** nested resplits; Mondrian bands; sensitivity to conservative SOTA bound derivations; alternative ladder unions.
7. **No pooling:** distinct finite-shot setups from earlier stages are never combined with this census.

---

## 8. Research Plan / Approach

### 8.1 Work package 1 — Formal theory (Aim 1)

Statements T1–T7 from §6.3, implemented in `RequestProject/AdvantageEligibility.lean` with reuse of existing files. Standard: `lake build`; no `sorry`; `#print axioms` yields only `propext`, `Classical.choice`, `Quot.sound`; `THEOREM_MAP.md` updated. Assumptions A1–A7 remain labelled.

### 8.2 Work package 2 — SOTA data and calibrated census (Aim 2)

| Item | Design | Ceiling |
|---|---|---|
| Decisions | Published spin-state/isomer gaps (SSE17 subset; QM9-G4(MP2) pairs; small FCI-reference molecules) | ≤ 60 decisions |
| SOTA values | Published DMRG/CASPT2/NEVPT2/CCSD(T)/iQCC-class results with reported uncertainties; conservative bound derivations logged | published data only |
| Reference | Published values; exact FCI in minimal basis for ≤ 12–14 orbitals | ≤ 2¹⁴ states |
| QPE statistics | Emulated from exact active-space spectra and trial overlaps; gate counts cited, not recomputed | reuse PILOT_QPE_FLOOR scripts |
| Compute | State-vector/sparse linear algebra, seeded runs | ≤ 300 CPU-hours, ≤ 16 GB RAM |

### 8.3 Work package 3 — Calibration, statistics, and gates (Aim 2)

Split-conformal `b̂` on n ≤ 30–50; ≥ 200 nested resplits; exact sign-flip and cluster bootstrap; Holm over Stage-1 primaries; equivalence margin for matched classical control; held-out decisions; no pooling; all historical values labelled.

### 8.4 Work package 4 — Gated superiority demonstration (Aim 3, conditional)

If and only if S0 passes and an external resource is secured: pre-register H4, define equal-error and equal-cost protocols, account for logical qubits/Toffoli/runtime/calibration/data acquisition, compare against unrestricted SOTA classical methods (not merely matched baselines), and report the paired test. If the resource gate fails, this work package becomes a one-page resource-requirement note and the project concludes at Aim 2.

### 8.5 Work package 5 — Reproducibility and manuscript

Self-contained package: seeded scripts, frozen data subset with SHA-256 manifest, run guide, theorem build instructions, script-generated tables, one canonical manuscript.

---

## 9. Evaluation Criteria and Go / No-Go Gates

| Gate | Timing | Criterion | Action on failure |
|---|---|---|---|
| **G0 — prior art** | Before computation | Full-text review of §4 works, forward citations from ≥ 5 seeds, Scholar/Scopus/WoS/patents; no direct precedent for SOTA-relative calibrated eligibility | **Stop**; publish existing QGD-Δ negative attribution paper |
| **G1 — formal** | Before empirical analysis | T1–T7 build with no `sorry`; axiom audit passes | Narrow claim; if P2/P3 fail, drop "exact characterization" |
| **G2 — calibration** | After calibration | Empirical coverage ≥ nominal 1−δ under nested resplits | Remove "calibrated"; report floor as heuristic |
| **S0 — eligibility (primary)** | After census | Lower 95% CI on `φ*_lo` > 0 **and** upper bound not trivially zero | **Stop Stage 2**; publish SOTA-relative boundary result |
| **S1 — resources** | After S0 | QPU/HPC access or credible near-term device programme, plus required expertise | **Do not attempt Aim 3**; publish resource-requirement note |
| **S2 — superiority** | After Aim 3 | H4 ratio < 1 with CI excluding 1 under full cost accounting | Publish negative superiority result; H5 may still stand |

Stop rule: after S0/S1/S2, no new direction is invented. A killed claim is a completed project outcome.

---

## 10. Schedule and Milestones

| Weeks | Activity | Deliverable / milestone |
|---|---|---|
| 1–3 | Full-text prior-art review; SOTA source audit; search log | **M1** positioning dossier; **G0** |
| 4–6 | Write and externally time-stamp protocol; freeze seeds and estimands | **M2** protocol frozen |
| 4–8 | Lean P2/P3/P7 and T1–T7; axiom audit; theorem map | **M3** clean theorem build; **G1** |
| 7–10 | Build decision/SOTA dataset; QPE-emulation scripts | **M4** frozen data subset + manifest |
| 10–12 | Floor calibration; census; gates | **M5** census frozen; **G2, S0** |
| 12–13 | Eligibility result or resource-requirement note | **M6**; **S1** |
| 13–16 | Manuscript; reproduction package; consistency audit | **M7** canonical manuscript + package |

Aim 3 begins only after M7 and only if S0 and S1 pass; it is a separate, resourced phase.

---

## 11. Facilities, Equipment, and Resources

- **Compute environment (Stage 1):** a modest local machine (≤ 8 cores, ≤ 16 GB RAM); no external compute, no QPU access, no HPC allocation. All design choices respect this ceiling.
- **Software:** Python 3.11, NumPy/SciPy/pandas/scikit-learn, RDKit, state-vector/sparse linear algebra, Lean 4 + Mathlib, Git; open source.
- **Data:** published datasets already in the project (MultiXC-QM9, QM9-G4(MP2), SSE17-derived tables, caches) plus published SOTA values; no licensed new data purchase.
- **Stage 2 requirement (not currently available):** fault-tolerant or near-term device access at the scale required by the eligible decision class, full classical benchmarking data, and multireference expertise. Cited resource scales range from tens of noisy qubits for quantum-data learning (Danaci et al. 2026) to 10⁶–10⁷ Toffoli for chemistry-scale advantage; this proposal does not assume access to either.

---

## 12. Risk Management and Alternative Approaches

| Risk | Mitigation / alternative |
|---|---|
| Precedent in unsearched indexes | G0 full-text + forward-citation + Scholar/Scopus/WoS/patents; fallback is the QGD-Δ paper |
| SOTA bounds not comparable or conservative enough | Pre-registered derivation rules; sensitivity analysis; exclude unusable results |
| `A*` empty (likely given pilot) | **Expected outcome**; publish SOTA-relative boundary with upper CI |
| Floor coverage below nominal | G2 downgrades claim; remove "calibrated" |
| No resources for Aim 3 | S1 stops; publish resource-requirement note |
| Small n → wide CIs | Report bounds; no "tight floor" claim |
| P2/P3 unprovable without new assumptions | Weaken to conditional statement; label assumptions |
| Compute/memory limits | ≤ 14 orbitals; sparse methods; ≤ 300 CPU-hours |
| Administrative blockers | Resolve in weeks 13–16; no fabricated metadata |

Alternative if the SOTA-relative formulation is killed at G0: complete the QGD-Δ matched-control negative attribution study.

---

## 13. Data Management, Reproducibility, and Research Integrity

Pre-registration with external timestamp before any run; deviations logged with date and reason. Frozen data subset with SHA-256 manifest; seeds recorded; held-out decisions identified; SOTA bound derivations logged. Versioned repository; scripts generate every table and figure; no hard-coded statistics; certification rule recomputed from primitives where inputs permit and labelled otherwise. All negative and failed components reported; historical/non-regenerable values labelled; no pooling of distinct setups. No human subjects, animal work or identifiable data; competing interests [to be confirmed]. AI-assisted computational/editorial support is disclosed; all scientific claims are checked against stored evidence.

---

## 14. Broader Impacts and Dissemination

The study supplies a decision-level attribution template calibrated against the **best** available classical method rather than a convenient baseline. Whether the eligible set is empty or non-empty, the result bounds where quantum refinement could matter and prevents advantage claims based on weak comparators. Dissemination: one journal manuscript, an open reproducibility package, and the Lean formalization. No clinical, drug-discovery or hardware-impact claim.

---

## 15. References (to be read in full at Gate G0)

1. Lee S. et al. Is there evidence for exponential quantum advantage in quantum chemistry? *Nat Commun* 14, 1952 (2023); arXiv:2208.02199.
2. Chan G. K.-L. Quantum chemistry, classical heuristics, and quantum advantage. arXiv:2407.11235 (2024).
3. 2202.01244 — P450 Compound I classical–quantum advantage boundary (0.02 kcal/mol gap).
4. Legeza Ö. et al. arXiv:2603.28648 (2026); Hosseini Jenab S. M. et al. arXiv:2603.08883 (2026); Oh C. et al. arXiv:2604.26813 (2026).
5. Bowles J., Ahmed S., Schuld M. arXiv:2403.07059 (2024).
6. Danaci O. et al. Evidence of Quantum Machine Learning Advantage with Tens of Noisy Qubits. arXiv:2605.21346 (2026).
7. Matsuura S., Johri S. Discretization-Aware Fine-Tuning for QML with Chemical Foundation Models. arXiv:2609.03220 (2026).
8. Hafid A. et al. Hardness of classically sampling quantum chemistry circuits. arXiv:2504.12893 (2025).
9. Project documents: `REPORT.md`; `STAGE2.md`; `STAGE3.md`; `analysis/BREAKTHROUGH/BREAKTHROUGH_RESEARCH_BLUEPRINT.md`; `analysis/PILOT_QPE_FLOOR/PILOT_REPORT.md`; `analysis/FINAL_BOTTLENECK_DISCOVERY/FINAL_DECISION.md`; `analysis/FINAL/FINAL_NOVELTY_AUDIT.md`; `FINAL_EVIDENCE_VERDICT.md`; `THEOREM_MAP.md`.

---

## Appendix A — Theorem-to-statement map (to be completed with Lean build)

| Paper statement | Lean declaration | File | Axioms |
|---|---|---|---|
| Decision relevance / stopping | `canFlip_iff_ambiguous`, `decision_certified` | `DecisionRelevance.lean` | standard |
| Floor impossibility | `level_cannot_resolve` | `QDecisionBand.lean` | standard |
| Identification band (new) | `advantage_eligibility_band` | `AdvantageEligibility.lean` (new) | to verify |
| Monotonicity / nesting (new) | `advantage_eligibility_mono` | same | to verify |
| Floor-ordering corollary (new) | `advantage_requires_floor_order` | same | to verify |
| Conformal floor coverage | `mondrian_marginal`, graph-max coverage | `ExtensionTheory.lean` | standard |
| Anytime soundness | `anytime_soundness_runningBox` | `Stage5.lean` | standard |
| Cost law / negative result | `drqrs_cost_whp`, `b7_ratio_unbounded` | `Stage5Cost.lean`, `Stage3.lean` | standard |

## Appendix B — Pre-registration skeleton

Claims and negations; endpoint; δ = 0.05; decision family; n_cal ≤ 50; ≥ 200 nested resplits; ≤ 60 held-out decisions; SOTA bound derivation rules; comparators; seed list; exclusions; stopping rule; gates G0–G2 and S0–S2; timestamp; deviations log.

## Appendix C — Title clearance and search log

See §4.1. Full query strings, dates, databases, result counts and screening decisions are recorded in `results/title_clearance_2026-12-08.md` [to be created when the project starts].

---

*This proposal targets SOTA advantage only through falsifiable gates. With the currently known floor ordering (quantum floor above SOTA classical floors), the expected outcome is the Stage-1 boundary result. If Gate S0 or S1 fires, the correct action is to stop and publish that result, not to manufacture an advantage claim.*
