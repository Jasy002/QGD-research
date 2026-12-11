module

public import Mathlib
public import RequestProject.Guarantee
public import RequestProject.FidelityLadder

/-!
# Audit findings on the DRQR formalization

Machine-checked results produced during the pre-submission audit (see `Q1_AUDIT.md`).
They sharpen, qualify or complete the earlier results in `DecisionRelevance.lean`,
`FidelityLadder.lean` and `Guarantee.lean`.

Limitations of the decision layer:

* `boundary_tie_always_ambiguous` : if two molecules are exactly tied at the selection boundary
  and every interval has positive width around the true value, the tied molecule is ambiguous.
  Exact certification therefore **never terminates** on boundary ties with finite-shot intervals.
* `ambiguous_not_canFlip_joint` : `canFlip_iff_ambiguous` depends on the evidence being a
  product of intervals (a box). With joint evidence, such as a paired-difference estimate
  from shared systematic bias, a molecule can be box-ambiguous but unable to flip the decision.
* `illformed_box_contradictory_certificates` : if the intersected intervals become empty
  (miscalibrated bias or a failed confidence event), a molecule can be certified both "in" and
  "out". Empty intersections must be treated as an alarm.

Monotonicity, precision and cost:

* `width_shrink_not_refinement` : narrower intervals that are not nested can turn a settled
  molecule back into an ambiguous one. `ambiguous_mono` needs nesting, not just smaller width.
* `halfWidth_antitone_shots` : at a fixed level, the confidence half-width is non-increasing in
  the shot count.
* `higher_fidelity_not_narrower` : a lower-bias level can still give a *wider* interval at the
  same shot count.
* `minShots_unbounded_near_floor` : near-ties are arbitrarily expensive. As the gap approaches
  the bias floor, the minimal shot count grows without bound.
* `adaptive_eq_uniform_of_equal_gaps` : if all gaps are equal, gap-matched allocation saves
  nothing.

Stopping:

* `false_certification_le_tsum`, `false_certification_anytime` : a version of the
  false-certification bound over a countably infinite sequence of evaluations. This is the
  statement actually needed for an unbounded, adaptively stopped procedure.
* `eps_stop_sandwich`, `eps_stop_can_select_all` : what the ε-tolerant stopping rule does and
  does not guarantee. The output contains the exact top-k and lies inside the ε-top-k, but its
  size is not controlled.

QUBO → Ising:

* `qubo_to_ising_upper` : QUBO → Ising coefficients re-derived for the upper-triangular
  convention `Σ_{i<j} b_ij z_i z_j`.
-/

@[expose] public section

namespace DRQR

open Finset MeasureTheory

variable {n : ℕ}

/-! ### Ties -/

/-- **Exact boundary ties are never certified.** Suppose molecule `i` sits exactly at position
`k` (`k - 1` molecules strictly above it), another molecule `j` has exactly the same true score,
and every interval contains its true value in its interior (as any finite-shot confidence
interval does). Then `i` is ambiguous, so the exact stopping rule `A = ∅` is never reached. -/
theorem boundary_tie_always_ambiguous {B : Box n} {μ : Fin n → ℝ}
    (hint : ∀ l, B.lo l < μ l ∧ μ l < B.hi l) {k : ℕ} {i j : Fin n} (hij : j ≠ i)
    (htie : μ j = μ i) (hrank : (univ.filter (fun l => μ i < μ l)).card + 1 = k) :
    Ambiguous B k i := by
  refine ⟨?_, ?_⟩
  · unfold CertainIn
    rw [not_lt, ← hrank]
    have hj : j ∉ univ.filter (fun l => μ i < μ l) := by simp [htie]
    rw [← card_insert_of_notMem hj]
    apply card_le_card
    intro l hl
    simp only [mem_insert, mem_filter, mem_univ, true_and] at hl ⊢
    rcases hl with rfl | hl
    · exact ⟨hij, by linarith [(hint i).1, (hint l).2]⟩
    · refine ⟨fun h => by subst h; exact lt_irrefl _ hl, ?_⟩
      linarith [(hint i).1, (hint l).2]
  · unfold CertainOut
    rw [not_le]
    have : (univ.filter (fun l => l ≠ i ∧ B.hi i < B.lo l)).card ≤
        (univ.filter (fun l => μ i < μ l)).card := by
      apply card_le_card
      intro l hl
      simp only [mem_filter, mem_univ, true_and] at hl ⊢
      linarith [(hint i).2, (hint l).1, hl.2]
    omega

/-! ### Joint (non-box) evidence -/

/-- The box `[0,1] × [0,1]` for two molecules. -/
def jointBox : Box 2 := ⟨fun _ => 0, fun _ => 1⟩

/-- **The characterization needs box-shaped evidence.** Two molecules, top-1. The marginal
intervals are both `[0,1]`, so molecule `0` is ambiguous. But suppose a paired estimate (for
example, a difference measured with the same active space, so that the systematic bias cancels)
also shows `μ 0 ≥ μ 1 + 1/10`. Then no score vector compatible with all the evidence rejects
molecule `0`: it is box-ambiguous but cannot flip the decision. -/
theorem ambiguous_not_canFlip_joint :
    Ambiguous jointBox 1 0 ∧
    ¬ ∃ μ μ' : Fin 2 → ℝ,
        (Consistent jointBox μ ∧ μ 1 + 1 / 10 ≤ μ 0) ∧
        (Consistent jointBox μ' ∧ μ' 1 + 1 / 10 ≤ μ' 0) ∧
        InTopK 1 μ 0 ∧ ¬ InTopK 1 μ' 0 := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · unfold CertainIn
    have : univ.filter (fun j : Fin 2 => j ≠ 0 ∧ jointBox.lo 0 < jointBox.hi j) = {1} := by
      ext j; fin_cases j <;> simp [jointBox]
    rw [this]; simp
  · unfold CertainOut
    have : univ.filter (fun j : Fin 2 => j ≠ 0 ∧ jointBox.hi 0 < jointBox.lo j) = ∅ := by
      ext j; fin_cases j <;> simp [jointBox]
    rw [this]; simp
  · rintro ⟨μ, μ', -, ⟨-, h'⟩, -, hout⟩
    apply hout
    unfold InTopK
    have : univ.filter (fun j : Fin 2 => μ' 0 < μ' j) = ∅ := by
      ext j; fin_cases j
      · simp
      · simp only [mem_filter, mem_univ, true_and, Finset.notMem_empty, iff_false, not_lt]
        show μ' 1 ≤ μ' 0
        linarith
    rw [this]; simp

/-- **Empty intersections produce contradictory certificates.** If intersected intervals
become empty (here molecule `0` has `lo = 5 > hi = 0`), molecule `0` is simultaneously
certified "in" and "out" of the top-1. -/
theorem illformed_box_contradictory_certificates :
    let B : Box 2 := ⟨![5, 1], ![0, 2]⟩
    CertainIn B 1 0 ∧ CertainOut B 1 0 := by
  intro B
  refine ⟨?_, ?_⟩
  · unfold CertainIn
    have : univ.filter (fun j : Fin 2 => j ≠ 0 ∧ B.lo 0 < B.hi j) = ∅ := by
      ext j; fin_cases j <;> norm_num [B]
    rw [this]; simp
  · unfold CertainOut
    have : univ.filter (fun j : Fin 2 => j ≠ 0 ∧ B.hi 0 < B.lo j) = {1} := by
      ext j; fin_cases j <;> simp [B]
    rw [this]; simp

/-! ### Monotonicity: what is and is not monotone -/

/-- **Smaller width is not refinement.** Replacing each interval by a narrower one that is not
nested inside the old one can make a settled molecule ambiguous again. Before: molecule `0` is
certainly out of the top-1. After (both intervals narrower): molecule `0` is ambiguous. -/
theorem width_shrink_not_refinement :
    let B : Box 2 := ⟨![0, 2], ![1, 3]⟩
    let B' : Box 2 := ⟨![1 / 2, 6 / 5], ![7 / 5, 13 / 10]⟩
    (∀ i, B'.hi i - B'.lo i < B.hi i - B.lo i) ∧ ¬ Ambiguous B 1 0 ∧ Ambiguous B' 1 0 := by
  intro B B'
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro i; fin_cases i <;> simp [B, B'] <;> norm_num
  · rintro ⟨-, hout⟩
    apply hout
    unfold CertainOut
    have : univ.filter (fun j : Fin 2 => j ≠ 0 ∧ B.hi 0 < B.lo j) = {1} := by
      ext j; fin_cases j <;> norm_num [B]
    rw [this]; simp
  · unfold CertainIn
    have : univ.filter (fun j : Fin 2 => j ≠ 0 ∧ B'.lo 0 < B'.hi j) = {1} := by
      ext j; fin_cases j <;> norm_num [B']
    rw [this]; simp
  · unfold CertainOut
    have : univ.filter (fun j : Fin 2 => j ≠ 0 ∧ B'.hi 0 < B'.lo j) = ∅ := by
      ext j; fin_cases j <;> norm_num [B']
    rw [this]; simp

/-- At a fixed fidelity level, the half-width is non-increasing in the number of shots. -/
theorem halfWidth_antitone_shots (L : Level) (hs : 0 ≤ L.s) {κ N N' : ℝ} (hκ : 0 ≤ κ)
    (hN : 0 < N) (hNN' : N ≤ N') : halfWidth L κ N' ≤ halfWidth L κ N := by
  unfold halfWidth
  have : Real.sqrt (κ / N') ≤ Real.sqrt (κ / N) :=
    Real.sqrt_le_sqrt (div_le_div_of_nonneg_left hκ hN hNN')
  nlinarith

/-- **Lower bias does not imply a narrower interval.** Level `L₂` has half the bias of `L₁` but
three times its per-shot scale. With `κ = 1` and `N = 100` shots, the half-widths are `0.2`
for `L₁` and `0.35` for `L₂`. -/
theorem higher_fidelity_not_narrower :
    let L₁ : Level := ⟨1 / 10, 1, 1⟩
    let L₂ : Level := ⟨1 / 20, 3, 1⟩
    L₂.b < L₁.b ∧ halfWidth L₁ 1 100 < halfWidth L₂ 1 100 := by
  intro L₁ L₂
  have h : Real.sqrt ((1 : ℝ) / 100) = 1 / 10 := by
    rw [show (1 : ℝ) / 100 = (1 / 10) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  refine ⟨by norm_num [L₁, L₂], ?_⟩
  simp only [halfWidth, L₁, L₂, h]
  norm_num

/-! ### Near ties and the cost of adaptivity -/

/-- **Near ties are arbitrarily expensive.** For any `M`, some admissible gap (just above the
bias floor `2b`) requires more than `M` shots. -/
theorem minShots_unbounded_near_floor (L : Level) (hs : 0 < L.s) {κ : ℝ} (hκ : 0 < κ)
    (M : ℕ) : ∃ Δ, Admissible L Δ ∧ M < minShots L κ Δ := by
  set η : ℝ := L.s * Real.sqrt κ / (M + 1) with hη
  have hsq : 0 < Real.sqrt κ := Real.sqrt_pos.2 hκ
  have hηpos : 0 < η := by positivity
  refine ⟨2 * (L.b + η), by unfold Admissible; linarith, ?_⟩
  have hT : shotThreshold L κ (2 * (L.b + η)) = ((M : ℝ) + 1) ^ 2 := by
    unfold shotThreshold
    have h1 : 2 * (L.b + η) / 2 - L.b = η := by ring
    rw [h1, hη, div_pow, mul_pow, Real.sq_sqrt hκ.le]
    field_simp
  unfold minShots
  rw [hT, Nat.lt_succ_iff]
  apply Nat.le_floor
  nlinarith

/-- **No saving without gap heterogeneity.** If every molecule has the same gap, gap-matched
allocation costs exactly as much as uniform allocation. -/
theorem adaptive_eq_uniform_of_equal_gaps (L : Level) {κ Δ₀ : ℝ} (Δ : Fin n → ℝ)
    (hΔ : ∀ i, Δ i = Δ₀) :
    ∑ i, levelCost L κ (Δ i) = n * levelCost L κ Δ₀ := by
  simp [hΔ]

/-! ### Stopping over an unbounded number of rounds -/

/-- **False-certification bound, countable version.** Evaluations are indexed by `r : ℕ` with
no bound on their number. `Good r` is the event that the `r`-th interval (if the `r`-th
evaluation happens) covers the true score. It must be defined for *every* `r`, including
rounds never reached. -/
theorem false_certification_le_tsum {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω)
    (B : Ω → Box n) (μ : Fin n → ℝ) (k : ℕ) (Good : ℕ → Set Ω) (δ : ℕ → ENNReal)
    (hδ : ∀ r, P (Good r)ᶜ ≤ δ r)
    (hcov : ∀ ω, (∀ r, ω ∈ Good r) → Consistent (B ω) μ) :
    P {ω | (∀ i, ¬ Ambiguous (B ω) k i) ∧ ∃ i, ¬ (InTopK k μ i ↔ CertainIn (B ω) k i)}
      ≤ ∑' r, δ r := by
  have hsub : {ω | (∀ i, ¬ Ambiguous (B ω) k i) ∧ ∃ i, ¬ (InTopK k μ i ↔ CertainIn (B ω) k i)}
      ⊆ ⋃ r, (Good r)ᶜ := by
    intro ω ⟨hstop, i, hwrong⟩
    by_contra hnot
    simp only [Set.mem_iUnion, Set.mem_compl_iff, not_exists, not_not] at hnot
    exact hwrong (decision_certified hstop (hcov ω hnot) i)
  calc P _ ≤ P (⋃ r, (Good r)ᶜ) := measure_mono hsub
    _ ≤ ∑' r, P (Good r)ᶜ := measure_iUnion_le _
    _ ≤ ∑' r, δ r := ENNReal.tsum_le_tsum hδ

/-- **Anytime false-certification guarantee.** With per-round risk `d / ((r+1)(r+2))`, the
probability of ever stopping with a wrong certified selection is at most `d`, however many
rounds are run and however the stopping time is chosen. -/
theorem false_certification_anytime {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω)
    (B : Ω → Box n) (μ : Fin n → ℝ) (k : ℕ) (Good : ℕ → Set Ω) {d : ℝ} (hd : 0 ≤ d)
    (hδ : ∀ r : ℕ, P (Good r)ᶜ ≤ ENNReal.ofReal (d / ((r + 1) * (r + 2))))
    (hcov : ∀ ω, (∀ r, ω ∈ Good r) → Consistent (B ω) μ) :
    P {ω | (∀ i, ¬ Ambiguous (B ω) k i) ∧ ∃ i, ¬ (InTopK k μ i ↔ CertainIn (B ω) k i)}
      ≤ ENNReal.ofReal d := by
  refine (false_certification_le_tsum P B μ k Good _ hδ hcov).trans ?_
  refine ENNReal.tsum_le_of_sum_range_le (fun T => ?_)
  rw [← ENNReal.ofReal_sum_of_nonneg (fun r _ => by positivity)]
  exact ENNReal.ofReal_le_ofReal (anytime_budget_le hd T)

/-! ### The ε-tolerant stopping rule -/

/-- **What ε-stopping guarantees.** If every molecule is either certainly out or ε-certified
in, then (on valid evidence) the ε-certified set contains the exact top-`k` and lies inside the
ε-tolerant top-`k`. -/
theorem eps_stop_sandwich {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ) {k : ℕ} {ε : ℝ}
    (hε : 0 ≤ ε) (hstop : ∀ i, CertainOut B k i ∨ CertainInTol B k ε i) (i : Fin n) :
    (InTopK k μ i → CertainInTol B k ε i) ∧ (CertainInTol B k ε i → InTopKTol k ε μ i) := by
  refine ⟨fun h => ?_, certainInTol_sound hμ hε⟩
  rcases hstop i with ho | hi
  · exact absurd h (certainOut_sound hμ ho)
  · exact hi

/-- **What ε-stopping does not guarantee: the size of the output.** If all intervals are
`[0, 1/2]` and `ε = 1`, every molecule is ε-certified for top-`k`, for every `k ≥ 1` and
every `n`. The certified set can therefore contain all `n` molecules. -/
theorem eps_stop_can_select_all (k : ℕ) (hk : 0 < k) (i : Fin n) :
    CertainInTol (⟨fun _ => 0, fun _ => 1 / 2⟩ : Box n) k 1 i := by
  unfold CertainInTol
  have : univ.filter (fun j : Fin n => j ≠ i ∧ (0 : ℝ) + 1 < 1 / 2) = ∅ := by
    ext j; simp only [mem_filter, mem_univ, true_and, Finset.notMem_empty, iff_false]
    norm_num
  simp only at this ⊢
  rw [this]; simpa using hk

/-! ### QUBO → Ising, upper-triangular convention -/

/-- **QUBO → Ising re-derived for `f(z) = Σᵢ aᵢ zᵢ + Σ_{i<j} bᵢⱼ zᵢ zⱼ`** under
`zᵢ = (1 - sᵢ)/2`:
`Jᵢⱼ = bᵢⱼ / 4` (for `i < j`), `hᵢ = -aᵢ/2 - ¼ Σ_{j ≠ i} b_{min(i,j),max(i,j)}`,
`c₀ = ½ Σ aᵢ + ¼ Σ_{i<j} bᵢⱼ`. -/
theorem qubo_to_ising_upper (a : Fin n → ℝ) (b : Fin n → Fin n → ℝ) (s : Fin n → ℝ) :
    ∑ i, a i * ((1 - s i) / 2) +
      ∑ i, ∑ j, (if i < j then b i j else 0) * ((1 - s i) / 2) * ((1 - s j) / 2) =
    ((1 / 2) * ∑ i, a i + (1 / 4) * ∑ i, ∑ j, (if i < j then b i j else 0))
    + ∑ i, (-(a i) / 2 - (1 / 4) * ∑ j, ((if i < j then b i j else 0) +
        (if j < i then b j i else 0))) * s i
    + ∑ i, ∑ j, ((if i < j then b i j else 0) / 4) * s i * s j := by
  set c : Fin n → Fin n → ℝ := fun i j => if i < j then b i j else 0 with hc
  have key : ∑ i, ∑ j, c i j * s j = ∑ i, ∑ j, (if j < i then b j i else 0) * s i := by
    rw [sum_comm]
  have h1 : ∑ i, a i * ((1 - s i) / 2) = (1/2) * ∑ i, a i - (1/2) * ∑ i, a i * s i := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib]; apply sum_congr rfl; intro i _; ring
  have h2 : ∑ i, ∑ j, c i j * ((1 - s i) / 2) * ((1 - s j) / 2) =
      (1/4) * ∑ i, ∑ j, c i j - (1/4) * ∑ i, ∑ j, c i j * s i - (1/4) * ∑ i, ∑ j, c i j * s j
        + ∑ i, ∑ j, (c i j / 4) * s i * s j := by
    simp only [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    apply sum_congr rfl; intro i _; apply sum_congr rfl; intro j _; ring
  have h3 : ∑ i, (-(a i) / 2 - (1 / 4) * ∑ j, (c i j + (if j < i then b j i else 0))) * s i =
      -(1/2) * ∑ i, a i * s i - (1/4) * ∑ i, ∑ j, c i j * s i
        - (1/4) * ∑ i, ∑ j, (if j < i then b j i else 0) * s i := by
    simp only [mul_sum, ← sum_sub_distrib]
    apply sum_congr rfl; intro i _
    have hsplit : (∑ j, 1 / 4 * (c i j + (if j < i then b j i else 0))) * s i =
        ∑ j, 1 / 4 * (c i j * s i) + ∑ j, 1 / 4 * ((if j < i then b j i else 0) * s i) := by
      rw [sum_mul, ← sum_add_distrib]; apply sum_congr rfl; intro j _; ring
    rw [sub_mul, hsplit]; ring
  rw [h1, h2, h3, key]
  ring

end DRQR

end
