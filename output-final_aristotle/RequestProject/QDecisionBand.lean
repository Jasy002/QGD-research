module

public import Mathlib

/-!
# Decision-conditioned quantum necessity: the quantum-decidable band

Core mathematics of the research blueprint in
`analysis/BREAKTHROUGH/BREAKTHROUGH_RESEARCH_BLUEPRINT.md` (Section K).

A molecular decision is the sign of a true energy difference `Δ` (for example
`E(high spin) - E(low spin)`, or `E(isomer A) - E(isomer B)`).

* The classical certifier returns an estimate `c` with calibrated half-width `u`
  (`|Δ - c| ≤ u` on its coverage event).
* The quantum model (exact active-space gap plus classical corrections) has value `g`,
  and its calibrated systematic floor is `b` (`|Δ - g| ≤ b` on the floor event).
* A phase-estimation run returns `gh` with half-width `w` (`|g - gh| ≤ w` on its
  coverage event).

Results:
* `sign_determined_iff` : exact knowledge of `g` determines the sign of `Δ`
  for every admissible truth iff `b < |g|` (sufficiency and converse of the floor).
* `stop_rule_sound` : the stopping rule `|gh| > b + w` never certifies a wrong sign.
* `stop_rule_fires` : the rule is guaranteed to fire once `2 w < |g| - b`.
* `heisenberg_time_suffices`, `sampling_shots_suffice` : the resulting cost laws
  `T > 2κ/(|g|-b)` (phase-estimation type) and `N > 4σ²/(|g|-b)²` (sampling type).
* `chemAcc_not_sufficient`, `chemAcc_not_necessary` : a uniform precision target
  is neither sufficient nor necessary for a decision.
* `band_trichotomy` : every decision is classically certified, quantum-decidable,
  or quantum-futile, and exactly one of these.
* `wrong_decision_prob_le` : the error of the combined procedure is at most
  `αC + αB + αQ` (union bound over the three coverage events).
-/

@[expose] public section

namespace QDB

open MeasureTheory

/-- Exact knowledge of the quantum-model value `g`, with systematic floor `b`,
determines the sign of every admissible truth `Δ` (with `|Δ - g| ≤ b`) iff `b < |g|`. -/
theorem sign_determined_iff (g b : ℝ) (hb : 0 ≤ b) :
    ((∀ Δ : ℝ, |Δ - g| ≤ b → 0 < Δ) ∨ (∀ Δ : ℝ, |Δ - g| ≤ b → Δ < 0)) ↔ b < |g| := by
  constructor
  · rintro (h | h)
    · have := h (g - b) (by rw [show g - b - g = -b by ring, abs_neg, abs_of_nonneg hb])
      exact lt_of_lt_of_le (by linarith) (le_abs_self g)
    · have := h (g + b) (by rw [show g + b - g = b by ring, abs_of_nonneg hb])
      exact lt_of_lt_of_le (by linarith) (neg_le_abs g)
  · intro h
    rcases le_or_gt 0 g with hg | hg
    · rw [abs_of_nonneg hg] at h
      left
      intro Δ hΔ
      linarith [neg_abs_le (Δ - g)]
    · rw [abs_of_neg hg] at h
      right
      intro Δ hΔ
      linarith [le_abs_self (Δ - g)]

/-- Soundness of the stopping rule: on the floor event and the phase-estimation coverage
event, if `|gh| > b + w` then the certified sign `sign gh` is the sign of the truth. -/
theorem stop_rule_sound (Δ g gh b w : ℝ) (hfloor : |Δ - g| ≤ b) (hcov : |g - gh| ≤ w)
    (hstop : b + w < |gh|) : (0 < gh ∧ 0 < Δ) ∨ (gh < 0 ∧ Δ < 0) := by
  rcases le_or_gt 0 gh with h | h
  · rw [abs_of_nonneg h] at hstop
    left
    refine ⟨by linarith [abs_nonneg (Δ - g), abs_nonneg (g - gh)], ?_⟩
    linarith [neg_abs_le (Δ - g), neg_abs_le (g - gh)]
  · rw [abs_of_neg h] at hstop
    right
    exact ⟨h, by linarith [le_abs_self (Δ - g), le_abs_self (g - gh)]⟩

/-- The stopping rule is guaranteed to fire once the half-width is below half of the
excess margin `|g| - b`. -/
theorem stop_rule_fires (g gh b w : ℝ) (hcov : |g - gh| ≤ w) (hw : 2 * w < |g| - b) :
    b + w < |gh| := by
  have := abs_sub_abs_le_abs_sub g gh
  linarith

/-- Phase-estimation-type cost law: with half-width `κ / T`, every evolution time
`T > 2κ / (|g| - b)` makes the rule fire (when `b < |g|`). -/
theorem heisenberg_time_suffices (g gh b κ T : ℝ) (hκ : 0 < κ) (hband : b < |g|)
    (hT : 2 * κ / (|g| - b) < T) (hcov : |g - gh| ≤ κ / T) : b + κ / T < |gh| := by
  have hm : 0 < |g| - b := by linarith
  have hT0 : 0 < T := lt_trans (by positivity) hT
  apply stop_rule_fires g gh b (κ / T) hcov
  rw [div_lt_iff₀ hm] at hT
  rw [mul_div_assoc', div_lt_iff₀ hT0]
  linarith

/-- Sampling-type cost law: with half-width `σ / √N`, every shot count
`N > 4σ² / (|g| - b)²` makes the rule fire (when `b < |g|`). -/
theorem sampling_shots_suffice (g gh b σ N : ℝ) (hσ : 0 < σ) (hband : b < |g|)
    (hN : 4 * σ ^ 2 / (|g| - b) ^ 2 < N) (hcov : |g - gh| ≤ σ / Real.sqrt N) :
    b + σ / Real.sqrt N < |gh| := by
  have hm : 0 < |g| - b := by linarith
  have hN0 : 0 < N := lt_trans (by positivity) hN
  have hs : 0 < Real.sqrt N := Real.sqrt_pos.mpr hN0
  apply stop_rule_fires g gh b _ hcov
  rw [div_lt_iff₀ (by positivity)] at hN
  have h2 : (2 * σ) ^ 2 < ((|g| - b) * Real.sqrt N) ^ 2 := by
    rw [mul_pow, mul_pow, Real.sq_sqrt hN0.le]; nlinarith
  have h3 : 2 * σ < (|g| - b) * Real.sqrt N :=
    lt_of_pow_lt_pow_left₀ 2 (by positivity) h2
  rw [mul_div_assoc', div_lt_iff₀ hs]
  linarith

/-- A uniform precision target `ε` (e.g. chemical accuracy) is not sufficient:
whenever `|g| ≤ b + ε`, there is an estimate inside the `ε`-window for which the
stopping rule cannot fire. -/
theorem chemAcc_not_sufficient (g b ε : ℝ) (hε : 0 ≤ ε) (hgap : |g| ≤ b + ε) :
    ∃ gh : ℝ, |g - gh| ≤ ε ∧ ¬ (b + ε < |gh|) := by
  refine ⟨g, by simp [hε], ?_⟩
  intro h
  have : b + ε < b + ε := lt_of_lt_of_le h (by simpa using hgap)
  exact lt_irrefl _ this

/-- A uniform precision target `ε` is not necessary: if `b + 2w < |g|`, a coarser
half-width `w` (possibly much larger than `ε`) already certifies the decision. -/
theorem chemAcc_not_necessary (g gh b w : ℝ) (hcov : |g - gh| ≤ w) (hw : b + 2 * w < |g|) :
    b + w < |gh| :=
  stop_rule_fires g gh b w hcov (by linarith)

/-- The three regimes of a decision with classical estimate `c`, classical half-width `u`,
quantum-model value `g` and floor `b`. -/
inductive Regime
  | classicallyCertified
  | quantumDecidable
  | quantumFutile
  deriving DecidableEq

/-- Classification of a decision into one of the three regimes. -/
noncomputable def regime (c u g b : ℝ) : Regime :=
  if u < |c| then .classicallyCertified
  else if b < |g| then .quantumDecidable
  else .quantumFutile

/-- Every decision lies in exactly one regime, characterised by the defining inequalities. -/
theorem band_trichotomy (c u g b : ℝ) :
    (regime c u g b = .classicallyCertified ↔ u < |c|) ∧
    (regime c u g b = .quantumDecidable ↔ |c| ≤ u ∧ b < |g|) ∧
    (regime c u g b = .quantumFutile ↔ |c| ≤ u ∧ |g| ≤ b) := by
  unfold regime
  refine ⟨?_, ?_, ?_⟩ <;> split_ifs with h1 h2 <;> simp_all [not_lt.mpr]

/-- Combined error bound. If a wrong certificate can only occur when the classical
coverage event, the floor event or the quantum coverage event fails, the probability
of a wrong certificate is at most `αC + αB + αQ`. -/
theorem wrong_decision_prob_le {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω)
    (wrong missC missB missQ : Set Ω) (hsub : wrong ⊆ missC ∪ missB ∪ missQ)
    (αC αB αQ : ENNReal) (hC : P missC ≤ αC) (hB : P missB ≤ αB) (hQ : P missQ ≤ αQ) :
    P wrong ≤ αC + αB + αQ := by
  calc P wrong ≤ P (missC ∪ missB ∪ missQ) := measure_mono hsub
    _ ≤ P (missC ∪ missB) + P missQ := measure_union_le _ _
    _ ≤ P missC + P missB + P missQ := by gcongr; exact measure_union_le _ _
    _ ≤ αC + αB + αQ := by gcongr

end QDB
