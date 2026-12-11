module

public import Mathlib

/-!
# Decision-relevant quantum refinement: the fidelity ladder

Quantum refinement is available at several *fidelity levels* (e.g. increasing active-space
size, ansatz depth, error-mitigation strength, or hardware platform). A level is modelled by

* `b` : a bound on its **systematic bias** (active-space truncation, ansatz expressivity,
  residual noise bias after mitigation). This does **not** decrease with more shots;
* `s` : its per-shot statistical scale (sub-Gaussian proxy of one measurement round);
* `c` : its cost per shot (or per circuit repetition).

With `N` shots and confidence parameter `κ` (for sub-Gaussian noise, `κ = 2 log (2/δ)`),
the resulting confidence interval has half-width `b + s * sqrt (κ / N)`.

Main results:

* `level_cannot_resolve` : a level whose bias floor satisfies `Δ ≤ 2b` can never resolve a
  decision gap `Δ`, whatever the number of shots (the drafts' "more shots improve ranking
  reliability" is false in the presence of bias).
* `resolves_iff` : exact characterization of the shot counts that resolve a gap `Δ`.
* `resolves_iff_minShots` : `minShots` is exactly the minimal number of shots.
* `minShots_antitone` : molecules with larger decision gaps need fewer shots.
* `cheapest_level_optimal` : the cheapest admissible level, run for `minShots`, is optimal
  among all (level, shot count) pairs that resolve the gap.
* `adaptive_le_uniform` : allocating per-molecule shot counts matched to the molecule's gap
  never costs more than uniform allocation calibrated to the smallest gap.
-/

@[expose] public section

namespace DRQR

open Finset

/-- A quantum fidelity level. -/
structure Level where
  /-- systematic bias bound -/
  b : ℝ
  /-- per-shot statistical scale -/
  s : ℝ
  /-- cost per shot -/
  c : ℝ

/-- Confidence half-width after `N` shots. -/
noncomputable def halfWidth (L : Level) (κ N : ℝ) : ℝ := L.b + L.s * Real.sqrt (κ / N)

/-- Real-valued shot threshold for resolving a gap `Δ` at level `L`. -/
noncomputable def shotThreshold (L : Level) (κ Δ : ℝ) : ℝ := κ * L.s ^ 2 / (Δ / 2 - L.b) ^ 2

/-- Minimal integer number of shots for resolving a gap `Δ` at level `L`. -/
noncomputable def minShots (L : Level) (κ Δ : ℝ) : ℕ := ⌊shotThreshold L κ Δ⌋₊ + 1

/-- Level `L` is admissible for gap `Δ` iff its bias floor is below `Δ / 2`. -/
def Admissible (L : Level) (Δ : ℝ) : Prop := 2 * L.b < Δ

/-- The bias floor: the half-width never drops below `b`. -/
theorem bias_floor (L : Level) (hs : 0 ≤ L.s) (κ N : ℝ) : L.b ≤ halfWidth L κ N := by
  unfold halfWidth
  have := Real.sqrt_nonneg (κ / N)
  nlinarith

/-- **Bias-floor impossibility.** If `Δ ≤ 2b`, no number of shots at level `L` yields an
interval of width below `Δ`. -/
theorem level_cannot_resolve (L : Level) (hs : 0 ≤ L.s) {Δ : ℝ} (hΔ : Δ ≤ 2 * L.b)
    (κ N : ℝ) : ¬ 2 * halfWidth L κ N < Δ := by
  have := bias_floor L hs κ N
  intro h; linarith

/-- **Exact shot requirement.** For positive noise scale, confidence parameter and shot count,
the width `2 * halfWidth` is below `Δ` iff the level is admissible and `N` exceeds the
threshold `κ s² / (Δ/2 - b)²`. -/
theorem resolves_iff (L : Level) (hs : 0 < L.s) {κ N Δ : ℝ} (hκ : 0 < κ) (hN : 0 < N) :
    2 * halfWidth L κ N < Δ ↔ Admissible L Δ ∧ shotThreshold L κ Δ < N := by
  unfold halfWidth shotThreshold Admissible
  have hsq : 0 < Real.sqrt (κ / N) := Real.sqrt_pos.2 (div_pos hκ hN)
  constructor
  · intro h
    have hg : 0 < Δ / 2 - L.b := by nlinarith
    refine ⟨by linarith, ?_⟩
    have h1 : Real.sqrt (κ / N) < (Δ / 2 - L.b) / L.s := by
      rw [lt_div_iff₀ hs]; nlinarith
    have h2 : κ / N < ((Δ / 2 - L.b) / L.s) ^ 2 :=
      (Real.sqrt_lt' (div_pos hg hs)).1 h1
    rw [div_pow, div_lt_div_iff₀ hN (by positivity)] at h2
    rw [div_lt_iff₀ (by positivity)]
    linarith
  · rintro ⟨hb, hT⟩
    have hg : 0 < Δ / 2 - L.b := by linarith
    rw [div_lt_iff₀ (by positivity)] at hT
    have h2 : κ / N < ((Δ / 2 - L.b) / L.s) ^ 2 := by
      rw [div_pow, div_lt_div_iff₀ hN (by positivity)]
      linarith
    have h1 : Real.sqrt (κ / N) < (Δ / 2 - L.b) / L.s :=
      (Real.sqrt_lt' (div_pos hg hs)).2 h2
    rw [lt_div_iff₀ hs] at h1
    nlinarith

lemma shotThreshold_nonneg (L : Level) {κ : ℝ} (hκ : 0 ≤ κ) (Δ : ℝ) :
    0 ≤ shotThreshold L κ Δ := by
  unfold shotThreshold; positivity

/-- `minShots` is exactly the minimal number of shots resolving the gap (for admissible
levels). -/
theorem resolves_iff_minShots (L : Level) (hs : 0 < L.s) {κ Δ : ℝ} (hκ : 0 < κ)
    (hadm : Admissible L Δ) {N : ℕ} (hN : 0 < N) :
    2 * halfWidth L κ N < Δ ↔ minShots L κ Δ ≤ N := by
  rw [resolves_iff L hs hκ (by exact_mod_cast hN)]
  unfold minShots
  rw [Nat.add_one_le_iff, Nat.floor_lt (shotThreshold_nonneg L hκ.le Δ)]
  exact ⟨fun h => h.2, fun h => ⟨hadm, h⟩⟩

/-- Larger decision gaps need (weakly) fewer shots. -/
theorem minShots_antitone (L : Level) {κ Δ Δ' : ℝ} (hκ : 0 ≤ κ) (hadm : Admissible L Δ)
    (hΔ : Δ ≤ Δ') : minShots L κ Δ' ≤ minShots L κ Δ := by
  unfold minShots
  apply Nat.add_le_add_right
  apply Nat.floor_mono
  unfold shotThreshold
  unfold Admissible at hadm
  apply div_le_div_of_nonneg_left (by positivity) (by nlinarith)
  nlinarith

/-- Cost of resolving gap `Δ` at level `L` with the minimal number of shots. -/
noncomputable def levelCost (L : Level) (κ Δ : ℝ) : ℝ := L.c * minShots L κ Δ

/-- **Cheapest sufficient fidelity.** Given a ladder of levels, if some level is admissible
for the gap `Δ`, there is a level `ℓ` such that running `minShots` at `ℓ` resolves the gap and
no other (level, shot count) pair that resolves the gap is cheaper. -/
theorem cheapest_level_optimal {m : ℕ} (lev : Fin m → Level) (hs : ∀ ℓ, 0 < (lev ℓ).s)
    (hc : ∀ ℓ, 0 ≤ (lev ℓ).c) {κ Δ : ℝ} (hκ : 0 < κ)
    (hex : ∃ ℓ, Admissible (lev ℓ) Δ) :
    ∃ ℓ, Admissible (lev ℓ) Δ ∧
      2 * halfWidth (lev ℓ) κ (minShots (lev ℓ) κ Δ) < Δ ∧
      ∀ ℓ' (N : ℕ), 0 < N → 2 * halfWidth (lev ℓ') κ N < Δ →
        levelCost (lev ℓ) κ Δ ≤ (lev ℓ').c * N := by
  classical
  obtain ⟨ℓ₀, h₀⟩ := hex
  have hne : (univ.filter (fun ℓ => Admissible (lev ℓ) Δ)).Nonempty := ⟨ℓ₀, by simp [h₀]⟩
  obtain ⟨ℓ, hℓ, hmin⟩ := exists_min_image _ (fun ℓ => levelCost (lev ℓ) κ Δ) hne
  simp only [mem_filter, mem_univ, true_and] at hℓ hmin
  refine ⟨ℓ, hℓ, ?_, ?_⟩
  · exact (resolves_iff_minShots (lev ℓ) (hs ℓ) hκ hℓ (Nat.succ_pos _)).2 le_rfl
  · intro ℓ' N hN hres
    have hadm' : Admissible (lev ℓ') Δ :=
      ((resolves_iff (lev ℓ') (hs ℓ') hκ (by exact_mod_cast hN)).1 hres).1
    have hmS : minShots (lev ℓ') κ Δ ≤ N :=
      (resolves_iff_minShots (lev ℓ') (hs ℓ') hκ hadm' hN).1 hres
    calc levelCost (lev ℓ) κ Δ ≤ levelCost (lev ℓ') κ Δ := hmin ℓ' hadm'
      _ = (lev ℓ').c * minShots (lev ℓ') κ Δ := rfl
      _ ≤ (lev ℓ').c * N := by
          apply mul_le_mul_of_nonneg_left _ (hc ℓ')
          exact_mod_cast hmS

/-- **Adaptive allocation never costs more than uniform allocation.** If molecule `i` has
decision gap `Δ i ≥ Δmin` and the level is admissible for `Δmin`, then spending the minimal
shots per molecule costs at most as much as spending, for every molecule, the shots required
by the hardest (smallest) gap. -/
theorem adaptive_le_uniform {n : ℕ} (L : Level) (hc : 0 ≤ L.c) {κ Δmin : ℝ} (hκ : 0 ≤ κ)
    (Δ : Fin n → ℝ) (hadm : Admissible L Δmin) (hΔ : ∀ i, Δmin ≤ Δ i) :
    ∑ i, levelCost L κ (Δ i) ≤ n * levelCost L κ Δmin := by
  calc ∑ i, levelCost L κ (Δ i) ≤ ∑ _i : Fin n, levelCost L κ Δmin := by
        apply sum_le_sum
        intro i _
        unfold levelCost
        apply mul_le_mul_of_nonneg_left _ hc
        exact_mod_cast minShots_antitone L hκ hadm (hΔ i)
    _ = n * levelCost L κ Δmin := by simp

end DRQR

end
