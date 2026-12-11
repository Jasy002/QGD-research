module

public import Mathlib
public import RequestProject.AuditFindings

/-!
# Stage 2: the adaptive DRQR algorithm — correctness and cost ingredients

* `Box.inter`, `consistent_inter`, `inter_refines_left` : running intersection of valid
  intervals is valid and nested (the chosen fix for the non-nesting problem).
* `stale_certainOut_separated` : an outsider that was certified out earlier can never block the
  certification of a true insider later (its old upper bound lies below the threshold or below
  the insider's current lower bound).
* `round_certifies_in` : the deterministic core of the cost analysis. With valid intervals, if a
  true insider `i` and all live outsiders have width at most `2r` and `4r` is below every gap
  `μ i - μ j`, then `i` is certified in.
* `budget_suffices` : a cost budget at least the cheapest level cost resolves the gap (fidelity
  choice by budget, not by target radius).
* `geometric_budget_total`, `overhead_factor_ge_four`, `overhead_factor_at_two`,
  `overhead_factor_at_four` : cost of a geometric budget schedule. Growth factor `γ` gives total
  cost at most `B₀ + γ²/(γ-1) · Φ`, where `Φ` is the (unknown) cost the candidate really needs.
  The factor is minimised at `γ = 2` (value `4`); radius halving at a fixed unbiased level is
  `γ = 4` (value `16/3`).
* `label`, `label_sound`, `certified_labels_anytime` : three-state output
  (certified in / certified out / unresolved) and its time-uniform error guarantee with the
  per-(candidate, round) risk split `δ / (n (s+1)(s+2))`.
* `binding_error_le`, `binding_error_tight` : error propagation for
  `E_bind = E_complex - E_protein - E_ligand` is `ε₁ + ε₂ + ε₃` (so `3ε`), and this is attained.
-/

@[expose] public section

namespace DRQR

open Finset MeasureTheory

variable {n : ℕ}

/-! ### Nested evidence by intersection -/

/-- Intersection of two boxes. -/
noncomputable def Box.inter (B B' : Box n) : Box n :=
  ⟨fun i => max (B.lo i) (B'.lo i), fun i => min (B.hi i) (B'.hi i)⟩

theorem consistent_inter {B B' : Box n} {μ : Fin n → ℝ} (h : Consistent B μ)
    (h' : Consistent B' μ) : Consistent (B.inter B') μ := fun i =>
  ⟨max_le (h i).1 (h' i).1, le_min (h i).2 (h' i).2⟩

theorem inter_refines_left (B B' : Box n) : (B.inter B').Refines B := fun _ =>
  ⟨le_max_left _ _, min_le_left _ _⟩

/-! ### Why certified-out candidates never block later certification -/

/-- **Stale certificates do not block.** Let `m` be a threshold with exactly `k` candidates above
it and `i` a true insider (`m < μ i`). If `j` is certified out by valid evidence `B`, then the upper
bound of `j` is below `m` or below the lower bound of `i`. Since running intersections only raise
lower bounds, a certified-out candidate never needs to be refined again to let `i` be
certified. -/
theorem stale_certainOut_separated {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ) {k : ℕ}
    {m : ℝ} (hk : (univ.filter (fun l => m < μ l)).card = k) {i j : Fin n} (hi : m < μ i)
    (hj : CertainOut B k j) : B.hi j < m ∨ B.hi j < B.lo i := by
  by_cases hL : B.hi j < B.lo i
  · exact Or.inr hL
  left
  unfold CertainOut at hj
  set L := univ.filter (fun l => l ≠ j ∧ B.hi j < B.lo l) with hLdef
  by_contra hcon
  push_neg at hcon
  have hsub : L ⊆ (univ.filter (fun l => m < μ l)).erase i := by
    intro l hl
    simp only [hLdef, mem_filter, mem_univ, true_and] at hl
    simp only [mem_erase, mem_filter, mem_univ, true_and]
    refine ⟨fun h => hL (h ▸ hl.2), ?_⟩
    linarith [(hμ l).1]
  have hmem : i ∈ univ.filter (fun l => m < μ l) := by simp [hi]
  have := card_le_card hsub
  rw [card_erase_of_mem hmem, hk] at this
  have : 0 < k := by rw [← hk]; exact card_pos.2 ⟨i, hmem⟩
  omega

/-- **Round lemma (deterministic core of the cost bound).** Valid evidence `B`, a threshold `m`
with exactly `k` candidates above it, and a true insider `i`. Suppose the interval of `i` has
width at most `2r`, `2r < μ i - m`, and every true outsider `j` either is *live* (width at most
`2r` and `4r < μ i - μ j`) or is already separated (`B.hi j < m` or `B.hi j < B.lo i`, as
guaranteed for certified-out candidates by `stale_certainOut_separated`). Then `i` is certified
in. -/
theorem round_certifies_in {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ) {k : ℕ} {m r : ℝ}
    (hk : (univ.filter (fun l => m < μ l)).card = k) {i : Fin n} (hi : m < μ i)
    (hwi : B.hi i - B.lo i ≤ 2 * r) (hfar : 2 * r < μ i - m)
    (hout : ∀ j, ¬ m < μ j →
      (B.hi j - B.lo j ≤ 2 * r ∧ 4 * r < μ i - μ j) ∨ B.hi j < m ∨ B.hi j < B.lo i) :
    CertainIn B k i := by
  unfold CertainIn
  have hloi : μ i - 2 * r ≤ B.lo i := by linarith [(hμ i).2]
  have hsub : univ.filter (fun j => j ≠ i ∧ B.lo i < B.hi j) ⊆
      (univ.filter (fun l => m < μ l)).erase i := by
    intro j hj
    simp only [mem_filter, mem_univ, true_and] at hj
    simp only [mem_erase, mem_filter, mem_univ, true_and]
    refine ⟨hj.1, ?_⟩
    by_contra hjm
    rcases hout j hjm with ⟨hwj, hgap⟩ | hlt | hlt
    · have : B.hi j ≤ μ j + 2 * r := by linarith [(hμ j).1]
      linarith [hj.2]
    · linarith [hj.2]
    · linarith [hj.2]
  have hmem : i ∈ univ.filter (fun l => m < μ l) := by simp [hi]
  have := card_le_card hsub
  rw [card_erase_of_mem hmem, hk] at this
  have : 0 < k := by rw [← hk]; exact card_pos.2 ⟨i, hmem⟩
  omega

/-! ### Fidelity choice by budget -/

/-- **A budget at least the level cost resolves the gap.** If level `L` is admissible for `Δ` and
the budget `C` is at least `levelCost L κ Δ`, then spending the budget at `L`
(`⌊C / c⌋` shots) resolves `Δ`. Choosing, for each budget, the level with the smallest
half-width therefore resolves `Δ` as soon as the budget reaches the cheapest level cost. -/
theorem budget_suffices (L : Level) (hs : 0 < L.s) (hc : 0 < L.c) {κ Δ C : ℝ} (hκ : 0 < κ)
    (hadm : Admissible L Δ) (hC : levelCost L κ Δ ≤ C) :
    2 * halfWidth L κ (⌊C / L.c⌋₊ : ℕ) < Δ := by
  have hms : minShots L κ Δ ≤ ⌊C / L.c⌋₊ := by
    apply Nat.le_floor
    rw [le_div_iff₀ hc]
    unfold levelCost at hC
    linarith
  have hpos : 0 < ⌊C / L.c⌋₊ := lt_of_lt_of_le (Nat.succ_pos _) hms
  exact (resolves_iff_minShots L hs hκ hadm hpos).2 hms

/-- **Fidelity–shot crossover (continuous relaxation).** At level `ℓ` the cost of reaching total
half-width `x > b` is `a² / (x - b)²` with `a = s √(c κ)`. For a cheap biased level `(a, b)` and a
lower-bias level `(a', b')` with `b' < b < x`, the biased level is at least as cheap iff
`a (x - b') ≤ a' (x - b)`. When `a < a'` this reads `x ≥ (a' b - a b')/(a' - a)`: more shots at
the cheap level win for large targets, higher fidelity wins for small targets, and for
`x ≤ b` only the lower-bias level is possible (`halving_target_below_floor`). -/
theorem crossover_iff {a a' b b' x : ℝ} (ha : 0 < a) (ha' : 0 < a') (hbb' : b' < b)
    (hx : b < x) :
    a ^ 2 / (x - b) ^ 2 ≤ a' ^ 2 / (x - b') ^ 2 ↔ a * (x - b') ≤ a' * (x - b) := by
  have h1 : 0 < x - b := by linarith
  have h2 : 0 < x - b' := by linarith
  rw [div_le_div_iff₀ (by positivity) (by positivity), ← mul_pow, ← mul_pow]
  exact pow_le_pow_iff_left₀ (by positivity) (by positivity) two_ne_zero

/-! ### Cost of a geometric budget schedule -/

/-- **Geometric schedule cost.** A candidate receives budget `B₀ γ^s` in rounds `s = 0, …, S`.
If all rounds before the last had budget below `Φ` (otherwise it would already have been
settled), the total spent on it is at most `B₀ + γ²/(γ-1) · Φ`. -/
theorem geometric_budget_total {B₀ γ Φ : ℝ} (hB₀ : 0 < B₀) (hγ : 1 < γ) (hΦ : 0 ≤ Φ) (S : ℕ)
    (hS : ∀ s < S, B₀ * γ ^ s < Φ) :
    ∑ s ∈ range (S + 1), B₀ * γ ^ s ≤ B₀ + γ ^ 2 / (γ - 1) * Φ := by
  have hγ1 : 0 < γ - 1 := by linarith
  have hgeom : ∑ s ∈ range (S + 1), B₀ * γ ^ s = B₀ * (γ ^ (S + 1) - 1) / (γ - 1) := by
    rw [← mul_sum, geom_sum_eq (by linarith : γ ≠ 1)]; ring
  rw [hgeom]
  rcases Nat.eq_zero_or_pos S with rfl | hSpos
  · have : B₀ * (γ ^ (0 + 1) - 1) / (γ - 1) = B₀ := by field_simp; ring
    rw [this]; have : 0 ≤ γ ^ 2 / (γ - 1) * Φ := by positivity
    linarith
  · obtain ⟨S', rfl⟩ : ∃ S', S = S' + 1 := ⟨S - 1, by omega⟩
    have hlast := hS S' (by omega)
    have hpow : γ ^ (S' + 1 + 1) = γ ^ 2 * γ ^ S' := by ring
    rw [div_le_iff₀ hγ1, hpow]
    have h1 : B₀ * (γ ^ 2 * γ ^ S') ≤ γ ^ 2 * Φ := by
      have : 0 < γ ^ 2 := by positivity
      nlinarith
    have h2 : γ ^ 2 / (γ - 1) * Φ * (γ - 1) = γ ^ 2 * Φ := by field_simp
    nlinarith

/-- The overhead factor `γ²/(γ-1)` is never below `4`. -/
theorem overhead_factor_ge_four {γ : ℝ} (hγ : 1 < γ) : 4 ≤ γ ^ 2 / (γ - 1) := by
  rw [le_div_iff₀ (by linarith)]; nlinarith [sq_nonneg (γ - 2)]

/-- Budget doubling (`γ = 2`) attains the optimal factor `4`. -/
theorem overhead_factor_at_two : (2 : ℝ) ^ 2 / (2 - 1) = 4 := by norm_num

/-- Radius halving at a fixed unbiased level multiplies the shots by `4` per round: factor
`16/3`. -/
theorem overhead_factor_at_four : (4 : ℝ) ^ 2 / (4 - 1) = 16 / 3 := by norm_num

/-- **Halving the total half-width overshoots the bias floor.** With bias floor `b > 0`, a
target total half-width `r` with `r ≤ b` can never be met at that level, however many shots are
used: a radius-halving schedule on the *total* half-width can ask for an impossible target even
though the gap is resolvable. -/
theorem halving_target_below_floor (L : Level) (hs : 0 ≤ L.s) {r : ℝ} (hr : r ≤ L.b) (κ N : ℝ) :
    ¬ halfWidth L κ N < r := by
  have := bias_floor L hs κ N
  intro h; linarith

/-- **DRQR target versus oracle target (single level).** Let `g > 4b` be the boundary gap
`μ_(k) - μ_(k+1)` (feasible by the bias-floor theorem), `x ≥ g/2` the distance of a candidate to
the midpoint, so that its standard gap is `x + g/2`. The statistical radius DRQR needs
(`(x + g/2)/4 - b`, from `round_certifies_in`) is positive and at least half the radius the
midpoint oracle needs (`x/2 - b`). At a fixed level, shots scale as the inverse square of the
statistical radius, so DRQR's target costs at most `4` times the oracle's. -/
theorem drqr_radius_vs_oracle {b g x : ℝ} (hg : 4 * b < g) (hx : g / 2 ≤ x) :
    0 < (x + g / 2) / 4 - b ∧ x / 2 - b ≤ 2 * ((x + g / 2) / 4 - b) := by
  constructor <;> linarith

/-! ### Three-state output and its time-uniform guarantee -/

/-- The three possible outputs for a candidate. -/
inductive Label
  | certifiedIn
  | certifiedOut
  | unresolved
  deriving DecidableEq

open Classical in
/-- Label of candidate `i` given evidence `B`. -/
noncomputable def label (B : Box n) (k : ℕ) (i : Fin n) : Label :=
  if CertainIn B k i then .certifiedIn else if CertainOut B k i then .certifiedOut
  else .unresolved

/-- A candidate is unresolved exactly when it is ambiguous. -/
theorem label_unresolved_iff (B : Box n) (k : ℕ) (i : Fin n) :
    label B k i = .unresolved ↔ Ambiguous B k i := by
  unfold label Ambiguous
  split_ifs with h1 h2 <;> simp_all

/-- On valid evidence, every certified label is correct. -/
theorem label_sound {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ) (k : ℕ) (i : Fin n) :
    (label B k i = .certifiedIn → InTopK k μ i) ∧
      (label B k i = .certifiedOut → ¬ InTopK k μ i) := by
  unfold label
  split_ifs with h1 h2
  · exact ⟨fun _ => certainIn_sound hμ h1, fun h => (by cases h)⟩
  · exact ⟨fun h => (by cases h), fun _ => certainOut_sound hμ h2⟩
  · exact ⟨fun h => (by cases h), fun h => (by cases h)⟩

lemma tsum_candidate_round_le {d : ℝ} (hd : 0 ≤ d) :
    ∑' p : Fin n × ℕ, ENNReal.ofReal (d / (n * ((p.2 + 1) * (p.2 + 2)))) ≤ ENNReal.ofReal d := by
  rw [ENNReal.tsum_prod (f := fun (_ : Fin n) (s : ℕ) =>
    ENNReal.ofReal (d / (n * ((s + 1) * (s + 2))))), tsum_fintype]
  have hinner : ∀ _i : Fin n, ∑' s : ℕ, ENNReal.ofReal (d / (n * ((s + 1) * (s + 2)))) ≤
      ENNReal.ofReal (d / n) := by
    intro _
    refine ENNReal.tsum_le_of_sum_range_le (fun T => ?_)
    rw [← ENNReal.ofReal_sum_of_nonneg (fun r _ => by positivity)]
    apply ENNReal.ofReal_le_ofReal
    have := anytime_budget_le (div_nonneg hd (Nat.cast_nonneg n)) T
    calc ∑ s ∈ range T, d / (n * ((s + 1) * (s + 2)))
        = ∑ s ∈ range T, d / n / ((s + 1) * (s + 2)) := by
          apply sum_congr rfl; intro s _; rw [div_div]
      _ ≤ d / n := this
  calc ∑ i : Fin n, ∑' s : ℕ, ENNReal.ofReal (d / (n * ((s + 1) * (s + 2))))
      ≤ ∑ _i : Fin n, ENNReal.ofReal (d / n) := sum_le_sum (fun i _ => hinner i)
    _ = n * ENNReal.ofReal (d / n) := by simp
    _ ≤ ENNReal.ofReal d := by
        rcases Nat.eq_zero_or_pos n with hn | hn
        · simp [hn]
        · rw [← ENNReal.ofReal_natCast, ← ENNReal.ofReal_mul (Nat.cast_nonneg n)]
          apply ENNReal.ofReal_le_ofReal
          rw [mul_div_cancel₀ _ (by positivity)]

/-- **Time-uniform three-state guarantee.** `B t ω` is the (nested or not) evidence after round
`t`. Confidence events are indexed by (candidate, round) and must be defined for every pair,
including pairs never reached (reward-table model), with risk `d / (n (s+1)(s+2))`. Then the
probability that **at any round** **any** candidate carries a wrong certified label is at most
`d`. This covers partial outputs, data-dependent stopping, and budget-capped runs that end with
unresolved candidates. -/
theorem certified_labels_anytime {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω)
    (B : ℕ → Ω → Box n) (μ : Fin n → ℝ) (k : ℕ) (Good : Fin n × ℕ → Set Ω) {d : ℝ}
    (hd : 0 ≤ d)
    (hδ : ∀ p : Fin n × ℕ, P (Good p)ᶜ ≤ ENNReal.ofReal (d / (n * ((p.2 + 1) * (p.2 + 2)))))
    (hcov : ∀ ω, (∀ p, ω ∈ Good p) → ∀ t, Consistent (B t ω) μ) :
    P {ω | ∃ t i, (label (B t ω) k i = .certifiedIn ∧ ¬ InTopK k μ i) ∨
        (label (B t ω) k i = .certifiedOut ∧ InTopK k μ i)} ≤ ENNReal.ofReal d := by
  have hsub : {ω | ∃ t i, (label (B t ω) k i = .certifiedIn ∧ ¬ InTopK k μ i) ∨
      (label (B t ω) k i = .certifiedOut ∧ InTopK k μ i)} ⊆ ⋃ p, (Good p)ᶜ := by
    rintro ω ⟨t, i, hbad⟩
    by_contra hnot
    simp only [Set.mem_iUnion, Set.mem_compl_iff, not_exists, not_not] at hnot
    have hs := label_sound (hcov ω hnot t) k i
    rcases hbad with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact h2 (hs.1 h1)
    · exact hs.2 h1 h2
  calc P _ ≤ P (⋃ p, (Good p)ᶜ) := measure_mono hsub
    _ ≤ ∑' p, P (Good p)ᶜ := measure_iUnion_le _
    _ ≤ ∑' p : Fin n × ℕ, ENNReal.ofReal (d / (n * ((p.2 + 1) * (p.2 + 2)))) :=
        ENNReal.tsum_le_tsum hδ
    _ ≤ ENNReal.ofReal d := tsum_candidate_round_le hd

/-! ### Error propagation for binding energies -/

/-- **Binding-energy error.** If the three energies have errors at most `ε₁, ε₂, ε₃`, the error of
`E_complex - E_protein - E_ligand` is at most `ε₁ + ε₂ + ε₃` (i.e. `3ε` for equal bounds). -/
theorem binding_error_le {E₁ E₂ E₃ e₁ e₂ e₃ ε₁ ε₂ ε₃ : ℝ} (h₁ : |e₁ - E₁| ≤ ε₁)
    (h₂ : |e₂ - E₂| ≤ ε₂) (h₃ : |e₃ - E₃| ≤ ε₃) :
    |(e₁ - e₂ - e₃) - (E₁ - E₂ - E₃)| ≤ ε₁ + ε₂ + ε₃ := by
  have : (e₁ - e₂ - e₃) - (E₁ - E₂ - E₃) = (e₁ - E₁) - (e₂ - E₂) - (e₃ - E₃) := by ring
  rw [this]
  calc |(e₁ - E₁) - (e₂ - E₂) - (e₃ - E₃)| ≤ |(e₁ - E₁) - (e₂ - E₂)| + |e₃ - E₃| := abs_sub _ _
    _ ≤ |e₁ - E₁| + |e₂ - E₂| + |e₃ - E₃| := by linarith [abs_sub (e₁ - E₁) (e₂ - E₂)]
    _ ≤ ε₁ + ε₂ + ε₃ := by linarith

/-- The bound `ε₁ + ε₂ + ε₃` is attained (errors `+ε₁, -ε₂, -ε₃`), so a worst-case bound of `ε`
for the binding energy is wrong. -/
theorem binding_error_tight (E₁ E₂ E₃ ε₁ ε₂ ε₃ : ℝ) (h₁ : 0 ≤ ε₁) (h₂ : 0 ≤ ε₂) (h₃ : 0 ≤ ε₃) :
    |((E₁ + ε₁) - (E₂ - ε₂) - (E₃ - ε₃)) - (E₁ - E₂ - E₃)| = ε₁ + ε₂ + ε₃ := by
  rw [show ((E₁ + ε₁) - (E₂ - ε₂) - (E₃ - ε₃)) - (E₁ - E₂ - E₃) = ε₁ + ε₂ + ε₃ by ring]
  exact abs_of_nonneg (by linarith)

end DRQR

end
