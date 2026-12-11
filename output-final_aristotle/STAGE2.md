# DRQR Stage 2 — the strongest defensible version, theory completion and research plan

This document follows the 45 numbered tasks of the Stage-2 brief. It does not repeat `Q1_AUDIT.md`.
It builds on that audit and adds new mathematics.

**Evidence labels (used literally throughout)**

| Label | Meaning |
|---|---|
| **[Lean ✓]** | Machine-checked in this repository. Compiles with no `sorry`; only the standard axioms `propext`, `Classical.choice`, `Quot.sound`. |
| **[Lean-parts + hand]** | Every non-trivial deterministic step is in Lean. The assembly into the final statement is a hand argument written out in this document. |
| **[hand]** | Derived by hand in this document. Not machine-checked. |
| **[lit ✓]** | A literature statement whose title, authors, arXiv identifier and abstract I retrieved and read. Where it says "model read from the PDF", the assumption quoted was checked in the paper itself. |
| **[lit, not re-checked]** | A well-known classical reference cited from memory. Bibliographic details are not re-verified here. |
| **NOT ESTABLISHED** | No proof exists. The reason is stated. |

**New Lean files written in this stage**

* `RequestProject/CertificationComplexity.lean`: exact certification condition, bias-floor theorem (both directions), impossibility for any algorithm, midpoint reduction.
* `RequestProject/AdaptiveDRQR.lean`: nesting by intersection, stale-certificate lemma, round lemma, fidelity choice by budget, fidelity–shot crossover, geometric-schedule overhead, three-state output with a time-uniform guarantee, binding-energy error propagation.

Both build with `lake build`. A `sorry` search returns nothing, and I checked the axioms of every main theorem with `#print axioms`.

**Simulation work performed in this stage: none.** No numerical results appear anywhere in this
document. Sections 19–32 are designs.

---

## 1. EXISTING WORK: CROSS-CHECK OF MANUSCRIPT CLAIMS AGAINST LEAN

"Manuscript claim" means the claim as worded in `REPORT.md` (Part B). No DRQR manuscript exists
besides `REPORT.md` (`Q1_AUDIT.md` §1). The old PDF drafts contain no DRQR claims.

| Existing result | Manuscript claim (`REPORT.md`) | Lean result | Exact assumptions in Lean | Status |
|---|---|---|---|---|
| Decision relevance | "A is **exactly** the set of molecules whose status is still open" (Thm 1) | `canFlip_iff_ambiguous` | Well-formed **box** evidence (independent per-molecule intervals), inclusive ties | **PARTIALLY VERIFIED**. True for boxes. False for joint evidence (`ambiguous_not_canFlip_joint`). |
| Soundness | "certificates never lie when the evidence is valid" | `certainIn_sound`, `certainOut_sound` | μ inside the box | **VERIFIED** |
| Settled stays settled | "intervals only shrink … never has to be revisited" (Thm 2) | `ambiguous_mono` | New box ⊆ old box (**nested**) | **PARTIALLY VERIFIED**. "Shrink" in width is not enough (`width_shrink_not_refinement`). Needs intersection; now built in (`Box.inter`, §16). |
| Certified stopping | "If A = ∅ … further refinement cannot change the decision" (Thm 3) | `decision_certified` | μ inside the box | **VERIFIED** |
| Per-molecule precision | "width < Δᵢ for all i ⇒ A = ∅" (Thm 4) | `no_ambiguous_of_gap` | Threshold t with exactly k above it | **VERIFIED**, and now shown to be also **necessary** in the worst case (`worstCaseCertified_iff_threshold`, §4) |
| Bias floor | "Δ ≤ 2b ⇒ no shot count gives width < Δ" (Thm 5) | `level_cannot_resolve` | s ≥ 0 | **VERIFIED** as a statement about one interval. The claim "such molecules cannot be resolved by any protocol" was **NOT VERIFIED** until now. It is now replaced by the pairwise, algorithm-independent theorem of §13. |
| Exact shot count | minShots formula (Thm 6) | `resolves_iff`, `resolves_iff_minShots` | s, κ, N > 0; half-width `b + s√(κ/N)` | **VERIFIED** (within the model) |
| Cheapest sufficient level | "no other (level, shot) pair is cheaper" (Thm 7) | `cheapest_level_optimal` | Per-shot cost, no setup cost, known gap | **VERIFIED** (oracle gap) |
| Adaptive ≤ uniform | "Σ cost(Δᵢ) ≤ n·cost(min Δ)" (Thm 8) | `adaptive_le_uniform` | **Known** true gaps, single level | **VERIFIED** as an oracle statement. **NOT VERIFIED** for the real algorithm until §5. |
| False certification | "holds however adaptively the evaluations were chosen" (Thm 9) | `false_certification_le` (finite), `false_certification_anytime` (countable) | Every interval is covered by an event of probability ≥ 1 − δ_r, **defined for every index**, including evaluations never made | **PARTIALLY VERIFIED**. The union bound is proved. The validity of each event under adaptive sampling is an **assumption**, now justified by the table model in §15. |
| Anytime budget | "no need to fix the number of quantum calls" (Thm 10) | `anytime_budget_le`, `false_certification_anytime` | As above | **VERIFIED** (countable version) |
| ε-certificate | "every selected molecule is within ε of the true top-k" (B.3) | `certainInTol_sound`, `eps_stop_sandwich`, `eps_stop_can_select_all` | ε ≥ 0 | **PARTIALLY VERIFIED**. Membership is ε-correct, but the output **size is uncontrolled** (can be all n). |
| Termination | Implicit in the B.5 loop | none; `boundary_tie_always_ambiguous` shows **non-termination** on ties | — | **INVALID** without a budget cap. Fixed by the three-state output (§14). |
| Algorithm cost | "doubling trick … its exact cost overhead is not analysed" (B.5 step 4) | none before this stage | — | **MISSING** before this stage. Now **PARTIALLY VERIFIED** (§5–6). |
| Critical-pair (LUCB) step | B.5 step 3 | none | — | **NOT VERIFIED** (no cost analysis). The Stage-2 algorithm replaces it by an analysable synchronized rule (§18). An LUCB variant remains P1. |
| Instance oracle cost C\*(μ) | B.3 formula with Δᵢ = \|μᵢ − t\| | none | — | Was **NOT VERIFIED** (definition only). Now shown to be the exact worst-case verification cost for fixed t, and the minimum over t is taken (§3). |
| Drafts' corrections | REPORT Part A | `DraftCorrections.lean` | as stated there | **VERIFIED** (unchanged) |

---

## 2. THE CENTRAL SCIENTIFIC QUESTION

Candidate framings:

* **Q-a:** "How can quantum resources be adaptively allocated?" This is too broad. Every adaptive-shot paper
  answers a version of it (for example Rosalin, iCANS [lit ✓], §9). It has no decision object and no
  optimality notion.
* **Q-b (proposed in the brief):** "How can a decision be certified using the minimum necessary
  quantum estimation resources when estimates have both fidelity-dependent systematic bias and
  finite-shot statistical uncertainty?" This is better. It names a decision, a certification requirement and two error
  types. It has two weaknesses:
  1. It says "a decision". The theory in this repository covers **top-k membership** only.
  2. It asks for the "minimum", but the true minimum over all δ-correct algorithms is **not established**
     in the biased multi-fidelity case (§7). A research question should not presuppose an answer we
     cannot deliver.
* **Q-c (recommended):**
  > *When every available fidelity of a quantum estimator carries an unknown but bounded systematic
  > bias as well as shot noise, which top-k screening decisions can be certified at all, what is the
  > least quantum resource that certification requires, and how close can an algorithm that does not
  > know the score gaps come to it?*

  Q-c keeps the user's research question intact: which molecules can change the decision, how much
  refinement each needs, and when to stop. It adds the one feature that the verified multi-fidelity bandit
  literature excludes: **no fidelity is exact** (§9). It also splits cleanly into three deliverables:
  1. **Feasibility.** An exact, algorithm-independent threshold (§13) [Lean ✓].
  2. **Resource.** An exact worst-case verification cost, plus bounds (§3–4) [Lean ✓ / hand].
  3. **Adaptivity gap.** An upper bound for the actual algorithm and an oracle ratio (§5–8)
     [Lean-parts + hand]. This part is honestly incomplete for multi-level ladders.

Q-c is more defensible than Q-b because each clause has a matching theorem or an explicitly
flagged gap.

---

## 3. CENTRAL CONCEPT: DECISION-REQUIRED QUANTUM RESOURCE

### 3.1 Model

* **Candidates and decision.** Candidates i = 1..n have true scores μᵢ. The decision is top-k with inclusive ties
  (`InTopK`).
* **Fidelity ladder.** Levels ℓ = 1..L, with bias bound b_ℓ ≥ 0, per-shot sub-Gaussian scale s_ℓ > 0 and cost
  per shot c_ℓ > 0.
* **Observation.** One shot of candidate i at level ℓ returns μᵢ + β_{iℓ} + noise, with
  |β_{iℓ}| ≤ b_ℓ unknown and noise s_ℓ-sub-Gaussian. Shots are independent given (i, ℓ).
* **Interval.** N shots at confidence parameter κ give the interval ȳ ± (b_ℓ + s_ℓ√(κ/N)).
* **Confidence.** κ = 2 log(2/δ′) for per-interval risk δ′.

### 3.2 Two resource quantities, and which is well-posed

**(R1) Worst-case verification resource (deterministic).** An *allocation* assigns to each candidate a level
ℓᵢ and a shot count Nᵢ. It **certifies in the worst case** if, for every estimate vector allowed by the
half-widths wᵢ = b_{ℓᵢ} + s_{ℓᵢ}√(κ/Nᵢ), no candidate is ambiguous (`WorstCaseCertified`).

R\*_wc(μ, k, ladder, κ) := inf { Σᵢ c_{ℓᵢ} Nᵢ : the allocation certifies in the worst case }.

* **Well-posedness [hand, from Lean pieces].** The feasible set is non-empty iff the bias-floor
  condition of §13 holds. There, R\*_wc is an infimum over a subset of ℕ-valued vectors times finitely
  many levels, so it is a minimum. With `worstCaseCertified_iff_threshold` [Lean ✓] and
  `cheapest_level_optimal` [Lean ✓],

  R\*_wc = min over t ∈ (μ_(k+1), μ_(k)) of Σᵢ φ(|μᵢ − t|),  where
  φ(Δ) = min over levels ℓ with 2b_ℓ < Δ of c_ℓ · minShots_ℓ(κ, Δ).

  The objective is piecewise constant in t with finitely many breakpoints, so the minimum over t is attained.
  R\*_wc is **computable** from (μ, ladder, κ): a one-dimensional search over t.
* **Strictly separable.** Once t is fixed, candidates decouple. Top-k couples them only through the
  shared threshold t. This is a genuine structural fact [Lean ✓: pairwise ⇔ threshold]. Choosing t
  optimally, rather than at the midpoint, matters when per-candidate costs differ (heterogeneous s).

**(R2) Decision-required resource (probabilistic).**

R\*(x, δ) := inf over δ-correct algorithms 𝒜 of E_x[cost(𝒜)],

where δ-correct means that on every instance with the same ladder the probability of a wrong
certified label is at most δ.

* **Well-posed?** Yes as an infimum: it may be +∞, and it is +∞ exactly in the bias-limited region for
  δ < 1/2 (§13, [Lean ✓]).
* **Computable?** No closed form. I can only bound it: from below by §7, from above by DRQR's cost (§5).

### 3.3 Is it new?

* **Reduction to known quantities [hand, from Lean pieces].** Take a single unbiased level (b = 0, s = σ, c = 1).
  Then φ(Δ) ≈ 4κσ²/Δ². With t at the midpoint m, |μᵢ − m| lies in [Δᵢ/2, Δᵢ], where Δᵢ is the standard top-k
  gap (μᵢ − μ_(k+1) for insiders, μ_(k) − μᵢ for outsiders). So R\*_wc is within constant factors of
  κσ² Σᵢ 1/Δᵢ², the classical top-k complexity H [lit ✓: Kaufmann–Cappé–Garivier 2016, Thm 4].
  `midpoint_dist_ge_half` [Lean ✓] gives the factor between optimal t and the midpoint.
* **Honest verdict.** R\*_wc is the multi-fidelity, bias-aware analogue of H. As a *concept* it is
  **not novel**: fixed-confidence identification complexity is standard. The multi-fidelity cost
  complexity with an unbiased top fidelity is established by Poiani et al. 2024 and Wang et al. 2023 [lit ✓].
  What is specific here:
  1. **No level is unbiased**, so R\*_wc can be +∞ with an exact finite feasibility boundary.
  2. The **exact** worst-case characterization, which is necessary as well as sufficient [Lean ✓].
* **Quantum-specific content.** None in the definition. The quantum content is entirely in the
  constants (b_ℓ, s_ℓ, c_ℓ), their derivation from protocols, and the fact that exact reference values are
  unavailable.
* **Central contribution?** Yes, but only together with §13 and §5. On its own it is a definition plus
  a characterization.

---

## 4. DECISION-DEPENDENT RESOURCE COMPLEXITY: THE EXACT CONDITION

Write Uᵢ = b_{ℓᵢ} + s_{ℓᵢ}√(κ/Nᵢ), the total half-width (bias + statistical radius).

**Theorem 4.1 (exact worst-case certification) [Lean ✓: `worstCaseCertified_iff_threshold`,
`worstCaseCertified_iff_pairwise`].** Assume every Uᵢ > 0 and k ≤ n. The following are equivalent:

1. every admissible estimate vector yields a box with no ambiguous candidate;
2. there is t with exactly k scores above t and **Uᵢ < |μᵢ − t| / 2 for every i**;
3. the true top-k has exactly k elements, and **2(Uᵢ + Uⱼ) < μᵢ − μⱼ** for every insider i and
   outsider j.

So the brief's candidate condition "U < Δ/2" is **exactly** right, with Δᵢ = |μᵢ − t| and a free threshold t.

**What the theorem does and does not say**

* **Sufficient for realized certification.** On the good event, (2) implies that the realized box
  certifies, whatever the noise realization.
* **Necessary only in the worst case.** A lucky realization can certify with larger U. So (2) is not
  necessary for a particular run. It is necessary for guaranteed certification.

**Edge cases**

* **Exact tie at the boundary** (μ_(k) = μ_(k+1)). No t has exactly k scores above it, so (2) fails
  for every U > 0. Such instances are never guaranteed certifiable. This is consistent with
  `boundary_tie_always_ambiguous` [Lean ✓].
* **Ties inside the top-k or among outsiders.** Harmless: (3) only constrains insider/outsider pairs.
* **k = 0 or k = n.** Trivially certifiable: take t above or below every score.
* **Multiple candidates.** The conditions are coupled through t (or pairwise). Precision can be traded
  between the k-th and (k+1)-th candidates.
* **Non-unique optimum.** This is the boundary tie. The only honest output is UNRESOLVED (§14).
* **Uᵢ = 0 (exact knowledge).** Excluded by the hypothesis. With U = 0 an exact tie is "certified" by inclusive
  ties, which is a convention, not an insight.

---

## 5. ACTUAL DRQR ALGORITHM COST (UNKNOWN GAPS)

The algorithm analysed is DRQR-S (§18): synchronized rounds, a geometric per-candidate budget,
fidelity chosen by budget, fresh batches, running intersections and three-state output. **No oracle
information is used by the algorithm.** Gaps appear only in the analysis.

**Definition.** C_DRQR(x, δ) is the total quantum cost Σ (shots × cost per shot) spent by DRQR-S on
instance x. It is a random variable. Classical overhead is counted separately (§6).

**Assumptions for the cost theorem**

* **H1.** A **homogeneous ladder**: the same (b_ℓ, s_ℓ, c_ℓ) for every candidate.
* **H2.** No exact tie at the boundary. Gap g = μ_(k) − μ_(k+1) > 0.
* **H3.** Feasibility: 4·b_min < g. (By §13, violating H3 makes the instance impossible for every algorithm.)
* **H4.** The good event of §15: every interval ever formed is valid.

**Theorem 5.1 (DRQR-S cost bound) [Lean-parts + hand].** Under H1–H4, with γ = 2, every candidate i
receives total budget at most B₀ + 4·Φᵢ, where

Φᵢ = min over levels ℓ with 4b_ℓ < Δᵢ of c_ℓ · minShots_ℓ(κ̄, Δᵢ/2),

Δᵢ is the standard gap and κ̄ = 2 log(2n(S+1)(S+2)/δ). Hence, with probability ≥ 1 − δ,

**C_DRQR ≤ Σ over i ∈ A₀ of (B₀ + 4Φᵢ)**,

where A₀ is the set of candidates not settled by the initial (classical) intervals, and S is the index of the
last round.

*Proof.*

1. **Candidate i is refined in round s only if it was ambiguous after round s − 1.**
2. **On the good event, with m = μ_(k+1):**
   * all live candidates in round s − 1 received the same budget B_{s−1} and the same level (H1), so each has
     width ≤ 2w(B_{s−1});
   * previously certified-out candidates satisfy `hi < m` or `hi < lo_i`
     (`stale_certainOut_separated` [Lean ✓]; intersections only raise lower bounds, `inter_refines_left` [Lean ✓]);
   * previously certified-in candidates are insiders, by soundness.
3. **So `round_certifies_in` [Lean ✓] certifies an insider i as soon as 4w(B_{s−1}) < Δᵢ.** Every live
   outsider j has μᵢ − μⱼ ≥ Δᵢ, and 2w < Δᵢ = μᵢ − m.
4. **Outsiders.** The symmetric statement is [hand]. It is the mirror image under μ ↦ −μ, and it holds
   except on the knife-edge event hi_j = lo_i. That event has probability 0 for continuous noise. It is
   excluded in the hand argument, not in Lean.
5. **Refinement rounds imply a budget bound.** By `budget_suffices` [Lean ✓], a budget
   ≥ c_ℓ·minShots_ℓ(κ̄, Δᵢ/2) at an admissible level gives 2·halfWidth < Δᵢ/2, i.e. 4w < Δᵢ. So candidate i
   is refined in round s only if B_{s−1} < Φᵢ.
6. **Geometric sum.** `geometric_budget_total` [Lean ✓] with γ = 2 gives Σ_{s≤S} B₀2^s ≤ B₀ + 4Φᵢ.
7. **κ.** κ_s increases with s, and levelCost is monotone in κ, so κ̄ bounds every round used. ∎

**What each cost component is**

| Component | Where it appears | Bound |
|---|---|---|
| Initial estimation | Round 0 budget B₀ per live candidate | n·B₀ additive (or \|A₀\|·B₀ after classical screening) |
| Confidence-interval construction | Classical arithmetic | §6 |
| Ambiguity detection, candidate selection | Certificate recomputation per round | §6 (classical, O(n log n) per round [hand]) |
| Fidelity selection | argmin over L levels per round | O(L) per round (classical) |
| Shot allocation, refinement | Budgets B₀2^s | Theorem 5.1 |
| Stopping checks, rechecking | Certificates recomputed on all n every round | §6 |
| Unresolved-case handling | Budget cap B_max; UNRESOLVED output | Cost ≤ B_max by construction |

**Limitations of Theorem 5.1 (not hidden)**

* H1 is essential in the proof. With heterogeneous per-candidate noise, live opponents can be wider than
  candidate i. The bound then involves the worst live opponent. **NOT ESTABLISHED** in closed form.
* The statement is a high-probability bound, not a bound on expected cost.
* The outsider side is [hand].
* It is not an end-to-end Lean theorem about a formal process model: the algorithm is not encoded as a
  stochastic process in Lean.

---

## 6. ADAPTIVE OVERHEAD

**Cost decomposition**

* **C_total = C_estimation + C_refinement + C_adaptation + C_certification**, where
  * **C_estimation**: the round-0 budget, |A₀|·B₀ (quantum).
  * **C_refinement**: all later batches (quantum).
  * **C_adaptation**: split into a quantum part and a classical part.
    * *Quantum part.* Budget spent in rounds that did not by themselves certify the candidate. This is
      the geometric "waste" plus the κ inflation.
    * *Classical part.* Certificate computation, sorting, level selection.
  * **C_certification**: counting candidates j with hi_j > lo_i, and so on, for all i. This is classical.

**Theorem 6.1 (geometric schedule overhead) [Lean ✓: `geometric_budget_total`,
`overhead_factor_ge_four`, `overhead_factor_at_two`, `overhead_factor_at_four`].** Suppose budgets grow
by γ > 1 per round and a candidate is refined only while the previous budget was below its need Φ. Then its
total spend is ≤ B₀ + γ²/(γ − 1) · Φ. The factor γ²/(γ − 1) ≥ 4 for all γ > 1, with equality at γ = 2. At γ = 4
it equals 16/3.

**Re-derivation of the audit's 16/3**

* **Where it is correct.** Halving the *statistical radius* at a **fixed, unbiased** level multiplies the shots
  by 4 per round, so γ = 4 and the factor is 16/3, relative to the known-gap cost **at the algorithm's own
  target radius**. The same holds with bias at a fixed level, provided the halving is applied to the statistical
  radius ρ and not to the total half-width.
* **Where it is wrong or misleading.**
  1. Halving the **total** half-width with bias b > 0 can request a target r ≤ b, which is unattainable
     (`halving_target_below_floor` [Lean ✓]). The 16/3 bound then fails: the round never completes.
  2. 16/3 is **not optimal**. Doubling the budget (γ = 2) gives 4, which is the best factor achievable by any
     geometric schedule [Lean ✓].
  3. The "known-gap cost" it compares against uses the algorithm's own target Δᵢ/4. Against the true
     oracle (target |μᵢ − m|/2), there is an additional factor (§8).
* **Replacement.** Use budget doubling with fidelity chosen per budget (`budget_suffices`). The overhead is
  **multiplicative 4 plus additive B₀** per candidate. Budget doubling also removes the overshoot problem,
  because the schedule is geometric in *cost*, not in radius.

**Other adaptation costs**

* **κ inflation (quantum, multiplicative).** κ̄/κ₀ = log(2n(S+1)(S+2)/δ)/log(2n/δ), with
  S ≤ 1 + log₂(max Φᵢ/B₀). This factor is 1 + O(log log(Φ_max/B₀)/log(n/δ)) [hand].
  Removing it requires LIL-type confidence sequences (Howard et al. 2021; lil'UCB [lit ✓]).
* **Classical adaptation.** Per round, the certificates for all candidates cost O(n log n): sort the upper
  bounds, then binary-search each lower bound [hand]. Level choice costs O(L). The number of rounds is at most
  1 + ⌈log₂(B_max/B₀)⌉. Total classical work is O((n log n + L) log(B_max/B₀)). This is **additive and
  classical**. It must be reported separately and never converted into quantum cost.
* **Setup costs** (for example VQE parameter optimization per level switch) are not in the model. With
  budget-driven level choice, a candidate may switch level at most once per round. The additive setup
  term is ≤ (number of rounds) × (setup cost) per candidate [hand]. This must be measured.

C_adaptation is therefore bounded: multiplicative factor ≤ 4 × κ̄/κ₀ on the quantum side, plus
additive B₀ per candidate, plus an additive classical term. Equal gaps are the worst case for the
multiplicative part (§27).

---

## 7. MATCHING LOWER BOUND

**(a) Feasibility threshold: exact, for any algorithm [Lean ✓].**

* **Impossibility** (`bias_limited_indistinguishable`, `bias_limited_error_ge_half`). Let j be the first
  outsider (exactly k scores strictly above it) and i any candidate above it, with μᵢ − μⱼ ≤ 2(bᵢ + bⱼ). Then
  there is a second instance with the same biased means in which j is an insider. Any procedure whose
  observation law depends only on the biased means (adaptive or not, any number of shots) errs with
  probability ≥ 1/2 on one of the two instances.
* **Sufficiency** (`exists_certifying_margin`, with `worstCaseCertified_iff_pairwise`). If every
  insider/outsider pair has μᵢ − μⱼ > 2(bᵢ + bⱼ) and there is no boundary tie, then half-widths just above the
  bias floors certify in the worst case, so finite resources suffice.
* **DRQR-S matches the threshold.** For a homogeneous ladder, DRQR-S's feasibility condition H3
  (g > 4b_min) is **exactly** this threshold. DRQR-S certifies every instance that any algorithm can certify.

**(b) Statistical lower bound, unbiased single level: via the literature.**

* **The lower bound.** Kaufmann, Cappé, Garivier (JMLR 2016, arXiv 1407.4443), Theorem 4 [lit ✓, statement
  read from the PDF]. For δ ≤ 0.15, any δ-PAC algorithm for m-best-arm identification satisfies
  E[τ] ≥ (Σ_{a ∈ S\*} 1/KL(ν_a, ν_[m+1]) + Σ_{a ∉ S\*} 1/KL(ν_a, ν_[m])) · log(1/(2.4δ)).
  For Gaussians of variance σ² this is Σ_a (2σ²/Δ_a²) · log(1/(2.4δ)).
* **DRQR-S upper bound, same case [hand from Theorem 5.1].** Σ_a (B₀ + 128σ² log(2n(S+1)(S+2)/δ)/Δ_a² + O(1)).
* **Ratio.** It tends to **64** as δ → 0 for a fixed instance. There are lower-order log n and log log(1/Δ)
  terms, and a high-probability upper bound is being compared with an expectation lower bound.
* **Verdict.** In this special case DRQR-S is **order-optimal** in δ and in the gap profile, up to logarithmic
  terms. The constant (64) is loose. The case is classical: nothing quantum enters.

**(c) Biased multi-level statistical lower bound: NOT ESTABLISHED.**

* **Obstacle.** A change-of-measure lower bound must range over alternative instances that the bias can make
  closer.
* **Unbiased top fidelity.** When the top fidelity is unbiased, Poiani et al. 2024 derive a tight lower bound
  of this kind. Their alternative-instance sets involve terms d±(μ_{k,m}, ψ ± ξ_m), which is exactly this
  structure [lit ✓, from the PDF].
* **All levels biased.** Every alternative can shift every level's mean by up to 2b_ℓ. The resulting
  optimization over fidelity mixtures has not been solved here.
* **The expected form.** Something like Σᵢ min_ℓ c_ℓ·2s_ℓ²/(Δᵢ − 2b_ℓ·(…))₊² · log(1/δ). I cannot state the
  correct bias term without the proof, so none is claimed.

**Overall verdict**

* Exact optimality of the feasibility region.
* Order-optimality in the unbiased single-level case.
* Upper bound only in the biased multi-level case.

---

## 8. ORACLE GAP

**Oracle (B0).** It knows μ and uses the worst-case-certifying allocation of minimum cost at the midpoint
m. Its cost is R_mid = Σᵢ φ(|μᵢ − m|). At the optimal threshold the cost is R\*_wc ≤ R_mid.

**Single level (homogeneous, continuous shot relaxation, same κ) [Lean-parts + hand]**

1. **DRQR target versus oracle target.** DRQR needs statistical radius ρ_D = Δᵢ/4 − b; the oracle needs
   ρ_O = |μᵢ − m|/2 − b. `drqr_radius_vs_oracle` [Lean ✓] shows ρ_O ≤ 2ρ_D whenever g > 4b. Shots scale as
   1/ρ², so Φᵢ ≤ 4φᵢ(oracle) + c (integer rounding).
2. **Midpoint versus optimal threshold.** For every feasible t, the midpoint radius is at least half the
   radius at t [hand; uses μᵢ − 2m + t ≥ t − μ_(k+1) > 2b], so R_mid ≤ 4R\*_wc.
3. **With Theorem 5.1:**

   **C_DRQR ≤ 16·R_mid + n(B₀ + 4c) ≤ 64·R\*_wc + n(B₀ + 4c)**, up to the factor κ̄/κ.

   Assumptions: single homogeneous level, H2–H4, continuous-noise tie exclusion (§5).

**Multi-level: no constant-factor bound. A counterexample family [hand].**

* **Ladder.**
  * Level 1: bias 0.4, cheap.
  * Level 2: unbiased, cost coefficient A₂ ≫ A₁.
* **Instance.** Boundary gap g = 1. Many "far" insiders at distance 1 from the midpoint (standard gap 1.5).
* **Oracle.** It certifies far candidates with level 1 (needs half-width < 0.5 > 0.4) at cost ≈ 100A₁ each.
* **DRQR-S under adversarial bias.** It keeps far candidates live until the synchronized budget reaches the
  level-2 regime needed by the boundary pair (half-width < 0.25). At that round each far candidate is
  refined at level 2 too.
* **Ratio.** C_DRQR/C_oracle grows like (number of far candidates)/2 as A₂/A₁ → ∞.

The cause is structural: synchronized budgets tie each candidate's fidelity to the hardest live candidate.
A useful multi-level oracle inequality is therefore **NOT ESTABLISHED** and is **false** for DRQR-S as
designed. The candidate fixes (per-candidate fidelity caps, LUCB-style sampling of only the critical
candidates) are P1 research, not claims.

---

## 9. DRQR VERSUS LUCB / TOP-K / MULTI-FIDELITY / QUANTUM METHODS

Retrieved and read for this stage (arXiv abstracts; for the rows marked "PDF", the model
assumptions were checked in the paper):

| Existing method | What it solves | Resource model | Fidelity/bias model | Decision certification | Adaptive stopping | Difference from DRQR |
|---|---|---|---|---|---|---|
| Kandasamy et al. 2016, *The Multi-fidelity Multi-armed Bandit*, arXiv 1610.09726 [lit ✓, PDF] | Regret minimization | Cost λ^(m) per pull | \|μ^(m) − μ\| ≤ ζ^(m), **ζ^(M) = 0** (top fidelity exact) | No (regret) | No | Different objective. DRQR has no exact level. |
| Wang, Wu, Chen, Lui 2023, *MF-MAB Revisited*, arXiv 2306.07761 [lit ✓, PDF] | Fixed-confidence **best-arm** identification + regret | Cost per fidelity, "cost complexity" | Error bounds ζ^(m), **ζ^(M) = 0** | Yes (best arm, δ-correct) | Yes | **Closest in spirit.** DRQR differs in top-k, all levels biased (so a feasibility threshold), three-state output. |
| Poiani, Degenne, Kaufmann, Metelli, Restelli 2024, *Optimal Multi-Fidelity Best-Arm Identification*, arXiv 2406.03033 [lit ✓, PDF] | Fixed-confidence best-arm identification | Costs λ₁ < … < λ_M | \|μ_{a,m} − μ_{a,M}\| ≤ ξ_m, **ξ_M = 0**; goal defined at fidelity M | Yes | Yes (asymptotically optimal) | **Strongest threat.** Tight lower bound and "optimal fidelity per arm". DRQR differs only by: target not observable at any level; top-k; exact finite-resource worst-case characterization; three-state output. |
| Kaufmann, Cappé, Garivier 2016, arXiv 1407.4443 [lit ✓, PDF] | Complexity of best-arm and m-best identification | Samples | Single fidelity, unbiased | Yes | — | Provides DRQR's lower bound in the unbiased case (§7b). |
| Garivier & Kaufmann 2016, *Optimal BAI with Fixed Confidence*, arXiv 1602.04589 [lit ✓, abstract] | Asymptotically optimal BAI (Track-and-Stop) | Samples | Unbiased | Yes | Yes | Optimal sampling proportions. DRQR is not asymptotically optimal. |
| Jamieson et al. 2013, *lil'UCB*, arXiv 1312.7308 [lit ✓, abstract] | BAI with LIL confidence bounds | Samples | Unbiased | Yes | Yes | Better confidence radii. DRQR uses a union bound (§6 κ inflation). |
| Bubeck, Wang, Viswanathan 2012/13, *Multiple Identifications*, arXiv 1205.3181 [lit ✓, abstract] | Top-m identification (successive accepts and rejects) | Fixed budget | Unbiased | Accept/reject | Fixed budget | DRQR's accept/reject certificates play the same role, in fixed confidence. |
| Kalyanakrishnan, Tewari, Auer, Stone 2012, LUCB (ICML) [lit, not re-checked] | Fixed-confidence top-k (critical pair) | Samples | Unbiased | Yes | Yes | REPORT's step 3 **is** LUCB. DRQR-S's certificates are LUCB/elimination-style. |
| Even-Dar, Mannor, Mansour 2006, action elimination (JMLR) [lit, not re-checked] | Fixed-confidence BAI by elimination | Samples | Unbiased | Yes | Yes | DRQR-S is a top-k, multi-fidelity, bias-aware **successive elimination**. |
| Réda, Tirinzoni, Degenne 2021, *Misspecified linear top-m*, arXiv 2111.01479 [lit ✓, abstract] | Top-m under model misspecification | Samples | Deviation from linearity (structure), unbiased samples | Yes | Yes | Misspecification is in the model, not in the observations. Different. |
| Zhong, Cheung, Tan 2020, *BAI with corruptions*, arXiv 2010.07904 [lit ✓, abstract] | Fixed-budget BAI under adversarial corruption | Samples | Adversarial corruption per step | Fixed budget | No | Also finds "no algorithm succeeds above a corruption threshold". Analogous in spirit to DRQR's bias-limited impossibility. |
| Jamieson & Talwalkar 2015, successive halving, arXiv 1502.07943; Li et al. 2016, Hyperband, arXiv 1603.06560 [lit ✓, abstract] | Non-stochastic BAI / hyperparameter search | Budget doubling | Learning-curve fidelity, no bias bound | No certificate | Budget schedule | Same geometric-budget idea as §6. No certification. |
| de Montbrun & Gerchinovitz 2023, *Certified Multi-Fidelity Zeroth-Order Optimization*, arXiv 2308.00978 [lit ✓, abstract] | Certified MF optimization with a data-driven error certificate | Cost per fidelity | Fidelity approximations | Yes (certificate) | Yes | Close to "certification + multi-fidelity" for continuous optimization, not top-k. |
| Howard, Ramdas, McAuliffe, Sekhon, *Time-uniform confidence sequences*, arXiv 1810.08240 [lit ✓, abstract] | Anytime-valid intervals | — | — | — | Optional stopping | Stronger tool than DRQR's union bound. Alternative A in §15–16. |
| Maron & Moore, Hoeffding races [lit, not re-checked] | Racing model selection | Samples | Unbiased | Elimination | Yes | Same elimination principle. |
| Arrasmith et al. 2020, Rosalin, arXiv 2004.06252; Kübler et al. 2019, iCANS, arXiv 1909.09083 [lit ✓, title/authors] | Shot-frugal variational optimization | Shots | Shot noise only | No (optimization) | Adaptive shots | Different objective (gradient steps, not decisions). |
| Huang & Izmaylov 2025, *Quantum Gambling: Best-Arm Strategies for Generator Selection*, arXiv 2509.14917 [lit ✓, abstract] | Generator selection in adaptive VQE as **BAI with successive elimination** | Measurements | Shot noise | Yes (BAI) | Yes | **Direct quantum precedent** for "bandit identification to save measurements". DRQR differs: top-k, fidelity ladder with bias floors, certificates. |
| Scavino 2026, *Decision Kernels for Quantum Error Mitigation*, arXiv 2607.02888 [lit ✓, abstract] | Theory of finite-shot QEM for downstream decisions (argmin, ranking, **top-k filtering**); shared-noise decision kernel | Shots | Mitigation map; shared device noise | Decision risk (Gaussian formulas) | "Fixed-allocation converse" | **Threat to the "decision-relevance" framing** for quantum estimation. Covers correlated noise (DRQR §17). It is fixed-allocation, so DRQR's adaptive certification and feasibility threshold are not covered by that abstract. |
| Huang, Hou, Tan 2026, *Bayesian BAI with Abstention*, arXiv 2606.29203 [lit ✓, abstract] | BAI that may abstain (Bayesian, fixed budget) | Budget | Unbiased | Abstention output | Fixed budget | Related to DRQR's UNRESOLVED output, in a Bayesian fixed-budget setting. |
| Bechhofer 1954, indifference-zone selection [lit, not re-checked] | ε-optimal selection | Samples | — | Yes | — | ε-top-k is classical. DRQR should not claim it. |

**Verdict.** DRQR's *mechanism* is a known one: confidence-interval elimination for top-k (LUCB /
successive elimination) plus a fidelity ladder. As a mechanism, DRQR **is** a multi-fidelity reinterpretation
of existing methods. What the verified literature does not appear to contain is the combination below.
This is based on the papers above plus targeted arXiv searches. It is **not** a systematic review, and a
systematic search remains P0.

1. **No level is exact.** Every level is biased.
2. **Exact characterizations under that model:**
   * the pairwise feasibility threshold, with an impossibility for any algorithm;
   * the exact worst-case verification condition;
   * a three-state, time-uniform certificate that remains correct in infeasible regions.

This is a modest but real niche. It is not a new algorithmic paradigm.

---

## 10. QUANTUM-SPECIFIC NOVELTY AUDIT

**"If the quantum estimator were replaced by a classical noisy estimator, would DRQR be mathematically
identical?" Yes, exactly.** Every theorem above is stated for an abstract estimator with bias bound b_ℓ,
sub-Gaussian scale s_ℓ and cost c_ℓ. The same holds for a DFT/CCSD(T) ladder, docking scores, or
subsampled machine-learning predictors.

1. **Stated honestly.** DRQR is a decision-certification framework for biased multi-fidelity estimators,
   instantiated for quantum estimation.
2. **Better description.** "Certified top-k screening with biased multi-fidelity quantum estimators"
   (quantum resource management), not "a quantum algorithm".
3. **Where quantum resource models matter:**
   * the cost unit: shots × circuit depth × error-mitigation sampling overhead (for example, the sampling
     overhead of probabilistic error cancellation grows with circuit size);
   * the bias sources, which are genuinely **not removable by shots**: active-space truncation, ansatz
     expressivity, Trotter error, residual noise after mitigation;
   * the fact that no exact reference is available, which motivates "all levels biased". Classical
     approximate-chemistry ladders share this property, so it is not uniquely quantum;
   * shared device noise induces **correlated** errors across candidates (§17, Scavino 2026). This is the
     only place where quantum hardware changes the *mathematics* rather than the constants, and it is not in
     the core model.
4. **Positioning.** Quantum resource management / methodology. **No quantum advantage is claimed or
   implied.**

---

## 11. FIDELITY MODEL

**Level.** ℓ ↦ (b_ℓ, v_ℓ, c_ℓ), where:

* b_ℓ ≥ 0 bounds the systematic bias |β_{iℓ}|;
* v_ℓ = s_ℓ² is the per-shot sub-Gaussian variance proxy, so the statistical radius is s_ℓ√(κ/N);
* c_ℓ > 0 is the cost per shot. Setup costs are not modelled; measure them (§6).

**Per-candidate optimization (known target Δ).**

minimize c_ℓ·N over ℓ ∈ {1..L}, N ∈ ℕ, subject to b_ℓ + s_ℓ√(κ/N) < Δ/2.

**Solution [Lean ✓: `resolves_iff_minShots`, `cheapest_level_optimal`].**

* Level ℓ is feasible iff 2b_ℓ < Δ.
* Then N\*_ℓ = ⌊κs_ℓ²/(Δ/2 − b_ℓ)²⌋ + 1.
* The optimum is the feasible ℓ minimizing c_ℓN\*_ℓ.

**Joint problem (all candidates, unknown t).** Minimize over t first, then solve the per-candidate problem
(§3.2). With the certification condition of Theorem 4.1 this is the exact optimization problem for
worst-case certification.

**Is this a contribution?** The per-candidate problem is elementary: closed form, finite argmin. It is a
**design tool**, not a headline theorem. The joint problem's reduction to a one-dimensional search over t is
a small structural result.

---

## 12. FIDELITY–SHOT JOINT OPTIMIZATION

Write the continuous relaxation cost of reaching total half-width x at level ℓ as
C_ℓ(x) = a_ℓ²/(x − b_ℓ)², with a_ℓ = s_ℓ√(c_ℓκ), defined for x > b_ℓ.

**Theorem 12.1 (crossover) [Lean ✓: `crossover_iff`].** Take a cheap biased level (a, b) and a lower-bias level
(a′, b′) with b′ < b < x. Then C(x) ≤ C′(x) iff a(x − b′) ≤ a′(x − b). When a < a′, this is equivalent to

x ≥ x× := (a′b − ab′)/(a′ − a).

**Characterization**

* **More shots are preferable** (stay at the cheap level) when the target x ≥ x×.
* **Higher fidelity is preferable** when b < x < x×.
* **Changing fidelity is necessary** (bias floor) when x ≤ b. No shot count at that level works
  (`halving_target_below_floor`, `level_cannot_resolve` [Lean ✓]).
* **No level works** when x ≤ b_min. Then no amount of shots at any level suffices. Pairwise, by §13, **no
  algorithm** can decide the pair.
* **"Higher fidelity is always better" is false.** A lower-bias level can give a *wider* interval at equal
  shots (`higher_fidelity_not_narrower` [Lean ✓]). It can also be more expensive for large targets (x ≥ x×).

Integer rounding shifts the crossover by at most one shot per level. That is not formalized.

---

## 13. BIAS-FLOOR THEORY: BIAS-LIMITED CERTIFICATION

This is the strongest theoretical result of the stage. It is algorithm-independent.

**Theorem 13.1 (bias-limited certification threshold) [Lean ✓].** Consider top-k with no boundary tie. Let bᵢ
be the smallest bias bound available for candidate i.

1. **Impossibility** (`bias_limited_indistinguishable`, `bias_limited_error_ge_half`). If the first outsider
   j and some candidate i above it satisfy μᵢ − μⱼ ≤ 2(bᵢ + bⱼ), then every decision procedure whose data law
   depends only on the biased means has error ≥ 1/2 on the instance or on a bias-equivalent alternative.
   This holds for any number of shots, any adaptivity and any stopping rule.
2. **Algorithm-free bias floor** (`not_worstCaseCertified_of_bias_floor`). If some insider/outsider pair has
   μᵢ − μⱼ ≤ 2(bᵢ + bⱼ), no half-widths w ≥ b certify in the worst case.
3. **Sufficiency** (`exists_certifying_margin`). If every insider/outsider pair has μᵢ − μⱼ > 2(bᵢ + bⱼ), there
   is η > 0 such that half-widths bᵢ + η certify in the worst case. These are reachable with finitely many shots.

**Scope.** Parts 1 and 3 match on the critical pair: when the first outsider is also the tightest outsider,
the pairwise condition is an exact iff. For a homogeneous ladder the threshold is g > 4b_min, and DRQR-S
attains it (§7a). This strengthens `level_cannot_resolve` in three ways:

* it is pairwise, not per-molecule with an arbitrary t;
* it applies to **any** algorithm, not just to one interval;
* it is tight.

**Caveat.** The impossibility uses **adversarial** bias within the bounds. If biases are random or known to
be correlated, the feasible region can be larger. The theorem is about what can be guaranteed from bias
*bounds* alone.

---

## 14. EXACT TIES AND UNRESOLVED DECISIONS

**Redesign: three-state output with a budget cap** [Lean ✓: `Label`, `label_unresolved_iff`,
`label_sound`, `certified_labels_anytime`]. Each candidate is labelled CERTIFIED-IN, CERTIFIED-OUT or
UNRESOLVED (UNRESOLVED ⇔ ambiguous). DRQR-S stops when no candidate is UNRESOLVED or when the budget B_max
would be exceeded.

**Guarantees**

1. **Correctness at all times** [Lean ✓, under the validity events of §15]. With probability ≥ 1 − δ,
   **no certified label is ever wrong at any round**, for any data-dependent stopping and for partial outputs.
2. **Termination** [trivial]. At most 1 + ⌈log₂(B_max/B₀)⌉ rounds.
3. **Ties** [Lean ✓: `boundary_tie_always_ambiguous`]. Boundary-tied candidates remain UNRESOLVED forever. The
   output honestly reports "the decision is not determined by the scores". This is the correct answer, not a
   failure.
4. **Infeasible instances** [Lean ✓, §13]. When the threshold fails, UNRESOLVED is also the correct output: no
   algorithm could do better with error < 1/2.
5. **Completeness** [hand, from Theorem 5.1]. Under H1–H4, if B_max ≥ Σ_{i∈A₀}(B₀ + 4Φᵢ), every candidate is
   certified with probability ≥ 1 − δ.

**ε-top-k.** Not needed. The three-state output already handles ties without changing the target. Offer ε
only as a user-specified indifference zone. The existing results show ε-stopping has uncontrolled output size
(`eps_stop_can_select_all` [Lean ✓]).

---

## 15. CONFIDENCE VALIDITY UNDER ADAPTIVE SAMPLING

**Problem.** An interval computed from a sample size that depends on past data need not have its nominal
coverage.

**Chosen construction: reward-table model with deterministic batch sizes.**

* **Pre-drawn table.** Before the run, imagine an independent table of shots Y_{i,ℓ,s,u} for every
  candidate i, level ℓ, round s and shot index u. This "stack of rewards" device is standard in bandit
  analysis [lit, not re-checked: Lattimore & Szepesvári, *Bandit Algorithms*, ch. 4].
* **Schedule.** In DRQR-S the batch size and level of candidate i in round s are **deterministic
  functions of s** (budget B₀2^s, level = argmin half-width for that budget). Only *whether* the batch is
  used is data-dependent.
* **Events.** Define Good(i, s) as the event that the round-s interval of candidate i, computed from the
  table, covers μᵢ. It is defined whether or not the batch is taken. Each such interval is a fixed-sample-size
  interval, so P(Good(i,s)ᶜ) ≤ δ_{i,s} by the ordinary sub-Gaussian bound. Assumptions: A2, bias bound valid;
  A3, per-shot s_ℓ-sub-Gaussian noise.
* **Adaptivity is harmless.** The algorithm's intervals are a subset of the table intervals. On
  ⋂ Good(i,s), all are valid simultaneously.
* **Union bound [Lean ✓: `certified_labels_anytime`, `tsum_candidate_round_le`].** With
  δ_{i,s} = δ/(n(s+1)(s+2)), Σ_{i,s} δ_{i,s} ≤ δ.

The concentration inequality itself (the sub-Gaussian tail bound for each batch) is **not** formalized. It is
standard and enters Lean as the hypothesis hδ.

**Alternative for data-dependent batch sizes** (for example LUCB with one shot at a time): time-uniform
confidence sequences (Howard et al., arXiv 1810.08240 [lit ✓]). They remove the κ inflation but require a
martingale argument that is not formalized here.

**Is this a contribution?** No. It is correct bookkeeping. Present it as a lemma with a citation, not as a
contribution.

---

## 16. NESTED INTERVALS

| Option | Correctness | Efficiency | Complexity |
|---|---|---|---|
| A. Nested (running intersection, or nested confidence sequences) | ✓ | Settled stays settled (`ambiguous_mono`) | Trivial; empty intersection ⇒ alarm |
| B. Reopening | ✓ (certificates recomputed from current box) | Candidates can bounce | Requires re-refinement policy |
| C. No nesting | **✓** — `certified_labels_anytime` holds for *any* boxes | May repeat work | — |

Key observation [Lean ✓]: the time-uniform correctness guarantee needs **no** nesting, because it bounds the
probability that any certified label at any round is wrong. Nesting is needed only for efficiency
(`stale_certainOut_separated` + `inter_refines_left` are used in the cost bound).

**Selected: A (running intersection) with an empty-intersection alarm.**

* On the good event the intersection is valid (`consistent_inter` [Lean ✓]) and nested (`inter_refines_left`
  [Lean ✓]).
* An empty intersection can happen only off the good event, or when the bias bounds are miscalibrated. It
  produces contradictory certificates (`illformed_box_contradictory_certificates` [Lean ✓]), so it must stop
  the run with a calibration alarm.

The old unconditional "settled stays settled" wording is retired.

---

## 17. CORRELATED / JOINT EVIDENCE

* **Shared bias can cancel.** Yes. If candidates i and j are computed with the same active space and
  ansatz, their bias difference can be much smaller than bᵢ + bⱼ. A paired estimator of μᵢ − μⱼ then has a
  smaller bias bound. Shared device noise likewise correlates shot errors (Scavino 2026 [lit ✓, abstract]).
* **Effect on the theory.**
  * `canFlip_iff_ambiguous` fails in one direction (`ambiguous_not_canFlip_joint` [Lean ✓]): box ambiguity
    over-refines.
  * The bias-limited threshold of §13 would change from 2(bᵢ + bⱼ) to 2·b_{ij} (the paired-difference bias
    bound). This is **NOT ESTABLISHED** here: it needs the joint-evidence certificate (a polytope, not a box),
    and the flip characterization becomes an LP feasibility question.
* **Classification: strong extension.** It is not essential for the core paper and it substantially complicates
  certification. Mention it as a limitation and future work. Optionally include one experiment showing the
  over-refinement.

---

## 18. ALGORITHM DESIGN: DRQR-S (FINAL)

```
Input : n candidates, k, ladder {(b_ℓ, s_ℓ, c_ℓ)}_{ℓ=1..L}, risk δ, initial budget B₀ > 0,
        growth γ = 2, cap B_max, optional classical intervals [lo⁰, hi⁰] with their own risk δ_cl.
State : box B = (lo, hi) (initialised to classical intervals or (−∞, +∞)),
        round s = 0, spent = 0, labels.

1  Initialisation   B ← classical intervals; labels ← label(B, k, ·);  A ← {i : UNRESOLVED}.
2  Loop (round s = 0, 1, 2, …):
3    Certification  if A = ∅: STOP (all certified).
4    Budget check   Bs ← B₀ γ^s; if spent + |A|·Bs > B_max: STOP (A reported UNRESOLVED).
5    Confidence     δ_s ← δ/(n(s+1)(s+2));   κ_s ← 2 log(2/δ_s).
6    Fidelity       ℓ_s ← argmin_ℓ  b_ℓ + s_ℓ √(κ_s / ⌊Bs/c_ℓ⌋)       (ties → cheaper level)
                    N_s ← ⌊Bs / c_{ℓ_s}⌋.        [deterministic in s: table model, §15]
7    Selection      refine exactly the candidates in A (decision-relevant set).
8    Refinement     for i ∈ A: draw a fresh batch of N_s shots at level ℓ_s;
                      ȳ_i ← batch mean; h ← b_{ℓ_s} + s_{ℓ_s} √(κ_s/N_s);
                      lo_i ← max(lo_i, ȳ_i − h);  hi_i ← min(hi_i, ȳ_i + h).
9    Alarm          if lo_i > hi_i for some i: STOP with CALIBRATION-ALARM.
10   Update         spent ← spent + |A|·c_{ℓ_s}·N_s;  labels ← label(B, k, ·);
                    A ← {i : UNRESOLVED}.   (certificates recomputed for all n: rechecking)
11   s ← s + 1.
Output: labels (CERTIFIED-IN / CERTIFIED-OUT / UNRESOLVED), spent, rounds, alarm flag,
        per-candidate (level, shots) history.
```

Required elements, mapped:

| # | Element | Step |
|---|---|---|
| 1 | Initialisation | 1 |
| 2 | Candidate confidence intervals | 8 |
| 3 | Decision boundary | implicit in `label` (count-based certificates) |
| 4 | Ambiguity test | 1, 10 |
| 5 | Candidate selection | 7 |
| 6 | Fidelity selection | 6 |
| 7 | Shot allocation | 4, 6 |
| 8 | Update rule | 8 |
| 9 | Certification test | 3, 10 |
| 10 | Reopening/rechecking | 10 (recompute all; with intersection nothing reopens on the good event) |
| 11 | Maximum budget | 4 |
| 12 | Unresolved output | 4, output |
| 13 | Termination | 3, 4, 9 |

**Guarantees**

* **G1: correctness** (Lean ✓ under A1–A3). P(any certified label wrong at any round) ≤ δ.
* **G2: termination** (trivial). At most ⌊log₂(B_max/B₀)⌋ + 1 rounds.
* **G3: ties** (Lean ✓). Boundary ties are never certified.
* **G4: cost** ([Lean-parts + hand], H1–H4). C ≤ Σ_{i∈A₀}(B₀ + 4Φᵢ) with probability ≥ 1 − δ.
* **G5: feasibility-optimality** (Lean ✓ + hand). DRQR-S certifies, given enough budget, exactly the instances
  that any algorithm can certify, for a homogeneous ladder.
* **G6: single-level oracle ratio** ([Lean-parts + hand]). C ≤ 64R\*_wc + n(B₀ + 4c), up to κ̄/κ.
* **Not guaranteed:** a multi-level oracle ratio (false, §8); asymptotic optimality; performance under
  miscalibrated bias.

---

## 19. REQUIRED BASELINES

All baselines use **the same** confidence construction, risk split and certificates as DRQR-S unless
stated. Only the allocation differs, so comparisons isolate the allocation.

| ID | Baseline | Definition | Justification |
|---|---|---|---|
| B0 | Oracle allocation | Knows μ. Allocation attaining R\*_wc (optimal t, cheapest level per candidate), run once | Lower reference. Not a competitor. |
| B1 | Uniform high-fidelity refinement | Round-robin over **all** candidates at the lowest-bias level with budget doubling, same certificate stopping | The "apply quantum uniformly" practice the research question rejects |
| B2 | Uniform fixed-shot allocation | Every candidate gets N shots at a fixed level, N chosen from a grid; report the error rate and the smallest N meeting δ empirically | Practitioner baseline. Shows the cost of not adapting at all. |
| B3 | Single-fidelity LUCB/top-k | LUCB critical-pair sampling (Kalyanakrishnan et al. 2012) at one level (each level tried; the best reported), same intervals | **Mandatory.** Isolates the value of multi-fidelity. |
| B4 | Multi-fidelity adaptive baseline | Top-k adaptation of Wang et al. 2023's elimination framework, treating the lowest-bias level as exact (as those methods assume) | Shows the consequence of assuming an unbiased top level: expected **false certifications** when b_min > 0 |
| B5 | Uncertainty-only threshold | Escalate candidates with width > τ (drafts' rule), τ from a grid; stop when all widths < τ_min | The conceptual foil (§22) |
| B6 | DRQR-S | §18 | — |
| B6′ | DRQR-LUCB (optional) | DRQR certificates, but only the critical pair is refined | Tests whether the §8 counterexample matters in practice |

**Why B4 is included despite its assumption.** It is the closest published algorithm family. Faithful
re-implementation of Poiani et al.'s GRAD/IISE for top-k is non-trivial. If it is not done, say so. Using
Wang et al.'s framework adapted to top-k is acceptable if the adaptation is documented.

---

## 20. SIMULATION STUDY DESIGN (SIMULATION ONLY)

**Generator** (Tier S, synthetic; all parameters logged per instance)

* **Scores.** μ ∈ ℝⁿ with a controlled gap profile. Boundary gap g; within-group spacing drawn from
  specified distributions.
* **Ladder.** L ∈ {1, 2, 3, 4} levels.
  * b_ℓ geometric: b_ℓ = b₁ρ^{ℓ−1}.
  * c_ℓ geometric increasing: c_ℓ = c₁τ^{ℓ−1}.
  * s_ℓ fixed or varying (to create crossovers).
* **Bias realization**, two modes:
  1. *random*: β_{iℓ} ~ Uniform[−b_ℓ, b_ℓ], fixed per instance;
  2. *adversarial*: β = −b for insiders and +b for outsiders (the worst case of §13).
* **Noise.** Gaussian with variance s_ℓ² per shot (sub-Gaussian, as assumed). Stress variant:
  heavy-tailed (Student-t) noise to test assumption A3.

**Regimes**

| Regime | Construction |
|---|---|
| A. Large gaps | g ≫ 4b₁ (the cheapest level suffices); spacing ~ g |
| B. Moderate gaps | g ∈ (4b₂, 4b₁): the cheap level is infeasible for the boundary pair |
| C. Heterogeneous gaps | Standard gaps log-uniform over 2–3 decades. **Heterogeneity index** Hh = n / Σᵢ (Δ_min/Δᵢ)² (the oracle-predicted saving factor of gap-matched over uniform allocation at one unbiased level; Hh = 1 for equal gaps), swept |
| D. Equal gaps | All \|μᵢ − m\| equal (two clusters): no saving predicted (`adaptive_eq_uniform_of_equal_gaps`) |
| E. Near ties | g ∈ 4b_min·(1 + {0.5, 0.2, 0.1, 0.05}): cost blows up as (g/4 − b)⁻² |
| F. Exact ties | μ_(k) = μ_(k+1): the correct output is UNRESOLVED |
| G. Bias-limited | g ≤ 4b_min: impossible (§13); correct output UNRESOLVED; measure false certifications |
| H. High statistical noise | s_ℓ scaled ×{1, 3, 10} |
| I. Increasing N | n ∈ {10, 30, 100, 300, 1000}, k = n/10 |
| J. Adversarial | Adversarial bias + the §8 multi-level counterexample family + Student-t noise + miscalibrated bias (true bias 1.5× the assumed bound) |
| K. High adaptation overhead | Tiny B₀ relative to Φ (many rounds); per-level setup cost added; all gaps equal |

---

## 21. MOST IMPORTANT EXPERIMENT: PAIRED COMPARISON

* **Design.** For each of R instances drawn at each heterogeneity level Hh ∈ {1, 2, 5, 10, 30}: run B0, B1,
  B3, B4, B6 (plus B2 and B5) on **the same** instance. Each method gets its own shot streams, generated
  from a per-(instance, method, candidate, level, round) seed. Paired seeds allow common random numbers
  where methods take the same batches.
* **Record per run:**
  * total cost (Σ c·shots);
  * total shots;
  * shots per level;
  * number of quantum evaluations (batches);
  * number of rounds;
  * final labels;
  * correctness of every certified label against μ;
  * false-certification indicator;
  * UNRESOLVED count;
  * wall-clock simulation time;
  * classical operations count;
  * adaptation overhead, split into the quantum waste (spend minus the spend of the last certifying round)
    and the classical time.
* **Primary endpoint.** Paired log-ratio log(C_B6/C_B3) and log(C_B6/C_B1), as a function of Hh.
* **Predicted by theory:**
  * the ratio to B1 decreases with Hh (§5 + `adaptive_le_uniform`);
  * roughly no saving at Hh = 1 (regime D);
  * against B3 the saving comes only from the ladder (zero when L = 1).

---

## 22. SIGNATURE EXPERIMENT: UNCERTAINTY ≠ DECISION RELEVANCE

**Instance.** Top-1, n = 3, the configuration of `uncertainty_threshold_not_decision_relevant` [Lean ✓],
scaled:

* candidate C: widest interval, but certainly out (its upper bound lies below both others' lower bounds);
* candidates A and B: narrow overlapping intervals.

Also a family: C's width ×{2, 5, 10} and the A/B overlap swept.

**Compare**

* B5 (σ > τ, every τ on a grid): spends on C first and, for some τ, never on A/B.
* DRQR-S: never spends on C.

**Metrics**

* cost to certify;
* fraction of spend on C;
* whether the method certifies at all within the budget.

**Prediction [Lean ✓ for the static instance].** No τ selects exactly {A, B}. DRQR's spend on C is 0.

---

## 23. DECISION-GAP SWEEP

* **Sweep.** Vary the boundary gap g on a log grid from 4.2·b_min to 50·b_min, with the other gaps fixed.
* **Measure:**
  * required cost and shots;
  * selected level per round;
  * rounds;
  * certification success.
* **Theory prediction.**
  * Per boundary candidate, cost ≤ B₀ + 4Φ(g). Φ scales as κ̄·s²/(g/4 − b_ℓ\*)², with ℓ\* the cheapest feasible
    level, and its level switches occur at the crossover points of §12.
  * **Report.** Plot the observed cost against the predicted Φ(g) and 4Φ(g) curves, computed from the formula,
    not fitted.
  * **Check.** The observed/predicted ratio should lie in [1/4·(realized luck), 4]. Do **not** fit exponents.
    If the log-log slope is reported, report it against the predicted local slope −2·g/(g − 4b).

---

## 24. BIAS-FLOOR PHASE DIAGRAM

* **Grid.** Boundary gap g × bias floor b (two-level ladder: b₁ = b, b₂ = b/4).
* **Predicted regions** (adversarial bias, from §12–13):

  | Region | Condition | Prediction |
  |---|---|---|
  | 1 | Classical intervals already certify | Zero quantum cost |
  | 2 | g > 4b₁ and above the crossover | Level 1 with more shots |
  | 3 | 4b₂ < g ≤ 4b₁, or below the crossover | Level 2 required |
  | 4 | g ≤ 4b₂ | Impossible: UNRESOLVED; any certification is a false certification with probability ≥ 1/2 under the paired alternative |

* **Measure.** Empirical fraction certified, level used and cost per cell.
* **Random-bias mode.** Repeat with random bias. The empirical boundary is expected to move inward (more
  instances certified). This tests how conservative the worst-case theory is.

---

## 25. FALSE-CERTIFICATION EXPERIMENT

* **δ values.** δ ∈ {0.2, 0.1, 0.05}. Smaller δ needs replicate counts beyond a pilot-sized budget. Justify
  the choice after the pilot.
* **Unit.** One independent instance + run. The indicator is "some certified label wrong".
* **Estimate.** p̂ with a Clopper–Pearson 95% interval.
* **Sample size.** R replicates per δ, from a one-sided binomial test of H₀: p ≤ δ against p = 1.5δ, α = 0.05,
  power 0.8: R ≈ [z_{0.95}√(δ(1−δ)) + z_{0.8}√(1.5δ(1−1.5δ))]²/(0.5δ)². This is a formula, not a result.
  Example planning value for δ = 0.05: about 540. Fix R after the pilot confirms that the run cost is
  affordable.
* **Expected outcome and interpretation.**
  * The union bound is conservative, so p̂ ≪ δ is expected under valid assumptions. A near-zero rate does not
    show tightness.
  * To show the guarantee is *meaningful*, also run (i) adversarial bias and (ii) miscalibrated bias (true
    1.5× assumed) and (iii) heavy-tailed noise. Violations are expected under (ii) and (iii), and this must be
    reported.

---

## 26. ANYTIME-STOPPING EXPERIMENT

* **Setup.** Stop DRQR-S at data-dependent times: (a) the natural stop; (b) "peek" stopping, where the run
  stops at the first round in which any label becomes certified and the partial labels are reported; (c) random
  budget caps drawn per run.
* **Measure.** The rate of wrong certified labels over all rounds of each run (the time-uniform event of
  `certified_labels_anytime`).
* **Control.** A naive variant with a fixed κ (no δ-splitting over rounds), expected to exceed δ under peeking.
* **Prediction.**
  * Time-uniform version: ≤ δ in all three modes.
  * Naive version: can exceed δ. This is the demonstration that the anytime split matters.

---

## 27. FAILURE-REGIME EXPERIMENT (MANDATORY)

| Failure case | Construction | Predicted outcome |
|---|---|---|
| Exact ties | Regime F | UNRESOLVED; cost = B_max; DRQR ≈ B1 cost |
| Equal gaps | Regime D | Cost ratio to B1 ≥ 1 (overhead ≤ 4×); **DRQR loses** |
| All candidates ambiguous | k ≈ n/2, dense scores | Savings ≈ 0 |
| Bias-dominated | Regime G, and g slightly above 4b | Impossible / cost explodes; the cheap level is useless |
| High adaptation overhead | Regime K | Waste up to 4× + setup costs; classical overhead visible |
| Multi-level synchronized trap | §8 family | DRQR-S ≫ oracle; compare with B6′ |

The paper must include this table with measured values. The abstract must say "savings require gap
heterogeneity".

---

## 28. SCALABILITY EXPERIMENT

* **Vary:**
  * n ∈ {10, 30, 100, 300, 1000, 3000};
  * L ∈ {1, 2, 3, 4};
  * B_max ∈ three levels;
  * gap distributions from regimes A, C, D.
* **Measure:**
  * total quantum cost;
  * adaptation overhead (quantum waste; classical time);
  * peak memory;
  * simulation time;
  * rounds.
* **Theory.**
  * Rounds are O(log(Φ_max/B₀)), independent of n.
  * Classical time per round is O(n log n).
  * κ̄ grows like log n.
* **Reporting.** Claim nothing beyond the largest n tested.

---

## 29. ABLATION STUDY

Observed effects are to be filled from runs. No values exist.

| Ablation | Change | Hypothesis | Expected effect |
|---|---|---|---|
| A1 decision relevance | Refine all candidates each round (B1-like) instead of only A | Relevance drives the savings | Cost ↑ with heterogeneity; no change at equal gaps |
| A2 adaptive fidelity | Fix the level to the lowest bias | Ladder saves on far candidates | Cost ↑ in regimes A/C; = in B |
| A3 adaptive shots | Fixed N per round instead of doubling | Doubling handles unknown gaps | Cost ↑ (too small N: many rounds; too large: waste) |
| A4 bias-floor model | Set b_ℓ = 0 in the intervals | Bias awareness prevents false certification | **False certifications ↑** in regimes B/G (key safety ablation) |
| A5 certification rule | Stop when all widths < τ (B5-like) | Certificates are necessary for correctness | Errors or waste |
| A6 adaptive stopping | Fixed number of rounds | Stopping saves cost | Cost ↑ (over-refinement) or errors |
| A7 nesting | No intersection (use the latest interval only) | Nesting is for efficiency, not correctness | Correctness unchanged (Lean ✓); cost ↑ slightly |

Interpretation column: to be written only after runs.

---

## 30. STATISTICAL METHODOLOGY

1. **Pilot.** Run 30 independent instances per regime and method (the pilot size is a choice to be justified
   by cost, not a derived number). Estimate σ_d, the SD of the paired log cost ratio, per comparison.
2. **Sample size.** R = ⌈((z_{1−α/(2m)} + z_{1−β})·σ_d/d_min)²⌉.
   * d_min: the smallest log-ratio of practical interest, pre-registered (for example log 1.2).
   * m: the number of primary comparisons (Bonferroni inside the formula).
   * β = 0.2.
3. **Units and seeds.**
   * Instance seed → μ, biases.
   * (Instance, method, candidate, level, round) seed → shots.
   * Seeds are recorded. Repetitions of shot noise on a fixed instance are a secondary analysis (within-instance
     variability).
4. **Estimates.** Report:
   * the median paired ratio with a bootstrap 95% CI over instances;
   * the Hodges–Lehmann estimate;
   * a Wilcoxon signed-rank test;
   * Holm correction over primary comparisons.
5. **Terminology.**
   * **SD**: spread across instances.
   * **SE**: SD/√R.
   * **CI**: a bootstrap or Clopper–Pearson interval.
   * **Empirical error probability**: a proportion with a Clopper–Pearson CI.
   Never report ± without saying which.
6. **Error rates.** §25.

---

## 31. RESOURCE METRICS

**Quantum**

* Shots, per level.
* Circuit evaluations (batches × circuits per estimate).
* Qubits and depth per level. These are properties of the chemistry protocol. For a synthetic ladder, state
  "not applicable".
* Fidelity level history.
* Measurement calls.
* The primary metric is Σ c_ℓ·shots, with c_ℓ declared.

**Classical**

* Interval updates.
* Certificate computations (count of comparisons).
* Sorting.
* Level selection.
* Post-processing.
* Wall-clock and memory of the simulator.

**Total.** Report the quantum and classical costs **side by side**, not summed, unless a conversion rate is
declared and justified. Simulation wall-clock is **never** a proxy for quantum runtime.

---

## 32. THEORY–EXPERIMENT MATRIX

| Theoretical claim | Mathematical assumption | Simulation prediction | Experiment | Metric | Result required |
|---|---|---|---|---|---|
| Certified labels correct w.p. ≥ 1 − δ at all times (G1) | A1–A3 | False-certification rate ≤ δ; naive peeking can exceed δ | §25, §26 | Clopper–Pearson upper bound | Upper bound ≤ δ for DRQR; violation shown for naive / miscalibrated |
| Bias-limited impossibility (§13) | Adversarial bias within bounds | No certification in region 4; B4 falsely certifies | §24, B4 in §21 | Certified fraction, false-certification rate | Region-4 certified fraction ≈ 0 for DRQR; B4 > 0 |
| Feasible ⇒ certifiable (§13, G5) | H1–H4 | All region 2/3 instances certified with enough budget | §24 | Certified fraction | ≈ 1 − (rate ≤ δ) |
| Cost ≤ Σ(B₀ + 4Φᵢ) (G4) | H1–H4 | Observed cost below the formula | §21, §23 | Observed/bound ratio | ≤ 1 in ≥ (1 − δ) of runs |
| Overhead factor ≤ 4 (§6) | Geometric doubling | Spend before a candidate's last round < its last-round spend | §27 (K) | Waste fraction | < 1/2 of the per-candidate total |
| Savings need heterogeneity | `adaptive_eq_uniform_of_equal_gaps` | Ratio to B1 ↓ with Hh; ≥ 1 at Hh = 1 | §21, §27 | Paired log-ratio vs Hh | Monotone trend; CI excludes 0 at high Hh |
| Uncertainty ≠ relevance | Lean instance | B5 wastes on C | §22 | Spend fraction on C | DRQR = 0; B5 > 0 |
| Crossover (§12) | Continuous relaxation | Level switch at x× | §23 | Selected level vs g | Switch within one grid step of the prediction |
| Single-level oracle ratio ≤ 64 (G6) | Single level, H2–H4 | Observed C/R\*_wc well below 64 | §21 (L = 1) | Ratio | ≤ 64 |
| Multi-level ratio unbounded (§8) | Adversarial bias, synchronized | Ratio grows with the number of far candidates | §27 trap | Ratio vs count | Increasing; B6′ smaller |
| Ties never certified (G3) | Finite-shot intervals | UNRESOLVED on ties | §27 F | Label counts | 0 certified tie pairs |

---

## 33. FORMAL VERIFICATION PLAN

| Priority | Result | Status |
|---|---|---|
| 1 | Decision-certification theorem (exact, worst case) | **Done** [Lean ✓] `worstCaseCertified_iff_threshold/pairwise` |
| 2 | Resource-complexity theorem | **Partly**: characterization done; R\*_wc as a Lean definition with the min over t, and its computability, not formalized (P2) |
| 3 | Bias-floor theorem | **Done** [Lean ✓] both directions + any-algorithm impossibility |
| 4 | Adaptive cost bound | **Parts done** (round lemma, stale lemma, budget lemma, geometric sum). Remaining: (a) outsider-side round lemma with a strict-inequality convention; (b) process-level theorem over a formal model of DRQR-S (P1) |
| 5 | Lower bound | Feasibility: done. Statistical: **not planned** (heavy; cite KCG16). |
| 6 | Anytime guarantee | **Done** [Lean ✓] `certified_labels_anytime` (time-uniform, three-state, per-(candidate, round) split) |
| 7 | Tie/unresolved logic | **Done** [Lean ✓] `label_*`, `boundary_tie_always_ambiguous` |
| — | Sub-Gaussian concentration for each batch | Not planned: standard; stays a hypothesis |

Do not formalize: simulation code, statistics, or the multi-level counterexample (hand arithmetic is adequate;
optional P2).

---

## 34. NOVELTY CLAIM (ONE SENTENCE)

> **For top-k selection from multi-fidelity estimators in which *every* fidelity carries an unknown but
> bounded bias (as with quantum-chemistry estimates, where no exact reference is available), DRQR provides
> an exact, algorithm-independent feasibility threshold (μᵢ − μⱼ > 2(bᵢ + bⱼ) on insider/outsider pairs, with
> an impossibility result below it), an exact characterization of worst-case certification cost, and a
> three-state certification algorithm that attains the feasibility threshold, is time-uniformly δ-correct,
> and costs at most a factor 4 (geometric schedule) above its own per-candidate requirement. These results
> are machine-checked in Lean.**

**What this is not.** Relative to Poiani et al. 2024 and Wang et al. 2023, whose top fidelity is exact, the
novelty is the *all-levels-biased* regime and its consequences, **not** the idea of multi-fidelity
identification, which is theirs. Relative to LUCB/elimination, the sampling mechanism is **not** new.

**If a systematic search finds all-levels-biased fixed-confidence identification already solved, the novelty
reduces to the top-k application and the formal verification.** State this possibility in the paper's
related-work section once the search is done.

---

## 35. APPLICATION LAYER

**Error propagation [Lean ✓: `binding_error_le`, `binding_error_tight`].** For
E_bind = E_complex − E_protein − E_ligand with per-term worst-case errors ε₁, ε₂, ε₃, the worst-case error is
ε₁ + ε₂ + ε₃ (3ε for equal bounds), and this is attained. Split into parts:

* **Bias.** b_bind = b₁ + b₂ + b₃ (worst case). Partial cancellation needs a correlated-evidence model (§17).
* **Statistical.** Independent sub-Gaussian terms combine to s_bind = √(s₁² + s₂² + s₃²) [hand; standard]. This
  gives a radius √3·s√(κ/N) for equal scales, **not** 3·s√(κ/N), and **not** s√(κ/N). Separate union-bounded
  intervals would give the looser sum.
* **Consequence.** The ladder for binding energies has b_ℓ tripled. The bias-feasibility threshold (§13)
  becomes μᵢ − μⱼ > 2·(3b + 3b) = 12b for equal per-term bias. This is the quantity to report.

**Placement.**

* Keep the application as a **secondary experiment**, with a small-molecule ladder whose (b_ℓ, s_ℓ, c_ℓ) are
  measured by classical emulation against a stated reference (for example FCI where feasible). Drug-sized
  binding energies are **not** computable on simulated quantum circuits. Present the molecular part as a
  *case study of the framework*, not as drug-discovery evidence.
* The main paper uses synthetic ladders plus this small case study. Detailed chemistry goes to the supplement.

---

## 36. REMOVE UNNECESSARY QUANTUM COMPONENTS

| Component | Needed by DRQR? | Action |
|---|---|---|
| QAOA | No. Top-k selection is a sort. | Remove |
| QUBO | No | Remove (keep the corrected QUBO→Ising only in an erratum/appendix if the old drafts are cited) |
| CVaR | No. It was misread as tail-risk detection (REPORT). | Remove |
| QMA | No. The argument was reversed (REPORT). | Remove |
| Grover | No. Sampling estimators are 1/ε² (Q1_AUDIT §3.7). | Remove |

Amplitude estimation (1/ε scaling) could change c_ℓ-versus-precision scaling. It is **not** in the model and
must not be claimed.

---

## 37. REPRODUCIBILITY PACKAGE (DESIGN)

```
drqr/
  src/            drqr/ (intervals.py, certificates.py, ladder.py, drqr_s.py, oracle.py)
  baselines/      uniform.py (B1,B2), lucb.py (B3), mf_elim.py (B4), sigma_threshold.py (B5), drqr_lucb.py (B6')
  data_generation/ instances.py (regimes A–K), ladders.py, bias.py
  configs/        one YAML per experiment (§21–29), including seeds, δ, B₀, B_max, grids
  experiments/    run_*.py — one entry point per experiment; writes raw per-run JSONL
  analysis/       paired.py (bootstrap, Wilcoxon, Holm), fc_rate.py (Clopper–Pearson), power.py (pilot → R)
  figures/        scripts only; figures regenerated from analysis outputs
  tables/         scripts only
  formalization/  this Lean project (lake build), with a map claim → Lean name
  environment/    lockfile (exact package versions), Lean toolchain, hardware.txt (filled by `lscpu`, `free`)
  tests/          unit tests: certificates vs brute force on small n; `label` vs `canFlip` enumeration
  README.md       commands for every figure/table; expected runtimes measured on the recorded hardware
```

Record, per result: git commit, config file, seeds, simulator name and version, Python/numpy versions,
CPU model, RAM and OS, **as produced by commands at run time**. None are known now, so none are filled in.

---

## 38. CLAIM–EVIDENCE MATRIX

| Claim | Evidence type | Current status | Required evidence |
|---|---|---|---|
| Ambiguous set = can-flip set (box evidence) | THEOREM, LEAN | Done (scope: independent intervals) | — |
| Exact worst-case certification condition U < \|μ − t\|/2 | THEOREM, LEAN | Done | — |
| Bias-limited impossibility for any algorithm | THEOREM, LEAN | Done | — |
| Feasible instances are certifiable with finite resources | THEOREM, LEAN | Done | — |
| Certified labels correct w.p. ≥ 1 − δ at all times | THEOREM, LEAN (+ assumption A1–A3) | Done, modulo the concentration hypothesis | SIMULATION §25–26 |
| DRQR-S cost ≤ Σ(B₀ + 4Φᵢ) | THEOREM (Lean parts + hand) | Partially verified | Outsider-side lemma; SIMULATION §21, §23 |
| Geometric overhead ≤ 4, optimal among geometric schedules | THEOREM, LEAN | Done | SIMULATION §27 K |
| DRQR-S attains the feasibility threshold | THEOREM (Lean + hand) | Partially verified | SIMULATION §24 |
| Single-level oracle ratio ≤ 64 | THEOREM (Lean parts + hand) | Partially verified | SIMULATION §21 |
| Order-optimal in the unbiased single-level case | THEOREM + LITERATURE | Hand + KCG16 | — |
| Multi-level constant oracle ratio | — | **NOT ESTABLISHED (false for DRQR-S)** | Do not claim |
| Savings grow with gap heterogeneity | SIMULATION | Not run | §21 |
| DRQR beats single-fidelity LUCB | SIMULATION | Not run | §21 (B3) |
| MF baselines that assume an exact top level falsely certify | SIMULATION | Not run | §21 (B4), §24 |
| Novel relative to the literature | LITERATURE | Targeted search done; systematic search not done | Systematic search (P0) |
| Quantum advantage | — | **NOT ESTABLISHED; not claimed** | — |
| Relevance to drug discovery | SIMULATION (case study) | Not run | §35 |
| Old drafts' benchmark numbers | — | **Unsupported; removed** | — |

---

## 39. Q1 REVIEWER ATTACK

| # | Objection | Valid? | Evidence needed | Method change? |
|---|---|---|---|---|
| 1 | "This is just LUCB." | **Partly valid.** The certificates and elimination are LUCB/SE-style. | §13 feasibility theorem, §4 exact condition, B3 comparison | No. Concede in the text. |
| 2 | "This is just multi-fidelity sampling." | **Partly valid**; the closest work is Poiani 2024 / Wang 2023. | Show the all-biased regime: B4 falsely certifies where DRQR reports UNRESOLVED (§21, §24) | No |
| 3 | "The quantum estimator is replaceable." | **Valid.** | None refutes it; position as quantum resource management (§10) | Framing only |
| 4 | "No quantum advantage." | **Valid; none claimed.** | — | Remove all advantage wording |
| 5 | "Only simulation." | **Valid.** | Small-molecule ladder calibrated by emulation (§35); honest limitation | No |
| 6 | "Favourable gap distributions." | **Valid unless failure regimes are shown.** | §27 table, equal-gap and tie results, Hh sweep | No |
| 7 | "Intervals invalid under adaptive sampling." | Valid for the old REPORT algorithm (adaptive batch sizes). **Answered for DRQR-S** by the table model with deterministic batch sizes (§15). | §15 lemma + §26 experiment | Yes: already changed (deterministic schedule) |
| 8 | "Fails to terminate on ties." | Valid for the old algorithm. **Answered**: three-state output + B_max (§14). | Lean `label_*`, §27 F | Yes: already changed |
| 9 | "Ignores adaptation overhead." | Valid for the old work. **Answered**: §6 bound + separate classical metric. | Lean `geometric_budget_total`; §27 K | Already changed |
| 10 | "Optimality claim unsupported." | **Valid for multi-level; partly answered** elsewhere. | Claim only: feasibility-optimality, single-level constant factor, order-optimality in the unbiased case; state the multi-level counterexample | Claims restricted |
| 11 | "Worst-case bias is too pessimistic." | Valid concern | §24 random-bias mode; state the results as guarantees from bounds only | No |
| 12 | "Bias bounds are never known." | **Valid; the strongest practical objection.** | Calibration protocol against references; miscalibration stress test (§25) | P1: calibration study |

---

## 40. ONE PAPER: THE STORY

Problem (certify a top-k screening decision with biased, noisy, costly estimators)
→ Decision-relevance formulation (ambiguity = can-flip, box scope)
→ Fidelity/bias/statistical model (b_ℓ, s_ℓ, c_ℓ; all levels biased)
→ **Feasibility** (bias-limited threshold, impossibility, sufficiency)
→ **Resource** (exact worst-case verification cost R\*_wc; reduction to H)
→ DRQR-S algorithm (three-state, time-uniform)
→ Correctness guarantee
→ Cost bound + overhead factor 4
→ Oracle / lower-bound comparison (feasibility-optimal; single-level constant factor; unbiased order-optimal;
multi-level counterexample)
→ Simulation validation (paired study, signature, sweeps, phase diagram, failure regimes)
→ Small-molecule case study
→ Limitations (correlated evidence, calibration of b, heterogeneous costs, multi-level gap).

This story is defensible if the multi-level result is presented as a limitation, not hidden.

---

## 41. FINAL CONTRIBUTION LIST

**THEORETICAL**

1. An exact bias-limited feasibility threshold for top-k certification when all fidelities are biased. It
   includes an impossibility for any algorithm below the threshold and sufficiency above it.
2. An exact characterization of worst-case certification (U < |μ − t|/2 ⇔ pairwise separation). It yields a
   computable verification cost R\*_wc that reduces to the classical top-k complexity in the unbiased case.

**ALGORITHMIC**

3. DRQR-S, a three-state, time-uniformly δ-correct certification algorithm with budget-driven fidelity
   choice. Its per-candidate cost is ≤ B₀ + 4Φᵢ; it attains the feasibility threshold; it has an explicit
   single-level oracle ratio. A multi-level counterexample delimits what synchronized allocation can achieve.

**EXPERIMENTAL** (to be produced)

4. A paired simulation study against uniform, single-fidelity LUCB and exact-top-fidelity multi-fidelity
   baselines, with the failure regimes and the phase diagram.

**FORMAL VERIFICATION**

5. Machine-checked proofs, in Lean 4/Mathlib, of the certification, feasibility, anytime-correctness and
   schedule-overhead results.

---

## 42. FINAL Q1-READINESS GATE

| Dimension | Status | Exact missing requirement |
|---|---|---|
| Novelty | SUBSTANTIAL WORK REQUIRED | Systematic literature search on all-levels-biased fixed-confidence identification. Position against Poiani 2024 / Wang 2023 / Scavino 2026. |
| Theory | NEARLY READY | Outsider-side round lemma (strict convention); written proof of Theorem 5.1; optionally the biased statistical lower bound (currently NOT ESTABLISHED) |
| Algorithm | NEARLY READY | Reference implementation of DRQR-S matching §18; unit tests against brute-force certificates |
| Complexity | SUBSTANTIAL WORK REQUIRED | Multi-level oracle ratio is false for DRQR-S. Either a fixed algorithm (B6′ with analysis) or a clearly stated limitation. Heterogeneous costs not covered. |
| Correctness | NEARLY READY | Empirical validation (§25–26); calibration of bias bounds |
| Baselines | CRITICAL GAP | None implemented (B0–B6) |
| Simulation | CRITICAL GAP | None run |
| Statistics | SUBSTANTIAL WORK REQUIRED | Pilot, power analysis, pre-registration of endpoints |
| Scalability | CRITICAL GAP | No runs |
| Ablation | CRITICAL GAP | No runs |
| Reproducibility | SUBSTANTIAL WORK REQUIRED | Repository per §37; environment captured at run time (Lean part is reproducible now) |
| Application | SUBSTANTIAL WORK REQUIRED | Calibrated small-molecule ladder; binding-energy propagation applied (3b, √3 s) |

---

## 43. PRIORITIES

### P0 — MUST DO

1. Implement DRQR-S exactly as in §18, with unit tests of certificates against brute force.
2. Implement B0, B1, B3, B4, B5 on the shared interval/certificate code.
3. Run the paired heterogeneity experiment (§21), including equal gaps and ties.
4. Run the failure-regime experiment (§27) and the bias-floor phase diagram (§24).
5. Run the false-certification and anytime experiments (§25–26), including the miscalibration stress.
6. Perform a systematic literature search (all-biased multi-fidelity identification; decision-aware quantum
   estimation) and rewrite §9/§34 accordingly.
7. Write out the proof of Theorem 5.1, including the outsider side. Label its non-Lean parts honestly.

### P1 — STRONGLY RECOMMENDED

1. Outsider-side round lemma in Lean; a process-level cost theorem.
2. Address the multi-level counterexample: analyse DRQR-LUCB (B6′) or per-candidate fidelity caps. Otherwise
   state it as a limitation.
3. Bias-bound calibration protocol and the small-molecule case study (§35).
4. Scalability (§28) and ablations (§29).
5. Replace the union bound by confidence sequences, to remove the κ inflation.

### P2 — OPTIONAL

1. A Lean definition of R\*_wc with the min over t.
2. Correlated evidence (§17) as an extension experiment.
3. A biased multi-level statistical lower bound (open).
4. Heterogeneous per-candidate ladders.

---

## 44. EXACT EXECUTION ORDER

| Step | WHAT | WHY | INPUT | OUTPUT | DEPENDENCY | DONE WHEN |
|---|---|---|---|---|---|---|
| T1 | Systematic literature search | Novelty may collapse | Query list (all-biased multi-fidelity identification, "no exact fidelity", quantum decision-aware estimation) | Annotated bibliography; updated §9/§34 | — | Every candidate threat read, and its overlap stated per row |
| T2 | Theorem 5.1 written proof (+ outsider side) | Main algorithmic claim | Lean lemmas; §5 | PDF/LaTeX proof | — | A second reader checks every step |
| T3 | Core library (`intervals`, `certificates`, `ladder`) | Shared by all methods | §18 | Tested package | — | Certificates match brute-force enumeration on all n ≤ 7 random tests |
| T4 | DRQR-S + B0/B1/B3/B4/B5 | Comparisons | T3 | Implementations | T3 | Each passes a scripted small instance with known outcome |
| T5 | Instance generator (regimes A–K) | Controlled experiments | §20 | `instances.py` + configs | T3 | Generated instances reproduce the specified g, Hh, bias mode (asserted) |
| T6 | Pilot (30 instances per regime/method) | Sample sizes | T4, T5 | σ_d per comparison; runtime per run | T4, T5 | R computed by `power.py` for every primary comparison |
| T7 | Paired heterogeneity experiment (§21) | Primary evidence | T6 | JSONL per run; paired log-ratio vs Hh with CIs | T6 | R instances per Hh level completed for B0/B1/B3/B4/B6 |
| T8 | Failure regimes (§27) + phase diagram (§24) | Honesty; theory test | T6 | Table of measured values; phase map | T6 | Every cell of §24 grid and every row of §27 has results |
| T9 | False certification + anytime (§25–26) | Guarantee check | T6 | p̂ with Clopper–Pearson per δ and mode | T6 | R replicates per δ (from the §25 formula) completed |
| T10 | Signature experiment (§22) + gap sweep (§23) | Motivation; scaling vs theory | T4 | Spend fractions; cost vs Φ(g) plot | T4 | All τ grid points and g grid points done |
| T11 | Ablations A1–A7 (§29) | Component value | T7 configs | Ablation table | T7 | Paired results for every ablation in regimes C and G |
| T12 | Scalability (§28) | Range of validity | T4 | Cost/time/memory vs n, L | T4 | All grid points to n = 3000 or a documented resource limit |
| T13 | Small-molecule ladder calibration + case study (§35) | Application | Emulator, reference energies | (b_ℓ, s_ℓ, c_ℓ) with provenance; case-study run | T4 | Ladder constants measured, not assumed |
| T14 | Lean: outsider round lemma (P1) | Close the hand gap | Lean project | New theorem | T2 | `lake build` clean, no `sorry` |
| T15 | Write the paper per §40; fill §38 | Submission | All | Manuscript | T1–T13 | Every abstract/conclusion sentence mapped to a row of §38 with evidence |

---

## 45. FINAL RESEARCH DECISION

1. **Strongest genuinely novel contribution.** The theory of top-k certification when *no* fidelity is
   exact: the exact bias-limited feasibility threshold (with an impossibility result for any algorithm), the exact
   worst-case certification condition, and a three-state time-uniform algorithm that attains the threshold. All are
   machine-checked. This novelty is conditional on T1 not finding prior work on the all-biased setting.
2. **Single most important missing theorem.** A **process-level cost bound for DRQR with a multi-level ladder
   against the oracle**, or a proof that no synchronized schedule achieves a constant ratio. Today it is false for
   DRQR-S (§8). A close second is the biased statistical lower bound (NOT ESTABLISHED).
3. **Single most important missing experiment.** The paired comparison DRQR-S vs B1 vs single-fidelity LUCB
   (B3) vs exact-top-fidelity multi-fidelity (B4) vs oracle across gap heterogeneity, **including the regimes where
   the lowest bias is non-zero** (B4's false certifications versus DRQR's UNRESOLVED) and the equal-gap/tie
   failures.
4. **Strongest literature that could invalidate novelty.** Poiani, Degenne, Kaufmann, Metelli, Restelli 2024
   (arXiv 2406.03033): optimal multi-fidelity best-arm identification with bias bounds and a tight cost lower bound.
   Also Wang et al. 2023 (arXiv 2306.07761). For the quantum "decision-aware" framing: Scavino 2026
   (arXiv 2607.02888). Their exact-top-fidelity assumption (ξ_M = 0 / ζ^(M) = 0) was verified in the PDFs of the
   first two. Scavino's content is known only from its abstract.
5. **Evidence that would make the claim defensible against it.**
   * (a) The systematic search (T1) shows the all-biased regime is not treated there or elsewhere.
   * (b) The Lean feasibility theorem (done) and a demonstration that applying an exact-top-fidelity method when
     b_min > 0 produces false certifications at rates above δ, while DRQR does not (§21/§24, B4 vs B6).
   * (c) A careful statement that DRQR does **not** claim their asymptotic optimality.

### "If I complete every P0 task successfully, what is the strongest claim I can honestly make?"

> *For top-k screening with multi-fidelity estimators in which every fidelity has a bounded but unknown
> bias, we characterize exactly which decisions can be certified (an algorithm-independent threshold, with a
> matching impossibility result) and the exact worst-case certification requirement. We give a three-state
> algorithm that never certifies a wrong label with probability more than δ at any time, reaches exactly the
> certifiable instances, and costs at most four times its own per-candidate requirement plus a fixed initial
> budget. In paired simulations on synthetic instances [and a small calibrated molecular ladder], it
> [reduces/does not reduce] quantum shot cost relative to uniform refinement and single-fidelity LUCB when
> score gaps are heterogeneous. It provides no saving for equal gaps or exact ties, and it avoids the false
> certifications of methods that assume an exact top fidelity. The key results are machine-checked in Lean. No
> quantum advantage is claimed; the framework applies to any biased noisy estimator.*

The bracketed parts depend on the experiments. If B3 matches DRQR-S in the experiments, the paper must say so,
and the multi-fidelity benefit claim is dropped. Acceptance at any venue is not predicted here.
