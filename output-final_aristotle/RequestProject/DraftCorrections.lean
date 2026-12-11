import Mathlib
import RequestProject.DecisionRelevance

/-!
# Machine-checked corrections to claims made in the drafts

Each item below either proves a corrected version of a claim in the drafts or exhibits a
concrete counterexample to the claim as written.

1. `ranking_stability`, `ranking_stability_tight`, `figure4_gap_not_sufficient` :
   the margin theorem `|Eᵢ - Eⱼ| > 2ε ⇒ order preserved` is correct and tight, but the
   numerical illustration (gap `0.40 eV`, `ε = 0.2 eV`) does **not** satisfy the strict
   hypothesis: a tie is possible.
2. `qubo_spin_map_sign_flip`, `qubo_to_ising` : writing `H_C = Σ wᵢ Zᵢ + Σ wᵢⱼ Zᵢ Zⱼ` with the
   *same* coefficients as the binary QUBO is wrong (it can even reverse the optimum); the
   correct Ising coefficients are derived.
3. `posterior_variance_can_increase`, `expected_posterior_variance_le` : "Bayesian updating
   reduces uncertainty monotonically, `σₖ₊₁ ≤ σₖ`" is false pathwise; only the *expected*
   posterior variance is non-increasing.
4. `uncertainty_threshold_not_decision_relevant` : the escalation rule `σ(x) > τ` cannot
   coincide with decision relevance for any `τ` — the widest interval may belong to a molecule
   that can never change the decision, while narrow intervals may be the decisive ones.
5. `variance_only_tail_bound_fails` : the inversion bound `P(Ẽᵢ > Ẽⱼ) ≤ exp(-(Eⱼ-Eᵢ)²/(4σ²))`
   does not follow from "independent, zero-mean, variance `σ²`" errors; a sub-Gaussian
   assumption is required.
-/

namespace DRQR

open Finset

/-! ### 1. Ranking stability -/

/-- Correct margin theorem (the drafts' Theorem 5.1). -/
theorem ranking_stability {E₁ E₂ δ₁ δ₂ ε : ℝ} (h₁ : |δ₁| ≤ ε) (h₂ : |δ₂| ≤ ε)
    (hgap : 2 * ε < E₂ - E₁) : E₁ + δ₁ < E₂ + δ₂ := by
  have := (abs_le.1 h₁).2
  have := (abs_le.1 h₂).1
  linarith

/-- The margin `2ε` is tight: if the gap is at most `2ε`, admissible perturbations can
destroy the strict order. -/
theorem ranking_stability_tight {E₁ E₂ ε : ℝ} (h : E₁ ≤ E₂) (hgap : E₂ - E₁ ≤ 2 * ε) :
    ∃ δ₁ δ₂ : ℝ, |δ₁| ≤ ε ∧ |δ₂| ≤ ε ∧ ¬ (E₁ + δ₁ < E₂ + δ₂) := by
  refine ⟨(E₂ - E₁) / 2, -((E₂ - E₁) / 2), ?_, ?_, ?_⟩
  · rw [abs_of_nonneg (by linarith)]; linarith
  · rw [abs_neg, abs_of_nonneg (by linarith)]; linarith
  · intro hlt; linarith

/-- The drafts' Figure 4 (`E₁ = -5.20`, `E₂ = -4.80`, `ε = 0.2`): the gap equals `2ε`, so the
strict hypothesis fails and a tie `Ẽ₁ = Ẽ₂ = -5.0` is attainable. -/
theorem figure4_gap_not_sufficient :
    ¬ (2 * (0.2 : ℝ) < (-4.80) - (-5.20)) ∧
    (-5.20 : ℝ) + 0.2 = (-4.80) + (-0.2) := by
  norm_num

/-! ### 2. QUBO → Ising mapping -/

/-- With `C(z) = z` and the drafts' map `H = Z` under `z = (1 - Z)/2`, the ordering of the two
configurations is **reversed**: the minimizer of `H` is the maximizer of `C`. -/
theorem qubo_spin_map_sign_flip :
    let C : ℝ → ℝ := fun z => z
    let H : ℝ → ℝ := fun Z => Z
    C 0 < C 1 ∧ H (1 - 2 * 1) < H (1 - 2 * 0) := by
  norm_num

/-- Correct QUBO → Ising transformation. For a symmetric coupling matrix `W`, under
`zᵢ = (1 - sᵢ)/2`, the QUBO cost `Σ wᵢ zᵢ + ½ Σᵢ Σⱼ Wᵢⱼ zᵢ zⱼ` equals
`c₀ + Σ hᵢ sᵢ + ½ Σᵢ Σⱼ Jᵢⱼ sᵢ sⱼ` with `Jᵢⱼ = Wᵢⱼ/4`, `hᵢ = -wᵢ/2 - ¼ Σⱼ Wᵢⱼ` and
`c₀ = ½ Σ wᵢ + ⅛ Σᵢ Σⱼ Wᵢⱼ`. -/
theorem qubo_to_ising {n : ℕ} (w : Fin n → ℝ) (W : Fin n → Fin n → ℝ)
    (hW : ∀ i j, W i j = W j i) (s : Fin n → ℝ) :
    ∑ i, w i * ((1 - s i) / 2) + (1 / 2) * ∑ i, ∑ j, W i j * ((1 - s i) / 2) * ((1 - s j) / 2) =
      ((1 / 2) * ∑ i, w i + (1 / 8) * ∑ i, ∑ j, W i j)
      + ∑ i, (-(w i) / 2 - (1 / 4) * ∑ j, W i j) * s i
      + (1 / 2) * ∑ i, ∑ j, (W i j / 4) * s i * s j := by
  have key : ∑ i, ∑ j, W i j * s j = ∑ i, ∑ j, W i j * s i := by
    rw [sum_comm]
    apply sum_congr rfl; intro i _; apply sum_congr rfl; intro j _; rw [hW]
  have h1 : ∑ i, w i * ((1 - s i) / 2) = (1/2) * ∑ i, w i - (1/2) * ∑ i, w i * s i := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib]; apply sum_congr rfl; intro i _; ring
  have h2 : ∑ i, ∑ j, W i j * ((1 - s i) / 2) * ((1 - s j) / 2) =
      (1/4) * ∑ i, ∑ j, W i j - (1/4) * ∑ i, ∑ j, W i j * s i - (1/4) * ∑ i, ∑ j, W i j * s j
        + ∑ i, ∑ j, (W i j / 4) * s i * s j := by
    simp only [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    apply sum_congr rfl; intro i _; apply sum_congr rfl; intro j _; ring
  have h3 : ∑ i, (-(w i) / 2 - (1 / 4) * ∑ j, W i j) * s i =
      -(1/2) * ∑ i, w i * s i - (1/4) * ∑ i, ∑ j, W i j * s i := by
    simp only [mul_sum, ← sum_sub_distrib]
    apply sum_congr rfl; intro i _
    rw [sub_mul, sum_mul]
    have : ∑ j, 1 / 4 * W i j * s i = ∑ j, 1 / 4 * (W i j * s i) :=
      sum_congr rfl (fun j _ => by ring)
    rw [this]; ring
  rw [h1, h2, h3, key]
  ring

/-! ### 3. Bayesian updating and uncertainty -/

/-- Binary parameter with prior `P(θ = 1) = 1/10`; an observation with likelihoods
`P(y | θ = 1) = 9/10`, `P(y | θ = 0) = 1/10` gives posterior `1/2`, and the posterior variance
`1/4` exceeds the prior variance `9/100`. -/
theorem posterior_variance_can_increase :
    let p : ℝ := 1 / 10
    let post : ℝ := p * (9 / 10) / (p * (9 / 10) + (1 - p) * (1 / 10))
    post = 1 / 2 ∧ p * (1 - p) < post * (1 - post) := by
  norm_num

/-- What *is* true: the expected posterior variance of a binary parameter never exceeds the
prior variance. Here the observation takes two values with probabilities `q`, `1 - q`, giving
posteriors `a`, `b` whose average is the prior mean `p`. -/
theorem expected_posterior_variance_le {q a b p : ℝ} (hq0 : 0 ≤ q) (hq1 : q ≤ 1)
    (hp : p = q * a + (1 - q) * b) :
    q * (a * (1 - a)) + (1 - q) * (b * (1 - b)) ≤ p * (1 - p) := by
  subst hp
  have : 0 ≤ q * (1 - q) * (a - b) ^ 2 := by
    have : 0 ≤ q * (1 - q) := mul_nonneg hq0 (by linarith)
    positivity
  nlinarith [this]

/-! ### 4. Uncertainty thresholding is not decision relevance -/

/-- Three molecules, top-1 selection. Molecule 2 has the widest interval `[0, 5]` but is
certainly rejected; molecules 0 (`[9, 10]`) and 1 (`[8.5, 9.5]`) are narrow but ambiguous. -/
noncomputable def exampleBox : Box 3 where
  lo := ![9, 8.5, 0]
  hi := ![10, 9.5, 5]

lemma exampleBox_amb0 : Ambiguous exampleBox 1 0 := by
  refine ⟨?_, ?_⟩
  · unfold CertainIn
    have : univ.filter (fun j : Fin 3 => j ≠ 0 ∧ exampleBox.lo 0 < exampleBox.hi j) = {1} := by
      ext j; fin_cases j <;> simp [exampleBox] <;> norm_num
    rw [this]; simp
  · unfold CertainOut
    have : univ.filter (fun j : Fin 3 => j ≠ 0 ∧ exampleBox.hi 0 < exampleBox.lo j) = ∅ := by
      ext j; fin_cases j <;> norm_num [exampleBox]
    rw [this]; simp

lemma exampleBox_amb1 : Ambiguous exampleBox 1 1 := by
  refine ⟨?_, ?_⟩
  · unfold CertainIn
    have : univ.filter (fun j : Fin 3 => j ≠ 1 ∧ exampleBox.lo 1 < exampleBox.hi j) = {0} := by
      ext j; fin_cases j <;> simp [exampleBox] <;> norm_num
    rw [this]; simp
  · unfold CertainOut
    have : univ.filter (fun j : Fin 3 => j ≠ 1 ∧ exampleBox.hi 1 < exampleBox.lo j) = ∅ := by
      ext j; fin_cases j <;> simp [exampleBox] <;> norm_num
    rw [this]; simp

lemma exampleBox_out2 : CertainOut exampleBox 1 2 := by
  unfold CertainOut
  have : univ.filter (fun j : Fin 3 => j ≠ 2 ∧ exampleBox.hi 2 < exampleBox.lo j) = {0, 1} := by
    ext j; fin_cases j <;> simp [exampleBox] <;> norm_num
  rw [this]; simp

/-- **No uncertainty threshold `τ` selects exactly the decision-relevant molecules.**
In `exampleBox`, for every `τ`, the rule "refine iff interval width `> τ`" disagrees with
"refine iff ambiguous" on some molecule. -/
theorem uncertainty_threshold_not_decision_relevant (τ : ℝ) :
    ¬ (∀ i : Fin 3, (τ < exampleBox.hi i - exampleBox.lo i ↔ Ambiguous exampleBox 1 i)) := by
  intro h
  have h0 := (h 0).2 exampleBox_amb0
  have h2 : ¬ τ < exampleBox.hi 2 - exampleBox.lo 2 := fun hlt => ((h 2).1 hlt).2 exampleBox_out2
  simp [exampleBox] at h0 h2
  norm_num at h0 h2
  linarith

/-! ### 5. The exponential inversion bound needs a sub-Gaussian assumption -/

/-- Three-point error law: values `-a, 0, a` with probabilities `q/2, 1-q, q/2`. -/
noncomputable def errProb (q : ℝ) : Fin 3 → ℝ := ![q / 2, 1 - q, q / 2]
noncomputable def errVal (a : ℝ) : Fin 3 → ℝ := ![-a, 0, a]

/-- With `q = 1/100`, `a = 10` the errors are zero-mean with variance `σ² = 1`. For two
independent such errors and a true gap `Eⱼ - Eᵢ = 9`, the inversion probability
`P(δᵢ - δⱼ > 9)` equals `0.009925`, which exceeds the claimed bound `exp(-9²/(4σ²))`. -/
theorem variance_only_tail_bound_fails :
    let q : ℝ := 1 / 100
    let a : ℝ := 10
    (∑ i, errProb q i = 1) ∧
    (∑ i, errProb q i * errVal a i = 0) ∧
    (∑ i, errProb q i * errVal a i ^ 2 = 1) ∧
    (∑ i, ∑ j, (if 9 < errVal a i - errVal a j then errProb q i * errProb q j else 0)
        = 0.009925) ∧
    Real.exp (-(9 : ℝ) ^ 2 / (4 * 1)) <
      ∑ i, ∑ j, (if 9 < errVal a i - errVal a j then errProb q i * errProb q j else 0) := by
  have hsum : (∑ i : Fin 3, ∑ j : Fin 3,
      (if (9 : ℝ) < errVal 10 i - errVal 10 j then errProb (1/100) i * errProb (1/100) j
        else 0)) = 0.009925 := by
    simp [Fin.sum_univ_three, errProb, errVal]
    norm_num
  refine ⟨?_, ?_, ?_, hsum, ?_⟩
  · simp [Fin.sum_univ_three, errProb]; norm_num
  · simp [Fin.sum_univ_three, errProb, errVal]
  · simp [Fin.sum_univ_three, errProb, errVal]; norm_num
  · show Real.exp (-(9 : ℝ) ^ 2 / (4 * 1)) < _
    rw [hsum]
    have h1 : (81 / 16 : ℝ) + 1 ≤ Real.exp (81 / 16) := Real.add_one_le_exp _
    have h4 : Real.exp (81 / 4) = Real.exp (81 / 16) ^ 4 := by
      rw [← Real.exp_nat_mul]; norm_num
    have hbig : (1300 : ℝ) < Real.exp (81 / 4) := by
      rw [h4]
      have : (97 / 16 : ℝ) ^ 4 ≤ Real.exp (81 / 16) ^ 4 :=
        pow_le_pow_left₀ (by norm_num) (by linarith) 4
      norm_num at this ⊢
      linarith
    have : Real.exp (-(9 : ℝ) ^ 2 / (4 * 1)) = (Real.exp (81 / 4))⁻¹ := by
      rw [← Real.exp_neg]; norm_num
    rw [this]
    rw [inv_lt_comm₀ (Real.exp_pos _) (by norm_num)]
    norm_num
    linarith

end DRQR
