# Decision-Relevant Quantum Refinement (DRQR)
## Review of the drafts and a revised mathematical model for your research question

**Research question (unchanged):** in hybrid quantum–classical drug discovery, instead of
running expensive quantum calculations on every molecule,
(i) work out **which molecules can actually change the downstream screening decision**,
(ii) give each of those molecules **only the quantum fidelity it needs**, and
(iii) **stop quantum computation** once the relevant ranking is resolved well enough.

Files in this project:

| File | Contents |
|---|---|
| `REPORT.md` | this document (review, novelty assessment, revised model, algorithm, evaluation plan) |
| `RequestProject/DecisionRelevance.lean` | decision layer: certificates, the *can-flip ⇔ ambiguous* theorem, certified stopping, monotonicity, per-molecule precision requirement |
| `RequestProject/FidelityLadder.lean` | fidelity ladder with bias floors: impossibility, exact minimal shot counts, cheapest-sufficient-level optimality, adaptive ≤ uniform cost |
| `RequestProject/Guarantee.lean` | probabilistic guarantee (false-certification bound) and the anytime risk-budget split |
| `RequestProject/DraftCorrections.lean` | machine-checked corrections and counterexamples to claims in the drafts |

All Lean files build with no `sorry` and use only the standard axioms
(`propext`, `Classical.choice`, `Quot.sound`).

---

## Part A — Review of the drafts

The ten PDFs contain **four distinct manuscripts** (with duplicates):

* **D1** "A Task-Aware Multi-Qubit Hybrid Quantum–Classical Architecture for Drug Discovery"
  — long 24-page version (`drug (1).pdf` and `drug (4).pdf` have identical text).
* **D2** The same paper in journal format, 10 pages (`drug (6).pdf` and `drug000.pdf`, which differ
  only in the "Received" date); `drug (7).pdf` is a variant with figures, `drug (8).pdf` a 6-page
  short version with a results table.
* **D3** A "Quantum Machine Intelligence" version of the same paper with an "information-theoretic"
  subtitle (`drug (5).pdf`).
* **D4** A separate paper, "Enhanced Molecular Property Prediction via Hybrid Graph Attention Quantum
  Networks" (GAT-PQC) (`drug (2).pdf`, `drug (3).pdf`, `drug (9).pdf`; (3) and (9) have identical text).

### A.1 Strengths

1. **You are asking the right question.** The central idea in D1–D3 is that what matters is
   *decision reliability and ranking stability, not chemically exact energies*, and that quantum
   resources should be spent *selectively*. That is a sound and useful framing, and it is exactly
   your research question.
2. The margin theorem (D2 Thm 5.1: if `|δᵢ| ≤ ε` and `|Eᵢ − Eⱼ| > 2ε`, the order is preserved) is
   **correct**, and its proof is correct (formalized: `ranking_stability`).
3. The cost-penalized risk `R(π) = E[L] + λE[C]` is a reasonable objective.
4. The standard background (Born–Oppenheimer Hamiltonian, second quantization, Jordan–Wigner,
   VQE, depolarizing channel, trace-distance contraction in D4, the form of permutation-equivariant
   linear layers in D4) is mostly stated correctly.
5. The drafts are candid that they are *not* claiming universal quantum advantage.

### A.2 Mathematical errors (ordered by how much they matter for your research question)

Items marked **[Lean]** are machine-checked in `RequestProject/DraftCorrections.lean`.

**Errors that affect the allocation question directly**

1. **The escalation rule `σ(x) > τ` is not decision-aware.** [Lean:
   `uncertainty_threshold_not_decision_relevant`] Whether quantum refinement can change the decision
   depends on *where the molecule's interval sits relative to the selection boundary*, not on its
   width alone. The Lean example has three molecules and top-1 selection: the molecule with the
   widest interval `[0,5]` is certainly rejected (refining it is wasted work), while the two narrow
   molecules `[9,10]` and `[8.5,9.5]` are the ones that decide the outcome. It is proved that **no
   threshold `τ`** makes "width > τ" pick out exactly the decision-relevant molecules.
2. **"Proposition/Theorem: `σ(x) > τ* ⇔ ΔR_q(x) > λ(C_q − C_cl)`" is not a theorem.** The
   right-hand side is the *definition* of a myopic value-of-information rule. It matches a threshold
   on σ only if the expected loss reduction `ΔR_q` is a monotone function of σ alone, and item 1
   shows that it is not. The "proof" ("comparing marginal benefit against marginal cost") only
   restates the definition.
3. **"Bayesian updating reduces uncertainty monotonically, `σ_{k+1} ≤ σ_k`" is false.**
   [Lean: `posterior_variance_can_increase`] One observation can *increase* the posterior variance
   (in the Lean example it goes from prior 0.09 to posterior 0.25). Only the **expected** posterior
   variance is non-increasing [Lean: `expected_posterior_variance_le`]. Since the drafts use this
   claim to justify "convergence toward stable rankings", the stopping logic has no valid basis
   as written.
4. **"More shots ⇒ better ranking reliability" ignores bias.** `Var(E) = Σ c_k² Var(P_k)/N_k`
   only controls statistical error. Active-space truncation, ansatz limits, incomplete VQE
   optimization and residual hardware bias add a **bias floor** that does not shrink with shots.
   [Lean: `level_cannot_resolve`] A fidelity level with bias `b` can **never** resolve a decision
   gap `Δ ≤ 2b`, however many shots it gets. (The variance formula also ignores covariances when
   commuting Pauli terms are measured together in one basis.)
5. **The rank-inversion bound** `P(Ẽᵢ > Ẽⱼ) ≤ exp(−(Eⱼ−Eᵢ)²/(4σ²))` is claimed for errors that are
   "independent, zero mean, variance σ²". **That assumption is not enough.** [Lean:
   `variance_only_tail_bound_fails`: a three-point error law with σ² = 1 and gap 9 has inversion
   probability 0.009925 > e^{−20.25}.] You need sub-Gaussian errors with variance proxy σ²
   (for example, bounded single-shot outcomes via Hoeffding). In D3 the same bound is stated under
   `|δ| ≤ ε`, where σ is never defined.
6. **Figure 4 contradicts Theorem 5.1.** [Lean: `figure4_gap_not_sufficient`,
   `ranking_stability_tight`] With E₁ = −5.20, E₂ = −4.80 and ε = 0.2, the gap is 0.40 = 2ε, **not**
   > 2ε. A tie Ẽ₁ = Ẽ₂ = −5.0 is attainable. The theorem is tight, so the figure does not
   illustrate it.
7. **Binding-energy error propagation.** `ΔE_bind = E_complex − E_protein − E_ligand`. If each energy
   has error ≤ ε, then ΔE has error up to 3ε, so the ranking condition must be `|ΔEᵢ − ΔEⱼ| > 6ε`,
   not `> 2ε`. In addition, the supermolecular ΔE of a protein complex cannot be computed by VQE.
   In practice it is an embedded fragment/active-space quantity, and ranking by electronic ΔE
   ignores entropy, solvation and conformational averaging (ΔG).

**Errors in the screening/QAOA part**

8. **The QUBO → Ising map is wrong.** [Lean: `qubo_spin_map_sign_flip`, `qubo_to_ising`] Substituting
   `zᵢ = (1 − Zᵢ)/2` changes the coefficients. Keeping `wᵢ, wᵢⱼ` unchanged can **reverse** the
   optimum (for `C(z) = z` the minimizer of `H = Z` is the maximizer of `C`). The correct map is
   `Jᵢⱼ = Wᵢⱼ/4`, `hᵢ = −wᵢ/2 − ¼Σⱼ Wᵢⱼ`, `c₀ = ½Σwᵢ + ⅛ΣᵢΣⱼ Wᵢⱼ`. D1 also writes `H_C` directly in
   terms of `zᵢ` in one place.
9. **Top-k selection does not need QAOA.** An unconstrained `min Σ wᵢzᵢ + Σ wᵢⱼzᵢzⱼ` with no
   cardinality constraint does not encode "select k candidates". Plain top-k selection is a sort
   (O(n log n)). A combinatorial problem only arises with pairwise diversity/redundancy terms plus a
   cardinality constraint, and then you have to argue why QAOA should beat classical heuristics.
10. **CVaR is misinterpreted.** In CVaR-QAOA (Barkoutsos et al., 2020) the CVaR is taken over the
    *measurement-outcome distribution of the circuit*. For minimization it averages the **best**
    α-fraction of sampled bitstrings, as an optimization aid. It does not detect "rare toxicity"
    or tail risk of a molecule. The drafts conflate two different distributions: the QAOA sampling
    distribution and the uncertainty about a molecule's property. Also, `F(γ,β) = CVaR_α(⟨ψ|H_C|ψ⟩)`
    is ill-typed, because `⟨ψ|H_C|ψ⟩` is a number and CVaR applies to the distribution of measured
    costs.
11. "Interference amplifies low-probability high-cost states" and "amplitude-level access enables
    efficient estimation of tail statistics that require exponential sampling classically" are
    unsupported. Amplitude amplification gives at most a **quadratic** saving (`O(1/√p)` versus
    `O(1/p)`), so `p ∼ e^{−N}` stays exponential. Preparing `Σ√p(x)|x⟩` for a molecular distribution
    is itself a hard problem. QAOA does not implement amplitude amplification.

**Errors in the complexity/physics background**

12. **The QMA argument is reversed.** QMA-hardness of the electronic-structure problem means it is
    unlikely to be efficiently solvable **even on a quantum computer** (unless QMA ⊆ BQP). The
    classical statement would need QMA ⊆ BPP, not "BPP = BQP". So the theorem undercuts, rather
    than supports, a claim of quantum advantage for ground-state energies. In D3 the proof sketch
    also goes the wrong way: hardness needs a reduction **from** k-local Hamiltonian **to**
    electronic structure, not the reverse. "Fermions encode universal QC via Jordan–Wigner" is not
    a hardness proof.
13. `dim(H) ∼ O(2^N)` in the number of electrons is inconsistent with the later (correct)
    `dim = C(M, N) ≤ 2^M` in the number of spin orbitals M.
14. "Qubit requirements reduced to `O(2^{M_act})`": the **number of qubits** is `M_act` (spin orbitals
    under Jordan–Wigner). `2^{M_act}` is the Hilbert-space dimension.
15. The canonical anticommutation relations are incomplete: `{a_p, a_q} = {a_p†, a_q†} = 0` is also
    required. The index order in `h_pqrs a_p† a_q† a_r a_s` has to match the integral convention
    (physicists' `⟨pq|sr⟩` or the chemists' convention).
16. "The variational principle guarantees `E(θ) ≥ E₀` even under noise": this holds for the exact
    expectation `Tr(Hρ)` of any state, but **finite-shot estimates** and **error-mitigated** (e.g.
    ZNE-extrapolated) values can fall below `E₀`.
17. The notation `σ(x) = Var[ŷ(x)]` (D1, D2) should be `σ = √Var`. D3 fixes this.
18. The Spearman formula `1 − 6Σd²/(n(n²−1))` is valid only without ties.

**Errors in D4 (GAT-PQC)**

19. The "attention semiring" `(ℝ≥0, log-sum-exp, +)` with `0⊕ = −∞`: `−∞ ∉ ℝ≥0`, so the carrier must
    be `ℝ ∪ {−∞}`. The version in `drug (2).pdf`, `a ⊕ b = log(eᵃ + eᵇ) − log Z`, is not
    associative.
20. Theorem 3.1 (approximate *any* L² function with `L = O(ε^{−1/2})`) is false as stated. A
    re-uploading circuit with L encodings of `R_Z(x)` gives a **trigonometric (Fourier) polynomial**
    of bounded degree (Schuld–Sweke–Meyer 2021), not a "polynomial expansion", and approximation
    rates need smoothness assumptions. The "kernel" `|⟨ψ(x)|ψ(x')⟩|²` also depends on θ.
21. Theorem 3.2 imitates the mutual-information generalization bound (Xu–Raginsky). That bound is
    on the **generalization gap of one model** and needs a sub-Gaussian loss. It is not a bound on the
    improvement of a quantum model over a classical one.
22. "π·sigmoid ∈ [0, π)" should be (0, π). Minor.

### A.3 Presentation and integrity problems (important before any submission)

* **Reported results with no experiment behind them.** D2/D8 state "Benchmarking demonstrates…",
  "Results confirm…", and D8 gives a table (Spearman 0.72 → 0.89, "+23.6%"). D3 gives *different*
  numbers for supposedly the same benchmark (0.72/0.78/0.81/0.86 in Table 1; 0.78 → 0.88 in the
  ablation, where "+CVaR" is 0.84 but "Hybrid (CVaR-Opt)" is 0.86 in Table 1). No dataset, hardware,
  shot budget, active space or protocol is described. Reviewers will treat this as fabricated
  unless it is backed by real runs. Remove every number you cannot reproduce.
* Duplicated sections (D1 repeats "Quantum-triggered escalation…" and "Quantum-assisted
  optimization…" verbatim). Empty section headers ("Complexity-theoretic limits of classical
  simulation", "Ranking stability and error bounds"). Empty reference list in D1. Placeholders
  ("Your Name", `github.com/yourusername`, `zenodo.XXXXXX`).
* Several references need checking. For example, Whitfield–Biamonte–Aspuru-Guzik, Mol. Phys. 109,
  735 was published in **2011**, not 2014. The trapped-ion reference is cited as "56-qubit" in the
  bibliography but as "32-qubit instances" in the text.
* The NV-sensing layer is presented as a routine validation step. Detecting single protein–ligand
  binding events by NV magnetometry in a screening workflow is speculative and should be framed
  as future work.

### A.4 Novelty verdict on the drafts

As written, **the novelty is weak**. The drafts combine standard building blocks (VQE, QAOA,
CVaR-QAOA, active spaces, error mitigation, NV sensing) into a system diagram, and the mapping
`f : T → Q` is never actually specified (no cost function is instantiated or optimized). The two
formal "decision" contributions, the σ-threshold rule and the "optimal threshold" proposition, are
respectively not decision-aware and not a theorem. The one correct theorem (margin ⇒ order
preserved) is elementary. The **research question itself is good and, as far as I can tell,
under-served**. What was missing is a mathematical model that answers it. Part B supplies one.

---

## Part B — Revised method: Decision-Relevant Quantum Refinement (DRQR)

The robust change is this: **quantum resources are allocated to *decisions*, not to *molecules* or
to *uncertainty*.** The rest of the pipeline (classical library reduction, active-space quantum
chemistry, heterogeneous hardware) is kept. The ill-founded pieces (σ-threshold, QUBO/QAOA for
top-k, CVaR-as-tail-risk) are replaced by a certified decision layer and a bias-aware fidelity
ladder.

### B.1 Objects

* Candidates `i ∈ {1,…,n}` (after classical reduction, n ∼ 10²–10³).
* **Target score** `μᵢ ∈ ℝ` (larger is better, e.g. `μᵢ = −ΔG_bind,i` or `−ΔE_bind,i` at the reference
  level of theory). It is unknown.
* **Downstream decision:** advance the top-k. Molecule i is in the top-k under μ iff
  `#{j : μⱼ > μᵢ} < k`, with ties counted inclusively
  (`InTopK`). The ε-tolerant version is `#{j : μⱼ > μᵢ + ε} < k` (`InTopKTol`). *Tiered decisions*
  (e.g. top-10 go to synthesis, top-50 to assays) are handled by applying everything below to each
  cutoff k₁ < k₂ < ….
* **Evidence:** at every moment, an interval `[Lᵢ, Uᵢ]` per molecule (`Box`). It comes from the
  classical model (Stage 1) and is intersected with every later quantum interval.
* **Fidelity ladder** `ℓ = 1,…,m` (`Level`). Each rung is a concrete quantum protocol (active space,
  ansatz depth, mitigation, platform) with
  * bias bound `b_ℓ` (systematic error that does *not* shrink with shots), with `b₁ ≥ b₂ ≥ … ≥ b_m ≥ 0`,
  * per-shot scale `s_ℓ` (for Pauli-sum estimators with single-shot outcomes in `[−Λ, Λ]`,
    `Λ = Σₖ|cₖ|`, Hoeffding gives `s_ℓ = Λ`),
  * cost per shot `c_ℓ` (a wall-clock/QPU-second price that can include queueing and calibration).

  After N shots at level ℓ with per-evaluation risk δ, the interval half-width is

  `h_ℓ(N) = b_ℓ + s_ℓ √(κ/N)`, with `κ = 2 log(2/δ)`.  (`halfWidth`)

### B.2 Which molecules can change the decision? (the decision layer)

Define the **certificates**:

* `CertainIn(i)`: `#{j ≠ i : Uⱼ > Lᵢ} < k`, meaning fewer than k rivals could possibly beat i;
* `CertainOut(i)`: `#{j ≠ i : Lⱼ > Uᵢ} ≥ k`, meaning at least k rivals surely beat i;
* `Ambiguous(i)`: neither holds. The **decision-relevant set** is `A = {i : Ambiguous(i)}`.

**Theorem 1 (decision-relevance characterization)** — `canFlip_iff_ambiguous`.
For well-formed evidence (`Lᵢ ≤ Uᵢ`), the following are equivalent:
(a) there are two score vectors μ, μ′, both compatible with all current evidence, such that i is
selected under μ and rejected under μ′;
(b) i is ambiguous.

So `A` is **exactly** the set of molecules whose status is still open. Every molecule outside `A` has
a status that no further computation can change. This is the precise answer to *"which molecules
are actually capable of changing the downstream screening decision"*. Theorem 1 is an exact
equivalence, not a heuristic score, and computing `A` costs `O(n log n)` (sort the L's and U's).

**Soundness** — `certainIn_sound`, `certainOut_sound`, `certainInTol_sound`: certificates never lie
when the evidence is valid.

**Theorem 2 (monotonicity: settled stays settled)** — `certainIn_mono`, `certainOut_mono`,
`ambiguous_mono`. If the evidence is refined (intervals only shrink), certified molecules remain
certified and `A` can only shrink. So a molecule removed from the quantum queue never has to be
revisited.

**Theorem 3 (certified stopping)** — `decision_certified`. If `A = ∅`, then for **every** compatible
score vector, the true top-k membership of every molecule equals `CertainIn`. Quantum computation
can stop, because further refinement cannot change the decision.

### B.3 How much quantum refinement does each molecule need? (the precision layer)

Let `t` be any threshold that separates the true top-k (for instance, the midpoint between the k-th
and (k+1)-th true scores), and define the **decision gap** of molecule i as `Δᵢ = |μᵢ − t|`.

**Theorem 4 (per-molecule precision suffices)** — `no_ambiguous_of_gap`. If every molecule's
interval has width `Uᵢ − Lᵢ < Δᵢ`, then `A = ∅`, so the decision is certified.

The requirement is **per molecule**: a molecule deep inside (or far outside) the selection only
needs a coarse interval, often the classical one already, while only molecules close to the
boundary need high fidelity. Uniform allocation instead has to meet `min_i Δᵢ` for everybody.

**Theorem 5 (bias-floor impossibility)** — `level_cannot_resolve`. If `Δ ≤ 2b_ℓ`, no number of shots
at level ℓ produces an interval of width `< Δ`.

**Theorem 6 (exact shot requirement)** — `resolves_iff`, `resolves_iff_minShots`. For
`s_ℓ, κ, N > 0`:

`2h_ℓ(N) < Δ  ⇔  2b_ℓ < Δ  and  N > κ s_ℓ² / (Δ/2 − b_ℓ)²`,

and `N*_ℓ(Δ) = ⌊κ s_ℓ²/(Δ/2 − b_ℓ)²⌋ + 1` (`minShots`) is exactly the minimal number of shots.

**Theorem 7 (necessary level = cheapest sufficient level)** — `cheapest_level_optimal`. Let
`cost_ℓ(Δ) = c_ℓ · N*_ℓ(Δ)`. If some level is admissible (`2b_ℓ < Δ`), the level
`ℓ*(Δ) = argmin_{ℓ admissible} c_ℓ N*_ℓ(Δ)` run for `N*_{ℓ*}(Δ)` shots resolves the gap, and **no
other (level, shot count) pair that resolves the gap is cheaper**. This is the formal meaning of
*"allocate only the necessary level of quantum refinement"*. The chosen level is **not** always the
highest-fidelity one. For large gaps a cheap, biased level wins; for small gaps only low-bias
levels are admissible.

**Theorem 8 (gap monotonicity and adaptive ≤ uniform)** — `minShots_antitone`,
`adaptive_le_uniform`. Larger gaps need fewer shots, and
`Σᵢ cost_ℓ(Δᵢ) ≤ n · cost_ℓ(min_i Δᵢ)`.

**Instance-dependent oracle cost.** Combining Theorems 4–8, the cost of the ideal (gap-aware)
allocation is

`C*(μ) = Σ_{i : wᵢ⁰ ≥ Δᵢ} min_{ℓ : 2b_ℓ < Δᵢ} c_ℓ N*_ℓ(Δᵢ)`,

where `wᵢ⁰` is the classical interval width, so molecules already resolved classically cost 0. This
is compared with the uniform cost `n · c_m N*_m(min Δ)`. The ratio `C*/C_uniform` is the
*predicted saving*, and it can be reported per library before any quantum run, using plug-in gap
estimates.

**Quantum-indistinguishable pairs.** Molecules with `Δᵢ ≤ 2b_m` (below the best bias floor)
**cannot** be resolved by any available protocol (Theorem 5). DRQR detects and reports them
explicitly, and resolves them with the ε-tolerant certificate (`certainInTol_sound`, with
ε ≥ 2b_m). The guarantee then becomes: *every selected molecule is within ε of the true top-k*.
This is a new, honest output: an explicit **resolvability frontier** of the available quantum
hardware for this decision.

### B.4 When to stop? (the statistical guarantee)

Every evaluation r (classical or quantum) produces an interval with its own confidence event
`Good_r` of failure probability ≤ δ_r.

**Theorem 9 (false-certification bound)** — `false_certification_le`. If, on `⋂_r Good_r`, the true
scores are compatible with the final evidence, then

`P(stop with A = ∅ and a wrong certified selection) ≤ Σ_r δ_r`.

The bound holds however adaptively the evaluations were chosen, as long as each interval used is
covered by its event.

**Theorem 10 (anytime risk budget)** — `anytime_budget_sum`, `anytime_budget_le`. With
`δ_r = δ/((r+1)(r+2))`, `Σ_{r<T} δ_r = δ(1 − 1/(T+1)) ≤ δ` for every T. So the overall error
probability is at most δ **uniformly over the (random) stopping time**, and there is no need to
fix the number of quantum calls in advance.

### B.5 The DRQR algorithm

```
Input : candidates 1..n, classical predictor with calibrated intervals, fidelity ladder
        {(b_ℓ, s_ℓ, c_ℓ)}, cutoff k, tolerance ε ≥ 0, risk δ, budget C_max.
Stage 1 (classical):  [L_i, U_i] ← calibrated classical interval, risk δ_{r} each (r = 1..n).
Loop  (r = n+1, n+2, ...):
  1. Compute certificates; A ← ambiguous set.                      (Thm 1, O(n log n))
  2. If A = ∅                        → STOP: certified exact top-k.            (Thm 3)
     If every i ∈ A is ε-certified   → STOP: certified ε-optimal top-k.        (certainInTol_sound)
     If spent ≥ C_max                → STOP: report A as "unresolved within budget".
  3. Critical pair (LUCB-type): T̂ ← k molecules with the largest midpoints;
        a ← argmin_{i ∈ T̂} L_i  (weakest insider),  b ← argmax_{j ∉ T̂} U_j (strongest outsider);
        i* ← the one of {a, b} ∩ A with the larger width.
  4. Target resolution: θ̂ ← (L_a + U_b)/2 ;  Δ̂ ← max(|mid_{i*} − θ̂|, ε, current width/2)
        (the last term halves the target width at each visit — a "doubling trick" — so an
         over-optimistic gap estimate is corrected geometrically instead of over-spending;
         its exact cost overhead is not analysed here).
  5. Level choice: ℓ* ← argmin_{ℓ : 2b_ℓ < Δ̂} c_ℓ · N*_ℓ(Δ̂)                  (Thm 7)
        if no level is admissible: mark i* as quantum-indistinguishable, raise ε for it to 2b_m.
  6. Run N*_{ℓ*}(Δ̂) shots at level ℓ* with risk δ_r = δ/((r+1)(r+2));
        intersect: L_{i*} ← max(L_{i*}, μ̂ − h), U_{i*} ← min(U_{i*}, μ̂ + h).   (Thm 2, 10)
Output: certified set {i : CertainIn(i)}, the list of ε-ties, the total quantum cost,
        and the realized saving versus uniform refinement.
```

Each step answers one part of the research question:
(i) *which molecules*: only `A` (Theorem 1), and within `A` only the critical pair;
(ii) *which level*: the cheapest sufficient level for the molecule's own gap (Theorems 5–8);
(iii) *when to stop*: exactly when `A = ∅` or everything is ε-resolved, with error ≤ δ
(Theorems 3, 9, 10).

### B.6 Novelty statement (what you can defensibly claim)

The following are, to my knowledge, not standard in the quantum-drug-discovery literature and
together form a coherent contribution. You should confirm this with a literature search before
submission. In particular, check the best-arm/top-k identification literature (e.g. LUCB-type
algorithms), multi-fidelity bandits and Bayesian optimization, and value-of-information methods,
all of which share ingredients.

1. **Decision-relevance as an exact criterion** (Theorem 1): refinement is justified iff the
   molecule can flip the decision given current evidence. This replaces uncertainty thresholds,
   which provably cannot do this (item A.2.1).
2. **A bias-floored multi-fidelity model of quantum refinement**, where each protocol has an
   irreducible bias `b_ℓ` and a shot-noise term. It yields an impossibility result (Theorem 5), exact
   shot counts (Theorem 6) and a provably cheapest sufficient protocol per molecule (Theorem 7).
   Standard multi-fidelity bandits usually assume that low fidelities are merely noisier, or that
   bias vanishes at the top fidelity. The explicit *resolvability frontier* `Δ ≤ 2b_m` is specific
   to quantum hardware.
3. **Certified, anytime stopping for a screening decision** (Theorems 3, 9, 10). The quantum
   budget is spent until the decision, not the energies, is resolved, with a formal error
   guarantee.
4. **An instance-dependent cost formula** `C*(μ)` that predicts the saving over uniform
   allocation before any quantum run.

Do **not** claim quantum advantage for energies, QMA-based necessity, or tail-risk detection
through CVaR-QAOA.

### B.7 Modelling assumptions that must be stated in the paper

* **Validity of the intervals.** The theorems assume that each interval contains the target
  score with the stated probability. For quantum levels this requires (a) a valid bias bound
  `b_ℓ`, which includes active-space/embedding error, VQE non-convergence and residual mitigation
  bias, and should be calibrated on a benchmark set against a higher-level reference, and (b)
  sub-Gaussian shot noise (Hoeffding for bounded single-shot outcomes). For the classical stage,
  split-conformal intervals give *marginal* coverage. Theorem 9 needs per-molecule events, so use
  risk α/n per molecule (Bonferroni) or a conformal procedure with simultaneous coverage.
* **Target score.** μ is the reference-level quantity (for example, the best available protocol
  in the infinite-shot limit, plus a stated model error). It is not experimental affinity.
  Agreement with experiment is a separate, empirical question.
* The Lean formalization proves the decision-theoretic and cost statements **given** these
  interval guarantees. The concentration inequality itself and the physics of the bias bounds are
  assumptions, not formal results.

### B.8 Evaluation protocol (to replace the unsupported results table)

1. **Ground truth:** a benchmark where reference scores are known (for example, small ligands or
   fragments with a feasible high-level reference such as CCSD(T)/DMRG in a fixed active space, or
   a simulated ladder built by truncating active spaces). Pre-register k, ε, δ.
2. **Ladder calibration:** estimate `b_ℓ` (for example the 99th percentile of |level − reference|
   on a held-out calibration set) and `s_ℓ` (from Λ = Σ|c_k|, or empirically).
3. **Baselines:** (i) uniform refinement at the top level; (ii) the drafts' σ > τ rule over a grid
   of τ; (iii) random allocation with the same budget; (iv) DRQR.
4. **Metrics:** total quantum cost (shots × c_ℓ) until certification; decision error rate
   (wrong top-k membership) over repeated runs, which should stay ≤ δ; fraction of molecules never
   sent to quantum refinement; realized cost / predicted `C*(μ)`; number of quantum-indistinguishable
   pairs.
5. **Report honestly:** simulated-noise results as simulations, with hardware, active space and
   shot counts stated.

---

## Part C — Map from claims to machine-checked statements

| Claim | Lean name | File |
|---|---|---|
| Certificates are sound (exact, ε-tolerant) | `certainIn_sound`, `certainOut_sound`, `certainInTol_sound` | DecisionRelevance |
| Can flip the decision ⇔ ambiguous | `canFlip_iff_ambiguous` | DecisionRelevance |
| Certified stopping | `decision_certified` | DecisionRelevance |
| Settled stays settled | `certainIn_mono`, `certainOut_mono`, `ambiguous_mono` | DecisionRelevance |
| Per-molecule precision suffices | `no_ambiguous_of_gap` | DecisionRelevance |
| Bias floor / impossibility | `bias_floor`, `level_cannot_resolve` | FidelityLadder |
| Exact shot requirement / minimal shots | `resolves_iff`, `resolves_iff_minShots` | FidelityLadder |
| Cheapest sufficient level is optimal | `cheapest_level_optimal` | FidelityLadder |
| Gap monotonicity, adaptive ≤ uniform | `minShots_antitone`, `adaptive_le_uniform` | FidelityLadder |
| False-certification probability ≤ Σδ | `false_certification_le` | Guarantee |
| Anytime risk budget | `anytime_budget_sum`, `anytime_budget_le` | Guarantee |
| Draft corrections (items A.2.1, 3, 5, 6, 8) | `uncertainty_threshold_not_decision_relevant`, `posterior_variance_can_increase`, `expected_posterior_variance_le`, `variance_only_tail_bound_fails`, `figure4_gap_not_sufficient`, `ranking_stability`, `ranking_stability_tight`, `qubo_spin_map_sign_flip`, `qubo_to_ising` | DraftCorrections |

Items A.2.2, 4 (in part), 7 and 9–22 are corrections argued in prose. They concern physics,
complexity theory or presentation and were not formalized.
