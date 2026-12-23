module

public import Mathlib
public import RequestProject.DecisionRelevance

/-!
# Calibrated quantum necessity: the advantage-eligible decision set

Formal core of the refined research proposal
`output-final_aristotle/REFINED_RESEARCH_PROPOSAL.md` (§6, §8.1, Appendix A;
Aim 1, hypotheses H1/H3).

A *decision* `d` has a true signed reference gap `g` (e.g. an isomer or
spin-state energy difference; only `|g|` matters for certification).

* `bhat` is the calibrated systematic-error floor of the quantum estimator
  (exact active-space answer plus classical corrections, in the proposal's
  Stage-1 emulation model). No number of shots reduces this floor; cf.
  `level_cannot_resolve` in `FidelityLadder.lean` and the band results in
  `QDecisionBand.lean` (`sign_determined_iff`, `stop_rule_sound`), which this
  file reuses by statement, not by re-proof.
* `bS` is the error bound of the best available classical (SOTA) method for
  the same decision.
* `gh` is the classical/SOTA *estimate* of the signed gap, with estimation
  bound `best`: `|gh - g| ≤ best` on its coverage event.

The *advantage-eligible* predicate is

`AdvantageEligible g bhat bS ↔ 2·bhat < |g| ∧ |g| ≤ 2·bS`,

i.e. the quantum estimator can certify the decision's sign at its floor
while the SOTA classical bound cannot. Because `g` is not observed, the
proposal identifies the eligible set only up to the band
`AdvantageSurely ⊆ AdvantageEligible ⊆ AdvantagePossibly` defined below.

Main results:

* `advantage_eligibility_band` (H1/P2): the inclusions hold whenever
  `|gh - g| ≤ best`. Set-level version: `advantage_eligibility_band_set`.
* `advantage_band_sharp_low`, `advantage_band_sharp_high`: both inclusions
  are strict in general — the band cannot be narrowed without extra
  assumptions (sharpness counterexamples required by H1).
* `advantage_band_tight_zero_best`: with a perfect estimate (`best = 0`,
  `gh = g`) the band collapses to the eligible set (the other tightness
  direction).
* `advantage_eligibility_mono` (H3/P3): eligibility is monotone — a smaller
  quantum floor or a weaker classical bound can only enlarge the set.
  Set-level version: `advantage_eligibility_mono_set`.
* `advantage_requires_floor_order` (P7): eligibility implies
  `bhat < bS`. Set-level corollary:
  `advantage_empty_of_floor_order` — if `bS ≤ bhat` for every decision,
  the advantage-eligible set is empty, so SOTA-relative quantum advantage
  is impossible in that population regardless of shot count.
* Ladder nesting (P3, sequence form): for a pointwise-nondecreasing ladder
  of classical bounds `bS k`, eligible sets are nested
  (`advantage_eligibility_ladder_nesting`, `…_nesting_le`), and a nonempty
  eligible set yields a decision with `bhat < bS d`
  (`advantage_exists_floor_order_of_nonempty`).

Assumptions A1–A7 of the proposal remain hypotheses of these theorems
(exchangeability/calibration validity is *assumed* here via the stated
bounds; it is tested empirically in the census work package, not proved).
-/

@[expose] public section

namespace DRQR

/-- A decision with true signed gap `g` is *advantage-eligible* at quantum
floor `bhat` against a classical bound `bS` when the quantum floor certifies
its sign (`2·bhat < |g|`) but the classical bound does not (`|g| ≤ 2·bS`). -/
def AdvantageEligible (g bhat bS : ℝ) : Prop :=
  2 * bhat < |g| ∧ |g| ≤ 2 * bS

/-- Surely eligible: every signed gap compatible with the estimate `gh`
within `best` is advantage-eligible. -/
def AdvantageSurely (g gh bhat bS best : ℝ) : Prop :=
  2 * bhat < |gh| - best ∧ |gh| + best ≤ 2 * bS

/-- Possibly eligible: some signed gap compatible with the estimate `gh`
within `best` is advantage-eligible. -/
def AdvantagePossibly (g gh bhat bS best : ℝ) : Prop :=
  2 * bhat < |gh| + best ∧ |gh| - best ≤ 2 * bS

/-- H1/P2: under the estimation bound `|gh - g| ≤ best`, the surely-eligible
condition implies eligibility, and eligibility implies possibly-eligible. -/
theorem advantage_eligibility_band {g gh bhat bS best : ℝ} (h : |gh - g| ≤ best) :
    (AdvantageSurely g gh bhat bS best → AdvantageEligible g bhat bS) ∧
    (AdvantageEligible g bhat bS → AdvantagePossibly g gh bhat bS best) := by
  have h1 : |gh| - |g| ≤ best := le_trans (abs_sub_abs_le_abs_sub gh g) h
  have hge : |g - gh| ≤ best := by
    rw [abs_sub_comm]
    exact h
  have h2 : |g| - |gh| ≤ best := le_trans (abs_sub_abs_le_abs_sub g gh) hge
  constructor
  · rintro ⟨ha, hb⟩
    constructor <;> linarith
  · rintro ⟨ha, hb⟩
    constructor <;> linarith

/-- Sharpness, lower inclusion: an eligible decision need not be surely
eligible (`g = 10`, estimate `9` with bound `1`, floors `4` and `6`). -/
theorem advantage_band_sharp_low :
    AdvantageEligible 10 4 6 ∧ ¬ AdvantageSurely 10 9 4 6 1 ∧
    AdvantagePossibly 10 9 4 6 1 ∧ |(9 : ℝ) - 10| ≤ 1 := by
  norm_num [AdvantageEligible, AdvantageSurely, AdvantagePossibly]

/-- Sharpness, upper inclusion: a possibly-eligible decision need not be
eligible (`g = 7`, estimate `10` with bound `3`, floors `4` and `6`). -/
theorem advantage_band_sharp_high :
    AdvantagePossibly 7 10 4 6 3 ∧ ¬ AdvantageEligible 7 4 6 ∧
    |(10 : ℝ) - 7| ≤ 3 := by
  norm_num [AdvantageEligible, AdvantagePossibly]

/-- Tightness: with a perfect estimate the band collapses — surely-eligible,
eligible and possibly-eligible coincide. -/
theorem advantage_band_tight_zero_best (g bhat bS : ℝ) :
    AdvantageSurely g g bhat bS 0 ↔ AdvantageEligible g bhat bS ∧
    AdvantagePossibly g g bhat bS 0 := by
  simp [AdvantageSurely, AdvantageEligible, AdvantagePossibly]

/-- H3/P3 (predicate form): eligibility is monotone in both floors. -/
theorem advantage_eligibility_mono {g bhat bhat' bS bS' : ℝ}
    (hhat : bhat ≤ bhat') (hS : bS ≤ bS')
    (h : AdvantageEligible g bhat' bS) : AdvantageEligible g bhat bS' := by
  constructor <;> linarith [h.1, h.2]

/-- The advantage-eligible set over an index type of decisions. -/
def AdvantageEligibleSet {ι : Type*} (g : ι → ℝ) (bhat : ℝ) (bS : ι → ℝ) : Set ι :=
  {d | AdvantageEligible (g d) bhat (bS d)}

/-- The surely-eligible set. -/
def AdvantageSurelySet {ι : Type*} (g gh : ι → ℝ) (bhat : ℝ) (bS best : ι → ℝ) : Set ι :=
  {d | AdvantageSurely (g d) (gh d) bhat (bS d) (best d)}

/-- The possibly-eligible set. -/
def AdvantagePossiblySet {ι : Type*} (g gh : ι → ℝ) (bhat : ℝ) (bS best : ι → ℝ) : Set ι :=
  {d | AdvantagePossibly (g d) (gh d) bhat (bS d) (best d)}

/-- H1/P2 (set form): `A*_lo ⊆ A* ⊆ A*_hi` under per-decision estimation bounds. -/
theorem advantage_eligibility_band_set {ι : Type*} {g gh : ι → ℝ}
    {bhat : ℝ} {bS best : ι → ℝ} (h : ∀ d, |gh d - g d| ≤ best d) :
    AdvantageSurelySet g gh bhat bS best ⊆ AdvantageEligibleSet g bhat bS ∧
    AdvantageEligibleSet g bhat bS ⊆ AdvantagePossiblySet g gh bhat bS best := by
  constructor
  · intro d hd
    exact (advantage_eligibility_band (h d)).1 hd
  · intro d hd
    exact (advantage_eligibility_band (h d)).2 hd

/-- H3/P3 (set form): lowering the quantum floor or weakening the classical
bound can only enlarge the eligible set. -/
theorem advantage_eligibility_mono_set {ι : Type*} {g : ι → ℝ}
    {bhat bhat' : ℝ} {bS bS' : ι → ℝ} (hhat : bhat ≤ bhat')
    (hS : ∀ d, bS d ≤ bS' d) :
    AdvantageEligibleSet g bhat' bS ⊆ AdvantageEligibleSet g bhat bS' := by
  intro d hd
  exact advantage_eligibility_mono hhat (hS d) hd

/-- P7 (predicate form): advantage eligibility requires the quantum floor to
be strictly below the classical bound. -/
theorem advantage_requires_floor_order {g bhat bS : ℝ}
    (h : AdvantageEligible g bhat bS) : bhat < bS := by
  linarith [h.1, h.2]

/-- P7 (set form): if the classical bound is no larger than the quantum
floor for every decision, the advantage-eligible set is empty. -/
theorem advantage_empty_of_floor_order {ι : Type*} {g : ι → ℝ}
    {bhat : ℝ} {bS : ι → ℝ} (h : ∀ d, bS d ≤ bhat) :
    AdvantageEligibleSet g bhat bS = ∅ := by
  apply Set.eq_empty_iff_forall_notMem.mpr
  intro d hd
  have hord := advantage_requires_floor_order hd
  linarith [h d]

/-- P3 (ladder form, one step): for a pointwise-nondecreasing ladder of
classical bounds, consecutive eligible sets are nested. -/
theorem advantage_eligibility_ladder_nesting {ι : Type*} {g : ι → ℝ}
    {bhat : ℝ} {bS : ℕ → ι → ℝ} (hmono : ∀ k d, bS k d ≤ bS (k + 1) d) (k : ℕ) :
    AdvantageEligibleSet g bhat (bS k) ⊆ AdvantageEligibleSet g bhat (bS (k + 1)) :=
  advantage_eligibility_mono_set le_rfl (hmono k)

/-- P3 (ladder form): eligible sets are nested along the whole ladder,
`j ≤ k → A*_j ⊆ A*_k` (stronger classical rungs can only shrink eligibility). -/
theorem advantage_eligibility_ladder_nesting_le {ι : Type*} {g : ι → ℝ}
    {bhat : ℝ} {bS : ℕ → ι → ℝ} (hmono : ∀ k d, bS k d ≤ bS (k + 1) d)
    {j k : ℕ} (hjk : j ≤ k) :
    AdvantageEligibleSet g bhat (bS j) ⊆ AdvantageEligibleSet g bhat (bS k) := by
  obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hjk
  clear hjk
  induction t with
  | zero => exact Set.Subset.refl _
  | succ t ih =>
      exact Set.Subset.trans ih
        (advantage_eligibility_mono_set le_rfl (hmono (j + t)))

/-- P7 (existential form): a nonempty eligible set witnesses a decision
whose classical bound strictly exceeds the quantum floor. -/
theorem advantage_exists_floor_order_of_nonempty {ι : Type*} {g : ι → ℝ}
    {bhat : ℝ} {bS : ι → ℝ}
    (h : (AdvantageEligibleSet g bhat bS).Nonempty) : ∃ d, bhat < bS d := by
  obtain ⟨d, hd⟩ := h
  exact ⟨d, advantage_requires_floor_order hd⟩

/-- SES step 4 (certify by refinement): if the shot estimate `gh` is within
`w` of the quantum-model value `gq`, the stop rule `bhat + w < |gh|` can
fire only when the model value itself exceeds the floor. Shot refinement
shrinks `w` but never this necessary condition. -/
theorem ses_stop_requires_exceeding_floor {gq gh bhat w : ℝ}
    (hgh : |gh - gq| ≤ w) (hstop : bhat + w < |gh|) : bhat < |gq| := by
  have h1 := abs_sub_abs_le_abs_sub gh gq
  linarith

/-- Reduction to DRQR (pair decisions are top-1 decisions on two scores):
for a box on `Fin 2` with `k = 1`, candidate `0` is ambiguous iff the two
score intervals overlap in the stated sense. With scores `μ = -E` this is
exactly the SES pair-ordering situation: non-ambiguity is certification of
the ordering in one direction or the other (boundary ties stay ambiguous,
matching `boundary_tie_always_ambiguous` in `AuditFindings`). -/
theorem ses_pair_ambiguous_iff {B : Box 2} :
    Ambiguous B 1 0 ↔ B.lo 0 < B.hi 1 ∧ B.lo 1 ≤ B.hi 0 := by
  have hCI : CertainIn B 1 0 ↔ ¬ B.lo 0 < B.hi 1 := by
    unfold CertainIn
    have hset : Finset.univ.filter (fun j => j ≠ (0 : Fin 2) ∧ B.lo 0 < B.hi j)
        = if B.lo 0 < B.hi 1 then {1} else ∅ := by
      ext j
      fin_cases j <;> split <;> simp_all
    rw [hset]
    by_cases h : B.lo 0 < B.hi 1 <;> simp [h]
  have hCO : CertainOut B 1 0 ↔ B.hi 0 < B.lo 1 := by
    unfold CertainOut
    have hset : Finset.univ.filter (fun j => j ≠ (0 : Fin 2) ∧ B.hi 0 < B.lo j)
        = if B.hi 0 < B.lo 1 then {1} else ∅ := by
      ext j
      fin_cases j <;> split <;> simp_all
    rw [hset]
    by_cases h : B.hi 0 < B.lo 1 <;> simp [h]
  unfold Ambiguous
  rw [hCI, hCO]
  constructor
  · rintro ⟨h1, h2⟩
    constructor
    · simpa using h1
    · linarith [not_lt.mp h2]
  · rintro ⟨h1, h2⟩
    constructor
    · simpa using h1
    · linarith

/-- Reduction, certified form: candidate `0` is not ambiguous (the pair
ordering is settled) iff one score interval lies weakly/strictly above
the other in the `CertainIn`/`CertainOut` senses above. -/
theorem ses_pair_not_ambiguous_iff {B : Box 2} :
    ¬ Ambiguous B 1 0 ↔ B.hi 1 ≤ B.lo 0 ∨ B.hi 0 < B.lo 1 := by
  rw [ses_pair_ambiguous_iff, not_and_or, not_lt, not_le]

/-- SES step 4, contrapositive: at or below the floor (`|gq| ≤ bhat`) the
stop rule never fires, for any shot radius `w`. -/
theorem ses_stop_never_fires_at_floor {gq gh bhat w : ℝ}
    (hfloor : |gq| ≤ bhat) (hgh : |gh - gq| ≤ w) : ¬ bhat + w < |gh| := by
  intro hstop
  have h1 := ses_stop_requires_exceeding_floor hgh hstop
  linarith

/-- Variational bound for sampled/subspace diagonalization (SQD-style):
if `μ` lower-bounds every Rayleigh quotient of `H`, then every nonzero
vector's Rayleigh quotient is at least `μ`. In particular a subspace
ground energy (minimized over a subspace) is bounded below by the global
floor `μ` — subspace restriction can only raise the energy. -/
theorem subspace_rayleigh_ge {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {H : E →ₗ[ℝ] E} {μ : ℝ}
    (hH : ∀ y : E, μ * inner (𝕜 := ℝ) y y ≤ inner (𝕜 := ℝ) y (H y)) {x : E} (hx : x ≠ 0) :
    μ ≤ inner (𝕜 := ℝ) x (H x) / inner (𝕜 := ℝ) x x := by
  have hpos : (0 : ℝ) < inner (𝕜 := ℝ) x x :=
    lt_of_le_of_ne real_inner_self_nonneg (Ne.symm (inner_self_eq_zero.not.mpr hx))
  exact (le_div_iff₀ hpos).mpr (by simpa using hH x)

end DRQR
