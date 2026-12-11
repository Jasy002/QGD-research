# Research blueprint: decision-conditioned quantum necessity in molecular energy ordering

**Status.** Discovery and blueprint only. Nothing was implemented, no experiment was run, and no existing file
(paper, submitted abstract, QGD-Δ, Stage 1, Stage 2, results, code, manuscript) was modified. The prior-art record is
in `BREAKTHROUGH_LITERATURE_AUDIT.md` (112 queries, 595 unique records, 348 forward citations, abstracts only).
The core mathematics is machine-checked in `RequestProject/QDecisionBand.lean`.

**Verdict in one line.** GO, but **as a separate research project**, not as an extension of the QGD-Δ paper. Its
novelty is narrow: it lies in how the problem is formulated, at the level of decisions. The quantum claim is a
resource-and-scaling claim, never a demonstrated advantage. A cheap pilot gate (§O.0) can kill it early.

---

## 0. How the candidate was found

* The starting point is your original question: decide which molecules can still change the downstream decision,
  give only those the quantum refinement they need, and stop once the ranking is resolved.
* Stage 2 showed the QGD-Δ feature map adds nothing measurable that is specific to quantum computation.
* Stage 3 and the A/B/C audit therefore pointed away from quantum *features* and toward quantum computation as
  the **refinement level itself**. This was C2 (stopping a quantum energy-difference calculation once the ordering
  is settled) and C\* (which spin-state orderings classical methods cannot certify).
* Neither passed all gates alone:
  * C2 had a weak "so what": stopping saves cost, but which decisions actually need the quantum level?
  * C\* had no mechanism: it says where classical methods fail, but not whether quantum computation fixes it.
* This mission screened 16 candidates (literature audit §4). The surviving candidate, K1, **fuses C2 and C\*** and
  adds one ingredient neither had. That ingredient is the **calibrated systematic floor of the quantum model**.
* Phase estimation solves the *active-space* Hamiltonian exactly. Decisions, however, depend on the *physical*
  energy difference, which also includes dynamic correlation and basis effects outside the active space.
* So for each decision, quantum refinement has value only if the margin exceeds that floor. The question "which
  decisions need a quantum computer?" thus becomes precise, falsifiable and measurable.
* arXiv 2609.16558 (2026) shows this effect directly on one selectivity problem: quantum active-space energies alone
  did not converge the decision-relevant relative energy.

---

## A. Final research question

> **For chemically consequential energy-ordering decisions in strongly correlated molecules, what fraction can be
> certified only by fault-tolerant quantum phase estimation? These are decisions that a budgeted classical method
> ladder leaves undecided at a calibrated error level, yet whose margin exceeds the calibrated systematic floor of the
> quantum active-space model. And what is the minimal decision-conditioned quantum cost, with anytime-valid stopping,
> to certify them, compared with uniform chemical-accuracy phase estimation and with an equally decision-adaptive
> classical ladder?**

## B. Scientific problem

* Quantum computing for chemistry is justified today by **per-energy, uniform-accuracy** resource estimates
  (chemical accuracy, 1.6 mHa, on every energy).
* Scientists, however, use energies to make **decisions**:
  * which spin state is the ground state;
  * which transition state controls selectivity;
  * which isomer or pose is lower.
* A decision needs only the sign of an energy difference to be certain. That requirement can be far looser than
  chemical accuracy (large margin) or far stricter (near-degenerate). It can also be **impossible to meet with any
  amount of active-space precision**, because the error is dominated by what the active space leaves out.
* Nobody currently knows how many real chemical decisions fall in the regime where exact active-space solution is
  both *necessary* (classical methods can't certify it) and *sufficient* (the floor is below the margin).
* This regime is the **quantum-decidable band**. Its size is the decision-level answer to "where will quantum
  computers matter in chemistry?".

## C. Why it matters

* **For quantum computing.** Resource estimates and "advantage tracker" instances (R1, R4, R9) set the agenda for
  hardware and algorithms. If the band is small, or dominated by futility, then exact active-space solution is not
  the bottleneck for chemical decisions, and the agenda should move toward floor reduction (dynamic correlation,
  embedding, basis). If the band is substantial, the project gives the first decision-level target list, together
  with its real cost.
* **For computational chemists.** They get a certified triage. Each decision comes out as *settled classically*,
  *worth quantum time (with a cost)*, or *not settleable by any active-space method*. Today this judgement is made
  informally, one system at a time (R2, R7).
* **For your original goal.** This is the quantum-chemistry-native realisation of selective, decision-aware quantum
  refinement with stopping. The quantum computer here is the expensive refinement level, which is the role the
  original question gave it.

## D. Closest prior work (abstract level; details in the literature audit §2)

| Work | What it did | Why it is not this project |
|---|---|---|
| R1 · arXiv 2406.06335 (2024), catalyst discovery with FTQC | Utility, classical hardness and QPE resources per ground-state problem for N₂-fixation catalysts; QPE ≈139k QPU-h vs DMRG ≈400k CPU-h | Per problem and per energy, fixed accuracy; no decision margin, no floor, no census, no stopping |
| R2 · arXiv 2202.01244 (2022), P450 classical vs quantum | DMRG+NEVPT2 / CCSD(T) convergence of spin gaps; qubitised-QPE estimates; a "classical–quantum advantage boundary" | One system family; boundary on energies and convergence; uncalibrated; no futility region |
| R7 · arXiv 2609.16558 (2026), SQD-TCC for Ti selectivity | Quantum active-space relative energies alone did not converge; dynamic correlation outside the active space changed the decision-relevant gap by >1 kcal/mol | One system; shows the floor mechanism but does not quantify or calibrate it, and has no decision rule |
| R3 · Nat. Commun. 2023, evidence for exponential advantage | No evidence of generic exponential advantage in ground-state energy estimation | Energy level |
| R13 · 2007.08697 and related | Direct phase-difference (gap) estimation | Fixed precision; no decision stopping |
| R15 · 2605.14672, 2606.28833, 2607.02888 | Decision-aware measurement allocation; decision kernels | Sampling estimators; no systematic floor; no molecular census |
| R4/R5/R6/R9 | Classical frontier (Fe₄S₄ CAS(54,36)); method-level timelines; utility perspective; chemical-accuracy resource estimates | All energy level and uniform accuracy |

## E. Exact research gap

* What has been done:
  * the classical–quantum boundary has been drawn on **energies at a uniform target**, for **single systems**
    (R1, R2, R9);
  * the floor problem has been demonstrated **anecdotally** (R7);
  * decision-driven stopping exists only for **sampling-type** estimators **without systematic floors** (R15).
* What remains unresolved:
  1. a **decision-level** definition of quantum necessity, with a calibrated systematic floor that separates
     "quantum precision helps" from "no precision helps";
  2. a **census** of real decisions under that definition, with uncertainty, as a function of active-space size and
     classical budget;
  3. a **matched comparison** of decision-adaptive QPE against decision-adaptive classical refinement, with the same
     stopping logic and the same error guarantee on both sides.

## F. Defensible novelty claim (narrowest form)

> Within the searched literature, no study was identified that, for a set of molecular energy-ordering decisions,
> (i) defines quantum necessity per decision via the margin of an energy difference rather than via uniform
> per-energy accuracy, (ii) calibrates the systematic floor of the quantum active-space model with a
> distribution-free guarantee and uses it to separate quantum-decidable from quantum-futile decisions, (iii) compares
> decision-adaptive phase estimation with an equally decision-adaptive classical ladder under a common anytime-valid
> error guarantee, and (iv) reports the resulting census with confidence intervals across active-space sizes.

Novelty classes:
* **Problem and question:** moderate. The "where is quantum needed" problem is known (R1, R2); the decision-level,
  floor-aware formulation is new within the search.
* **Mechanism and insight:** moderate. The prediction that chemical accuracy is neither necessary nor sufficient is
  proved (§K) and becomes testable through the census.
* **Algorithm:** low. Confidence-sequence stopping and conformal calibration are known tools.
* **Representation:** none claimed.
* **Evaluation:** moderate. The matched adaptive-vs-adaptive comparison is new.

No worldwide novelty is claimed.

## G. Hypothesis (H1, pre-registered; two primary parts)

* **H1a (existence).** At the largest tested active-space size and the pre-registered classical budget, the
  quantum-decidable band fraction β satisfies β > β₀ = 0.10, judged by the lower 95 % confidence bound.
* **H1b (decision-conditioned efficiency).** On the classically undecided decisions, the total quantum cost of
  decision-adaptive phase-difference estimation (with futility stopping) is at most ρ₀ = 0.25 of uniform
  chemical-accuracy QPE on the same decisions (95 % CI upper bound), with an empirical wrong-certificate rate ≤ α.
* **H1c (secondary; quantum-specific scaling).** The active-space size at which decision-adaptive QPE becomes cheaper
  than decision-adaptive DMRG, for band decisions, decreases as the excess margin |g| − b shrinks. In other words,
  the quantum benefit is concentrated in near-degenerate decisions.

## H. Null hypothesis

* **H0a:** β ≤ 0.10. The band is essentially empty: classical certification and floor-limited futility together
  account for almost all decisions.
* **H0b:** cost ratio ρ ≥ 0.25. Decision conditioning gives no material saving over uniform chemical-accuracy QPE
  on the undecided set.
* **H0c:** no dependence of the crossover on the margin.

## I. Proposed solution: the Decision-Band Certification framework (DBC)

1. **Decision set.** Each decision d is a pair of states (A, B) of one molecule (two spin states; two transition
   states). It has a true difference Δ_d = E_A − E_B.
2. **Classical certification ladder.** Levels: DFT consensus → DLPNO-CCSD(T) → CASPT2/NEVPT2 at moderate active
   space → DMRG-NEVPT2 with adaptive bond dimension → AFQMC.
   * Each level gives an estimate c_{d,ℓ} and a **group-conformal** half-width u_{d,ℓ}, calibrated on reference
     decisions and split by metal/ligand family.
   * The ladder is climbed only while undecided and while within the budget C.
3. **Quantum model of each decision.**
   * Active-space Hamiltonians H_A, H_B with n orbitals.
   * The quantum-model value is g_d = Δ_d^{AS,n} + δ_d, where δ_d is the classical dynamic-correlation and basis
     correction (e.g. NEVPT2/TCC on top of the active-space solution, as in R7/R8).
4. **Calibrated systematic floor.** b_d = q̂_{1−α_B} · σ̂_d.
   * q̂ is a conformal quantile of normalised residuals |Δ − g| / σ̂.
   * The residuals come from calibration decisions with high-level references: larger active spaces, CBS-corrected
     coupled cluster, and SSE17-type experiment-derived values with their stated uncertainty.
   * σ̂_d is a difficulty scale, for example the size of δ_d plus the change of g with n.
5. **Triage** (`regime` in the Lean file):
   * *classically certified* if u < |c|;
   * *quantum-decidable* if classically undecided and b < |g|;
   * *quantum-futile* if classically undecided and |g| ≤ b.
   * Because g is unknown before the quantum run, the triage of an undecided decision is made **sequentially** by the
     quantum run itself (step 6).
6. **Decision-adaptive phase-difference estimation.**
   * Run robust / statistical phase (difference) estimation on the pair, from trial states with overlaps p_A, p_B.
   * Maintain an anytime-valid confidence sequence ĝ_t ± w_t.
   * **Certify** sign(ĝ_t) as soon as |ĝ_t| > b + w_t.
   * **Declare futile** as soon as [ĝ_t − w_t, ĝ_t + w_t] ⊂ [−b, b].
   * Otherwise **stop at budget** and refer the decision.
7. **Output per decision:** the certified sign, or "futile: floor-limited", or "unresolved at budget", plus the
   cost spent. **Output per study:** the census (β, futile fraction φ, classically certified fraction) with CIs, the
   cost ratios, and the crossover curves.

## J. Why quantum? (hard gate)

1. **Resource and mechanism.** Phase estimation on the active-space Hamiltonian returns eigenvalue (differences) at
   Heisenberg-limited cost. That cost is ∝ λ/ε walk steps, times a 1/p overlap factor, for precision ε, where λ is
   the block-encoding normalisation. The cost is **polynomial in active-space size** at fixed ε and overlap.
2. **What it accesses.** The exact (FCI-quality) spectrum of the strongly correlated active space. That is precisely
   the information whose classical cost grows exponentially in the worst case and is heuristic in practice
   (DMRG/SHCI/AFQMC).
3. **Why a classical analogue may be insufficient.**
   * For large, strongly entangled active spaces, the cost of classical heuristics at a fixed error rises steeply
     (R2, R3 and R4 document both the steepness and the moving frontier).
   * Decision-adaptivity lowers the classical cost too, so the project gives the classical side the **same**
     adaptivity.
4. **Strongest classical alternative.** Decision-adaptive DMRG-NEVPT2 (bond-dimension escalation with extrapolation
   error bars), plus AFQMC with adaptive sampling, plus a Δ-ML spin-gap model with conformal intervals.
5. **Matched experiment.** The same decisions, the same floor b, the same stopping rule and the same α. Only the
   estimator differs (QPE emulation with fault-tolerant Toffoli costing, vs DMRG/AFQMC with wall-clock costing).
6. **What falsifies the quantum hypothesis.**
   * The band is empty (H0a). Then exact active-space solution never changes a certifiable decision, whoever
     provides it.
   * Or the decision-adaptive classical ladder certifies every band decision more cheaply than decision-adaptive
     QPE at all tested and extrapolated sizes (H0c).

The claim is **not** "quantum is more expressive" and **not** "quantum is faster" in general. It is that a
specific, measurable set of decisions needs exact active-space spectra and has margins above the floor, and that the
cost of certifying exactly those decisions scales as 1/(|g| − b) on a quantum computer.

## K. Mathematical formulation

**Objects.**
* Decisions d ∈ D, each with true difference Δ_d.
* Classical certifier: estimate c_d, half-width u_d, with P(|Δ_d − c_d| > u_d) ≤ α_C (group split-conformal).
* Quantum-model value g_d, with floor b_d: P(|Δ_d − g_d| > b_d) ≤ α_B (conformal over calibration decisions).
* Quantum estimator: confidence sequence (ĝ_t, w_t) with P(∃t : |g_d − ĝ_t| > w_t) ≤ α_Q.

**K1. Floor characterisation** (Lean `QDB.sign_determined_iff`). For b ≥ 0, exact knowledge of g determines
sign(Δ) for every admissible Δ (|Δ − g| ≤ b) **iff** b < |g|. If |g| ≤ b, both signs remain admissible, so no
quantum precision can settle the decision. This converse is what makes "futile" a theorem rather than a heuristic.

**K2. Stopping rule.**
* Certify sign(ĝ_t) at τ = inf{t : |ĝ_t| > b + w_t}.
* Soundness (`QDB.stop_rule_sound`): on the floor and coverage events, the certified sign is correct.
* Firing (`QDB.stop_rule_fires`): the rule fires once 2w_t < |g| − b.

**K3. Cost laws.**
* **Phase-estimation type**, w = κ/T (T is total evolution time or walk steps). It suffices that
  T > 2κ / (|g| − b) (`QDB.heisenberg_time_suffices`).
* **Sampling type**, w = σ/√N. It suffices that N > 4σ² / (|g| − b)² (`QDB.sampling_shots_suffice`).
* So the decision-conditioned quantum cost of decision d is

  C_Q(d) ≈ (Toffoli per walk step)_d · (2κ_d / (|g_d| − b_d)) · (1/p_d) · L(α_Q),

  where L(α) is the logarithmic overhead of an anytime-valid confidence sequence (O(log log T + log 1/α)).
* For comparison, uniform chemical-accuracy QPE on two states costs C_Q^unif(d) ≈ (Toffoli/step)_d · 2·√2·κ_d/ε_chem
  · (1/p_d) · log(1/α).

**K4. Chemical accuracy is neither necessary nor sufficient** (`QDB.chemAcc_not_sufficient`,
`QDB.chemAcc_not_necessary`).
* If |g| ≤ b + ε, there are ε-accurate estimates with which no certificate is possible.
* If |g| > b + 2w, half-width w (possibly ≫ ε) already certifies.
* Hence C_Q(d)/C_Q^unif(d) ≈ ε_chem / (√2 (|g_d| − b_d)): below 1 for comfortable margins, above 1 near the floor.

**K5. Census.**
* Each decision falls in exactly one regime (`QDB.band_trichotomy`): classically certified (u < |c|),
  quantum-decidable (|c| ≤ u, b < |g|), or futile (|c| ≤ u, |g| ≤ b).
* Fractions: β (band), φ (futile), and 1 − β − φ (classical).
* All three are reported as functions β(n, C), φ(n, C) of active-space size n and classical budget C, with
  cluster-bootstrap CIs (clusters = complexes).

**K6. Combined validity** (`QDB.wrong_decision_prob_le`). If a wrong certificate requires a failure of classical
coverage, floor coverage or quantum coverage, then P(wrong) ≤ α_C + α_B + α_Q. With α_C = α_B = α_Q = α/3, the
whole pipeline makes a wrong certificate with probability ≤ α.

**K7. Matched comparison and crossover.**
* C_C(d) is the cost of the decision-adaptive classical ladder to reach 0 ∉ c ± u at the **same** b and α. For DMRG
  it is modelled from measured bond-dimension and discarded-weight extrapolation curves, as a function of n and of
  the required precision (|g| − b)/2.
* The crossover is n*(d) = min{n : C_Q(d; n) < C_C(d; n)}, reported in common units (energy-to-solution or dollar
  cost, with stated conversion assumptions).
* H1c predicts that n* decreases as |g| − b decreases.

**Assumptions stated openly.**
* Exchangeability of calibration and test decisions within the group split; violations are tested out of family.
* The floor references are themselves imperfect: their stated uncertainties are added to the residual scores.
* QPE statistics are emulated **exactly** from the eigenvalues and trial-state overlaps of the active-space
  Hamiltonians. This is valid because the outcome distribution of ideal (robust/statistical) phase estimation
  depends only on {E_k, |⟨ψ_k|φ⟩|²}. Early-FT logical noise is added as a perturbation model.

## L. Architecture

```
Decision set D (spin-state orderings; competing transition states)
        │
        ▼
Classical ladder (budget C, decision-adaptive, group-conformal u)
  DFT-consensus → DLPNO-CCSD(T) → CASPT2/NEVPT2 → DMRG-NEVPT2 (adaptive M) → AFQMC
        │ certified? ──yes──► CLASSICALLY CERTIFIED (stop)
        │ no
        ▼
Quantum model of the decision: active space n, H_A, H_B, trial states (p_A, p_B),
classical correction δ, calibrated floor b (conformal on reference decisions)
        │
        ▼
Decision-adaptive phase-difference estimation (anytime-valid CS: ĝ_t ± w_t)
   |ĝ_t| > b + w_t ─────────► QUANTUM-CERTIFIED (sign, cost C_Q)
   [ĝ_t ± w_t] ⊂ [−b, b] ───► FUTILE: floor-limited (send to floor reduction: larger n, better δ, basis)
   budget hit ──────────────► UNRESOLVED (refer)
        │
        ▼
Census β(n,C), φ(n,C) with CIs · cost ratios vs uniform QPE · crossover n*(d) vs adaptive classical
```

In the proof-of-concept, the "quantum" box is an **exact emulator** of QPE outcome statistics plus fault-tolerant
resource costing (Toffoli counts for double-factorised or THC qubitisation, with published cost formulas). It is not
quantum hardware.

## M. Strongest classical controls

1. **Decision-adaptive DMRG-NEVPT2**: bond-dimension escalation with extrapolated error bars, under the **same**
   stopping rule and floor (the classical twin of DBC).
2. AFQMC with adaptive sampling and its statistical error bars.
3. DLPNO-CCSD(T) and CASPT2/NEVPT2 with group-conformal intervals.
4. A Δ-ML spin-gap model trained to CASPT2/CC level (the R16-type 500-complex approach), with conformal intervals.
5. DFT consensus (several functionals) with conformal intervals: the cheap baseline.
6. **Uniform policy**: send every classically undecided decision to QPE at chemical accuracy (the H1b comparator).

## N. Quantum-specific controls

1. **Estimator class swap**: identical decision logic with a sampling-type estimator (VQE-like expectation,
   cost ∝ 1/(|g| − b)²) vs phase estimation (∝ 1/(|g| − b)). This isolates the Heisenberg-scaling contribution.
2. **Overlap ablation**: Hartree–Fock vs CASSCF vs low-bond-dimension MPS trial states. Tests the 1/p factor and
   checks that no conclusion depends on an optimistic overlap.
3. **Direct phase difference vs two separate energies**: tests correlated-error cancellation.
4. **Active-space sweep n**: the "quantum resource sensitivity curve" of b(n), β(n) and C_Q(n). If b does not fall
   as n grows, quantum precision cannot help, whatever the hardware.
5. **Classical twin of the stopping rule** (= M1): separates the gain from decision-adaptivity from the gain from the
   quantum estimator.
6. **Early-FT noise model**: logical error per Toffoli, swept until validity (wrong rate ≤ α) breaks.
7. **Floor-misspecification injection**: shift b by ±50 % to show how the validity and futility calls fail.

## O. Decisive experiment

**O.0 Pilot gate (cheap; run first).**
* Use about 20 decisions from published benchmark sets whose references already include multiple active-space
  sizes and dynamic-correlation corrections (for example SSE17-type spin-state data and P450/Fe–porphyrin models).
* Compute the floor proxy |g(n_max) + δ − Δ_ref| and the classical half-width u from published method errors.
* **Kill** if the floor proxy exceeds u for ≥ 90 % of the classically undecided decisions. That would make the band
  empty before any quantum costing.

**O.1 Decisive experiment.**
* **Decisions.** A pre-registered set of 60–100:
  * spin-state orderings of first-row transition-metal complexes (an SSE17-type set extended with heme/P450 and
    Fe/Co catalyst models);
  * plus about 20 competing-transition-state selectivity decisions (R7-type).
* **Split.** Calibration vs test by metal/ligand family (group split, no complex in both); about 40/60.
  * Floors and conformal widths are fitted on calibration only.
  * Every decision rule, threshold (β₀, ρ₀, α), budget C and active-space protocol is frozen before test.
* **Computation.**
  * DMRG at converged bond dimension for active spaces n ∈ {≈16, 24, 32, 40+}, giving exact-quality spectra and
    overlaps.
  * Dynamic correlation δ (NEVPT2/TCC-type).
  * QPE emulation: ≥ 1,000 independent emulated runs per decision for the validity rate.
  * Toffoli costing.
  * The decision-adaptive classical ladder.
* **Primary outputs.** β and φ with 95 % CIs at n_max (H1a); the cost ratio ρ with 95 % CI (H1b); the empirical
  wrong-certificate rate with its Clopper–Pearson CI.
* **Statistics.**
  * Cluster bootstrap over complexes (10,000 resamples).
  * One-sided tests against β₀ and ρ₀.
  * Holm correction over H1a, H1b, H1c.
  * Effect sizes: β, ρ and median C_Q/C_C with BCa CIs.
  * 5 seeds for each stochastic component (AFQMC, QPE emulation, DMRG sweeps' initial guesses).
* **Robustness.** α ∈ {0.05, 0.10}; three active-space selection protocols (AVAS-type, entanglement-based, QICAS-type);
  two basis sets; two floor-calibration variants; out-of-family test.
* **Why this single experiment is decisive.** It measures directly whether the set of decisions that need, and can
  use, exact active-space spectra is non-empty. It also measures whether certifying them costs materially less when
  decision-conditioned, under one error guarantee, against an equally adaptive classical competitor.

## P. Falsification (what kills the idea)

* **Kill 1 (pilot or main).** The upper 95 % bound of β < 0.05 at n_max, and the β(n) curve is not increasing.
  Exact active-space solution then essentially never changes a certifiable decision.
* **Kill 2.** The empirical wrong-certificate rate exceeds α by more than its CI. The floor cannot be calibrated, so
  the framework is invalid.
* **Kill 3 (quantum-specific part only).** At every tested and extrapolated n, the decision-adaptive classical twin
  certifies band decisions at lower cost than decision-adaptive QPE, and the gap does not shrink with |g| − b.
  The decision-level framework would survive as a classical triage tool, but the quantum claim would be dropped.

## Q. Scientific utility if it succeeds

* A **certified, decision-level target list** for fault-tolerant quantum chemistry, with a quantum cost per
  decision.
* A triage tool for chemists: each decision is settled classically, worth quantum time, or floor-limited.
* An evidence-based replacement for the uniform chemical-accuracy target in resource estimates.
* Measurable quantities: β and φ; the cost ratio ρ; the number of wrong decisions avoided; expensive calculations
  saved; the crossover n\*.

## R. Failure value

* **Band empty.** This is a quantitative, decision-level negative result: for this class of chemistry decisions,
  the bottleneck is the floor (dynamic correlation, basis, embedding), not exact active-space solution. That
  redirects quantum-algorithm effort toward floor reduction and is publishable as such.
* **Floor not calibratable.** This shows that uncertainty-aware quantum chemistry needs better reference data before
  any advantage claim can be checked.
* **Classical twin wins.** DBC survives as a classical, certified, decision-adaptive triage method, which fits the
  certification line of the existing work.

## S. Computational requirements (planning estimates, not measurements)

| Component | Estimate | Note |
|---|---|---|
| DMRG spectra (2–3 states × 4 active-space sizes × ~80 complexes ≈ 800 runs) | ~10⁵–10⁶ CPU-h | Dominant cost; scales down 4–5× for a 20-complex pilot |
| Dynamic-correlation corrections (NEVPT2/TCC-type on DMRG references) | ~10⁴–10⁵ CPU-h | Use RDM approximations where needed |
| Classical ladder (DFT, DLPNO-CCSD(T), CASPT2/NEVPT2, AFQMC) | ~10⁴–10⁵ CPU-h | AFQMC on GPUs where available |
| QPE emulation + Toffoli costing | < 10³ CPU-h | Cheap once spectra and overlaps exist |
| Pilot O.0 | ~10³–10⁴ CPU-h, mostly reuse of published data | Run first |
| Expertise | Multireference electronic structure, DMRG, FT resource estimation, conformal statistics | The main feasibility risk is expertise, not compute |
| Software | Open-source (PySCF, block2-type DMRG, open QPE resource-estimation formulas) | Everything pre-registered and released |

These figures are order-of-magnitude planning estimates from typical published DMRG costs. They were not measured
here and must be re-estimated in the pilot.

## T. Minimal change to existing work

* **UNCHANGED:**
  * the existing research question;
  * the QGD-Δ baseline;
  * the Stage 1 and Stage 2 validated results;
  * the existing conformal certification framework;
  * the submitted abstract;
  * all code and manuscript files.
* **ADDED (to the existing paper):** nothing is required. Optionally, one sentence of future work can point to this
  project once it exists. That is not done now, because of the freeze.
* **REPLACED:** nothing.
* **NEW SEPARATE COMPONENT:** this is a **separate paper and project**. It changes the central scientific problem
  (QM9 isomer ordering with QML features → strongly correlated decisions with phase estimation as the refinement
  level), so it must not be forced into the QGD-Δ paper.
* **Reused intellectually:** the decision-relevance and bias-floor theory (DRQR, `THEOREM_MAP.md`), the
  group-conformal edge machinery (E1), the differential-bias model (Stage 4) and the new Lean core in
  `RequestProject/QDecisionBand.lean`.
* **A separate zero-cost observation, not run because of the freeze:** QM9-type isomer decisions are not strongly
  correlated, so DBC predicts their band is empty. The referred pairs of the frozen certifier would be resolved by
  classical coupled cluster. This is a prediction, not a result.

## U. Expected paper contributions (no hype)

1. A decision-level definition of quantum necessity for molecular energy ordering, with a proved floor converse and
   proved cost laws (machine-checked).
2. A calibrated, anytime-valid decision-band certification procedure (DBC) usable with any phase-estimation variant.
3. The first census, within the searched literature, of quantum-decidable vs floor-limited vs classically certified
   decisions on a benchmark of spin-state and selectivity decisions, with confidence intervals across active-space
   sizes.
4. A matched adaptive-vs-adaptive quantum–classical cost comparison and crossover analysis.
5. Open data and code: decisions, spectra, overlaps, floors and resource counts.

## V. Hostile-reviewer verdict

| # | Objection | Answer |
|---|---|---|
| 1 | "Done before (R1, R2)." | R1 and R2 work per energy at a uniform target on single systems, with no calibrated floor, no futility converse and no decision census. The claim is restricted to that combination (§F). |
| 2 | "Is the problem important?" | Resource estimates steer the field (R1, R4, R9). Whether quantum precision changes real decisions is the question practitioners ask (R6). |
| 3 | "Why quantum?" | Exact active-space spectra at polynomial cost with 1/(|g| − b) scaling (§J). The claim is limited to decisions in the band. |
| 4 | "Classical methods can do it." | Possibly, and the project tests exactly that with a decision-adaptive classical twin (M1). Kill 3 is the stated outcome if so. |
| 5 | "No quantum computation is performed." | Correct, and stated. The PoC is hardness class **B**, with exact emulation of QPE statistics and FT costing. The large-n claim is a scaling hypothesis (class **D/E**). No advantage is claimed. |
| 6 | "The benchmark is arbitrary." | The decision set, splits, thresholds and protocols are pre-registered. Two decision families, out-of-family tests. |
| 7 | "It doesn't scale." | Emulation needs exact spectra, so the PoC stops near n ≈ 40–50. Beyond that, only resource costing and a fitted floor trend are extrapolated, and they are labelled as extrapolation. |
| 8 | "Generalisable?" | The formulation applies to any sign decision (conformers, poses, redox ordering). Generalisation is claimed only for the tested families. |
| 9 | "The floor references are wrong." | Reference uncertainty is added to the residuals; floor-misspecification injection (N7); experiment-derived references where available. |
| 10 | "Artifact of the active-space choice." | Three selection protocols, n sweep, basis variation. |
| 11 | "Unfair comparison." | Same decisions, floor, α and stopping rule on both sides. Costs are reported in two currencies with explicit conversion assumptions. |
| 12 | "Reproducible?" | Open-source codes, released spectra and overlaps, fixed seeds, pre-registration. |
| 13 | "What would invalidate the main claim?" | Kills 1–3 (§P). |
| 14 | "Guided-LH complexity already says precision decides hardness." | It motivates the 1/ε cost. But the margin-to-norm ratio is tiny for **all** chemical decisions, so complexity theory alone cannot draw the practical band. The census is needed. |
| 15 | "The classical frontier moves (R4)." | The band is defined relative to a stated classical budget C and is re-measurable. A shrinking band over time is itself a reportable finding. |

**Residual risks that cannot be removed in advance:**
* the band may be empty (high prior plausibility given R3, R4 and R7);
* multireference expertise and HPC access are required;
* the novelty is a formulation-level novelty, not a new algorithm.

None of these is a scientific flaw. Each is a stated risk with a defined outcome.

## W. Final GO / NO-GO

**Critical-rule checklist** (judgement; reasons in the sections cited):

| Gate | Status | Where |
|---|---|---|
| Important scientific problem | ✔ | B, C |
| Clearly unresolved | ✔ (within searched literature; abstract-level evidence) | E, audit §3 |
| Defensible prior-art distinction | ✔ (narrow) | F |
| Useful solution | ✔ | I, Q |
| Quantum-specific scientific mechanism | ✔ (phase estimation of exact active-space spectra; 1/(\|g\| − b) law) | J, K3 |
| Strong classical comparison | ✔ (decision-adaptive classical twin) | M |
| Falsifiable hypothesis | ✔ | G, H, P |
| Experimentally testable | ✔ (classical emulation and FT costing; no hardware needed) | O |
| Reproducible | ✔ | O, S |
| Computationally feasible | ✔ with HPC and multireference expertise (main practical risk) | S |
| Scientifically interpretable | ✔ (three-regime census) | K5 |
| Potentially generalisable | ✔ (any sign decision) | V8 |
| Stronger than adding another QML model | ✔ (no QML component) | — |
| Publishable if supported, and informative if not | ✔ | R, U |
| No unsupported quantum-advantage claim | ✔ (class B PoC; scaling hypothesis only) | V5 |

**Decision: GO, for a separate project, not for an extension of the existing paper.**
* The existing QGD-Δ work stays frozen and remains the fallback and the current paper.
* Implementation should start only with the pilot gate O.0. If the pilot triggers Kill 1, stop and report the
  negative census.
* A NO-GO would apply to any attempt to fold this into the QGD-Δ manuscript: it replaces the central scientific
  problem, so it fails the minimal-disruption requirement for that paper.

---

## Blueprint checklist (Section 21 of the brief)

1. Final RQ: §A
2. Gap: §E
3. Novelty claim: §F
4. Solution: §I
5. Mathematical model: §K
6. Architecture: §L
7. Controls: §M, §N
8. Decisive experiment: §O
9. Falsification criteria: §P
10. Computational requirements: §S
11. Integration with existing work: §T
12. Manuscript contribution structure:
    * (1) Introduction: decisions vs energies;
    * (2) Theory: band, floor converse, cost laws;
    * (3) DBC procedure and guarantee;
    * (4) Decision benchmark and calibration;
    * (5) Census results;
    * (6) Matched cost comparison and crossover;
    * (7) Ablations and robustness;
    * (8) Limitations: emulation, scaling extrapolation, reference quality.
