module

public import Mathlib
public import RequestProject.Stage5Algorithm

/-!
# Stage 5 (continued): the DRQR-S cost bound with probability `1 − d`

This file closes the loop between the algorithm (`drqrsBox`), the good event (`drqrs_run_whp`)
and the deterministic per-candidate cost bounds of Stage 3.

* `spend_le_of_refined_only_if_horizon`, `drqr_cost_insider_level_horizon`,
  `drqr_cost_outsider_level_horizon` : horizon versions of the Stage-3 cost bounds. The schedule
  hypotheses (`κ s ≤ κ̄`, `w s ≤ halfWidth L (κ s) ⌊B₀ 2^s / c⌋`) are only needed for the rounds
  `s < T` actually paid for, and the width comparison only once `L` is affordable (`c ≤ B₀ 2^s`). This lets the confidence parameter grow with the round, as the
  anytime schedule requires, with `κ̄ = κ` at the horizon.
* `homRadius_eq_halfWidth` : with level `lev s` and `⌊B₀ 2^s / c⌋` shots in round `s`, the
  DRQR-S round half-width is exactly `halfWidth (lev s) κₛ Nₛ` with
  `κₛ = 2 log(2 n (s+1)(s+2) / d)`.
* `drqrs_cost_whp` : **the DRQR-S cost bound on a fidelity ladder.** With probability at least
  `1 − d`, simultaneously for every horizon `T` and every ladder level `ℓ`: every true insider `i`
  at a gap admissible for `ℓ` costs at most `B₀ + 4 · levelCost ℓ κ_T ((μ i − t)/2)`, and every
  rejected candidate `j` without a knife-edge tie costs at most
  `B₀ + 4 · levelCost ℓ κ_T ((M − μ j)/2)`.
-/

@[expose] public section

open MeasureTheory ProbabilityTheory Real Finset
open scoped NNReal

namespace DRQR.Stage5

variable {n : ℕ}

/-- A level's resolution cost is at least one shot's cost. -/
lemma le_levelCost (L : Level) (hc : 0 ≤ L.c) (κ Δ : ℝ) : L.c ≤ levelCost L κ Δ := by
  unfold levelCost minShots
  have : (1 : ℝ) ≤ ((⌊shotThreshold L κ Δ⌋₊ + 1 : ℕ) : ℝ) := by
    exact_mod_cast Nat.succ_le_succ (Nat.zero_le _)
  nlinarith

/-- Horizon version of `spend_le_of_refined_only_if`. -/
theorem spend_le_of_refined_only_if_horizon {B₀ Φ : ℝ} (hB₀ : 0 < B₀) (hΦ : 0 ≤ Φ)
    (refined : ℕ → Prop) [DecidablePred refined] (T : ℕ)
    (h : ∀ s, s + 1 < T → refined (s + 1) → B₀ * 2 ^ s < Φ) :
    ∑ s ∈ (range T).filter refined, B₀ * 2 ^ s ≤ B₀ + 4 * Φ := by
  have heq : (range T).filter refined = (range T).filter (fun s => refined s ∧ s < T) := by
    ext s; simp only [mem_filter, mem_range]; tauto
  rw [heq]
  exact spend_le_of_refined_only_if hB₀ hΦ _ (fun s hs => h s hs.2 hs.1) T

open Classical in
/-- Horizon version of `drqr_cost_insider_level`. -/
theorem drqr_cost_insider_level_horizon {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ}
    (R : DRQRRun n k μ w) {t : ℝ} (hk : (univ.filter (fun l => t < μ l)).card = k)
    {i : Fin n} (hi : t < μ i) (L : Level) (hs : 0 < L.s) (hc : 0 < L.c) {κ : ℕ → ℝ}
    {κbar B₀ : ℝ} (hB₀ : 0 < B₀) (T : ℕ) (hκ : ∀ s < T, 0 < κ s) (hκle : ∀ s < T, κ s ≤ κbar)
    (hadm : Admissible L ((μ i - t) / 2))
    (hwL : ∀ s < T, L.c ≤ B₀ * 2 ^ s → w s ≤ halfWidth L (κ s) (⌊B₀ * 2 ^ s / L.c⌋₊ : ℕ)) :
    ∑ s ∈ (range T).filter
        (fun s => s = 0 ∨ ∃ s', s = s' + 1 ∧ ¬ CertainIn (R.B s') k i ∧ ¬ CertainOut (R.B s') k i),
      B₀ * 2 ^ s ≤ B₀ + 4 * levelCost L κbar ((μ i - t) / 2) := by
  apply spend_le_of_refined_only_if_horizon hB₀ (by unfold levelCost; positivity) _ T
  rintro s hsT (h | ⟨s', hs', hin, -⟩)
  · omega
  · obtain rfl : s = s' := by omega
    by_contra hlt
    push_neg at hlt
    have hcost : L.c ≤ B₀ * 2 ^ s := le_trans (le_levelCost L hc.le _ _) hlt
    have h4 := four_width_lt_of_budget L hs hc (hκ s (by omega)) (hκle s (by omega)) hadm hlt
      (hwL s (by omega) hcost)
    refine hin (R.run_insider_certified hk hi (by linarith) fun j hj => ?_)
    push_neg at hj
    linarith

open Classical in
/-- Horizon version of `drqr_cost_outsider_level` (knife-edge excluded). -/
theorem drqr_cost_outsider_level_horizon {k : ℕ} {μ : Fin n → ℝ} {w : ℕ → ℝ}
    (R : DRQRRun n k μ w) {t M : ℝ} (hk : (univ.filter (fun l => t < μ l)).card = k)
    (hM : ∀ l, t < μ l → M ≤ μ l) (htM : t < M) {j : Fin n} (hj : ¬ t < μ j)
    (L : Level) (hs : 0 < L.s) (hc : 0 < L.c) {κ : ℕ → ℝ} {κbar B₀ : ℝ} (hB₀ : 0 < B₀)
    (T : ℕ) (hκ : ∀ s < T, 0 < κ s) (hκle : ∀ s < T, κ s ≤ κbar)
    (hadm : Admissible L ((M - μ j) / 2))
    (hwL : ∀ s < T, L.c ≤ B₀ * 2 ^ s → w s ≤ halfWidth L (κ s) (⌊B₀ * 2 ^ s / L.c⌋₊ : ℕ))
    (hknife : ∀ s l, CertainIn (R.B s) k l → (R.B s).hi j ≠ (R.B s).lo l) :
    ∑ s ∈ (range T).filter
        (fun s => s = 0 ∨ ∃ s', s = s' + 1 ∧ ¬ CertainIn (R.B s') k j ∧ ¬ CertainOut (R.B s') k j),
      B₀ * 2 ^ s ≤ B₀ + 4 * levelCost L κbar ((M - μ j) / 2) := by
  apply spend_le_of_refined_only_if_horizon hB₀ (by unfold levelCost; positivity) _ T
  rintro s hsT (h | ⟨s', hs', -, hout⟩)
  · omega
  · obtain rfl : s = s' := by omega
    by_contra hlt
    push_neg at hlt
    have hcost : L.c ≤ B₀ * 2 ^ s := le_trans (le_levelCost L hc.le _ _) hlt
    have h4 := four_width_lt_of_budget L hs hc (hκ s (by omega)) (hκle s (by omega)) hadm hlt
      (hwL s (by omega) hcost)
    obtain ⟨m, hmk, hmj, hm2, hm4⟩ := exists_threshold_for_outsider hk hM htM hj h4
    exact hout (R.run_outsider_certified hmk hmj hm2 hm4 (hknife s))

/-- Confidence parameter of round `s` in the anytime schedule (risk `d / (n (s+1)(s+2))`). -/
noncomputable def kappaRound (n : ℕ) (d : ℝ) (s : ℕ) : ℝ :=
  2 * log (2 / (d / (n * ((s + 1) * (s + 2)))))

lemma kappaRound_eq (n : ℕ) (d : ℝ) (s : ℕ) :
    kappaRound n d s = 2 * log (2 * (n * ((s + 1) * (s + 2))) / d) := by
  unfold kappaRound; congr 2; field_simp

lemma kappaRound_pos (hn : 0 < n) {d : ℝ} (hd : 0 < d) (hd1 : d ≤ 1) (s : ℕ) :
    0 < kappaRound n d s := by
  rw [kappaRound_eq]
  have hnr : (1:ℝ) ≤ n := by exact_mod_cast hn
  have h1 : (1:ℝ) ≤ (s + 1) * (s + 2) := by nlinarith [(Nat.cast_nonneg s : (0:ℝ) ≤ s)]
  have h2 : 1 < 2 * (n * ((s + 1) * (s + 2))) / d := by
    rw [lt_div_iff₀ hd]; nlinarith
  have := Real.log_pos h2
  linarith

lemma kappaRound_mono (hn : 0 < n) {d : ℝ} (hd : 0 < d) {s T : ℕ} (hsT : s ≤ T) :
    kappaRound n d s ≤ kappaRound n d T := by
  rw [kappaRound_eq, kappaRound_eq]
  have hnr : (1:ℝ) ≤ n := by exact_mod_cast hn
  have hs : (s:ℝ) ≤ T := by exact_mod_cast hsT
  have h0 : 0 < 2 * (n * ((s + 1) * (s + 2))) / d := by positivity
  have hle : 2 * (n * ((s + 1) * (s + 2))) / d ≤ 2 * (n * ((T + 1) * (T + 2))) / d := by
    apply div_le_div_of_nonneg_right _ hd.le
    have : ((s:ℝ) + 1) * (s + 2) ≤ (T + 1) * (T + 2) := by
      nlinarith [(Nat.cast_nonneg s : (0:ℝ) ≤ s)]
    nlinarith
  linarith [Real.log_le_log h0 hle]

/-- With the level schedule `lev` (level `lev s` in round `s`, with bias `(lev s).b` and variance
proxy `(lev s).s²`) and `⌊B₀ 2^s / (lev s).c⌋` shots in round `s`, the DRQR-S round half-width
equals `halfWidth (lev s) (kappaRound n d s) ⌊B₀ 2^s / (lev s).c⌋`. -/
theorem homRadius_eq_halfWidth (lev : ℕ → Level) (hs : ∀ s, 0 ≤ (lev s).s) (B₀ d : ℝ) (s : ℕ) :
    homRadius n (fun s => (lev s).b) (fun s => ((lev s).s ^ 2).toNNReal)
        (fun s => ⌊B₀ * 2 ^ s / (lev s).c⌋₊) d s =
      halfWidth (lev s) (kappaRound n d s) (⌊B₀ * 2 ^ s / (lev s).c⌋₊ : ℕ) := by
  unfold homRadius halfWidth kappaRound
  rw [Real.coe_toNNReal _ (sq_nonneg _)]
  congr 1
  rw [show 2 * (lev s).s ^ 2 * log (2 / (d / (n * ((s + 1) * (s + 2))))) /
        (⌊B₀ * 2 ^ s / (lev s).c⌋₊ : ℕ)
      = (lev s).s ^ 2 * (2 * log (2 / (d / (n * ((s + 1) * (s + 2))))) /
        (⌊B₀ * 2 ^ s / (lev s).c⌋₊ : ℕ)) by ring,
    Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (hs s)]

open Classical in
/-- Quantum budget spent on candidate `i` in rounds `0..T-1`: round `0`, plus every round `s+1`
in which `i` was still uncertified after round `s`, each at cost `B₀ 2^s`. -/
noncomputable def drqrsSpend (B : ℕ → Box n) (k : ℕ) (B₀ : ℝ) (T : ℕ) (i : Fin n) : ℝ :=
  ∑ s ∈ (range T).filter
      (fun s => s = 0 ∨ ∃ s', s = s' + 1 ∧ ¬ CertainIn (B s') k i ∧ ¬ CertainOut (B s') k i),
    B₀ * 2 ^ s

/-- The DRQR-S boxes on sample `ω` with level schedule `lev` and doubling budgets `B₀ 2^s`:
round `s` uses `⌊B₀ 2^s / (lev s).c⌋` shots of level `lev s`. -/
noncomputable def drqrsLadderBox {Ω : Type*} (k : ℕ) (μ : Fin n → ℝ) (β : Fin n → ℕ → ℝ)
    (Z : Fin n → ℕ → ℕ → Ω → ℝ) (lev : ℕ → Level) (B₀ d : ℝ) (ω : Ω) : ℕ → Box n :=
  drqrsBox k (fun i s => shotMean (μ i) (β i s) (Z i s) ⌊B₀ * 2 ^ s / (lev s).c⌋₊ ω)
    (homRadius n (fun s => (lev s).b) (fun s => ((lev s).s ^ 2).toNNReal)
      (fun s => ⌊B₀ * 2 ^ s / (lev s).c⌋₊) d)

/-- **DRQR-S cost bound on a fidelity ladder, with probability `≥ 1 − d`.**
`ladder : Fin m → Level` is the fidelity ladder. In round `s` DRQR-S uses the level `lev s`,
with budget `B₀ 2^s ≥ (lev s).c`, and the anytime confidence schedule `kappaRound`. The schedule
is synchronised: the level depends only on the round. Hypothesis `hbest` is the arg-min rule
(step L8): the chosen level's half-width is at most that of every ladder level affordable at the
same budget. Shots are
independent and sub-Gaussian with variance proxy `(lev s).s²`, with bias `|β| ≤ (lev s).b`. `t`
is a threshold with exactly `k` true scores above it, all of them at least `M > t`. Then, except
on an event of probability at most `d`, for every horizon `T` and every ladder level `ℓ`:
* every true insider `i` whose gap is admissible at `ℓ` costs at most
  `B₀ + 4 · levelCost (ladder ℓ) κ_T ((μ i − t)/2)`;
* every true outsider `j` whose gap is admissible at `ℓ`, with no knife-edge tie along the run,
  costs at most `B₀ + 4 · levelCost (ladder ℓ) κ_T ((M − μ j)/2)`.
Here `κ_T = kappaRound n d T`. Taking the best admissible `ℓ` gives the bound `B₀ + 4 Φᵢ` with
`Φᵢ` the cheapest admissible level cost. -/
theorem drqrs_cost_whp {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (hn : 0 < n) (k : ℕ) (μ : Fin n → ℝ) (β : Fin n → ℕ → ℝ) (Z : Fin n → ℕ → ℕ → Ω → ℝ)
    {m : ℕ} (ladder : Fin m → Level) (hsl : ∀ ℓ, 0 < (ladder ℓ).s) (hcl : ∀ ℓ, 0 < (ladder ℓ).c)
    (lev : ℕ → Level) (hs : ∀ s, 0 < (lev s).s) (hc : ∀ s, 0 < (lev s).c) {B₀ d : ℝ}
    (hB₀c : ∀ s, (lev s).c ≤ B₀ * 2 ^ s) (hB₀ : 0 < B₀)
    (hbest : ∀ s ℓ, (ladder ℓ).c ≤ B₀ * 2 ^ s → halfWidth (lev s) (kappaRound n d s) (⌊B₀ * 2 ^ s / (lev s).c⌋₊ : ℕ) ≤
      halfWidth (ladder ℓ) (kappaRound n d s) (⌊B₀ * 2 ^ s / (ladder ℓ).c⌋₊ : ℕ))
    (hd : 0 < d) (hd1 : d ≤ 1)
    (hind : ∀ i s, iIndepFun (Z i s) P)
    (hsub : ∀ i s j, HasSubgaussianMGF (Z i s j) ((lev s).s ^ 2).toNNReal P)
    (hβ : ∀ i s, |β i s| ≤ (lev s).b)
    {t M : ℝ} (hk : (univ.filter (fun l => t < μ l)).card = k) (hM : ∀ l, t < μ l → M ≤ μ l)
    (htM : t < M) :
    P {ω | ¬ ∀ T ℓ,
      (∀ i, t < μ i → Admissible (ladder ℓ) ((μ i - t) / 2) →
        drqrsSpend (drqrsLadderBox k μ β Z lev B₀ d ω) k B₀ T i ≤
          B₀ + 4 * levelCost (ladder ℓ) (kappaRound n d T) ((μ i - t) / 2)) ∧
      (∀ j, ¬ t < μ j → Admissible (ladder ℓ) ((M - μ j) / 2) →
        (∀ s l, CertainIn (drqrsLadderBox k μ β Z lev B₀ d ω s) k l →
          (drqrsLadderBox k μ β Z lev B₀ d ω s).hi j ≠
            (drqrsLadderBox k μ β Z lev B₀ d ω s).lo l) →
        drqrsSpend (drqrsLadderBox k μ β Z lev B₀ d ω) k B₀ T j ≤
          B₀ + 4 * levelCost (ladder ℓ) (kappaRound n d T) ((M - μ j) / 2))} ≤
      ENNReal.ofReal d := by
  have hN : ∀ s : ℕ, 0 < ⌊B₀ * 2 ^ s / (lev s).c⌋₊ := by
    intro s
    apply Nat.floor_pos.mpr
    rw [le_div_iff₀ (hc s), one_mul]
    exact hB₀c s
  have hcpos : ∀ s : ℕ, 0 < ((lev s).s ^ 2).toNNReal := fun s =>
    Real.toNNReal_pos.mpr (by have := hs s; positivity)
  refine le_trans (measure_mono ?_) (drqrs_run_whp P k μ β (fun s => (lev s).b) Z
    (fun s => ((lev s).s ^ 2).toNNReal) (fun s => ⌊B₀ * 2 ^ s / (lev s).c⌋₊) hd hd1 hind hcpos
    hsub hβ hN)
  intro ω hω
  simp only [Set.mem_setOf_eq] at hω ⊢
  rintro ⟨R, hR⟩
  apply hω
  intro T ℓ
  have hwL : ∀ s < T, (ladder ℓ).c ≤ B₀ * 2 ^ s → homRadius n (fun s => (lev s).b) (fun s => ((lev s).s ^ 2).toNNReal)
      (fun s => ⌊B₀ * 2 ^ s / (lev s).c⌋₊) d s ≤
        halfWidth (ladder ℓ) (kappaRound n d s) (⌊B₀ * 2 ^ s / (ladder ℓ).c⌋₊ : ℕ) :=
    fun s _ hcs => (homRadius_eq_halfWidth lev (fun s => (hs s).le) B₀ d s).le.trans (hbest s ℓ hcs)
  have hκ : ∀ s < T, 0 < kappaRound n d s := fun s _ => kappaRound_pos hn hd hd1 s
  have hκle : ∀ s < T, kappaRound n d s ≤ kappaRound n d T :=
    fun s hs => kappaRound_mono hn hd hs.le
  have hRB : R.B = drqrsLadderBox k μ β Z lev B₀ d ω := hR
  refine ⟨fun i hi hadm => ?_, fun j hj hadm hknife => ?_⟩
  · have := drqr_cost_insider_level_horizon R hk hi (ladder ℓ) (hsl ℓ) (hcl ℓ) hB₀ T hκ hκle
      hadm hwL
    rw [hRB] at this
    exact this
  · rw [← hRB] at hknife
    have := drqr_cost_outsider_level_horizon R hk hM htM hj (ladder ℓ) (hsl ℓ) (hcl ℓ) hB₀ T hκ
      hκle hadm hwL hknife
    rw [hRB] at this
    exact this

/-- **Single-level special case** of `drqrs_cost_whp`: one level `L`, used in every round, with
`B₀ ≥ L.c`. All the schedule hypotheses of the ladder theorem are then discharged. -/
theorem drqrs_cost_whp_single {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω)
    [IsProbabilityMeasure P] (hn : 0 < n) (k : ℕ) (μ : Fin n → ℝ) (β : Fin n → ℕ → ℝ)
    (Z : Fin n → ℕ → ℕ → Ω → ℝ) (L : Level) (hs : 0 < L.s) (hc : 0 < L.c) {B₀ d : ℝ}
    (hB₀c : L.c ≤ B₀) (hd : 0 < d) (hd1 : d ≤ 1) (hind : ∀ i s, iIndepFun (Z i s) P)
    (hsub : ∀ i s j, HasSubgaussianMGF (Z i s j) (L.s ^ 2).toNNReal P)
    (hβ : ∀ i s, |β i s| ≤ L.b)
    {t M : ℝ} (hk : (univ.filter (fun l => t < μ l)).card = k) (hM : ∀ l, t < μ l → M ≤ μ l)
    (htM : t < M) :
    P {ω | ¬ ∀ T,
      (∀ i, t < μ i → Admissible L ((μ i - t) / 2) →
        drqrsSpend (drqrsLadderBox k μ β Z (fun _ => L) B₀ d ω) k B₀ T i ≤
          B₀ + 4 * levelCost L (kappaRound n d T) ((μ i - t) / 2)) ∧
      (∀ j, ¬ t < μ j → Admissible L ((M - μ j) / 2) →
        (∀ s l, CertainIn (drqrsLadderBox k μ β Z (fun _ => L) B₀ d ω s) k l →
          (drqrsLadderBox k μ β Z (fun _ => L) B₀ d ω s).hi j ≠
            (drqrsLadderBox k μ β Z (fun _ => L) B₀ d ω s).lo l) →
        drqrsSpend (drqrsLadderBox k μ β Z (fun _ => L) B₀ d ω) k B₀ T j ≤
          B₀ + 4 * levelCost L (kappaRound n d T) ((M - μ j) / 2))} ≤
      ENNReal.ofReal d := by
  have hB₀ : 0 < B₀ := lt_of_lt_of_le hc hB₀c
  refine le_trans (measure_mono ?_) (drqrs_cost_whp P hn k μ β Z (fun _ : Fin 1 => L)
    (fun _ => hs) (fun _ => hc) (fun _ => L) (fun _ => hs) (fun _ => hc)
    (fun s => le_trans hB₀c (le_mul_of_one_le_right hB₀.le (one_le_pow₀ (by norm_num)))) hB₀
    (fun _ _ _ => le_rfl) hd hd1 hind hsub hβ hk hM htM)
  intro ω hω
  simp only [Set.mem_setOf_eq] at hω ⊢
  intro h
  exact hω fun T => h T 0

end DRQR.Stage5

end
