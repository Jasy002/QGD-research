module

public import Mathlib
public import RequestProject.DecisionRelevance

/-!
# Decision-relevant quantum refinement: probabilistic guarantee

The adaptive procedure evaluates molecules (classically and at various quantum fidelity
levels) and intersects the resulting confidence intervals. Each individual evaluation `r`
comes with a confidence event `Good r` (its interval contains the true value) of failure
probability at most `δ r`.

* `false_certification_le` : the probability that the procedure stops with a certified
  selection that is wrong is at most `∑ r, δ r` (no matter how adaptively the evaluations
  were chosen, provided every interval it used is covered by one of the events).
* `anytime_budget_sum` / `anytime_budget_le` : the split `δ_t = δ / ((t+1)(t+2))` of a total
  risk budget `δ` over an unbounded number of rounds sums to `δ (1 - 1/(T+1)) ≤ δ`, so the
  guarantee holds uniformly over the (random) stopping time.
-/

@[expose] public section

namespace DRQR

open MeasureTheory Finset

/-- Risk-budget split for an unbounded number of refinement rounds. -/
theorem anytime_budget_sum (δ : ℝ) (T : ℕ) :
    ∑ t ∈ range T, δ / ((t + 1) * (t + 2)) = δ * (1 - 1 / (T + 1)) := by
  induction T with
  | zero => simp
  | succ T ih =>
    rw [sum_range_succ, ih]
    push_cast
    field_simp
    ring

theorem anytime_budget_le {δ : ℝ} (hδ : 0 ≤ δ) (T : ℕ) :
    ∑ t ∈ range T, δ / ((t + 1) * (t + 2)) ≤ δ := by
  rw [anytime_budget_sum]
  have : 0 ≤ 1 / ((T : ℝ) + 1) := by positivity
  nlinarith

/-- **False-certification bound.** Let `B ω` be the evidence held when the procedure stops.
Suppose that whenever all confidence events `Good r` (`r ∈ R`) occur, the true scores `μ`
are compatible with `B ω`. Then the probability of stopping with *no ambiguous molecule* but a
*wrong* certified selection is at most `∑ r ∈ R, δ r`. -/
theorem false_certification_le {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω)
    {n : ℕ} (B : Ω → Box n) (μ : Fin n → ℝ) (k : ℕ)
    {ι : Type*} (R : Finset ι) (Good : ι → Set Ω) (δ : ι → ENNReal)
    (hδ : ∀ r ∈ R, P (Good r)ᶜ ≤ δ r)
    (hcov : ∀ ω, (∀ r ∈ R, ω ∈ Good r) → Consistent (B ω) μ) :
    P {ω | (∀ i, ¬ Ambiguous (B ω) k i) ∧ ∃ i, ¬ (InTopK k μ i ↔ CertainIn (B ω) k i)}
      ≤ ∑ r ∈ R, δ r := by
  have hsub : {ω | (∀ i, ¬ Ambiguous (B ω) k i) ∧ ∃ i, ¬ (InTopK k μ i ↔ CertainIn (B ω) k i)}
      ⊆ ⋃ r ∈ R, (Good r)ᶜ := by
    intro ω ⟨hstop, i, hwrong⟩
    by_contra hnot
    simp only [Set.mem_iUnion, Set.mem_compl_iff, not_exists, not_not] at hnot
    exact hwrong (decision_certified hstop (hcov ω hnot) i)
  calc P _ ≤ P (⋃ r ∈ R, (Good r)ᶜ) := measure_mono hsub
    _ ≤ ∑ r ∈ R, P (Good r)ᶜ := measure_biUnion_finset_le R _
    _ ≤ ∑ r ∈ R, δ r := sum_le_sum hδ

end DRQR

end
