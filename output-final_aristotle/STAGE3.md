# DRQR Stage 3: frozen specification, P0 novelty audit and execution plan

This document answers the Stage-3 brief. Sections A–O are the required output. The brief's numbered
tasks 1–37 are answered inside them. The brief item is given in brackets, e.g. "[§9]" refers to
brief item 9. Tasks T1–T15 are those of the execution plan in Section M.

**Inputs read.** `STAGE2.md`, `Q1_AUDIT.md`, `REPORT.md`, `README.md`, the Properties table, every
Lean file in `RequestProject/`, and the ten PDF drafts (through the earlier audits; none of them
mentions DRQR). The project contains **no code, data, figures, tables or benchmark files**. There are
no DRQR experiments of any kind.

**What Stage 3 added (all verified in this session)**

1. **New Lean files `RequestProject/Stage3.lean` and `RequestProject/Stage3Assembly.lean`.** They build, contain no `sorry`, and every
   theorem uses only the axioms `propext`, `Classical.choice` and `Quot.sound`. It closes several
   gaps that Stage 2 had left as hand arguments:
   * the rejected-candidate side of the round lemma, and the per-round assembly on both sides;
   * the round-by-round assembly of the per-candidate cost bound B₀ + 4Φ, for an abstract run model
     (`RequestProject/Stage3Assembly.lean`);
   * the bias-floor converse for **every** selected/rejected pair (Stage 2 covered only pairs that
     involve the first rejected candidate), extended to multi-level ladders;
   * a bound for δ-correct three-state procedures: they certify the pair with probability ≤ δ below
     the floor;
   * the fact that the floor is a statement about the **worst admissible bias**, not about every instance;
   * shift-invariance, which makes a shared protein energy drop out of the binding-energy ranking;
   * the midpoint-versus-threshold step of the oracle comparison.
2. **A systematic arXiv search.** 66 queries, 432 unique records, scripts and logs in `literature/`. Close
   papers were read at abstract level, and four were checked in the full text. The search changes the
   novelty verdict (Section C).
3. **Two corrections to Stage 2** (Sections A and B):
   * **"Certification impossible" is not an instance-level statement.** The pairwise threshold
     μᵢ − μⱼ > 2(bᵢ + bⱼ) says when certification is guaranteed for every admissible bias. Below it,
     some instances are still certifiable when the realised bias is favourable
     (`favourable_bias_certifies_below_threshold`).
   * **The binding-energy error bound 3ε is not the right quantity for ranking ligands against one
     protein.** The protein term cancels, so the relevant bias bound is b_complex + b_ligand
     (`binding_rank_protein_invariant`).

**Evidence labels (used literally)**

| Label | Meaning |
|---|---|
| **FORMALLY VERIFIED** | Lean theorem in this repository. Builds, no `sorry`, standard axioms only. The assumptions are exactly the Lean hypotheses. |
| **MATHEMATICALLY ESTABLISHED BUT PARTLY HAND-PROVED** | Every non-trivial deterministic step is in Lean. The remaining glue is written out by hand here and in `STAGE2.md`. |
| **EMPIRICALLY UNTESTED** | A claim about behaviour in simulation or practice. No experiment exists. |
| **PLAUSIBLE BUT UNPROVED** | Believed true, with no proof. |
| **FALSE** | Refuted by a counterexample (the label says whether it is formal or by hand). |
| **UNSUPPORTED** | Asserted somewhere (drafts or earlier text) with no evidence. |
| **OUT OF SCOPE** | Not part of the frozen paper. |

Nothing in this document is a numerical result. **No simulation has been run.**

---

## A. VERIFIED RESEARCH STATE  [§1]

Lean names refer to `RequestProject/*.lean`. "Box" means independent per-candidate intervals
[loᵢ, hiᵢ]. Top-k uses inclusive ties: i is in if fewer than k candidates are strictly better.

| # | Component | Status | Exact result | Formal proof? | Assumptions | Publication-safe? |
|---|---|---|---|---|---|---|
| 1 | Decision relevance | FORMALLY VERIFIED | A candidate can change the top-k decision given the evidence ⇔ it is ambiguous (neither certificate holds) | `canFlip_iff_ambiguous` | Box evidence, well-formed intervals | Yes, stated for box evidence only. False for joint evidence (`ambiguous_not_canFlip_joint`). |
| 2 | Certificate soundness | FORMALLY VERIFIED | If μ lies in the box, CERTIFIED-IN ⇒ in and CERTIFIED-OUT ⇒ out | `certainIn_sound`, `certainOut_sound`, `label_sound` | μ ∈ box | Yes |
| 3 | Certified stopping | FORMALLY VERIFIED | No ambiguous candidate ⇒ the certified set equals the true top-k for every μ in the box | `decision_certified` | μ ∈ box | Yes |
| 4 | Exact worst-case certification condition | FORMALLY VERIFIED | For Uᵢ > 0 and k ≤ n: (every admissible estimate certifies) ⇔ ∃t with exactly k scores above t and 2Uᵢ < \|μᵢ − t\| ∀i ⇔ (no boundary tie, and 2(Uᵢ + Uⱼ) < μᵢ − μⱼ for every selected i and rejected j) | `worstCaseCertified_iff_threshold`, `worstCaseCertified_iff_pairwise` | Uᵢ > 0, k ≤ n | Yes |
| 5 | Bias-floor converse, first-rejected pair | FORMALLY VERIFIED | μᵢ − μⱼ ≤ 2(bᵢ + bⱼ), with j the first rejected candidate ⇒ a second instance with identical biased means has j selected. Any procedure errs with probability ≥ ½ on one of the two instances. | `bias_limited_indistinguishable`, `bias_limited_error_ge_half` | Observation law depends only on the biased means; \|βᵢ\| ≤ bᵢ | Yes |
| 6 | **Bias-floor converse, every pair and multi-level (new)** | FORMALLY VERIFIED | For any selected i and rejected j with μᵢ − μⱼ ≤ 2(bᵢ^min + bⱼ^min), where b^min is the smallest bias bound over levels: there are admissible level-wise biases giving identical biased means at every (candidate, level), under which the membership of i or of j differs | `bias_limited_pair_indistinguishable`, `bias_limited_indistinguishable_multilevel` | Law depends only on the table of biased means; bias bounds carry no cross-level structure | Yes, with the cross-level caveat (B.3) |
| 7 | **δ-correct procedures below the floor (new)** | FORMALLY VERIFIED | For a δ-correct procedure and a pair violating the threshold: there is an admissible bias under which P(certify i in and j out) ≤ δ. For the first-rejected j, P(certify j either way) ≤ 2δ on both paired instances. | `bias_limited_joint_certify_le`, `bias_limited_certify_prob_le` | As in #6, plus δ-correctness on all admissible instances | Yes |
| 8 | Sufficiency above the floor | FORMALLY VERIFIED | If there is no boundary tie and μᵢ − μⱼ > 2(bᵢ + bⱼ) for every pair, half-widths bᵢ + η (some η > 0) certify for every admissible estimate. Finite shots therefore suffice within the interval model. | `exists_certifying_margin` | bᵢ ≥ 0 | Yes |
| 9 | **Instance-level feasibility (new; corrects Stage 2)** | FORMALLY VERIFIED (necessity + example) | If j is ambiguous in the infinite-shot box [ν − b, ν + b] built from the biased means ν, then two score vectors reproduce ν with opposite membership of j. There is an explicit instance below the worst-case threshold that is certifiable with favourable bias. | `limit_ambiguous_indistinguishable`, `favourable_bias_certifies_below_threshold` | b ≥ 0 | Yes. The Stage-2 phrase "impossible region" must become "not certifiable under worst-case bias". |
| 10 | Equal-bias special case | FORMALLY VERIFIED | 2(b + b) < g ⇔ 4b < g | `equal_bias_threshold` | — | Yes (trivial) |
| 11 | Three-state output, time-uniform | FORMALLY VERIFIED, conditional on per-interval coverage | If each (candidate, round) coverage event fails with probability ≤ δ/(n(s+1)(s+2)), then P(at some round some certified label is wrong) ≤ δ. Holds for any stopping time and any budget cap; nesting not needed. | `certified_labels_anytime`, `tsum_candidate_round_le` | Coverage events defined for every (i, s), including rounds never reached | Yes, if the coverage assumption is stated |
| 12 | Coverage of each interval (sub-Gaussian + bias bound) | MATHEMATICALLY ESTABLISHED (standard), not formalized | A batch of N shots at level ℓ gives ȳ ± (b_ℓ + s_ℓ√(2 log(2/δ′)/N)), covering μᵢ with probability ≥ 1 − δ′ | none (enters Lean as the hypothesis `hδ`) | Valid bias bound; per-shot s_ℓ-sub-Gaussian noise; batch size and level fixed by the round index (table model) | Yes, cite a standard concentration bound |
| 13 | Exact ties | FORMALLY VERIFIED | A boundary tie is never certified by finite-width intervals, so it stays UNRESOLVED | `boundary_tie_always_ambiguous` | — | Yes |
| 14 | Nesting | FORMALLY VERIFIED | Running intersections are valid and nested. Nesting is not needed for correctness (#11), only for the cost bound. | `consistent_inter`, `inter_refines_left` | μ in both boxes | Yes |
| 15 | Adaptive overhead | FORMALLY VERIFIED (deterministic arithmetic) | With budgets B₀γ^s, refining only while the previous budget < Φ: total ≤ B₀ + γ²/(γ−1)·Φ; the factor is ≥ 4, = 4 at γ = 2, = 16/3 at γ = 4 | `geometric_budget_total`, `overhead_factor_*` | γ > 1, B₀ > 0 | Yes |
| 16 | Halving the total error overshoots the floor | FORMALLY VERIFIED | A target total half-width r ≤ b is unreachable at that level | `halving_target_below_floor` | s ≥ 0 | Yes |
| 17 | **Round lemma, both sides + per-round assembly (new for the rejected side)** | FORMALLY VERIFIED | Under the invariant "every candidate is certified or has width ≤ 2r": a selected i with 2r < μᵢ − m and 4r < μᵢ − μⱼ for all rejected j is certified in. The mirror statement holds for rejected j, **excluding the knife-edge** hiⱼ = loₗ with an already certified-in l. | `round_certifies_in`, `round_certifies_out`, `stale_certainOut_separated`, `stale_certainIn_separated`, `box_certifies_insider`, `box_certifies_outsider` | Valid box; m has exactly k scores above it; no knife-edge (probability 0 under continuous noise) | Yes |
| 18 | Per-candidate cost of DRQR-S: B₀ + 4Φᵢ w.p. ≥ 1 − δ | MATHEMATICALLY ESTABLISHED BUT PARTLY HAND-PROVED | Stated in Stage 2, Theorem 5.1 | **Stage 3: formal for an abstract run model.** `DRQRRun`, `run_invariant`, `spend_le_of_refined_only_if`, `drqr_cost_insider_level`, `drqr_cost_outsider_level` (`Stage3Assembly.lean`): valid nested boxes with the synchronised width property ⇒ spend ≤ B₀ + 4·levelCost(L, κ̄, Δ/2) for any admissible level L. **Hand (by inspection of D.1):** (a) the boxes of DRQR-S form such a run (a fresh interval of half-width U_s is intersected into the box, so width ≤ 2U_s); (b) the arg-min level has half-width ≤ that of L; (c) the probability ≥ 1 − δ comes from #11. | H1 same ladder for all candidates; H2 no boundary tie; H3 g > 4b_min; H4 good event; H5 no knife-edge | Yes. State it as a theorem about the run model and give the correspondence in one paragraph. |
| 19 | Single-level oracle ratio ≤ 64 (plus initial cost, up to κ̄/κ) | MATHEMATICALLY ESTABLISHED BUT PARTLY HAND-PROVED | C_DRQR ≤ 64·R\*_wc + n(B₀ + 4c) | Radius ratios in Lean (`drqr_radius_vs_oracle`, `midpoint_radius_vs_threshold`). Shots ∝ 1/ρ² and integer rounding by hand. | One level, homogeneous, H2–H4 | Only as a sanity check (Section D, E) |
| 20 | Multi-fidelity constant-factor oracle guarantee for DRQR-S | **FALSE** (hand counterexample, not machine-checked) | The ratio grows linearly with the number of far candidates as the cost ratio of the top level grows | none | Adversarial admissible bias | Must be reported as a negative result |
| 21 | Statistical lower bound, all levels biased | PLAUSIBLE BUT UNPROVED | Only the feasibility converse (#6) is known | none | — | Must not be claimed |
| 22 | Order-optimality in the unbiased single-level case | MATHEMATICALLY ESTABLISHED BUT PARTLY HAND-PROVED (via the literature) | Ratio to the Kaufmann–Cappé–Garivier lower bound → 64 as δ → 0 (up to logarithmic terms) | none | Gaussian/sub-Gaussian, one level | Yes, as a remark |
| 23 | Fidelity–shot crossover | FORMALLY VERIFIED (continuous relaxation) | Cheap biased level is at least as cheap ⇔ a(x − b′) ≤ a′(x − b) | `crossover_iff` | b′ < b < x | Yes (remark) |
| 24 | Binding-energy error propagation | FORMALLY VERIFIED | Independent errors: ε₁ + ε₂ + ε₃ (3ε), attained. **For ranking against one protein, the protein term cancels.** | `binding_error_le`, `binding_error_tight`, `binding_rank_protein_invariant` | — | Yes (Section F.12) |
| 25 | Savings over uniform refinement / LUCB / MF baselines | EMPIRICALLY UNTESTED | — | — | — | No claim allowed yet |
| 26 | Heterogeneous per-candidate noise, cost bound | PLAUSIBLE BUT UNPROVED | — | — | — | No |
| 27 | Correlated / joint evidence | OUT OF SCOPE (future work) | Box certificates over-refine (`ambiguous_not_canFlip_joint`) | partial | — | Limitation only |
| 28 | Quantum advantage / hardware speed-up | UNSUPPORTED | — | — | — | No |
| 29 | Drafts' benchmark numbers (Spearman 0.72→0.89, "+23.6%") | UNSUPPORTED | No experiment behind them | — | — | No, delete |
| 30 | QAOA / QUBO / CVaR / Grover / QMA content | OUT OF SCOPE (several draft statements FALSE, see `REPORT.md`) | QUBO→Ising coefficients corrected in Lean | `qubo_to_ising*` | — | Remove (Section B.9) |
| 31 | ε-tolerant stopping | FORMALLY VERIFIED | Output lies between the exact and ε-relaxed top-k; its size is uncontrolled (can be n) | `eps_stop_sandwich`, `eps_stop_can_select_all` | — | Yes, as a limitation |
| 32 | "Uncertainty threshold σ > τ selects decision-relevant molecules" (drafts) | FALSE (formal counterexample) | No τ selects exactly the relevant set | `DraftCorrections.lean` | — | Yes, as motivation |

**Summary of the state.**
* The decision layer, the certification condition, the feasibility converse and the three-state
  time-uniform guarantee are formally verified. So is the per-round core of the cost argument.
* The per-candidate cost bound is formal for an abstract run model (Stage 3). Its correspondence to the pseudocode is by inspection.
* The single-level oracle ratio is partly hand-proved.
* The multi-level oracle guarantee is false for DRQR-S.
* Every empirical claim is untested.

---

## B. FROZEN MATHEMATICAL SPECIFICATION  [§2–§8]

### B.1 Problem definition and notation (frozen)

| Symbol | Meaning |
|---|---|
| [n] = {1..n} | Candidates (molecules) |
| μᵢ ∈ ℝ | True score of candidate i. **Larger is better** (e.g. μᵢ = −ΔG_bind,i at a stated reference level of theory). "True" always means this reference quantity. |
| k, 0 ≤ k ≤ n | Number to advance |
| InTopK(μ, i) | #{j : μⱼ > μᵢ} < k (inclusive ties) |
| Levels ℓ = 1..L | Fidelity ladder, e.g. active space × ansatz × mitigation × device |
| b_{iℓ} ≥ 0 | **Known** bound on the systematic bias of level ℓ for candidate i. Frozen case: b_{iℓ} = b_ℓ (homogeneous ladder, H1). |
| β_{iℓ} | Unknown actual bias, \|β_{iℓ}\| ≤ b_{iℓ} |
| s_ℓ > 0 | Per-shot sub-Gaussian scale bound at level ℓ |
| c_ℓ > 0 | Modelled cost per shot at level ℓ |
| Observation | One shot of (i, ℓ) returns μᵢ + β_{iℓ} + ξ, with ξ zero-mean and s_ℓ-sub-Gaussian, independent across shots given (i, ℓ) |
| Batch | N shots at level ℓ give mean ȳ |
| δ ∈ (0, 1) | Total risk for wrong certified labels (δ_cl for the optional classical prior intervals is additional, so the total is δ + δ_cl) |
| δ_{i,s} | δ/(n(s+1)(s+2)), the risk of candidate i in round s |
| κ_s | 2 log(2/δ_{i,s}) |
| Half-width | U = b_ℓ + s_ℓ√(κ_s/N) (bias part + statistical part) |
| Interval | [ȳ − U, ȳ + U]. The **running interval** is the intersection over all rounds. |
| Box B | (loᵢ, hiᵢ) for i ∈ [n] |
| CertainIn(B, i) | #{j ≠ i : loᵢ < hiⱼ} < k |
| CertainOut(B, i) | #{j ≠ i : hiᵢ < loⱼ} ≥ k |
| Label | CERTIFIED-IN if CertainIn; else CERTIFIED-OUT if CertainOut; else UNRESOLVED |
| Budget | B₀ > 0 initial per-candidate budget, growth γ = 2, cap B_max |
| Cost | C = Σ over shots of c_ℓ, i.e. **modelled** quantum cost. Classical cost is logged separately. |
| Standard gap Δᵢ | μᵢ − μ_(k+1) if i is selected, μ_(k) − μᵢ if rejected. Boundary gap g = μ_(k) − μ_(k+1). |
| Threshold gap | Δᵢ(t) = \|μᵢ − t\| for a threshold t with exactly k scores above it |

### B.2 Assumptions, classified  [§2]

A = essential to correctness · B = needed only for the current proof · C = convenience · D = removable
in future work.

| ID | Assumption | Used by | Class |
|---|---|---|---|
| A-bias | Bias bounds are **valid**: \|β_{iℓ}\| ≤ b_{iℓ} for every (i, ℓ) | #2, #11, #12, every guarantee | **A**. If violated, certificates can be wrong; the guarantee is void, not degraded. |
| A-noise | Per-shot noise is zero-mean s_ℓ-sub-Gaussian with a known upper bound s_ℓ | #12 | **A** for the stated κ. It can be replaced by any valid concentration bound (e.g. Hoeffding for bounded outcomes, empirical Bernstein). |
| A-indep | Shots are conditionally independent given (i, ℓ) and the past choices (reward-table model) | #12 | **A** for the union-bound construction. Correlated device drift violates it. |
| A-sched | Batch size and level at round s are deterministic functions of s | #12 (fixed-sample intervals) | **B**. Removable with time-uniform confidence sequences (D). |
| A-box | Evidence is per-candidate intervals (no joint evidence) | #1 (⇐ direction), #17 | **B/C**. Joint evidence is sound but over-refines; it is out of scope (D). |
| A-law | The observation law depends only on the table of biased means | #5–#7 | **A for the converse**. This is what "no extra information about the bias" means. |
| A-nostruct | No cross-level structure on the biases (the adversary may use the same bias at every level) | #6, #7 multi-level | **A for the converse**. If the physics provides structure (e.g. a known extrapolation law in noise strength or basis size), the floor b^min can be beaten. See B.3. |
| H1 | Homogeneous ladder: b, s, c identical across candidates | #18, #19 | **B**. Needed for the equal-width invariant (D). |
| H2 | No boundary tie (g > 0) | #18 | **A** for termination with certification. Ties are handled by the three-state output. |
| H3 | g > 4·b_min (homogeneous) or the pairwise floor (general) | #18 | **A**. Below it, certification under worst-case bias is impossible (#6). |
| H4 | The good event (all intervals valid) | #18 | **A** (probability ≥ 1 − δ) |
| H5 | No knife-edge equality hiⱼ = loₗ | #17 rejected side | **B**. Probability 0 for continuous noise. In the worst case it adds one extra round. |
| C-cont | Continuous shot counts | #23, #19 conversion | **C** |
| C-cost | Linear cost per shot, no setup or level-switch cost | #15, #18 | **C**. Switching costs are logged and reported separately. |

**No other assumption is used.** In particular, none of the theorems uses the quantum origin of
the estimates.

### B.3 Bias-floor theory  [§4]

* **Indistinguishability below the threshold (FORMALLY VERIFIED, #6).** Let i be selected, j rejected,
  and μᵢ − μⱼ ≤ 2(bᵢ + bⱼ), with bᵢ := min_ℓ b_{iℓ}. Set β_{iℓ} = −bᵢ, β_{jℓ} = +bⱼ and β′ = −β on
  {i, j} (zero elsewhere), and μ′ = μ + β − β′. Then μ + β = μ′ + β′ at every level, so every
  observation has the same law. Under μ′ we have μ′ⱼ ≥ μ′ᵢ, so i and j cannot keep their
  memberships (i in, j out): that would need k ≤ #{x : μ′ₓ > μ′ⱼ} ≤ #{x : μ′ₓ > μ′ᵢ} < k.
* **Error at least ½ (FORMALLY VERIFIED, #5).** For j the first rejected candidate, any decision
  rule D satisfies P_{μ+β}(D) ≥ ½ or P_{μ′+β′}(Dᶜ) ≥ ½, because both probabilities are taken under
  one law.
* **For three-state procedures (FORMALLY VERIFIED, #7).** "Error ≥ ½" counts abstention as an error. The
  relevant statement for DRQR is different: a δ-correct procedure **certifies** the violating pair with
  probability ≤ δ (both labels) or ≤ 2δ (either label of the first rejected candidate). Below the floor, a
  correct three-state algorithm *must* mostly answer UNRESOLVED on the adversarial instance.
* **Sufficiency above the threshold (FORMALLY VERIFIED, #8).** With no boundary tie and every pair above
  2(bᵢ + bⱼ), there is η > 0 such that half-widths bᵢ + η certify for every admissible estimate.
  At a level with bias bᵢ, the statistical radius η is reached with N ≥ s²κ/η² shots (`resolves_iff_minShots`).
* **Equal bias (#10).** Uniform bias bound b: the condition becomes g > 4b.
* **Interpretation of "gap > 4b".** Each of the two boundary candidates can be displaced by b in
  the observations. The adversary can also move the *true* value by b in the other direction while
  keeping the observation fixed. So a gap of up to 2b + 2b = 4b can be hidden.
* **Correction to Stage 2: worst case versus instance (#9).**
  * The instance-level feasibility of a *given* (μ, β) is decided by the biased means ν = μ + β. It holds iff the
    infinite-shot box [ν − b, ν + b] has no ambiguous candidate (necessity formal; sufficiency needs
    strict separation, which is immediate from #8's argument).
  * With favourable bias, instances below 2(bᵢ + bⱼ) can be certified. An explicit n = 2 example is in Lean.
  * So the threshold is exact **as a guarantee over all admissible biases**. It does not say that every
    instance below it fails.
* **Cross-level caveat (A-nostruct).** The converse needs the adversary to be free to use the same bias at every
  level. Richardson/zero-noise extrapolation and basis-set extrapolation exploit a *known functional form* of
  the bias across levels. Under such a model the effective floor is the extrapolation residual, not
  b^min. DRQR does not model this. It is a limitation, and it is the most likely objection from a quantum
  reviewer (Section J).

**Conceptual figure specification (NOT GENERATED; no plotting environment was used and no figure
file exists).**

* **Axes and the curve in the plane.**
  * X-axis: boundary gap g (units of energy).
  * Y-axis: bias floor b = b_min of the best available level.
  * The line g = 4b separates the plane.
* **Regions, from the analytic formulas only:**
  1. *Certification infeasible under worst-case bias* — g ≤ 4b_min. The label must say "under
     worst-case bias", because of #9.
  2. *Fidelity refinement required* — 4b_min < g ≤ 4b_cheap, where b_cheap is the floor of the cheapest
     level: the cheap level cannot certify, a better level can.
  3. *Statistically refinable at the cheap level* — g > 4b_cheap: only shots are needed.
  4. *Certification feasible* = regions 2 ∪ 3.
* **Overlay.** Contours of the minimal modelled cost Φ(g/2) (from `levelCost`) to show the cost blow-up
  near each floor (`minShots_unbounded_near_floor`).
* **Empirical counterpart.** Section F.6 (bias-floor experiment) produces the empirical boundary for
  comparison.

### B.4 Exact certification condition  [§3]

**Theorem (FORMALLY VERIFIED, #4).** Let Uᵢ > 0 be the half-widths and k ≤ n. The following are equivalent:
- (a) every estimate vector e with \|eᵢ − μᵢ\| ≤ Uᵢ yields a box [e − U, e + U] with no ambiguous candidate;
- (b) ∃ t with #{i : μᵢ > t} = k and 2Uᵢ < \|μᵢ − t\| for all i;
- (c) #{i : InTopK(μ, i)} = k and 2(Uᵢ + Uⱼ) < μᵢ − μⱼ for all selected i and rejected j.

* **Sufficiency.** (b) implies that every realisation on the good event certifies.
* **Necessity.** Necessary only for *guaranteed* certification. The proof uses the pessimistic
  estimate e (selected pushed down, rejected pushed up). A lucky realisation can certify with larger U.
  So "exact certification" (for this run) and "worst-case guaranteed certification" are different
  notions, and only the second is characterised.
* **Relation to Δᵢ.** "U < Δ/2" is exact with Δᵢ = \|μᵢ − t\| for a free t. With the standard gap
  Δᵢ it is off by at most a factor 2 in distance (`midpoint_dist_ge_half`).
* **Strict inequalities.**
  * All strict inequalities are needed. With 2(Uᵢ + Uⱼ) = μᵢ − μⱼ, the pessimistic boxes touch.
    The certificates use strict comparisons, so they fail, and the Lean proof covers the equality case.
  * U = 0 is excluded: with exact knowledge, inclusive ties "certify" a tie by convention.
* **Edge cases.**
  * k = 0 or k = n: trivially certifiable.
  * Ties inside the selected set or inside the rejected set: harmless.
  * Boundary tie: never guaranteed (#13).

### B.5 Three-state certification  [§5]

**Theorem (FORMALLY VERIFIED, #11, conditional on #12).** Let (Ω, P) carry all randomness. Let B_t(ω) be
any sequence of boxes (nested or not) produced after rounds t = 0, 1, 2, …. Let Good(i, s) be events with
P(Good(i, s)ᶜ) ≤ δ/(n(s+1)(s+2)) for **every** i ∈ [n], s ∈ ℕ, such that on ⋂_{i,s} Good(i, s) every B_t
contains μ. Then

  P( ∃ t ∈ ℕ, ∃ i ∈ [n] : label(B_t, i) = CERTIFIED-IN ∧ ¬InTopK(μ, i), or label(B_t, i) = CERTIFIED-OUT ∧ InTopK(μ, i) ) ≤ δ.

* **δ-correctness at arbitrary stopping times.** The event quantifies over all t. So for every random
  time τ (a stopping time or not), P(some label at τ is wrong) ≤ δ.
* **Budget caps.** A cap only truncates the sequence. UNRESOLVED labels are never wrong.
* **No incorrect certified label**, with probability ≥ 1 − δ, simultaneously over all rounds and candidates.
  It is not "always correct".
* **Ties.** A boundary tie is never certified (#13).
* **Nesting** is not required for the probability statement. It is used only for efficiency.
* **What makes the anytime guarantee valid.**
  1. A-bias and A-noise.
  2. A-indep with A-sched, so that each Good(i, s) is the coverage event of a *fixed-size* batch in
     the reward table, defined even when the batch is never drawn.
  3. The risk series sums to δ.
  4. On an empty intersection (lo > hi) the run must stop with a calibration alarm. That event
     implies a violated assumption; contradictory certificates are possible there
     (`illformed_box_contradictory_certificates`).

### B.6 Adaptive overhead  [§6]

**Theorem (FORMALLY VERIFIED, #15).** Suppose candidate i receives B₀γ^s in rounds s = 0..S, and
B₀γ^s < Φ for every s < S. Then Σ_{s≤S} B₀γ^s ≤ B₀ + γ²/(γ−1)·Φ. The factor is ≥ 4, with equality at γ = 2.

* **Φ.** Φᵢ = min over levels ℓ with 4b_ℓ < Δᵢ of c_ℓ·minShots_ℓ(κ̄, Δᵢ/2). This is the modelled cost at
  which one batch at the best admissible level makes candidate i's interval narrow enough for the round
  lemma (4w < Δᵢ). **It is DRQR's own requirement, not the oracle's.**
* **Per candidate or global?** Per candidate. The global bound sums over the candidates that are
  initially unresolved: C ≤ Σ_{i∈A₀}(B₀ + 4Φᵢ).
* **Confidence overhead** is included only through κ̄ = 2 log(2n(S+1)(S+2)/δ) inside Φᵢ. The ratio κ̄/κ₀
  (union bound over rounds) is a separate multiplicative factor. It is not in the "4".
* **Fidelity-switching costs:** not included (C-cost).
* **Identical fidelity structures:** yes, H1. The theorem uses equal budgets and levels for all live
  candidates, to obtain the width invariant used by `box_certifies_*`.
* **Formally verified (Stage 3, `Stage3Assembly.lean`):**
  * the geometric sum and the factor;
  * `budget_suffices` (budget → width) and κ monotonicity (`halfWidth_mono_kappa`);
  * the per-round assembly, and the invariant over rounds (`run_invariant`);
  * the statement that a candidate is refined in round s + 1 only if B₀2^s < Φ, and the resulting per-candidate spend
    bound (`drqr_cost_insider_level`, `drqr_cost_outsider_level`).
* **Hand-proved (by inspection of the pseudocode):** that DRQR-S's boxes form a `DRQRRun`, and that the arg-min
  level is at least as narrow as the reference level L.
* **The earlier 16/3.**
  * γ = 4 arises when the *statistical radius* is halved at a fixed level: shots scale as 1/ρ², so ×4 per
    round, and 4²/3 = 16/3.
  * It is conditional on halving the statistical part only. Halving the *total* half-width asks for
    targets ≤ b that are unreachable (#16), and the round never completes.
  * 16/3 is not optimal: doubling the budget (γ = 2) gives 4.
* **Invalid interpretations, explicitly rejected.**
  * "DRQR costs at most 4× the optimum." False: the comparison is with DRQR's own Φᵢ, not with the
    oracle or with any lower bound.
  * "4 includes the confidence overhead." False.
  * "It holds for heterogeneous candidates." Unproved.
  * "It holds in expectation." It is a high-probability bound.

### B.7 Multi-fidelity oracle comparison: NEGATIVE RESULT  [§7]

> **The previously hoped-for constant-factor multi-fidelity oracle guarantee is false for the
> current algorithm (DRQR-S).**

**Counterexample (hand, not machine-checked).**
* **Ladder.**
  * L1: bias 0.4, cost coefficient A₁ = c₁s₁²κ.
  * L2: unbiased, A₂ = c₂s₂²κ, with A₂/A₁ → ∞.
* **Instance.**
  * Boundary gap g = 1 around the midpoint m.
  * F "far" selected candidates at μ = m + 1.
  * Adversarial admissible biases: −0.4 on the far candidates, +0.4 on the first rejected candidate.
* **Oracle.** Certifies the far candidates at L1 (it needs U < 0.5 > 0.4), at cost Θ(A₁) each, and the
  boundary pair at L2, at cost Θ(A₂). Total Θ(F·A₁ + A₂).
* **DRQR-S.**
  * While the level is L1, the first rejected candidate has hi ≥ m + 0.3, and each far candidate has
    lo ≤ m + 0.2. So no far candidate is certified: its CertainIn count includes the other k − 1
    selected candidates and the first rejected one.
  * The synchronised schedule switches every live candidate to L2 at the budget where L2's half-width
    first beats L1's. That budget is Θ(A₂).
  * Each far candidate therefore spends Θ(A₂).
* **Ratio.** C_DRQR / C_oracle ≥ c·F·A₂/(A₂ + F·A₁) → c·F as A₂/A₁ → ∞, for a constant c > 0 that depends only on
  the ladder. It grows linearly with the number of far candidates. (Stage 2 quoted "≈ F/2"; the constant is not
  re-derived here and only linear growth is claimed.)
* **Cause.** Synchronised budgets tie every live candidate's fidelity to the hardest live comparison.

**Classification: CURRENT LIMITATION / NEGATIVE RESULT.**
* No rescue is attempted here.
* Per-candidate fidelity caps and LUCB-style critical-pair sampling are *different algorithms*. Their
  analysis would need the heterogeneous-width round lemma, which is unproved.
* The paper must state the negative result. It must not replace it with a weaker positive claim under the old name.

### B.8 Single-fidelity oracle result  [§8]

* **Setting.** One level (b, s, c), homogeneous, H2–H4, continuous-noise tie exclusion, continuous shot
  relaxation for the conversion.
* **Oracle.** It knows μ and uses the minimum-cost worst-case-certifying allocation over all thresholds t
  (R\*_wc).
* **Algorithm.** DRQR-S with γ = 2.
* **Result.** C_DRQR ≤ 64·R\*_wc + n(B₀ + 4c), up to the factor κ̄/κ ≈ 1 + O(log log(Φ_max/B₀)/log(n/δ)).
  The factor 64 = 4 (geometric) × 4 (DRQR's radius target, `drqr_radius_vs_oracle`) × 4 (midpoint versus
  optimal t, `midpoint_radius_vs_threshold`).
* **Confidence dependence.** Logarithmic in 1/δ through κ, as in every fixed-confidence method.
* **Scope.**
  * Classical, single level. Nothing about bias beyond a single floor, and nothing quantum.
  * In the unbiased case, the literature's lower bound (Kaufmann–Cappé–Garivier 2016, Thm 4) gives order-optimality with constant ≈ 64.
  * LUCB and elimination algorithms already have guarantees of this order.
* **Strength verdict: weak.** It is not a contribution. Present it as a sanity-check remark ("in the classical
  special case DRQR-S is order-optimal, with a loose constant"), in the appendix or one paragraph, never in the abstract.

### B.9 Unnecessary quantum components  [§12]

| Component | Present in | Decision | Justification |
|---|---|---|---|
| QAOA | old drafts | **REMOVE** | Top-k by score is a sort (O(n log n)). There is no combinatorial optimisation to approximate. |
| QUBO / Ising | old drafts (coefficients corrected in `DraftCorrections.lean`) | **REMOVE** | Same reason. The corrected map may stay in the repository as an erratum, not in the paper. |
| CVaR(-QAOA) | old drafts | **REMOVE** | Was misread as tail-risk detection. Unrelated to certification. |
| Grover | old drafts | **REMOVE** | No unstructured search. Amplitude estimation would change A-noise constants only (FUTURE WORK: quadratic shot scaling changes s_ℓ√(κ/N) to O(1/N), which is a different interval model). |
| QMA / BQP / BPP arguments | old drafts | **REMOVE** | The direction was wrong in the drafts (`REPORT.md`). There is no complexity claim in DRQR. |
| "Quantum-native", "quantum advantage" wording | drafts | **REMOVE** | No theorem uses quantum mechanics. |
| Quantum estimator as the *source* of (b_ℓ, s_ℓ, c_ℓ) | frozen spec | **KEEP** | This is the application: bias from active space, ansatz, device noise or mitigation; shot noise; cost per circuit. |
| Adaptive quantum measurement (grouping, classical shadows) | not present | **FUTURE WORK** | These would improve s_ℓ, not the decision layer. |

### B.10 Quantum-necessity audit  [§11]

> *If the quantum estimator is replaced by a classical biased noisy estimator, which DRQR theorems change?*

**None.** Every theorem is stated for an abstract estimator with a bias bound, a sub-Gaussian scale and a
per-shot cost (checked against every Lean statement: none mentions quantum objects). The quantum content
is limited to three things:
1. where the constants come from;
2. the fact that in quantum chemistry *no* practical level is exact, which motivates "all levels biased";
3. the shot/circuit cost model.

**Framing selected: D — a general framework for certifying top-k decisions under biased multi-fidelity
noisy estimation, with quantum-chemistry estimation as the motivating application.**
* A (quantum algorithm) and B (quantum-specific method) are false.
* C is acceptable only as a venue-dependent emphasis. It must not imply that the method uses quantum
  properties.

---

## C. P0 LITERATURE & NOVELTY AUDIT  [§9, §10, §33]

### C.1 Search protocol (what was actually done)

* **Database.** arXiv only, through its public API. The scripts `literature/arxiv_search.py` and
  `literature/arxiv_search2.py` can be re-run.
  * Queries and hit counts: `literature/arxiv_search_log.md`.
  * Raw records (title, authors, date, abstract): `arxiv_results.json`, `arxiv_results2.json`.
* **Coverage.** 66 field-restricted abstract queries over all the topic groups in the brief: top-k /
  fixed-confidence identification, multi-fidelity, adaptive allocation, quantum measurement / error
  mitigation, and the application terms. They returned **432 unique records**.
* **Screening.**
  1. Titles of all 432 records were screened.
  2. About 45 abstracts were read.
  3. Four papers were checked in the **full text** in this stage: 2505.23165, 2601.21471, 2111.07458 and 2606.21889.
     Stage 2 had already checked four others in the full text: 2406.03033, 2306.07761, 1610.09726 and 1407.4443.
* **Not searched.** Google Scholar, IEEE Xplore, ACM DL, Springer, Nature, APS and AIP full-text search were
  **not** performed. Scholar is not accessible to scripts, and a Semantic Scholar request was rate-limited.
  Journal-only work (for example operations-research ranking-and-selection) is therefore under-covered.
  **This is why Gate C cannot pass yet (Section L).**
* **Classical references** not on arXiv (LUCB 2012, action elimination 2006, Hoeffding races,
  Bechhofer 1954, Chen et al. 2014 CPE) are cited from memory and marked "not re-checked".

### C.2 Close papers: per-paper record

Legend for the "All biased" column:
* **Y** — no source observes the target without bias;
* **N (top exact)** — some fidelity or source is unbiased.

"Cert." means a δ-correct fixed-confidence output. "Anytime" means a time-uniform guarantee.

| # | Citation (arXiv id, year) | Exact problem | Noise / bias model | All biased? | Adaptive | Decision-aware | Cert. | Anytime | Bias-floor-type impossibility | Resource complexity | Quantum | Similarity to DRQR | Exact difference from DRQR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mukherjee, Tajer, Chen, *Mean-based BAI under reward contamination*, 2111.07458 (2021) [full text] | Best-arm, fixed confidence, "partially identifiable BAI" | Every reward is replaced by adversarial output w.p. ε; each mean is identifiable only within Uᵢ | **Y** (single source, all observations contaminated) | Y | Y (best arm) | Y (δ-PAC) | N (at stopping time) | **Feasibility assumed**: µ_{a*} − U_{a*} > µ_a + U_a; cites impossibility | Y (asymptotically optimal) | N | **High.** The same partial-identification logic and the same pairwise feasibility form, for best-arm | Best-arm, not top-k. One fidelity. Contamination model (U derived from ε, σ), not a bounded additive bias. No exact converse proved in the paper (assumed). No fidelity choice. |
| 2 | Ao, Chen, Gao, Li, *BAI with LLM judges and limited human*, 2601.21471 (2026) [full text] | Best-arm with a cheap biased proxy for every sample and selective ground-truth audits | Proxy bias is arm- and context-dependent and arbitrary; audits are unbiased | N (the audit is exact) | Y | Y | Y | **Y** (anytime-valid confidence sequences) | **Y**: "judge-only impossibility", Thm 3.3. Two instances with identical data law and different best arm ⇒ P(error) ≥ ½ on one. This is the same two-point construction as DRQR's #5. | Y (near-oracle audit efficiency) | N | High for the converse technique | An unbiased source exists. Best-arm. The converse is for *unbounded* bias, whereas DRQR gives a quantitative threshold for bounded bias. |
| 3 | Yang, Tan, Cheung, *BAI with possibly biased offline data*, 2505.23165 (2025) [full text] | Best-arm with biased offline samples plus unbiased online pulls | Offline mean ≠ online mean; a bias bound V(i) is given to the algorithm | N (online is unbiased) | Y | Y | Y | N | Y: no algorithm beats LUCB everywhere without a bias bound | Y (LUCB-H, matching lower bound in some cases) | N | Medium–high: bias bounds as an input, within LUCB | Online samples are unbiased. Best-arm. Two sources. No feasibility threshold is needed (online data resolves everything). |
| 4 | Poiani, Degenne, Kaufmann, Metelli, Restelli, *Optimal multi-fidelity BAI*, 2406.03033 (2024) [full text, Stage 2] | Multi-fidelity best-arm | \|μ_{a,m} − μ_{a,M}\| ≤ ξ_m, ξ_M = 0 | N (top exact) | Y | Y | Y | N | N | **Y (tight lower bound + asymptotically optimal)** | N | High on the multi-fidelity cost side | The top fidelity is exact, so there is no feasibility threshold. Best-arm. No three-state output. It is stronger than DRQR on optimality. |
| 5 | Wang, Wu, Chen, *MF-MAB revisited*, 2306.07761 (2023) [full text, Stage 2] | MF best-arm + regret | ζ^(M) = 0 | N | Y | Y | Y | N | N | Y (cost complexity) | N | High | As #4 |
| 6 | Kandasamy et al., *The multi-fidelity MAB*, 1610.09726 (2016) [full text, Stage 2] | MF regret | ζ^(M) = 0 | N | Y | N | N | N | N | Y (regret) | N | Low–medium | Regret objective. Exact top level. |
| 7 | Chen & Chen, *Two-fidelity best-action identification for stochastic minimax trees*, 2606.01708 (2026) [abstract] | Fixed-confidence BAI in trees with cheap biased heuristic and accurate rollout | Cheap = biased, accurate = reliable | N | Y | Y | Y ("local certification") | N | N (from the abstract) | Y (polynomial-depth cost bound) | N | Medium | Accurate level treated as unbiased. Tree structure. |
| 8 | Ma, Qin, Zhu, Zuo, *BAI with generative proxy*, 2607.06879 (2026) [abstract] | Fixed-confidence BAI with a correlated proxy (control variate) | Known proxy mean; unknown correlation | N | Y | Y | Y ("certificate" on residual variance) | N | N | Y | N | Low–medium | Variance reduction, not bias. |
| 9 | Lu, Hong, Wang, Lin, *Adaptive MF bandits with improving proxies*, 2605.08558 (2026) [abstract] | Two-fidelity MAB, regret | Low-to-high mismatch shrinks with use | N | Y | N | N | N | N | Y (regret) | N | Low | Regret. High fidelity is the target. |
| 10 | Wang & You, *Ranking-and-selection with multiple correct answers and non-answerable estimates*, 2606.21889 (2026) [full text] | Fixed-precision R&S with GLR stopping; the multi-fidelity R&S example is one instance | MF example: \|θ_{i,m} − θ_{i,M}\| ≤ ξ_m with **ξ_M = 0 assumed** (Example 2); ties at the top fidelity excluded | N (top exact) | Y | Y | Y (GLR stopping) | N | N. "Non-answerable" means *noisy estimates that temporarily violate the model constraints*, not an infeasible instance. | lower bound + numerical | N | Low–medium. The word "non-answerable" suggests DRQR's UNRESOLVED, but the concept differs. | Top fidelity is exact. Non-answerability is a transient estimation artefact, not a bias-limited impossibility. |
| 11 | de Montbrun & Gerchinovitz, *Certified MF zeroth-order optimization*, 2308.00978 (2023) [abstract] | Certified MF optimisation of Lipschitz f | Fidelity approximation errors | unclear | Y | N (optimisation) | Y (error certificate) | N | lower bound (f-dependent) | Y | N | Medium on "certified + MF" | Continuous optimisation, not top-k. |
| 12 | Zhong, Cheung, Tan, *Probabilistic sequential shrinking*, 2010.07904 (2020) [abstract] | Fixed-budget BAI with adversarial corruptions | Corruption per step | Y | Y | Y | N (fixed budget) | N | **Y: success above a corruption threshold is impossible for any algorithm ("bifurcation is necessary")** | Y | N | Medium on the threshold phenomenon | Fixed budget, best-arm, corruption rather than bounded bias. |
| 13 | Kaufmann, Cappé, Garivier, 1407.4443 (2016) [full text, Stage 2] | Complexity of BAI and top-m | Unbiased, one level | — | — | Y | Y | N | N | **Y (lower bound used by DRQR)** | N | Baseline theory | — |
| 14 | Kalyanakrishnan, Tewari, Auer, Stone, LUCB (ICML 2012) [not re-checked] | Fixed-confidence top-k (critical pair) | Unbiased | — | Y | Y | Y | N | N | Y | N | **Very high on the mechanism** | Unbiased. One level. |
| 15 | Bubeck, Wang, Viswanathan, *Multiple identifications*, 1205.3181 (2013) [abstract] | Top-m, successive accepts and rejects | Unbiased | — | Y | Y | Accept/reject labels | N | N | Y | N | High on the accept/reject labelling | Fixed budget. Unbiased. |
| 16 | Locatelli, Gutzeit, Carpentier, *Thresholding bandit*, 1605.08671 (2016) [abstract] | Classify arms above/below a threshold | Unbiased | — | Y | Y | Fixed budget | N | N | Y (optimal) | N | Medium (known threshold) | DRQR's threshold is endogenous (the k-th score). |
| 17 | Mason, Jain, Tripathy, *All ε-good arms*, 2006.08850 (2020) [abstract] | Identify all ε-good arms | Unbiased | — | Y | Y | Y | N | N | Y | N | Medium (ε-relaxation ≈ DRQR's ε-stop) | Unbiased. |
| 18 | Huang, Hou, Tan, *Bayesian BAI with abstention*, 2606.29203 (2026) [abstract] | Fixed-budget Bayesian BAI with an abstain option | Unbiased | — | Y | Y | Abstention | N | N | Y (error exponent) | N | Medium on "UNRESOLVED as an output" | Bayesian, fixed budget, best-arm. |
| 19 | Howard, Ramdas, McAuliffe, Sekhon, *Time-uniform confidence sequences*, 1810.08240 [abstract, Stage 2] | Anytime-valid inference | — | — | — | — | — | **Y** | — | — | N | Tool | DRQR uses a coarser union bound. |
| 20 | Jamieson et al., lil'UCB, 1312.7308 [abstract, Stage 2] | BAI with LIL bounds | Unbiased | — | Y | Y | Y | partial | N | Y | N | Tool | — |
| 21 | Huang & Izmaylov, *Quantum gambling: best-arm strategies for generator selection in adaptive VQE*, 2509.14917 (2025) [abstract] | Choose the generator with the largest gradient using successive elimination | Shot noise | — | Y | Y | Y (BAI) | N | N | empirical | **Y** | **High on "bandit identification to save quantum measurements"** | Best-arm. No bias model. No fidelity ladder. No certification theory beyond successive elimination. |
| 22 | Scavino, *Decision kernels for quantum error mitigation*, 2607.02888 (2026) [abstract] | Finite-shot QEM for downstream decisions (argmin, ranking, **top-k filtering**) | Shared device noise pulled back through the mitigation map | — | N (fixed allocation) | **Y** | Decision-risk formulas | N | "marginal no-go", "fixed-allocation converse" | Y (fixed allocation) | **Y** | **High on "decision-relevance, not accuracy" for quantum estimates** | Fixed allocation, Gaussian risk. No adaptive certification. No bias-bounded feasibility threshold. Covers correlated noise, which DRQR does not. |
| 23 | Scavino Alfaro, *Certified finite-shot operating windows for VD and SV*, 2606.15464 (2026) [abstract] | Compare two QEM methods with finite-shot MSE laws | Bias + sampling penalty | — | N | Partly | Certified crossing windows | N | N | Y | Y | Medium (bias–variance crossover ≈ DRQR's fidelity–shot crossover) | Method comparison, not candidate selection. |
| 24 | Scavino Alfaro, *Finite-shot help-harm boundary of ZNE*, 2605.08251 (2026) [abstract] | When ZNE reduces MSE at finite shots | Bias vs. variance | — | N | N | N | N | N | Y | Y | Medium (the crossover) | Estimation MSE, not decisions. |
| 25 | Bharati, Siddhu, Jagannathan, *Batch entanglement detection using classical bandit algorithms*, 2406.19738 (2024) [abstract] | Identify all entangled states among K by a thresholding bandit | Measurement noise | — | Y | Y | Y (thresholding) | N | N | Y | **Y** | Medium: a classical pure-exploration bandit applied to quantum measurement | Known threshold. No bias ladder. |
| 26 | Arrasmith et al. Rosalin 2004.06252; Kübler et al. iCANS 1909.09083 [abstract] | Shot-frugal variational optimisation | Shot noise | — | Y | N | N | N | N | Y | Y | Low | Optimisation, not selection. |
| 27 | Woo, Qian, Tan, Jha, *Optimal decision making in HTVS pipelines*, 2109.11683 (2021) [abstract] | Multi-fidelity virtual-screening pipeline, return on computational investment | Model accuracy per stage | Y (every stage is a model) | partly | Y (screening) | N | N | N | N | N | **Medium–high on the application** | No certification, no confidence guarantee, no bias bounds. |
| 28 | Basu, *Accelerated dopant screening via multi-fidelity contextual bandits*, 2604.10157 (2026) [abstract] | MF screening of materials | Surrogate + DFT tiers | Y (no tier exact) | Y | Y | N | N | N | empirical | N | Medium (application) | Heuristic, no guarantee. |
| 29 | Haddadnia et al., *BOBa*, 2606.26657 (2026) [abstract] | Bandit allocation across library partitions | — | — | Y | Y | N | N | N | empirical | N | Low | — |
| 30 | Neopane, Ramdas, Singh, *BAI under additive transfer*, 2112.04083 (2021) [abstract] | BAI on target arms by pulling source arms with a known additive relation | Known offset | Y (never observe the target) | Y | Y | Y (ε-optimal) | N | N | Y | N | Medium: target never observed directly, LUCB-style | Known relation (not a bounded unknown bias); best-arm. |

**Papers retrieved and screened out.** Around 400 titles or abstracts are off-topic: LLM quantisation, fairness "bias",
unrelated quantum physics, and similar. They are listed in the JSON files.

### C.3 Novelty matrix  [§10]

Y = yes, N = no, P = partial, ? = not determinable from what was read.

| Prior work | Top-k | Adaptive | Multi-fidelity | All levels biased | Certification | Bias-floor theorem | Anytime guarantee | Quantum-specific | Resource complexity |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LUCB (2012) | Y | Y | N | N | Y | N | N | N | Y |
| KCG 2016 | Y | — | N | N | Y | N | N | N | Y (lower bd) |
| Bubeck et al. 2013 (SAR) | Y | Y | N | N | P (accept/reject, fixed budget) | N | N | N | Y |
| Thresholding bandit 2016 | P | Y | N | N | P | N | N | N | Y |
| Kandasamy 2016 | N | Y | Y | N | N | N | N | N | Y |
| Wang et al. 2023 | N | Y | Y | N | Y | N | N | N | Y |
| Poiani et al. 2024 | N | Y | Y | N | Y | N | N | N | Y (tight) |
| Mukherjee et al. 2021 (PIBAI) | N | Y | N | **Y** (single source) | Y | P (feasibility assumed) | N | N | Y |
| Zhong et al. 2020 | N | Y | N | Y (corruption) | N (fixed budget) | **Y** (threshold, corruption) | N | N | Y |
| Yang et al. 2025 (LUCB-H) | N | Y | P (offline + online) | N | Y | P (needs a bias bound) | N | N | Y |
| Ao et al. 2026 (LLM judge) | N | Y | Y (proxy + audit) | N | Y | **Y** (two-point, unbounded bias) | **Y** | N | Y |
| Chen & Chen 2026 (2FFS) | N | Y | Y | N | Y | N | N | N | Y |
| Wang & You 2026 | N | Y | Y (MF R&S) | N (ξ_M = 0) | Y | N | N | N | Y (lower bd) |
| Huang et al. 2026 (abstention) | N | Y | N | N | P (abstain) | N | N | N | Y |
| Huang & Izmaylov 2025 | N | Y | N | N | Y | N | N | **Y** | empirical |
| Scavino 2026 (decision kernels) | Y (top-k filtering) | N | N | N | P (decision risk) | P (fixed-allocation converse) | N | **Y** | Y |
| Woo et al. 2021 (HTVS) | Y (screening) | P | Y | Y | N | N | N | N | N |
| **DRQR (this work)** | **Y** | **Y** | **Y** | **Y** | **Y** | **Y** (pairwise, exact over worst-case bias; the technique is standard) | **Y** (union bound) | **N** | **P** (upper bound only; multi-level oracle bound false) |

### C.4 Test of the proposed claim

> *"DRQR is the first framework for top-k certification when every fidelity level has systematic bias."*

**Rejected in this form.**
1. **Search coverage is not enough to support "first".** It is arXiv-only.
2. **The single-level version of "every observation is biased" already exists** for best-arm identification
   (Mukherjee et al. 2021, partial identification). Its feasibility condition has the same pairwise form.
   Going from best-arm to top-k with inclusive ties is routine.
3. **The converse technique is standard.** The same two-point indistinguishability appears in Ao et al.
   2026, Thm 3.3, and is classical (Le Cam).
4. **"Framework" overstates the contribution.** The mechanism is LUCB/elimination with widened intervals.

**Narrowest defensible novelty claim** (to be re-tested after the non-arXiv search, task T1):

> *Among the works we reviewed, we found none that treats fixed-confidence top-k selection over a
> multi-level estimator ladder in which no level is unbiased. For this setting we give: (i) an exact,
> pairwise characterisation of which decisions can be certified for every admissible bias, with an
> algorithm-independent converse (formally verified); (ii) a three-state, time-uniform δ-correct
> certification rule and a simple algorithm that certifies every such instance, with a per-candidate
> cost bound for homogeneous ladders; and (iii) a negative result: synchronised fidelity schedules
> admit no constant-factor multi-fidelity oracle guarantee.*

### C.5 Novelty stress test  [§33]

**Strongest attack.**
> *"This is LUCB / successive elimination for top-k, run on intervals widened by a known bias bound b_ℓ.*
> * *Widening an interval by a known bias bound is the standard misspecification or partial-identification device.*
> * *The feasibility threshold follows at once from that device plus a two-point argument.*
> * *The three-state output is accept/reject/undecided, which LUCB and SAR already maintain.*
> * *The time-uniform guarantee is a union bound.*
> * *Fidelity choice by budget is successive halving/Hyperband's schedule.*
> * *The cost bound is the standard doubling trick.*
> * *Everything is classical; the quantum label is decoration."*

**What survives, point by point.**

| Attack | Verdict | What remains |
|---|---|---|
| Mechanism = LUCB/elimination | **Correct** | Nothing, as a mechanism |
| Widening by b is standard | **Correct** | Nothing |
| The threshold follows immediately | **Mostly correct** | The *exact* two-sided characterisation for top-k with a multi-level ladder, formally verified: the converse for every pair (including non-adjacent pairs when bias is heterogeneous), sufficiency, and the worst-case versus instance-level distinction. Correct and precise, but a **modest** result. |
| Three-state output is known | **Correct** | Only the statement that it stays δ-correct in the infeasible region, which is immediate |
| Union bound is standard | **Correct** | Nothing |
| Budget doubling is standard | **Correct** | Only that a schedule geometric *in cost* avoids the bias-floor overshoot of radius-halving, a small but concrete point (#16) |
| Quantum is decoration | **Correct for the theory** | The application: realistic, calibrated (b_ℓ, s_ℓ, c_ℓ) for quantum-chemistry levels. It does not exist yet. |
| (not raised) | — | **The negative result** (#20), which the literature does not appear to state for top-k multi-fidelity, and the **exact worst-case verification condition** (#4) |

**Conclusion.** The genuine mathematical distinction is **small**. The paper should be reframed from
"a new method" to **"what can and cannot be certified when every fidelity is biased: exact
feasibility, a δ-correct certifier that reaches it, and the limits of synchronised fidelity schedules"**.
It should present LUCB/elimination as the mechanism, openly. With the present content, the realistic venue
class is a methods or statistics paper with a quantum-chemistry *case study*, not a quantum-algorithms paper.
If the non-arXiv search (task T1) finds a top-k result with all levels biased, contribution (i) of C.4 falls away
and the paper reduces to the negative result plus an application study.

---

## D. FINAL DRQR-S ALGORITHM  [§13, §14]

### D.1 Pseudocode with justification for every line

Notation is from B.1. The **only** data-dependent choice in the algorithm is *which* candidates are
refined. Batch size and level are functions of the round index s alone (A-sched).

```
INPUTS
 I1  n, k (0 ≤ k ≤ n); candidate ids
 I2  ladder {(b_ℓ, s_ℓ, c_ℓ)}_{ℓ=1..L}, with b_ℓ ≥ 0 valid bias bounds, s_ℓ > 0, c_ℓ > 0
 I3  δ ∈ (0,1); optional prior intervals [lo⁰_i, hi⁰_i] with their own risk δ_cl
 I4  B₀ > 0, γ = 2, B_max ≥ n·B₀; RNG seed

INITIALISATION
 L1  lo_i ← lo⁰_i (or −∞),  hi_i ← hi⁰_i (or +∞)  for all i;  s ← 0;  spent ← 0
 L2  label_i ← LABEL(B, k, i)  for all i;  A ← {i : label_i = UNRESOLVED}

MAIN LOOP
 L3  while A ≠ ∅:
 L4     B_s ← B₀ · γ^s
 L5     if spent + |A| · B_s > B_max: break                              # budget cap
 L6     δ_s ← δ / (n (s+1)(s+2));   κ_s ← 2 ln(2/δ_s)                    # confidence allocation
 L7     for each ℓ: N_ℓ ← ⌊B_s / c_ℓ⌋;  U_ℓ ← b_ℓ + s_ℓ √(κ_s / N_ℓ)  (U_ℓ = +∞ if N_ℓ = 0)
 L8     ℓ_s ← argmin_ℓ U_ℓ  (ties → smaller c_ℓ, then smaller ℓ);  N_s ← N_{ℓ_s};  U_s ← U_{ℓ_s}
 L9     for each i ∈ A:                                                  # refine only decision-relevant candidates
L10        draw N_s fresh shots of (i, ℓ_s); ȳ ← mean
L11        lo_i ← max(lo_i, ȳ − U_s);   hi_i ← min(hi_i, ȳ + U_s)         # running intersection
L12        spent ← spent + c_{ℓ_s} · N_s
L13     if ∃ i: lo_i > hi_i: return CALIBRATION-ALARM (+ full log)       # failure handling
L14     label_i ← LABEL(B, k, i) for ALL i;  A ← {i : label_i = UNRESOLVED}   # recheck everyone
L15     s ← s + 1

OUTPUT
L16  labels (CERTIFIED-IN / CERTIFIED-OUT / UNRESOLVED), spent, s, per-candidate history,
     status ∈ {CERTIFIED-ALL, BUDGET-CAP, CALIBRATION-ALARM}

LABEL(B, k, i):
     if #{j ≠ i : lo_i < hi_j} < k:  return CERTIFIED-IN
     if #{j ≠ i : hi_i < lo_j} ≥ k:  return CERTIFIED-OUT
     return UNRESOLVED
```

| Line | Brief item | Justification (theorem / assumption) |
|---|---|---|
| I2 | inputs | A-bias, A-noise. Without valid b_ℓ no guarantee holds. |
| I3 | δ, prior | Total risk is δ + δ_cl (union bound). The prior intervals must themselves be valid with probability ≥ 1 − δ_cl. |
| L1 | initialisation | Infinite intervals are valid trivially. |
| L2, L14 | certification test, CERTIFIED-IN/OUT/UNRESOLVED rules | `label`, `label_sound` (#2), `canFlip_iff_ambiguous` (#1: A is exactly the set that can still change the decision) |
| L4 | refinement rule / shot allocation | `geometric_budget_total`, `overhead_factor_at_two` (#15). γ = 2 minimises the overhead factor. |
| L5 | budget update, stopping, maximum budget | Guarantees termination in at most ⌊log₂(B_max/(nB₀))⌋ + 1 rounds. UNRESOLVED labels are never wrong (#11). |
| L6 | confidence calculation | `certified_labels_anytime`, `tsum_candidate_round_le` (#11): Σ_{i,s} δ_s ≤ δ |
| L7 | confidence interval construction | #12 (sub-Gaussian + bias bound). Fixed-size batch at a level fixed by s ⇒ a valid table-model interval. |
| L8 | fidelity selection | `budget_suffices`: the level with the smallest half-width at this budget resolves any gap that some admissible level resolves at cost ≤ B_s. The fidelity choice is **deterministic in s** (A-sched). |
| L9 | refinement rule | Refine exactly the ambiguous set (#1). This is the "decision relevance" of the research question. |
| L10 | fresh batch | Table model (#12). **No pooling across rounds.** Pooling would make the batch size data-dependent and needs confidence sequences (A-sched). |
| L11 | running interval | `consistent_inter`, `inter_refines_left` (#14). Correctness does not need it; the cost bound does (`stale_*`). |
| L12 | budget accounting | Modelled cost C-cost |
| L13 | failure handling | An empty intersection implies a violated A-bias/A-noise or an off-good-event draw (`illformed_box_contradictory_certificates`). Stop and report; never output labels from an ill-formed box. |
| L14 | recheck everyone | Certificates are recomputed for all n. On the good event with intersections, nothing reopens (`ambiguous_mono`). |
| — | tie handling | A boundary tie is never certified (#13). It ends as UNRESOLVED at the budget cap. **No tie-breaking is ever performed.** |
| — | bias-floor handling | No special rule is needed. When the best level cannot separate a pair (below the worst-case floor, #6), the pair stays UNRESOLVED until the cap. Diagnostic: when U_s − b_{ℓ_s} < 0.05·b_{ℓ_s} for the best level, log `FLOOR-LIMITED` for the unresolved candidates. This is a report, not a decision. |
| L16 | output | Three-state output, δ-correct simultaneously over all rounds (#11) |

**Guarantees of DRQR-S (exact scope)**
* **G1 correctness.** P(any certified label wrong, at any round) ≤ δ (+ δ_cl). FORMALLY VERIFIED
  conditional on #12.
* **G2 termination.** At most ⌊log₂(B_max/(nB₀))⌋ + 1 rounds. Trivial.
* **G3 ties.** Never certified. FORMALLY VERIFIED.
* **G4 cost.** Under H1–H5, w.p. ≥ 1 − δ: C ≤ Σ_{i∈A₀}(B₀ + 4Φᵢ). Formal for the abstract run model (`Stage3Assembly.lean`); the pseudocode ↔ run-model correspondence is by inspection.
* **G5 feasibility reach.** Given enough budget, DRQR-S certifies every instance that is certifiable
  under worst-case bias (H3 = the pairwise floor for homogeneous ladders). From G4 plus #8; same status as G4.
* **G6 single-level ratio** ≤ 64 (B.8). Partly hand-proved; sanity check only.
* **NOT guaranteed:**
  * a multi-level oracle ratio (false, B.7);
  * asymptotic optimality;
  * anything when A-bias fails;
  * savings over any baseline (untested).

### D.2 Implementation specification  [§14]

**Language and precision.**
* Python ≥ 3.11 and NumPy. All arithmetic in float64.
* Certificate comparisons use exact float comparisons. There is **no epsilon slack**: slack would
  invalidate `label_sound`.
* Knife-edge equalities are logged (event `KNIFE_EDGE`).

**Data structures**

| Object | Fields | Invariants (asserted at run time) |
|---|---|---|
| `Ladder` | `b: float[L] ≥ 0`, `s: float[L] > 0`, `c: float[L] > 0`, `name[L]` | Immutable after construction. Hash stored in the metadata. |
| `Instance` | `mu: float[n]`, `beta: float[n, L]`, `k`, `instance_id`, `generator_params` | \|beta[i, ℓ]\| ≤ b[ℓ] unless the regime is `MISCALIBRATED` (flag stored). **mu and beta are never passed to the algorithm object.** |
| `Oracle` (simulator) | `sample(i, ℓ, N, rng) → float mean` | Only interface to the instance. Counts shots and cost. |
| `Box` | `lo: float[n]`, `hi: float[n]` | lo ≤ hi, else ALARM |
| `RunState` | `s`, `spent`, `labels[n]`, `A`, `history` (list of `RoundRecord`) | spent ≤ B_max |
| `RoundRecord` | `s, B_s, ℓ_s, N_s, U_s, κ_s, refined_ids, lo, hi, labels, spent, wall_time_classical` | Append-only |
| `Result` | `labels`, `status`, `spent`, `shots_per_level[L]`, `circuit_evals`, `level_switches`, `rounds`, `classical_time` | — |

**Functions and classes**
* `label(lo, hi, k) → labels[n]`. O(n log n): sort `hi`, binary-search each `lo`, and symmetrically for `lo`.
  Must agree with the O(n²) reference implementation on random tests.
* `half_width(ladder, ℓ, N, κ)`.
* `choose_level(ladder, B_s, κ_s)`.
* `DRQRS.run(oracle, ladder, k, δ, B0, Bmax, prior=None) → Result`.
* One class per baseline (Section E) with the same `run` signature.
* `evaluate(result, instance) → metrics`. This is the **only** function that sees μ.

**Configuration file** (YAML, one per experiment):
* `regime`, `n`, `k`, `gap_distribution`, `bias_distribution`, `bias_sign_policy`
  ∈ {random, adversarial, favourable};
* `ladder`, `delta`, `B0`, `Bmax`, `repetitions`;
* `seeds: {master, instance, algorithm}`, `baselines`, `metrics`, `output_dir`.

**Seeds.**
* One master seed per experiment, and `numpy.random.SeedSequence` spawning.
* Instance seed = spawn(master, instance_idx). Algorithm seed = spawn(instance seed, method_idx, rep).
* **Common random numbers.** Every method gets the same reward table for the same instance and repetition.
  The table is keyed by (i, ℓ, s, u), so paired comparisons are exact.

**Confidence allocation.**
* δ_s = δ/(n(s+1)(s+2)) per candidate and round, as in L6.
* Baselines that sample one shot at a time use the same per-(candidate, time) allocation over their own
  index, or a published anytime bound. This must be documented per baseline.

**Fidelity and shot schedule.** L4–L8. The table of (s, B_s, ℓ_s, N_s, U_s) is precomputed and saved
before the run (`schedule.csv`). This proves that it is data-independent.

**Budget accounting.**
* Modelled cost Σ c_ℓ·shots.
* Also recorded: shots per level, circuit evaluations (one per batch per candidate), level switches per
  candidate, rounds, and classical CPU time (`time.process_time`) excluding oracle calls.

**Logging.** JSON lines per round (`RoundRecord`), plus a run header with:
* config hash, git commit, package versions, seeds;
* ladder hash and instance hash (μ and β are stored in a separate evaluation-only file).

**Output files per run.**
* `runs/<exp>/<instance_id>/<method>/<rep>/result.json`, `rounds.jsonl`
* `truth/<instance_id>.json` (evaluation only)
* The aggregate table is `results/<exp>.parquet`. It is produced only by `analysis/aggregate.py`.

**Guard rails against reporting unsupported quantities.**
1. **Type separation.**
   * `ModelledCost` and `WallTime` are different classes.
   * Adding them raises an error.
   * Plotting utilities refuse to label `ModelledCost` as "time" or "speed-up".
2. **Report schema.**
   * The aggregation script produces only the metrics registered in the schema (Section F.14).
   * Any "speed-up" column requires a `hardware_run=true` flag, which no simulation can set.
3. **Validity check.**
   * `evaluate` checks the ground truth against the certified labels.
   * Any run with a wrong certified label is counted as a false certification. Such runs are never
     silently dropped.
4. **Failure accounting.**
   * UNRESOLVED and ALARM runs are always included in denominators.
   * Cost statistics are reported both over all runs and conditional on full certification. Both
     are labelled.
5. **Pre-registration.**
   * Configs, metrics and the analysis script are committed and tagged *before* the full run (task T9).
   * Pilot data are never pooled with full-study data.

---

## E. BASELINES  [§15]

**Common rules for all methods.**
* Same instances, same reward table (common random numbers), same ladder, same δ and same B_max.
* Same certificate function `label` wherever a method certifies.
* Same cost accounting.
* Every method outputs three-state labels, so that false certification and UNRESOLVED are comparable.

| ID | Exact algorithm | Inputs | Confidence treatment | Cost model | Stopping condition | Fairness constraints |
|---|---|---|---|---|---|---|
| **B0 Oracle allocation** | Knows μ (not β). Computes the allocation attaining R\*_wc: search over t in (μ_(k+1), μ_(k)); for each candidate the cheapest admissible level and minShots at radius \|μᵢ − t\|/2. Runs it once, then labels. | μ, ladder, δ | Same κ with δ_s at s = 0 (a single round) | Same | One round | **A reference, not a competitor.** It is excluded from hypothesis tests. Infeasible instances get cost = ∞ and are reported separately. |
| **B1 Uniform high-fidelity** | Every round, **all n** candidates (not just A) get a fresh batch at the **lowest-bias level** with budget B₀2^s. Certificates as in DRQR-S. | same as DRQR-S | Same δ_s | Same | All certified or cap | This is "apply quantum uniformly": the practice the research question rejects. |
| **B2 Uniform fixed-shot** | Every candidate gets N shots at a fixed level ℓ, in one batch. Labels from the same certificate. Run over a pre-registered grid of (ℓ, N). Report (i) the cost and certification rate per grid point and (ii) the cheapest grid point whose empirical full-certification rate ≥ that of DRQR-S (chosen on a *separate* calibration set of instances, to avoid selection bias). | ladder, grid | δ at s = 0 | Same | One batch | The grid is fixed before the experiment. The calibration and test instance sets are disjoint. |
| **B3 Single-fidelity LUCB (top-k)** | LUCB1-style critical-pair sampling at one fixed level ℓ: each step, sample the selected candidate with the smallest lower bound and the rejected candidate with the largest upper bound. Batches of size B₀2^{s(i)} per candidate (per-candidate doubling), so that the table model applies. Run at every level; report each level and the best level chosen on calibration instances. | ladder level ℓ | δ/(n(s+1)(s+2)) indexed by the per-candidate batch count | Same | All certified or cap | **Mandatory.** It isolates the value of multi-fidelity and of refining the whole ambiguous set rather than the critical pair. |
| **B4 Multi-fidelity adaptive (exact-top assumption)** | A top-k adaptation of the Wang et al. 2023 elimination framework: fidelity chosen per candidate by their rule; **the lowest-bias level is treated as unbiased** (its b set to 0 in the intervals), as those methods assume. The adaptation must be documented line by line. | ladder with b_min := 0 | Their construction with our δ allocation | Same | All certified or cap | Tests the consequence of assuming an exact top fidelity. **Expected: false certifications when b_min > 0.** Report them; they are a finding, not a bug. |
| **B4′ Same, bias-aware** | B4 with the true bias bounds added to its intervals | ladder | same | Same | same | Separates the value of bias-awareness from the value of the allocation rule |
| **B5 Uncertainty-only** | Each round, refine every candidate whose interval width exceeds τ (τ from a pre-registered grid), with the same level/budget schedule. Stop when all widths < τ_min or the cap is reached. Labels from the same certificate at stop. | ladder, τ grid | Same δ_s | Same | Width rule or cap | The drafts' rule. It is the conceptual foil (F.3). |
| **B6 DRQR-S** | D.1 | — | — | — | — | — |
| B6-LUCB (optional, P1) | DRQR certificates, but refine only the critical pair each round | — | — | — | — | Tests whether the B.7 counterexample matters in practice. It is not a claimed method. |

The ablations (F.11) are further variants of B6.

---

## F. EXPERIMENTAL PROTOCOL  [§16–§26, §29, §30]

**Status: design only. Nothing has been run, and no expected numbers are given.**
* "Expected outcome" entries are *qualitative predictions derived from the theorems*. They are there so that
  the experiments can falsify them.
* All numeric settings below (ladders, grids) are *design parameters*, fixed before the pilot. They are not results.
* Repetition counts are **not** fixed here; they come from the pilot (F.15).

### F.1 Instance generator (methodological benchmark, Tier S)

* **Units.** Scores are in "energy units" (EU). One EU can be read as 1 kcal/mol for orientation only.
* **Default ladder** (design parameter, varied in F.6, F.9 and regime K):
  * ℓ = 1: (b, s, c) = (0.40, 1, 1)
  * ℓ = 2: (0.10, 1, 10)
  * ℓ = 3: (0.02, 1, 100)
* **Scores.** μ is generated from a *gap profile* around the boundary. The candidates are placed at the
  boundary midpoint m = 0 plus signed offsets drawn from the regime's gap distribution, then sorted.
  k and the boundary gap g are exact by construction.
* **Biases.** β_{iℓ} are drawn by the regime's `bias_sign_policy`:
  * *random*: independent Uniform[−b_ℓ, b_ℓ];
  * *adversarial*: selected candidates get −b_ℓ and rejected candidates +b_ℓ (the construction in #6);
  * *favourable*: the opposite signs;
  * *miscalibrated*: \|β\| up to ρ·b_ℓ with ρ > 1 (negative control only).
* **Noise.** Gaussian with standard deviation s_ℓ per shot. This is sub-Gaussian with the stated scale,
  so A-noise holds exactly.
* **Prior intervals.** None by default. Regime C′ adds prior intervals from a "classical model" of
  known width (for the signature experiment).

### F.2 Regimes A–K  [§16]

Common settings:
* δ = 0.05 unless stated;
* B₀ = c₁·8 (8 shots at the cheapest level);
* B_max = a regime-specific multiple of the oracle cost of the hardest feasible instance.

Reps = independent instances × repetitions per instance, from F.15. Randomisation: instance order and
method order are irrelevant (deterministic seeds); seeds as in D.2.

| Regime | Scientific question | Data generation | n | k | Gap distribution | Bias distribution | Noise | Fidelity structure | Primary metric | Secondary metrics | Expected qualitative outcome (from theory) | Theorem tested |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **A** Large gaps | Does DRQR-S certify cheaply when the decision is easy? | offsets ~ ±(g/2 + Exp(mean 2)), g = 2 | 50, 200 | 10 | g ≫ 4b₁ | random | s = 1 | default | modelled cost to full certification | rounds, level use, false-cert | Certified mostly at ℓ = 1. Savings over B1 from the fidelity choice. Small differences from B3. | G4, `budget_suffices` |
| **B** Moderate gaps | Typical case | g = 0.6, offsets ~ ±(g/2 + Exp(0.5)) | 50, 200 | 10 | 4b₂ < g < 4b₁ | random | 1 | default | cost | same | ℓ = 2 is needed for the boundary. Far candidates are settled at ℓ = 1 **if** they are settled before the synchronised switch. | G4, B.7 |
| **C** Heterogeneous gaps | Does refining only the ambiguous set pay off when difficulty varies? | log-uniform offsets over 3 decades | 50, 200, 1000 | 10 | heavy-tailed | random | 1 | default | paired cost ratio vs B1 and B3 | fraction of spend on candidates with Δᵢ > median | Largest expected advantage over B1. Comparison with B3 open. | #1, G4 |
| **D** Equal gaps | Is there a price for adaptivity? | all selected at +g/2, all rejected at −g/2 | 50, 200 | 10 | degenerate | random | 1 | default | cost ratio vs B2 (best fixed N on calibration set) | overhead = cost / Σ Φᵢ | **No savings expected.** DRQR-S may cost more than tuned B2 (factor ≤ 4 · κ̄/κ₀ plus B₀). | `adaptive_eq_uniform_of_equal_gaps`, #15 |
| **E** Near ties | How does cost scale as g → 4b_min⁺? | g = 4b₃(1 + ε), ε on a log grid | 20 | 5 | boundary pair near the floor, others moderate | adversarial and random | 1 | default | cost and P(full certification within B_max) | UNRESOLVED rate | Cost blows up like 1/(g/4 − b)². UNRESOLVED at the cap. | `minShots_unbounded_near_floor` |
| **F** Exact ties | Are ties ever certified? | μ_(k) = μ_(k+1) exactly | 20 | 5 | tie at the boundary | random | 1 | default | P(tied pair certified) | cost to cap | **Zero** certifications of the tied pair. The others are certified. | #13 |
| **G** Bias-limited | What happens below the worst-case floor? | g ∈ (0, 4b₃] | 20 | 5 | at or below the floor | adversarial (primary), random, favourable | 1 | default | P(pair certified); false-cert | cost to cap; B4 false-cert | Adversarial: the pair is UNRESOLVED w.p. ≥ 1 − 2δ (from #7). Favourable: may certify (#9). B4: false certifications. | #6, #7, #9 |
| **H** High statistical noise | Does behaviour scale with s² as predicted? | as B, s ∈ {1, 3, 10} | 50 | 10 | as B | random | varied | default | cost / s² | level use | Cost ∝ s² in the shot-limited regime. The level switch happens at larger budgets. | `levelCost`, #23 |
| **I** Increasing n | How do quantum cost and classical overhead scale? | as C | 10 → 10⁴ (log grid) | n/10 | as C | random | 1 | default | cost / Σᵢ Φᵢ | rounds, classical time, κ̄/κ₀ | Cost tracks Σ Φᵢ with a log n factor through κ. Classical time O(n log n) per round. | G4, B.6 |
| **J** Adversarial | Does the B.7 counterexample occur? | the B.7 family: F far candidates, A₂/A₁ varied | F + 2 + (k−1) … | k | B.7 | adversarial | 1 | two-level ladder (b = 0.4 / 0) | cost ratio DRQR-S / B0 as F grows | same for B6-LUCB, B3 | Linear growth in F for DRQR-S. B6-LUCB possibly bounded (untested). | #20 |
| **K** Adaptation-overhead stress | Is the factor 4 attained? | equal gaps with Φ placed just above B₀·2^S (worst case of the doubling schedule) | 20 | 5 | degenerate | random | 1 | single level | spend / Φ | rounds | Ratio approaches B₀/Φ + 4 from below. It never exceeds it (on the good event). | #15 |

Regime C′ (signature) and the application layer are separate (F.3, F.12).

### F.3 Signature experiment: uncertainty magnitude ≠ decision relevance  [§17]

**Construction** (k = 2, n = 6, prior intervals given, one level plus the default ladder for refinement):

| Candidate | μ | Prior interval | Role |
|---|---|---|---|
| X₁ | +3.0 | [2.6, 3.4] | clearly in (certified in at start) |
| A | +0.15 | [−0.25, 0.55] | narrow, overlaps B: **decides the 2nd slot** |
| B | −0.15 | [−0.55, 0.25] | narrow, overlaps A: **decides the 2nd slot** |
| C | −6.0 | [−6 − w_C/2, −6 + w_C/2], with upper end clipped to −1.0 | **widest interval**, but entirely below lo_A and lo_B, so certified out at start: it **cannot** alter the decision |
| Y₁, Y₂ | −3.0 | [−3.4, −2.6] | clearly out |

w_C ∈ {2, 5, 10, 20}. After clipping, C's width is 2, 5, 10 and 15, i.e. 2.5× to about 19× the width of A and B (0.8). At the start, C is certified out: its upper end, −1.0 or lower, lies below lo of X₁, A and B. A and B are ambiguous; X₁ is certified in; Y₁ and Y₂ are certified out. The pair gap μ_A − μ_B = 0.3 lies between 4b₃ = 0.08 and 4b₂ = 0.4, so the pair can be separated only at level 3.

**Variant S2 (C ambiguous but far).** C's interval overlaps the boundary only through its upper tail, e.g.
[−8, +0.5]. C is now ambiguous. DRQR-S refines it until it is certified out, which needs only coarse
precision (width < 2·(distance to the boundary)). An uncertainty-only rule keeps refining it to a global
width target.

**Methods.** B5 (uncertainty-only; τ on its grid, and the best τ on a calibration replicate), DRQR-S,
and B1 for reference.

**Metrics (exact definitions).**

| Metric | Definition |
|---|---|
| Total cost | Σ modelled cost until the method stops |
| Decision-relevant resources | Cost spent on candidate i in a round in which i was **ambiguous** under the common certificate applied to that method's own box *before* the round |
| Wasted resources (evidence-based) | Total cost − decision-relevant resources. **Caveat: this is 0 for DRQR-S by construction, so it is reported but not used as evidence.** |
| **Wasted resources (oracle-based, primary)** | Cost spent on candidates to which the oracle allocation B0 assigns zero budget, i.e. whose prior interval already satisfies the worst-case condition at the optimal threshold t\*. The ground truth defines it, so it is not tautological for any method. |
| Certification time | Rounds and cumulative cost until all 6 candidates are certified (∞ if never, reported as censored) |
| Certification accuracy | Indicator of any wrong certified label, and indicator of full certification |

**Predictions to falsify.**
* **P-S1.** B5's oracle-based waste grows with w_C. DRQR-S's is 0 in the base variant, and small but
  non-zero in S2.
* **P-S2.** DRQR-S's cost to full certification does not depend on w_C (base variant).
* **P-S3.** Neither method produces a false certification beyond the δ-rate.

**Acceptance.** The median paired difference in oracle-based waste (B5 − DRQR-S) is > 0 with a 95%
bootstrap CI excluding 0, for every w_C ≥ 5. The effect size is reported as a ratio.

### F.4 Gap sweep  [§18]

* **Design.** Two candidates around the boundary plus 8 far candidates, k = 5.
  * Sweep the ratio r = g/(4U₀), where U₀ is the round-0 half-width at the cheapest level. Use a log grid of
    25 values from r = 0.25 to 50.
  * Run at fixed b (the default ladder), under each bias policy.
* **Measured.**
  * required shots, total modelled cost, fidelity switches;
  * P(full certification), P(UNRESOLVED at cap);
  * overhead = cost / Σ Φᵢ (Φᵢ computed from the true gaps).
* **Theory overlay.** Φ(g) and B₀ + 4Φ(g) from the closed form (`levelCost`). The level-switch points are
  predicted by #23.
* **Scaling check.**
  * Plot log cost against log(g/4 − b_{ℓ*}) *within* each level's shot-limited range.
  * A slope estimate (with a bootstrap CI) is reported **only** if it passes three checks: at least 8 grid
    points in the range, residual diagnostics without curvature (a lack-of-fit test against a quadratic
    term), and no level switch inside the range.
  * Otherwise report the curves only. The prediction to test is slope ≈ −2.
* **Acceptance.**
  * The empirical cost never exceeds the B₀ + 4Φ envelope on runs where the good event held. Any exceedance
    is reported individually.
  * P(full certification) ≥ 1 − δ whenever r is in the certifiable region and B_max ≥ envelope.

### F.5 Main paired comparison

* **Regimes.** A–D and H–I.
* **Methods.** DRQR-S against B1, B2, B3, B4′ and B5. B4 is reported as a false-certification study.
* **Primary outcome.** The per-instance paired log cost ratio log(C_DRQR / C_baseline), computed over runs in
  which both methods fully certified.
* **Joint reporting.** The same comparison is also reported with censoring: a method that fails to certify
  within B_max is assigned B_max, and this is flagged. Certification rates are reported alongside.
* **Pre-registered hypotheses.**
  * DRQR-S < B1 in C.
  * DRQR-S ≈ or > B2 in D.
  * DRQR-S vs B3: two-sided, no directional hypothesis.

### F.6 Bias-floor experiment (phase diagram)  [§19]

* **Grid.**
  * Boundary gap g: 30 values.
  * Bias floor of the best level b ∈ {0.01, 0.02, 0.05, 0.1, 0.2}. Vary b₃ with b₁, b₂ scaled.
  * Shot cap N_max: 4 values, applied via B_max.
  * n = 10, k = 3.
* **Per cell.** Record the fraction of runs that are:
  1. certified using only ℓ = 1 (**shot-limited region**);
  2. certified after switching to a higher level (**fidelity-refinement region**);
  3. UNRESOLVED because of the cap, with the gap above the floor (**budget-limited**);
  4. UNRESOLVED with the gap at or below the worst-case floor (**bias-limited / infeasible under worst-case bias**).
* **Boundary estimate.**
  * At each b, fit P(full certification) against g with a monotone (isotonic) or logistic regression.
  * g₅₀ is the gap at which the probability crosses ½, with a bootstrap CI.
* **Comparison with theory.**
  * Adversarial policy: g₅₀ → 4b as N_max → ∞. The acceptance criterion is that the CI of g₅₀ at the largest
    N_max contains 4b or lies within 4b + (predicted statistical margin at that N_max).
  * Random policy: the boundary should follow the **instance-level** condition (#9), which lies to the left of 4b.
  * Report both. This is the experimental form of the Stage-3 correction.
* **Required figure** (after the run): the empirical phase diagram with the analytic lines g = 4b₁, 4b₂, 4b₃.

### F.7 False-certification experiment  [§20]

* **Configurations.** δ ∈ {0.01, 0.05, 0.10, 0.20}, crossed with the instance families of regimes B, E and G
  (adversarial bias, where the risk is highest).
* **Run count.** R independent repetitions per configuration (R from F.15).
* **Estimate.** p̂ = #runs with ≥ 1 wrong certified label / R.
* **Reporting.**
  * p̂ with a two-sided 95% Clopper–Pearson interval, and the theoretical δ.
  * Configurations are listed individually, never averaged across δ.
* **Acceptance.** For every configuration, the one-sided 95% Clopper–Pearson upper bound ≤ δ, with Holm
  correction across configurations.
  * Because of the union bound, p̂ is expected to be far below δ. **The experiment tests validity, not tightness.**
* **Negative controls (they must fail, to show the test has power).**
  * the miscalibrated-bias policy (ρ = 1.5, 3);
  * B4 (exact top level);
  * DRQR-S without the round split (δ_s = δ/n for every s).
* **One run is never evidence.** The protocol forbids reporting any single run as "validation".

### F.8 Anytime-stopping experiment  [§21]

* **Setup.** For each run, record the labels after every round. Then evaluate these stopping rules on the
  same trajectories:
  * τ₁ = the first round with any certified label;
  * τ₂ = a uniformly random round;
  * τ₃ = the budget caps B_max ∈ {¼, ½, 1}·(nominal);
  * **τ_adv** = the first round at which a wrong certified label exists. This uses the ground truth, and it is
    the strongest possible stopping rule.
* **Estimate.** P(labels wrong at τ) for each τ. P(wrong at τ_adv) = P(∃t wrong), exactly the quantity in #11.
* **Acceptance.** The Clopper–Pearson upper bound ≤ δ for τ_adv, in every configuration.
* **Negative control.** Per-round risk δ without the (s+1)(s+2) split should exceed δ in some long-run
  configurations. If it does not, report that too.
* **Independence.** Repeated independent instances, with fresh reward tables per repetition.

### F.9 Failure-regime experiments  [§22]

These are reported in the main text, not in the supplement.

| Failure regime | Construction | Expected (theory) | Metric |
|---|---|---|---|
| Exact ties | Regime F | Tied pair UNRESOLVED; spend = cap | P(certified), cost |
| Arbitrarily small gaps | Regime E with ε → 0 | Cost → ∞; UNRESOLVED at cap | cost vs ε |
| Bias-floor violation | Regime G | UNRESOLVED (adversarial); B4 false-certifies | P(cert), false-cert |
| Poor fidelity schedule | The ladder's middle level removed, or costs mis-specified so that ℓ = 3 is picked too early | Higher cost; correctness unchanged | cost ratio to the good ladder |
| Large adaptation overhead | Regime K | Up to 4× Φ + B₀ | spend / Φ |
| Many irrelevant candidates | n large with a far majority (C with n = 10⁴) | DRQR spends ~B₀ on each irrelevant candidate that the prior does not settle: the additive term n·B₀ dominates | cost share of the round-0 budget |
| High noise | Regime H, s = 10 | Cost ∝ s²; relative ordering unchanged | cost / s² |
| Miscalibrated bias (A-bias violated) | ρ ∈ {1.5, 3} | False certifications possible; the guarantee is void | false-cert rate |
| Adversarial multi-level instance | Regime J | Oracle ratio grows with F | ratio |

### F.10 Scalability  [§23]

* **Design.** n ∈ {10, 30, 10², 3·10², 10³, 3·10³, 10⁴} under regime C. Report separately:
  1. total modelled quantum cost and total shots;
  2. number of fidelity evaluations (batches);
  3. number of adaptive rounds;
  4. classical CPU time for certification and scheduling, measured without oracle sampling time.
* **Rule.** Classical bookkeeping is **never** converted into or added to quantum cost.
* **Predictions.**
  * Rounds are O(log(B_max/B₀)).
  * Classical time is O(n log n) per round.
  * Quantum cost ≈ Σ Φᵢ · κ̄/κ₀-type factor.

### F.11 Ablation study  [§24]

| Ablation | Change | What it isolates | Expected |
|---|---|---|---|
| −Relevance | Refine **all** unresolved-or-not candidates each round (DRQR schedule otherwise) | Value of refining only the ambiguous set | Higher cost when gaps are heterogeneous; equal when gaps are equal |
| −Adaptive | A single round at a fixed budget chosen on calibration instances | Value of the doubling schedule | Lower cost on equal gaps, higher on heterogeneous gaps, lower certification rate |
| −Fidelity | Fix ℓ (each ℓ separately) | Value of level choice by budget | ℓ₁ only: infeasible below 4b₁; ℓ₃ only: expensive |
| −Bias-aware | Intervals without b_ℓ | Value of bias-aware certification | **False certifications** under adversarial bias (a correctness ablation, not a cost one) |
| −Three-state | At the cap, force a top-k output by point estimates | Value of UNRESOLVED | Forced labels wrong at a high rate in F and G; report the wrong-decision rate |
| −Intersection | No running intersection (latest interval only) | Value of nesting | Correctness unchanged (#11). Cost possibly higher (reopening). |

### F.12 Application layer  [§29]

**Mapping.** E_bind,i = E_complex,i − E_protein − E_ligand,i. The score is μᵢ = −E_bind,i (a more
negative binding energy is better).

* **Shared protein (FORMALLY VERIFIED, `binding_rank_protein_invariant`).** If all ligands bind the same
  protein and one estimate of E_protein is used, the top-k decision depends only on
  E_complex,i − E_ligand,i.
  * Estimate E_protein **once, or not at all**.
  * Its bias and noise do not enter the certification.
* **Bias propagation.** b_i = b_complex,i + b_ligand,i, in the worst case and attained (`binding_error_le`,
  `binding_error_tight`, specialised).
  * The earlier "3ε" is the correct worst case for **absolute** binding energies, or if E_protein is
    re-estimated per candidate.
  * **It is the wrong bound for ranking against one protein**, where 2ε applies.
* **Statistical propagation.** With independent estimates from N_c and N_l shots, the combined statistical
  term is √(s_c²κ/N_c + s_l²κ/N_l). This uses the sub-Gaussian scale of a sum of independent variables, and
  its risk is spent once per interval.
  * Adding the two half-widths linearly is valid but conservative, and it costs an extra union-bound split.
  * Shot split: N_c/N_l = s_c/s_l · √(c_l/c_c) minimises cost for a target radius [hand, standard Lagrange argument].
* **Certification threshold and ranking.** Use the B.4 condition on μᵢ with Uᵢ = b_i + statistical term.
  Correlated bias between complex and ligand (e.g. from a shared basis-set error) could make b_i smaller.
  That is joint evidence, which is out of scope (#27).
* **Two layers, never mixed.**
  1. **Methodological benchmark** (F.1–F.11): synthetic instances with chemistry-inspired constants. It is not a
     chemistry result.
  2. **Application demonstration** (optional, P1): small molecules where an exact reference (e.g. FCI in a
     small basis) is classically computable.
     * Ladder: levels defined by active space / ansatz / noise-model strength.
     * Bias bounds: estimated on a *separate* calibration set, and then **checked** against the reference.
       The coverage of the calibration is reported.
     * It must be labelled "classically simulated estimators", not "quantum hardware".
* **A toy estimator must never be presented as a realistic quantum-chemistry simulator.**

### F.13 Statistical methodology  [§26]

* **Unit of analysis.** The independent problem instance. Repetitions within an instance are averaged first,
  or modelled hierarchically.
* **Seeds.** As in D.2. Common random numbers across methods.
* **Paired comparison.** The per-instance log cost ratio.
* **Summaries.**
  * Median and IQR; mean and SD of log ratios.
  * Geometric-mean ratio with a 95% bootstrap CI (instance-clustered, BCa, 10⁴ resamples).
* **Effect sizes.**
  * The geometric-mean cost ratio.
  * The probability of superiority P(C_DRQR < C_baseline), with CI.
  * Differences in certification rates (Newcombe/Wilson CI).
* **Tests** (secondary to effect sizes):
  * Wilcoxon signed-rank on paired log ratios, per regime and baseline.
  * Holm correction over the pre-registered family (regimes × baselines).
  * Exploratory analyses are labelled as exploratory.
* **Binary outcomes.** Clopper–Pearson (false certification) and Wilson (certification probability).
* **Censoring.** For runs that do not certify, report the certification rate separately, and the costs with a
  censoring flag. A Kaplan–Meier-type curve of "certified by cost C" is permitted.
* **No significance-only claims.** Every claim cites an effect size with a CI.

### F.14 Resource metrics  [§25]

| Metric | Definition | Category |
|---|---|---|
| Total shots | Σ N over all batches | modelled quantum |
| Shots per fidelity | Σ N per ℓ | modelled quantum |
| Circuit evaluations | Number of batches (one circuit configuration per batch) | modelled quantum |
| Fidelity switches | Number of times a candidate's level changes between consecutive refinements; total and per candidate | modelled quantum (setup cost not in the model; logged) |
| Rounds | Adaptive rounds executed | algorithmic |
| Modelled quantum cost | Σ c_ℓ N | **MODELLED QUANTUM COST** |
| Classical computation time | CPU time excluding oracle sampling | classical |
| Wall-clock time | End-to-end simulation time; hardware runs only, if any | **ACTUAL HARDWARE TIME, only for hardware runs** |

**No hardware speed-up can be claimed from simulation.** Modelled cost ratios are reported as
"modelled cost ratios".

### F.15 Pilot-based sample-size determination  [§16]

1. **Pilot.** 20 instances per regime, 5 repetitions each. The pilot data are **discarded** from the final
   analysis.
2. **Cost comparisons.**
   * From the pilot, estimate σ_d, the SD of per-instance paired log cost ratios.
   * Choose the minimal important difference MID *before* the pilot. Proposal: log(1.10), a 10% modelled-cost difference.
   * Instances per regime: I = ⌈(z_{0.975} + z_{0.9})² σ_d² / MID²⌉, for 90% power at α = 0.05 (two-sided).
     Holm adjustment is approximated by using α/m for m comparisons.
3. **False certification.**
   * With zero observed failures, the 95% upper bound is ≈ 3/R. To show "≤ δ", R ≥ ⌈3/δ⌉ runs per
     configuration are needed as a floor.
   * For precision ±h around an estimated p̂, R = ⌈z² p̂(1 − p̂)/h²⌉.
   * The larger of the two is used.
4. **Phase-diagram cells.** R per cell such that the Wilson CI half-width of P(certified) is ≤ 0.1, i.e.
   R ≈ 96 at p = ½. Confirm with the pilot variance.
5. **Freeze.** All R and I values are written into the configs and tagged before the full run.

### F.16 Reproducibility package  [§30]

```
DRQR/
├── README.md                 # scope, claims, exact commands; "modelled cost ≠ hardware time"
├── LICENSE
├── environment.yml           # pinned versions; plus requirements.txt
├── configs/                  # one YAML per experiment (F.2–F.12), pilot and full, tagged
├── src/drqr/                 # ladder.py, box.py, certificates.py (label), drqr_s.py, oracle.py, metrics.py
├── baselines/                # b0_oracle.py … b5_uncertainty.py, b6_lucb.py; each documents its adaptation
├── data_generation/          # instance generators, bias policies, reward-table RNG
├── experiments/              # run_<exp>.py; one entry point per section of F
├── results/                  # raw run logs (jsonl) + aggregated parquet; checksums
├── analysis/                 # aggregate.py, stats.py (bootstrap, CP, Wilson, Holm), preregistration.md
├── figures/                  # scripts only; every figure regenerated from results/
├── tables/                   # scripts only
├── formal/                   # this Lean project (lake build), with a map theorem ↔ paper statement
├── tests/                    # unit tests: label vs O(n²) reference, soundness on random boxes,
│                             #   schedule independence of data, seed determinism, cost accounting
└── manuscript/               # LaTeX; claims table linked to the claim–evidence matrix (Section I)
```

**Needed to reproduce every result:**
* configs, master seeds, the code at a tagged commit, the pinned environment;
* raw logs and the aggregation scripts;
* the Lean project with its `lake-manifest.json` and a theorem ↔ statement map;
* the pre-registration document;
* a single `make all` target that rebuilds every table and figure from `results/`, and every result from
  `configs/`.

---

## G. THEORY–EXPERIMENT MATRIX  [§27]

| Theorem / claim | Prediction | Experiment | Metric | Acceptance criterion |
|---|---|---|---|---|
| #11 time-uniform δ-correctness | P(∃ t, i: wrong certified label) ≤ δ | F.7, F.8 (τ_adv) | Clopper–Pearson upper bound on p̂ | Upper bound ≤ δ in every configuration (Holm). Negative controls exceed δ in at least one configuration. |
| #11 at arbitrary stopping times | Same bound for τ₁, τ₂, τ₃ | F.8 | same | same |
| #13 ties never certified | The tied pair is never certified | Regime F | count | 0 certifications in all runs (any certification ⇒ a bug or a violated assumption; investigate) |
| #6, #7 worst-case floor | Under adversarial bias with g ≤ 4b_min, P(pair certified) ≤ 2δ | Regime G, F.6 | P(cert) with a Wilson CI | Upper CI bound ≤ 2δ + (CI half-width) |
| #9 instance-level feasibility | Under favourable/random bias, some g < 4b are certified; the boundary follows the ν-box condition | F.6 (random, favourable) | g₅₀ vs the predicted instance boundary | g₅₀ < 4b, and consistent with the ν-box prediction within the CI |
| #8 / G5 sufficiency | For g > 4b_min and enough budget, P(full certification) ≥ 1 − δ | F.4, F.6 | P(cert) | Lower Wilson bound ≥ 1 − δ − h, for B_max ≥ the envelope |
| G4 cost bound B₀ + 4Φᵢ | Per-candidate spend ≤ B₀ + 4Φᵢ on the good event | F.4, regime K | spend / (B₀ + 4Φᵢ) | Never > 1 on good-event runs. Every exceedance is listed. |
| #15 overhead factor | Spend/Φ ≤ 4 + B₀/Φ; close to 4 when Φ sits just above a budget level and is the actual certification threshold | Regime K | max ratio | Never exceeds 4 + B₀/Φ on good-event runs. The maximum observed ratio is reported. A value near 4 shows the bound is tight; a lower value is reported as such, because Φ is a sufficient requirement and runs may certify earlier. |
| `minShots_unbounded_near_floor` | Cost ∝ (g/4 − b)⁻² | Regime E, F.4 | slope of log cost | Slope CI contains −2, where the slope is estimable (F.4 rule) |
| `adaptive_eq_uniform_of_equal_gaps` + overhead | No savings on equal gaps | Regime D | paired ratio vs B2 | Geometric-mean ratio CI ≥ 1 or containing 1 (i.e. **no claimed saving**) |
| #1 decision relevance (motivation) | Spend concentrates on ambiguous candidates; uncertainty-only wastes on wide but irrelevant candidates | F.3 | oracle-based waste | Median difference (B5 − DRQR) > 0 with CI excluding 0 for w_C ≥ 5 |
| #20 negative result | DRQR-S / B0 grows ~ linearly in F | Regime J | ratio vs F | The fitted slope of ratio against F has a CI excluding 0. The result is reported whatever it is. |
| B.8 single-level ratio | Cost ≤ 64 R\*_wc + n(B₀ + 4c) | Regime A/B with one level | cost / R\*_wc | Never > 64 plus the additive term (a sanity check) |
| B4 assumption failure | Treating the lowest-bias level as exact produces false certifications when b_min > 0 | F.7 with B4 | p̂ | p̂ > δ in some adversarial configurations (it demonstrates the gap in the prior assumption) |
| Bias-aware ablation | Removing b ⇒ false certifications | F.11 | p̂ | p̂ > δ under adversarial bias |
| Classical overhead O(n log n) per round | CPU time / (n log n) roughly constant | F.10 | CPU time | Reported descriptively; no hypothesis test |
| Savings vs B1 (heterogeneous gaps) | DRQR < B1 | Regime C | paired ratio | Pre-registered one-sided hypothesis; effect size with CI |
| DRQR vs B3 (LUCB) | **No prediction** | A–D, H, I | paired ratio | Two-sided; reported whatever the direction |

---

## H. FORMAL VERIFICATION PLAN  [§28]

**Already formal (as of Stage 3).** Everything marked FORMALLY VERIFIED in Section A. The files are
`DecisionRelevance`, `FidelityLadder`, `Guarantee`, `DraftCorrections`, `AuditFindings`,
`CertificationComplexity`, `AdaptiveDRQR`, `Stage3` and `Stage3Assembly`. All build, contain no `sorry`, and use standard
axioms only.

| Priority | Item | Status now | Why this priority | Effort |
|---|---|---|---|---|
| P0 (**done in Stage 3**) | Final assembly of G4: an abstract run (valid nested boxes, synchronised widths) has per-candidate spend ≤ B₀ + 4·levelCost(L, κ̄, Δ/2) | **Done** (`Stage3Assembly.lean`: `DRQRRun`, `run_invariant`, `drqr_cost_insider_level`, `drqr_cost_outsider_level`) | G4 is a main-text theorem | — |
| **P1** | Pseudocode ↔ run model: DRQR-S's boxes form a `DRQRRun`, and the arg-min level is at least as narrow as any reference level. It needs the algorithm written as a Lean function. | By inspection (three one-line facts, row #18) | Removes the last hand step of G4. The facts are definitional. | medium (mostly modelling) |
| P0 (done in Stage 3) | Rejected-candidate lemma | **Done** (`round_certifies_out`, `stale_certainIn_separated`, `box_certifies_outsider`) | Was the Stage-2 hand step | — |
| P0 (done in Stage 3) | Converse for all pairs, multi-level; δ-correct certification bound | **Done** (#6, #7) | Main-text theorem | — |
| **P1** | Coverage lemma #12: a batch mean of N i.i.d. s-sub-Gaussian shots with bias ≤ b covers μ with probability ≥ 1 − δ′ at half-width b + s√(2 log(2/δ′)/N) | Not formal (enters as the hypothesis `hδ`) | Standard, and citable. Formalising it removes the last probabilistic assumption from G1. Mathlib has sub-Gaussian MGF machinery (to be checked). | medium |
| **P1** | Table-model lemma: the algorithm's intervals are table intervals when batch sizes and levels depend only on s | By hand (B.5) | This is where adaptivity could hide a bug. It is short. | medium |
| **P1** | Box-level part of the B.7 counterexample: on the good event, at level 1, no far candidate is certified in | By hand | Main-text negative result. The deterministic part is a short counting lemma. | small |
| P2 | Single-level 64× assembly (1/ρ² conversion, integer rounding) | Pieces formal | Appendix-only claim | small |
| P2 | Instance-level sufficiency (#9, strict ν-separation ⇒ finite shots) | By hand (immediate) | Remark | small |
| P2 | Knife-edge removal (H5) | Excluded by hypothesis | Probability 0 | small |
| — (do not do) | QUBO/QAOA/complexity material; the full stochastic process of the algorithm; the heterogeneous-ladder cost bound (unproved mathematics, not a formalisation task) | — | Irrelevant to the paper, or research rather than formalisation | — |

**Specific checks requested by the brief.**
* **Rejected-candidate lemma:** formal (above).
* **Final assembly:** formal, per box and over rounds (Stage 3, `Stage3Assembly.lean`).
* **Per-molecule cost:** formal for the abstract run model. The pseudocode ↔ run-model correspondence is P1.
* **Oracle comparison:**
  * single level: P2;
  * multi-level: negative, and its box lemma is P1.
* **Adaptive confidence assumptions:** stated as A-sched. The table-model lemma is P1.
* **Hidden use of independence.**
  * `certified_labels_anytime` uses only countable subadditivity (`measure_iUnion_le`). It needs **no**
    independence between intervals.
  * Independence (A-indep) is used only *inside* each interval's coverage (#12).
  * The multiple-candidate union bound is dependence-free.
* **Confidence-interval validity:** P1 (coverage lemma).
* **Fidelity selection:** `budget_suffices` is formal. That the argmin level's width is at most the width of
  any level with cost ≤ B_s is immediate (P2).

---

## I. CLAIM–EVIDENCE MATRIX  [§31]

Conservative. "Abstract" means allowed in the abstract *after* the listed evidence exists. Current
permission is given in brackets.

| Claim | Evidence required | Current evidence | Missing evidence | Allowed in abstract? | Allowed in main text? |
|---|---|---|---|---|---|
| Exact worst-case certification condition (U < Δ/2 with a free threshold; pairwise form) | Proof | FORMALLY VERIFIED (#4) | — | Yes [yes] | Yes |
| When every level is biased, a top-k decision is certifiable for all admissible biases iff every selected/rejected pair is separated by > 2(bᵢ + bⱼ) (with no boundary tie) | Proofs of both directions | FORMALLY VERIFIED (#6, #8) | — | Yes, with "for all admissible biases" and "known bias bounds" [yes] | Yes |
| Below that threshold no procedure can certify reliably | Proof | FORMALLY VERIFIED for the adversarial bias (#7) | — | Yes, as "under worst-case bias" [yes] | Yes, with the cross-level caveat |
| Below that threshold certification is impossible (every instance) | — | **FALSE** (#9) | — | **No** | **No**; state the correction |
| Three-state output: with probability ≥ 1 − δ no certified label is wrong at any round, for any stopping rule or budget | Proof + coverage assumption | FORMALLY VERIFIED conditional on #12 | Coverage lemma formal (P1, optional) | Yes, with "under calibrated bias bounds" [yes] | Yes |
| DRQR-S certifies every instance that is certifiable under worst-case bias (homogeneous ladder) | Proof | Formal for the run model; correspondence by inspection | P1 correspondence (optional) | Yes, with "homogeneous ladder" [yes] | Yes |
| Per-candidate cost ≤ B₀ + 4Φᵢ w.h.p. (homogeneous ladder) | Proof | Formal for the run model (`drqr_cost_*_level`); correspondence by inspection | P1 correspondence (optional) | Yes, with "homogeneous ladder" and "relative to its own requirement Φᵢ" [yes] | Yes |
| γ = 2 minimises the geometric overhead factor (4) | Proof | FORMALLY VERIFIED | — | No (too minor) | Yes |
| Order-optimal in the unbiased single-level case, constant 64 | Proof + literature | Partly hand | — | **No** | Appendix remark only |
| No constant-factor multi-fidelity oracle guarantee for synchronised schedules | Counterexample | Hand counterexample | P1 box lemma; regime J confirms empirically | Yes, as a limitation or negative result, after regime J [not yet] | Yes (now) |
| DRQR-S saves modelled quantum cost vs uniform refinement | Paired experiment | **None** | F.5, F.13 | Only with effect size and CI, after F.5 [no] | After F.5 [no] |
| DRQR-S beats LUCB / MF baselines | Paired experiment | **None** | F.5 | Only if F.5 shows it; otherwise report equality [no] | After F.5 [no] |
| Uncertainty magnitude ≠ decision relevance | Formal counterexample + signature experiment | Formal counterexample (`DraftCorrections`) | F.3 | After F.3 [no] | Yes (formal part now) |
| No savings on equal gaps / ties / below the floor | Theory + experiment | Theory (formal) | F.9 | Yes, as a limitation [yes, theory] | Yes |
| Bias floor must be respected: treating the best level as exact causes false certifications | Theory + experiment | Theory | F.7 (B4) | After F.7 [no] | Yes (theory now) |
| Binding-energy ranking needs b_complex + b_ligand, not 3ε | Proof | FORMALLY VERIFIED | — | No (application detail) | Yes |
| Quantum advantage / speed-up | Hardware experiments | None | — | **Never** (out of scope) | **No** |
| DRQR is a quantum algorithm / quantum-specific | — | Contradicted (B.10) | — | **No** | **No** |
| "First framework for top-k certification with all levels biased" | Systematic multi-database search | arXiv-only search. Close single-level analogue exists. | Non-arXiv search (T2) | **No** | Only the narrow C.4 wording, after T2 |
| Drafts' benchmark numbers | — | None | — | **No** | **No** |
| Machine-checked proofs | Lean build | Yes | — | Optional, as "formally verified in Lean" | Yes, with a theorem map |

---

## J. HOSTILE REVIEW  [§32]

### Reviewer 1: theoretical ML / bandits
* **Strongest objection.**
  * "This is LUCB/successive elimination for top-k with intervals widened by a known bias. The converse is
    a two-point argument that appears in Ao et al. 2026 and in partial-identification BAI (Mukherjee et al.
    2021).
  * There is no instance-dependent lower bound in the biased multi-fidelity case, so 'resource complexity'
    is only an upper bound.
  * The multi-fidelity oracle guarantee is false. Why should I accept an algorithm whose multi-fidelity
    performance can be arbitrarily worse than the oracle's, when Poiani et al. give asymptotically optimal
    multi-fidelity algorithms (with an exact top fidelity)?"
* **Evidence required.**
  * An honest positioning against LUCB, PIBAI, LUCB-H and Poiani et al.
  * Either a lower bound for the all-biased multi-level case, or a clear statement that none is claimed.
  * An empirical comparison with B3/B4′, and B6-LUCB on regime J.
* **Does the current work survive?** Only as a modest contribution with the reframing of C.5. As a "new
  method" paper: **no**.
* **Revision needed.**
  * Adopt the C.4 claim.
  * Put the negative result in the main text.
  * Add B6-LUCB.
  * Drop "resource complexity" from any title or abstract unless a lower bound is proved.

### Reviewer 2: quantum information / computing
* **Strongest objection.**
  * "Nothing here uses quantum mechanics.
  * Worse, the key modelling assumption (a known, valid bias bound for every level, with no cross-level
    structure) is not how quantum error mitigation works. ZNE, PEC and basis-set/active-space
    extrapolation exploit structure across levels.
  * You have not shown that valid bias bounds can be obtained for any real quantum estimator."
* **Evidence required.**
  * A concrete procedure for obtaining (b_ℓ, s_ℓ) for at least one realistic estimator family, validated on
    systems with exact references.
  * A discussion of extrapolation-based estimators as an extension, with the floor replaced by the
    extrapolation residual.
* **Does the current work survive?** **Not in a quantum venue.** Framing D is required.
* **Revision needed.**
  * Remove all quantum-algorithm language (B.9).
  * Add the A-nostruct caveat.
  * Add the optional application study (F.12, layer 2), or target a methods venue.

### Reviewer 3: statistics
* **Strongest objection.**
  * "The guarantee rests on A-bias. Bias bounds are themselves estimated in practice, so their uncertainty
    must be propagated, or the δ statement is false.
  * The union bound over rounds is conservative. Confidence sequences would be tighter.
  * Fresh batches waste data.
  * The false-certification experiment cannot validate a bound that is loose by construction."
* **Evidence required.**
  * A sensitivity analysis to miscalibrated bias (F.7 negative controls, F.9).
  * An explicit statement that the experiment tests validity, not tightness.
  * Optionally, a confidence-sequence variant as an ablation.
* **Does the current work survive?** Yes, if assumptions are stated precisely and the miscalibration study is
  in the main text.
* **Revision needed.**
  * Main-text miscalibration results.
  * State that δ is conditional on A-bias.
  * Discuss confidence sequences (Howard et al.).

### Reviewer 4: quantum chemistry / application
* **Strongest objection.**
  * "The 'drug discovery' application is a synthetic generator with made-up constants.
  * Binding energies from supermolecular differences have correlated errors (BSSE, shared basis). Ranking
    ligands against one protein cancels the protein term. Real screening uses free energies, not
    single-point electronic energies.
  * The claim that quantum refinement is decision-relevant for drug screening is unsupported."
* **Evidence required.**
  * The shared-protein cancellation (now formal) used in the model.
  * A statement that scores are single-point energies at a stated reference level.
  * The application layer clearly separated from the benchmark.
  * If any chemistry claim is made, a small classically simulated study with exact references.
* **Does the current work survive?** Only if the application is presented as motivation plus an optional small
  demonstration, not as a drug-discovery result.
* **Revision needed.**
  * Rename the application section to "illustrative mapping".
  * Remove drug-discovery performance claims.
  * Cite the joint-evidence limitation.

### Reviewer 5: Q1 journal editor
* **Strongest objection.**
  * "The theoretical contribution is correct but incremental. There are no experiments.
  * The novelty claim in earlier drafts overreached, and the benchmark numbers in the drafts were unsupported.
  * I need a clear, bounded contribution statement, reproducible experiments with pre-registered analysis,
    and evidence that the problem matters in practice."
* **Evidence required.** Gates C–H (Section L).
* **Does the current work survive?** **Not now.** Desk rejection is likely without experiments.
* **Revision needed.**
  * Complete T1–T15.
  * Submit with the narrow claim.
  * Choose a venue matching framing D.

---

## K. FINAL CONTRIBUTIONS  [§34]

At most 5; currently **4 are supported**. A fifth is conditional on experiments.

1. **Exact worst-case certification condition for top-k.**
   * *Claim.* Per-candidate half-widths guarantee a certified top-k decision for every admissible estimate iff
     some threshold with exactly k scores above it lies more than twice each half-width away from every
     score, equivalently 2(Uᵢ + Uⱼ) < μᵢ − μⱼ for all selected/rejected pairs.
   * *Evidence.* #4 (formal).
   * *Novelty basis.* The necessity half is not stated for top-k in the works reviewed. The sufficiency half is
     standard (LUCB-type analyses).
   * *Limitation.* Worst-case only. Box evidence only.
2. **Exact bias-limited certifiability when no fidelity is exact.**
   * *Claim.* With known bias bounds and no cross-level structure, a top-k decision is certifiable for every
     admissible bias iff every selected/rejected pair is separated by more than 2(bᵢ^min + bⱼ^min) (and there
     is no boundary tie). Below this, any δ-correct procedure certifies the violating pair with probability
     ≤ δ on an adversarial instance. Instance-level certifiability is decided by the biased means.
   * *Evidence.* #6–#9 (formal).
   * *Novelty basis.* The multi-level, top-k, all-levels-biased setting. The two-point technique is standard
     (Le Cam; Ao et al. 2026). There is a single-level best-arm analogue (Mukherjee et al. 2021).
   * *Limitation.* Worst case over bias. Needs valid bias bounds. Defeated by extrapolation structure.
3. **A three-state, time-uniform certifier that reaches the feasible region.**
   * *Claim.* DRQR-S labels every candidate CERTIFIED-IN / CERTIFIED-OUT / UNRESOLVED. With probability
     ≥ 1 − δ no certified label is wrong at any round or stopping time. On homogeneous ladders it certifies
     every worst-case-certifiable instance, at per-candidate cost ≤ B₀ + 4Φᵢ.
   * *Evidence.* #11, #13, #17 (formal); G4/G5 (formal for the run model, correspondence by inspection).
   * *Novelty basis.* Assembly and analysis in the all-biased setting. **The mechanism (LUCB/elimination,
     doubling) is not new.**
   * *Limitation.* Homogeneous ladder. Union-bound conservatism. Fresh batches. Cost relative to its own
     requirement Φᵢ, not to an optimum.
4. **A negative result for synchronised multi-fidelity schedules.**
   * *Claim.* For DRQR-S (and any schedule that ties all live candidates to one fidelity per round), the
     modelled cost relative to the known-μ oracle can grow linearly with the number of far candidates. No
     constant-factor multi-fidelity oracle guarantee holds.
   * *Evidence.* Hand counterexample (B.7); regime J pending.
   * *Novelty basis.* Not found in the reviewed multi-fidelity identification literature, whose algorithms
     choose fidelity per arm.
   * *Limitation.* Algorithm-specific. The fix is open.
5. *(Conditional; only if F.3 and F.5 support it)* **Empirical demonstration that decision-relevant allocation
   differs from uncertainty-driven allocation**, with savings over uniform refinement on heterogeneous gaps and
   none on equal gaps. *Currently unsupported; do not list until the experiments exist.*

The Lean formalisation is **evidence** for contributions 1–3, not a separate contribution.

---

## L. Q1 READINESS GATES  [§35]

| Gate | Pass criterion (objective) | Evidence now | Result |
|---|---|---|---|
| **A: Theory** | Every main-text theorem has a complete proof (formal or written). Assumptions explicit (B.2). No retained false claim. Negative results stated. | All main-text theorems proved. G4/G5 are formal for the abstract run model; the correspondence to the pseudocode is by inspection. Stage-2 wording corrected (#9). Negative result stated (B.7). | **PASS** (for the frozen claim set in I; a multi-level lower bound is not claimed) |
| **B: Formal verification** | All P0 items formal. `lake build` clean, no `sorry`, standard axioms only. A theorem ↔ paper map exists. | Build clean, no `sorry`, standard axioms (checked). All P0 items formal (Stage 3). Theorem map: `THEOREM_MAP.md`. The P1 items (coverage lemma, pseudocode ↔ run model, table model, B.7 box lemma) remain. | **PASS** (for the P0 list in H; P1 items remain) |
| **C: Literature novelty** | Multi-database systematic search, documented. Every close paper read in full text. The narrow claim survives. | arXiv only (66 queries, 432 records, 7 full texts). The narrow claim survives *on arXiv*. | **FAIL** |
| **D: Implementation** | Code for DRQR-S and B0–B5 with passing unit tests; schedule independence and seed determinism tested | None | **FAIL** |
| **E: Experimental evidence** | F.3–F.11 executed at pilot-determined sizes. Every acceptance criterion in G evaluated and reported, including failures. | None | **FAIL** |
| **F: Statistics** | Pre-registration tagged before the full run. Analysis executed as registered. Effect sizes with CIs. Multiplicity handled. | Plan only (F.13, F.15) | **FAIL** |
| **G: Reproducibility** | Repository per F.16; `make all` regenerates every number and figure; environment pinned | Lean project only | **FAIL** |
| **H: Manuscript** | Claims match I. Abstract written last (§37). Limitations and negative results in the main text. | No manuscript | **FAIL** |

**DRQR is not Q1-ready. Two of eight gates pass (A and B).**

---

## M. T1–T15 EXECUTION PLAN  [§36]

| Task | Exact action | Input | Output | Completion criterion | Depends on | Performed by |
|---|---|---|---|---|---|---|
| **T1** | Non-arXiv P0 search: run the query set of `literature/arxiv_search_log.md` plus the queries in N-1 in Google Scholar, IEEE Xplore, ACM DL, Scopus/Web of Science and APS/AIP. Screen titles and abstracts. Read full texts of every paper that has top-k *or* all-sources-biased. | query list; C.2 template | `literature/NONARXIV_SEARCH.md` with per-paper records in the C.2 format | Every database logged with date, query, hits and screened count. Every close paper full-text coded. | — | Human (database access) + Aristotle (coding and comparison) |
| **T2** | Re-evaluate novelty. Keep, narrow or replace the C.4 claim. Update C.3. | T1 | Revised C.3/C.4 | Written verdict: claim survives / narrowed / fails | T1 | Aristotle + human |
| **T3** | **Freeze the claim set and the framing (D)** based on T2. If contribution 2 falls, re-scope to contributions 1, 3, 4 plus the application study. | T2, Section I | `CLAIMS_FROZEN.md` | Signed-off claim list | T2 | Human |
| **T4** | Formalise the P1 correspondence: write DRQR-S (D.1) as a Lean function on a reward table, and prove that its boxes form a `DRQRRun` and that its chosen level is at least as narrow as any reference level | `Stage3Assembly.lean` | Lean theorem linking the pseudocode to `drqr_cost_*_level` | `lake build` clean, no `sorry`, axioms checked | — (parallel with T1–T3) | Aristotle / Lean |
| **T5** | Implement the core library (D.2): `label`, schedule, DRQR-S, oracle/reward table, metrics, guard rails, unit tests | D.1, D.2 | `src/`, `tests/` | All tests pass. `label` equals the O(n²) reference on 10⁵ random boxes. Schedule independent of data (test). | T3 | Python |
| **T6** | Implement baselines B0–B5, B4′ and B6-LUCB with documented adaptations | E | `baselines/` | Each baseline passes the correctness tests and false-certification smoke test (except B4, which is expected to fail) | T5 | Python |
| **T7** | Fix the design parameters (ladder, grids, B₀, B_max, MID) and write the pre-registration draft | F.1, F.2, F.15 | `configs/*`, `analysis/preregistration.md` (draft) | Reviewed by a co-author | T6 | Human + Python |
| **T8** | Pilot: 20 instances per regime, 5 repetitions | T7 | pilot logs (kept separate) | All regimes run. No crashes. Guard rails trigger correctly on the negative controls. | T7 | Python |
| **T9** | Compute the sample sizes (F.15). Freeze and tag configs and analysis scripts (pre-registration). | T8 | tagged commit | Tag exists before any full-run output | T8 | Human + Python |
| **T10** | Full experiments in this order: F.7, F.8 (correctness) → F.6 → F.3 → F.4 → F.5 → F.9 → F.10 → F.11 → regime J | T9 | `results/` | All configs complete. Failures logged, not rerun selectively. | T9 | Python |
| **T11** | Statistical analysis exactly as registered, plus labelled exploratory analyses | T10 | `tables/`, `figures/`, `analysis/report.md` | Every row of G evaluated with PASS/FAIL | T10 | Python |
| **T12** | (Optional) Application demonstration: classically simulated small molecules with exact references; calibrated bias bounds and a coverage check | F.12 | `experiments/application/` | Calibration coverage reported. Labelled as classical simulation. | T5 | Python + domain expert |
| **T13** | P1 formalisation: coverage lemma, table-model lemma, B.7 box lemma. Write the theorem ↔ paper map. | H | Lean + `formal/THEOREM_MAP.md` | Build clean | T4 | Aristotle / Lean |
| **T14** | Final novelty audit against the results. Update I. Only then write the abstract and introduction. | T2, T11, T13 | revised Section I; manuscript draft | Every sentence of the abstract maps to a row of I with evidence | T11, T13 | Aristotle + human |
| **T15** | Package the repository (F.16); run `make all` from a clean clone; internal hostile review against J | all | release candidate | Clean-clone rebuild reproduces every number. Every J objection answered in the paper. | T14 | Human + Aristotle |

**Why this order.** Literature and framing (T1–T3) come first because they can change the claim set, and
therefore the baselines and experiments. Formalisation (T4, T13) runs in parallel because it does not
depend on code. Correctness experiments run before cost experiments: a correctness failure invalidates
cost comparisons.

**What the eventual abstract MUST contain (not drafted, per §37).**
1. The problem: fixed-confidence top-k selection when every estimator fidelity is biased, with known bias bounds.
2. The exact certifiability result, with the words "for all admissible biases".
3. The three-state δ-correct certifier and the precise scope of its cost bound (homogeneous ladder).
4. The negative multi-fidelity result.
5. The empirical findings, stated as effect sizes with the regimes where they hold *and* where they do not
   (equal gaps, ties, below the floor).
6. The assumption on which everything rests (valid bias bounds).
7. That quantum chemistry is the motivating application, not a source of quantum advantage.

It must **not** contain: "first", "quantum algorithm", "speed-up", "optimal" (except for the γ = 2 factor
or the feasibility threshold), or any number not in `results/`.

---

## N. BLOCKERS

| # | Blocker | Type | Consequence | Resolution |
|---|---|---|---|---|
| N-1 | Non-arXiv literature not searched (Scholar, IEEE, ACM, Springer, Nature, APS, AIP, operations-research journals). Additional queries to run there: "ranking and selection" + "biased simulation"; "multi-fidelity" + "ranking and selection" + "bias"; "partial identification" + "selection"; "robust best arm" + "bounded bias"; "top-k" + "measurement error" + "sequential". | Evidence gap | Novelty cannot be asserted. Gate C fails. | T1 (needs a human with database access) |
| N-2 | No implementation or experiments | Evidence gap | Gates D–G fail. No empirical claim is possible. | T5–T11 |
| N-3 | Valid bias bounds for real quantum-chemistry estimators are not available in closed form | Scientific | Applying the guarantee to real quantum chemistry is unsupported | Framing D. Optional T12 calibration study. State A-bias prominently. |
| N-4 | Multi-level oracle guarantee is false for DRQR-S | Scientific (negative) | Multi-fidelity efficiency cannot be claimed | Report it. Per-candidate fidelity variants are future research. |
| N-5 | Heterogeneous ladders (per-candidate b, s) have no cost bound | Scientific | G4 is restricted to homogeneous ladders | State the restriction, or treat it as future work |
| N-6 | No lower bound in the all-biased multi-level case | Scientific | "Resource complexity" cannot be claimed as tight | Do not claim it |
| N-7 | ~~P0 assembly over rounds not formal~~. **Resolved in Stage 3** (`Stage3Assembly.lean`). The pseudocode ↔ run-model correspondence (P1) remains. | Formal | — | T4 (optional) |
| N-8 | No manuscript | Writing | Gate H fails | T14 (after the evidence) |

---

## O. EXACT NEXT ACTION

**Run the non-arXiv half of the P0 literature search (task T1).**
* Execute every query of `literature/arxiv_search_log.md`, plus the five additional queries listed in N-1, in
  Google Scholar, IEEE Xplore, ACM Digital Library and Scopus (or Web of Science).
* Log date, query, hit count and screened count per database in `literature/NONARXIV_SEARCH.md`.
* Code every paper that treats top-k selection *or* a setting in which no source is unbiased, in the C.2 format,
  from the full text.

**Why this action.** Its outcome decides whether contribution 2 (the core novelty) survives, and therefore
what is implemented and tested. Every later task depends on it.
