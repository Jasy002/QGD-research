module

public import Mathlib
public import RequestProject.Stage3

/-!
# Stage 3: round-by-round assembly of the DRQR-S cost bound (deterministic part)

An abstract run of DRQR-S is a sequence of boxes `B s` (evidence after round `s`) such that

* every box is valid (the good event),
* each box refines the previous one (running intersection),
* in round `0` every candidate has width at most `2 w 0` or is already certified, and a candidate
  that is uncertified after round `s` is refined in round `s+1` to width at most `2 w (s+1)`
  (synchronised budgets, homogeneous ladder).

* `run_invariant` : after every round, each candidate is certified or has width `≤ 2 w s`.
* `run_insider_certified`, `run_outsider_certified` : the per-round certification conditions.
* `spend_le_of_refined_only_if` : a candidate refined in round `s+1` only when `B₀ 2^s < Φ`
  spends at most `B₀ + 4 Φ` over the whole run.
* `drqr_cost_per_insider`, `drqr_cost_per_outsider` : the per-candidate cost bound
  `B₀ + 4 Φ` for a candidate whose certification condition holds (for some threshold `m s` with
  exactly `k` scores above it, allowed to depend on the round) once the budget reaches `Φ`.

* `four_width_lt_of_budget`, `exists_threshold_for_outsider`, `drqr_cost_insider_level`,
  `drqr_cost_outsider_level` : instantiation with a fidelity level. If the round half-width is at
  most that of an admissible level `L` at budget `B₀ 2^s`, a candidate spends at most
  `B₀ + 4 · levelCost L κ̄ (Δ/2)`.

What is *not* in this file: the probabilistic good event (see `certified_labels_anytime`) and the
facts that DRQR-S's boxes form a `DRQRRun` (fresh batch of half-width `w s` intersected into the
running box) and that its chosen level has half-width at most that of `L` (definition of the
arg-min in step L8).
-/

@[expose] public section

namespace DRQR

open Finset

variable {n : ℕ}

/-- Abstract DRQR-S run: valid, nested boxes with the synchronised width property. -/
structure DRQRRun (n k : ℕ) (μ : Fin n → ℝ) (w : ℕ → ℝ) where
  B : ℕ → Box n
  valid : ∀ s, Consistent (B s) μ
  nested : ∀ s, (B (s + 1)).Refines (B s)
  init : ∀ i, CertainIn (B 0) k i ∨ CertainOut (B 0) k i ∨ (B 0).hi i - (B 0).lo i ≤ 2 * w 0
  refine : ∀ s i, ¬ CertainIn (B s) k i → ¬ CertainOut (B s) k i →
    (B (s + 1)).hi i - (B (s + 1)).lo i ≤ 2 * w (s + 1)

/-- **Run invariant.** After every round each candidate is certified or has width `≤ 2 w s`. -/
theorem DRQRRun.run_invariant {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ} (R : DRQRRun n k μ w)
    (s : ℕ) (i : Fin n) :
    CertainIn (R.B s) k i ∨ CertainOut (R.B s) k i ∨ (R.B s).hi i - (R.B s).lo i ≤ 2 * w s := by
  cases s with
  | zero => exact R.init i
  | succ s =>
    by_cases hin : CertainIn (R.B s) k i
    · exact Or.inl (certainIn_mono (R.nested s) hin)
    by_cases hout : CertainOut (R.B s) k i
    · exact Or.inr (Or.inl (certainOut_mono (R.nested s) hout))
    exact Or.inr (Or.inr (R.refine s i hin hout))

/-- Per-round certification of a true insider along a run. -/
theorem DRQRRun.run_insider_certified {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ}
    (R : DRQRRun n k μ w) {m : ℝ} (hk : (univ.filter (fun l => m < μ l)).card = k) {i : Fin n}
    (hi : m < μ i) {s : ℕ} (hfar : 2 * w s < μ i - m)
    (hgap : ∀ j, ¬ m < μ j → 4 * w s < μ i - μ j) : CertainIn (R.B s) k i :=
  box_certifies_insider (R.valid s) hk (R.run_invariant s) hi hfar hgap

/-- Per-round certification of a true outsider along a run (knife-edge excluded). -/
theorem DRQRRun.run_outsider_certified {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ}
    (R : DRQRRun n k μ w) {m : ℝ} (hk : (univ.filter (fun l => m < μ l)).card = k) {j : Fin n}
    (hj : ¬ m < μ j) {s : ℕ} (hfar : 2 * w s < m - μ j)
    (hgap : ∀ l, m < μ l → 4 * w s < μ l - μ j)
    (hknife : ∀ l, CertainIn (R.B s) k l → (R.B s).hi j ≠ (R.B s).lo l) :
    CertainOut (R.B s) k j :=
  box_certifies_outsider (R.valid s) hk (R.run_invariant s) hj hfar hgap hknife

/-- **Spend of one candidate.** If a candidate is refined in round `s+1` only when the previous
budget `B₀ 2^s` was below `Φ`, then its total spend over any horizon is at most `B₀ + 4 Φ`. -/
theorem spend_le_of_refined_only_if {B₀ Φ : ℝ} (hB₀ : 0 < B₀) (hΦ : 0 ≤ Φ) (refined : ℕ → Prop)
    [DecidablePred refined] (h : ∀ s, refined (s + 1) → B₀ * 2 ^ s < Φ) (T : ℕ) :
    ∑ s ∈ (range T).filter refined, B₀ * 2 ^ s ≤ B₀ + 4 * Φ := by
  have hex : ∃ S : ℕ, Φ ≤ B₀ * 2 ^ S := by
    obtain ⟨S, hS⟩ := pow_unbounded_of_one_lt (Φ / B₀) (by norm_num : (1 : ℝ) < 2)
    exact ⟨S, by rw [div_lt_iff₀ hB₀] at hS; linarith⟩
  classical
  set S := Nat.find hex with hSdef
  have hmin : ∀ s < S, B₀ * 2 ^ s < Φ := fun s hs => by
    have := Nat.find_min hex hs; push_neg at this; exact this
  have hsub : (range T).filter refined ⊆ range (S + 1) := by
    intro s hs
    simp only [mem_filter, mem_range] at hs ⊢
    rcases s with _ | s
    · omega
    · have h1 := h s hs.2
      by_contra hcon
      have : S ≤ s := by omega
      have h2 : Φ ≤ B₀ * 2 ^ S := Nat.find_spec hex
      have h3 : B₀ * 2 ^ S ≤ B₀ * 2 ^ s :=
        mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) this) hB₀.le
      linarith
  calc ∑ s ∈ (range T).filter refined, B₀ * 2 ^ s
      ≤ ∑ s ∈ range (S + 1), B₀ * 2 ^ s :=
        sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity)
    _ ≤ B₀ + (2 : ℝ) ^ 2 / (2 - 1) * Φ := geometric_budget_total hB₀ (by norm_num) hΦ S hmin
    _ = B₀ + 4 * Φ := by norm_num

open Classical in
/-- **Per-candidate cost bound, selected side.** Along a DRQR-S run with round budgets `B₀ 2^s`,
suppose that whenever the budget of round `s` reaches `Φ`, the half-width parameter `w s` meets the
certification condition of the true insider `i` (this is what `budget_suffices` provides at the
best admissible level). Then the budget spent on `i` (round `0`, plus every round `s+1` in which `i`
was still uncertified after round `s`) is at most `B₀ + 4 Φ`. -/
theorem drqr_cost_per_insider {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ} (R : DRQRRun n k μ w)
    {m : ℕ → ℝ} (hk : ∀ s, (univ.filter (fun l => m s < μ l)).card = k) {i : Fin n}
    {B₀ Φ : ℝ} (hB₀ : 0 < B₀) (hΦ : 0 ≤ Φ)
    (hbudget : ∀ s, Φ ≤ B₀ * 2 ^ s →
      m s < μ i ∧ 2 * w s < μ i - m s ∧ ∀ j, ¬ m s < μ j → 4 * w s < μ i - μ j) (T : ℕ) :
    ∑ s ∈ (range T).filter
        (fun s => s = 0 ∨ ∃ s', s = s' + 1 ∧ ¬ CertainIn (R.B s') k i ∧ ¬ CertainOut (R.B s') k i),
      B₀ * 2 ^ s ≤ B₀ + 4 * Φ := by
  classical
  apply spend_le_of_refined_only_if hB₀ hΦ
  rintro s (h | ⟨s', hs', hin, -⟩)
  · omega
  · obtain rfl : s = s' := by omega
    by_contra hlt
    push_neg at hlt
    obtain ⟨h0, h1, h2⟩ := hbudget s hlt
    exact hin (R.run_insider_certified (hk s) h0 h1 h2)

open Classical in
/-- **Per-candidate cost bound, rejected side** (knife-edge excluded along the run). -/
theorem drqr_cost_per_outsider {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ} (R : DRQRRun n k μ w)
    {m : ℕ → ℝ} (hk : ∀ s, (univ.filter (fun l => m s < μ l)).card = k) {j : Fin n}
    {B₀ Φ : ℝ} (hB₀ : 0 < B₀) (hΦ : 0 ≤ Φ)
    (hbudget : ∀ s, Φ ≤ B₀ * 2 ^ s →
      ¬ m s < μ j ∧ 2 * w s < m s - μ j ∧ ∀ l, m s < μ l → 4 * w s < μ l - μ j)
    (hknife : ∀ s l, CertainIn (R.B s) k l → (R.B s).hi j ≠ (R.B s).lo l) (T : ℕ) :
    ∑ s ∈ (range T).filter
        (fun s => s = 0 ∨ ∃ s', s = s' + 1 ∧ ¬ CertainIn (R.B s') k j ∧ ¬ CertainOut (R.B s') k j),
      B₀ * 2 ^ s ≤ B₀ + 4 * Φ := by
  classical
  apply spend_le_of_refined_only_if hB₀ hΦ
  rintro s (h | ⟨s', hs', -, hout⟩)
  · omega
  · obtain rfl : s = s' := by omega
    by_contra hlt
    push_neg at hlt
    obtain ⟨h0, h1, h2⟩ := hbudget s hlt
    exact hout (R.run_outsider_certified (hk s) h0 h1 h2 (hknife s))

/-! ### Instantiation with a fidelity level (closing the cost bound) -/

lemma halfWidth_mono_kappa (L : Level) (hs : 0 ≤ L.s) {κ κ' : ℝ} (hκ : κ ≤ κ') (N : ℕ) :
    halfWidth L κ N ≤ halfWidth L κ' N := by
  unfold halfWidth
  have : Real.sqrt (κ / N) ≤ Real.sqrt (κ' / N) :=
    Real.sqrt_le_sqrt (div_le_div_of_nonneg_right hκ (Nat.cast_nonneg N))
  nlinarith

/-- **Budget ⇒ width.** If the round's half-width parameter `w` is at most the half-width of an
admissible level `L` run with the round budget `C` (at confidence `κ ≤ κ̄`), and `C` is at least
the cost of resolving `Δ/2` at `L` with confidence `κ̄`, then `4 w < Δ`. -/
theorem four_width_lt_of_budget (L : Level) (hs : 0 < L.s) (hc : 0 < L.c) {κ κbar Δ C w : ℝ}
    (hκ : 0 < κ) (hκle : κ ≤ κbar) (hadm : Admissible L (Δ / 2))
    (hC : levelCost L κbar (Δ / 2) ≤ C) (hw : w ≤ halfWidth L κ (⌊C / L.c⌋₊ : ℕ)) :
    4 * w < Δ := by
  have h1 := budget_suffices L hs hc (lt_of_lt_of_le hκ hκle) hadm hC
  have h2 := halfWidth_mono_kappa L hs.le hκle ⌊C / L.c⌋₊
  linarith

/-- A threshold adapted to a rejected candidate: from a threshold `t` with exactly `k` scores
above it, all of them at least `M > t`, and `4 w < M - μ j`, one gets a threshold `m` with exactly
`k` scores above it that satisfies the rejected-side conditions of `drqr_cost_per_outsider`. -/
theorem exists_threshold_for_outsider {μ : Fin n → ℝ} {k : ℕ} {t M w : ℝ}
    (hk : (univ.filter (fun l => t < μ l)).card = k) (hM : ∀ l, t < μ l → M ≤ μ l)
    (htM : t < M) {j : Fin n} (hj : ¬ t < μ j) (hgap : 4 * w < M - μ j) :
    ∃ m, (univ.filter (fun l => m < μ l)).card = k ∧ ¬ m < μ j ∧ 2 * w < m - μ j ∧
      ∀ l, m < μ l → 4 * w < μ l - μ j := by
  push_neg at hj
  set m := max t ((M + μ j) / 2) with hm
  have hmM : m < M := max_lt htM (by linarith)
  have htm : t ≤ m := le_max_left _ _
  have hm2 : (M + μ j) / 2 ≤ m := le_max_right _ _
  have hfilter : univ.filter (fun l => m < μ l) = univ.filter (fun l => t < μ l) := by
    ext l
    simp only [mem_filter, mem_univ, true_and]
    constructor
    · intro h; linarith
    · intro h; linarith [hM l h]
  refine ⟨m, by rw [hfilter, hk], by push_neg; linarith, by linarith, fun l hl => ?_⟩
  have : t < μ l := lt_of_le_of_lt htm hl
  linarith [hM l this]

open Classical in
/-- **Per-candidate cost of DRQR-S, selected side, with a fidelity level.** Along a run whose
round-`s` half-width `w s` is at most that of a fixed admissible level `L` at budget `B₀ 2^s`
(the level chosen by DRQR-S is at least as good), a true insider `i` spends at most
`B₀ + 4 Φ` with `Φ = levelCost L κ̄ ((μ i - t)/2)`, where `t` is any threshold with exactly `k`
scores above it (`t = μ_(k+1)` gives the standard gap). -/
theorem drqr_cost_insider_level {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ} (R : DRQRRun n k μ w)
    {t : ℝ} (hk : (univ.filter (fun l => t < μ l)).card = k) {i : Fin n} (hi : t < μ i)
    (L : Level) (hs : 0 < L.s) (hc : 0 < L.c) {κ : ℕ → ℝ} {κbar B₀ : ℝ} (hB₀ : 0 < B₀)
    (hκ : ∀ s, 0 < κ s) (hκle : ∀ s, κ s ≤ κbar) (hadm : Admissible L ((μ i - t) / 2))
    (hwL : ∀ s, w s ≤ halfWidth L (κ s) (⌊B₀ * 2 ^ s / L.c⌋₊ : ℕ))
    (T : ℕ) :
    ∑ s ∈ (range T).filter
        (fun s => s = 0 ∨ ∃ s', s = s' + 1 ∧ ¬ CertainIn (R.B s') k i ∧ ¬ CertainOut (R.B s') k i),
      B₀ * 2 ^ s ≤ B₀ + 4 * levelCost L κbar ((μ i - t) / 2) := by
  refine drqr_cost_per_insider R (m := fun _ => t) (fun _ => hk) hB₀
    (by unfold levelCost; positivity) (fun s hΦ => ?_) T
  have h4 := four_width_lt_of_budget L hs hc (hκ s) (hκle s) hadm hΦ (hwL s)
  refine ⟨hi, by linarith, fun j hj => ?_⟩
  push_neg at hj
  linarith

open Classical in
/-- **Per-candidate cost of DRQR-S, rejected side, with a fidelity level** (knife-edge excluded).
Here `M` is a lower bound on all selected scores (e.g. `μ_(k)`), and the gap is `M - μ j`. -/
theorem drqr_cost_outsider_level {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ} (R : DRQRRun n k μ w)
    {t M : ℝ} (hk : (univ.filter (fun l => t < μ l)).card = k) (hM : ∀ l, t < μ l → M ≤ μ l)
    (htM : t < M) {j : Fin n} (hj : ¬ t < μ j)
    (L : Level) (hs : 0 < L.s) (hc : 0 < L.c) {κ : ℕ → ℝ} {κbar B₀ : ℝ} (hB₀ : 0 < B₀)
    (hκ : ∀ s, 0 < κ s) (hκle : ∀ s, κ s ≤ κbar) (hadm : Admissible L ((M - μ j) / 2))
    (hwL : ∀ s, w s ≤ halfWidth L (κ s) (⌊B₀ * 2 ^ s / L.c⌋₊ : ℕ))
    (hknife : ∀ s l, CertainIn (R.B s) k l → (R.B s).hi j ≠ (R.B s).lo l) (T : ℕ) :
    ∑ s ∈ (range T).filter
        (fun s => s = 0 ∨ ∃ s', s = s' + 1 ∧ ¬ CertainIn (R.B s') k j ∧ ¬ CertainOut (R.B s') k j),
      B₀ * 2 ^ s ≤ B₀ + 4 * levelCost L κbar ((M - μ j) / 2) := by
  set Φ := levelCost L κbar ((M - μ j) / 2)
  -- a round-dependent threshold: adapted when the budget suffices, `t` otherwise
  let good : ℕ → Prop := fun s => Φ ≤ B₀ * 2 ^ s
  have hex : ∀ s, good s → ∃ m, (univ.filter (fun l => m < μ l)).card = k ∧ ¬ m < μ j ∧
      2 * w s < m - μ j ∧ ∀ l, m < μ l → 4 * w s < μ l - μ j := fun s hs' =>
    exists_threshold_for_outsider hk hM htM hj
      (four_width_lt_of_budget L hs hc (hκ s) (hκle s) hadm hs' (hwL s))
  let m : ℕ → ℝ := fun s => if h : good s then Classical.choose (hex s h) else t
  refine drqr_cost_per_outsider R (m := m) (fun s => ?_) hB₀
    (by unfold Φ levelCost; positivity) (fun s hΦ => ?_) hknife T
  · by_cases h : good s
    · simp only [m, dif_pos h]; exact (Classical.choose_spec (hex s h)).1
    · simp only [m, dif_neg h]; exact hk
  · have h : good s := hΦ
    simp only [m, dif_pos h]
    exact (Classical.choose_spec (hex s h)).2

end DRQR

end
