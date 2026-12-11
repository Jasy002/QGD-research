module

public import Mathlib
public import RequestProject.CertificationComplexity
public import RequestProject.AdaptiveDRQR

/-!
# Stage 3: closing formal gaps identified in the Stage-3 audit

* `stale_certainIn_separated` : mirror of `stale_certainOut_separated`. A candidate that was
  certified in earlier either has its lower bound above the threshold or is (weakly) above the
  upper bound of every true outsider.
* `round_certifies_out` : the rejected-candidate side of the round lemma (previously a hand
  argument). The only remaining non-formal point is the knife-edge equality
  `B.hi j = B.lo l`, which is excluded by an explicit strict hypothesis.
* `bias_limited_indistinguishable_multilevel` : the bias-floor indistinguishability for a whole
  fidelity ladder with per-(candidate, level) bias bounds; the relevant floor is the smallest
  bias bound of each candidate over all levels.
* `bias_limited_certify_prob_le` : in the bias-limited region, any procedure that is
  `δ`-correct (wrong certified labels with probability at most `δ` on every admissible instance)
  certifies the boundary candidate, in either direction, with probability at most `2 δ`.
* `midpoint_radius_vs_threshold` : the statistical radius needed at the midpoint threshold is at
  least half the radius needed at any feasible threshold (hand step of the Stage-2 oracle
  comparison).
* `limit_ambiguous_indistinguishable`, `favourable_bias_certifies_below_threshold` : the
  instance-level feasibility condition is ambiguity of the infinite-shot box `[ν - b, ν + b]`
  built from the *biased* means `ν`; the pairwise threshold `μ i - μ j > 2 (b i + b j)` is the
  worst case over admissible biases, and some instances below it are certifiable.
* `bias_limited_pair_indistinguishable`, `bias_limited_joint_certify_le` : the necessity half of
  the pairwise threshold for **every** insider/outsider pair (heterogeneous bias bounds), and the
  consequence that a complete certificate has probability at most `δ` below it.
* `inTopK_add_const`, `binding_rank_protein_invariant` : top-`k` is shift-invariant, so a
  protein energy shared by all candidates (and the error of one shared estimate of it) cancels
  from the screening decision.
* `box_certifies_insider`, `box_certifies_outsider` : per-box assembly of the cost argument
  under the synchronized-width invariant (every candidate certified or of width at most `2r`).
-/

@[expose] public section

namespace DRQR

open Finset MeasureTheory

variable {n : ℕ}

/-- **Stale in-certificates.** Let `m` be a threshold with exactly `k` candidates strictly above it
and suppose every true insider lies strictly above `m`. If `l` is certified in by valid evidence
and `j` is a true outsider, then either `B.lo l > m` or `B.hi j ≤ B.lo l`. -/
theorem stale_certainIn_separated {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ) {k : ℕ}
    {m : ℝ} (hk : (univ.filter (fun l => m < μ l)).card = k) {l j : Fin n}
    (hj : ¬ m < μ j) (hl : CertainIn B k l) : m < B.lo l ∨ B.hi j ≤ B.lo l := by
  by_contra hcon
  push_neg at hcon
  obtain ⟨h1, h2⟩ := hcon
  unfold CertainIn at hl
  have hjl : j ≠ l := by
    intro h
    rw [← h] at hl
    have hin := certainIn_sound hμ hl
    unfold InTopK at hin
    have : (univ.filter (fun l' => m < μ l')).card ≤ (univ.filter (fun x => μ j < μ x)).card := by
      apply card_le_card
      intro x hx
      simp only [mem_filter, mem_univ, true_and] at hx ⊢
      push_neg at hj
      linarith
    omega
  set T := univ.filter (fun l' => m < μ l') with hT
  have hsub : insert j (T.erase l) ⊆ univ.filter (fun j' => j' ≠ l ∧ B.lo l < B.hi j') := by
    intro x hx
    simp only [mem_insert, mem_erase, hT, mem_filter, mem_univ, true_and] at hx
    simp only [mem_filter, mem_univ, true_and]
    rcases hx with rfl | ⟨hxl, hxm⟩
    · exact ⟨hjl, h2⟩
    · exact ⟨hxl, by linarith [(hμ x).2]⟩
  have hjT : j ∉ T.erase l := by
    simp only [mem_erase, hT, mem_filter, mem_univ, true_and]; tauto
  have hcard := card_le_card hsub
  rw [card_insert_of_notMem hjT] at hcard
  have : k ≤ (T.erase l).card + 1 := by
    have := pred_card_le_card_erase (s := T) (a := l)
    rw [← hk]; omega
  omega

/-- **Round lemma, rejected side.** Valid evidence `B`, a threshold `m` with exactly `k`
candidates strictly above it, and a true outsider `j` whose interval has width at most `2r`
with `2r < m - μ j`. Suppose every true insider `l` is either *live* (width at most `2r` and
`4r < μ l - μ j`) or already separated (`m < B.lo l` or `B.hi j < B.lo l`). Then `j` is
certified out. -/
theorem round_certifies_out {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ) {k : ℕ} {m r : ℝ}
    (hk : (univ.filter (fun l => m < μ l)).card = k) {j : Fin n}
    (hwj : B.hi j - B.lo j ≤ 2 * r) (hfar : 2 * r < m - μ j)
    (hin : ∀ l, m < μ l →
      (B.hi l - B.lo l ≤ 2 * r ∧ 4 * r < μ l - μ j) ∨ m < B.lo l ∨ B.hi j < B.lo l) :
    CertainOut B k j := by
  unfold CertainOut
  have hhij : B.hi j ≤ μ j + 2 * r := by linarith [(hμ j).1]
  rw [← hk]
  apply card_le_card
  intro l hl
  simp only [mem_filter, mem_univ, true_and] at hl ⊢
  refine ⟨fun h => ?_, ?_⟩
  · rw [h] at hl; linarith [(hμ j).1, (hμ j).2]
  rcases hin l hl with ⟨hwl, hgap⟩ | hlt | hlt
  · linarith [(hμ l).2]
  · linarith
  · exact hlt

/-- **Bias-floor indistinguishability for a whole fidelity ladder.** Biases are indexed by
candidate and level, with bounds `b i ℓ`. Let `bmin i` be a lower bound (e.g. the minimum) of the
bias bounds of candidate `i` over all levels. If the boundary pair satisfies
`μ i - μ j ≤ 2 (bmin i + bmin j)`, there is a second instance and admissible biases producing the
**same biased mean at every (candidate, level)**, while `j` is out under `μ` and in under `μ'`. -/
theorem bias_limited_indistinguishable_multilevel {L : ℕ} {μ : Fin n → ℝ}
    {b : Fin n → Fin L → ℝ} {bmin : Fin n → ℝ} (hbmin : ∀ l, 0 ≤ bmin l)
    (hle : ∀ l ℓ, bmin l ≤ b l ℓ) {k : ℕ} {i j : Fin n}
    (hj : (univ.filter (fun l => μ j < μ l)).card = k) (hij : μ j < μ i)
    (hgap : μ i - μ j ≤ 2 * (bmin i + bmin j)) :
    ∃ μ' : Fin n → ℝ, ∃ β β' : Fin n → Fin L → ℝ, (∀ l ℓ, |β l ℓ| ≤ b l ℓ) ∧
      (∀ l ℓ, |β' l ℓ| ≤ b l ℓ) ∧ (∀ l ℓ, μ l + β l ℓ = μ' l + β' l ℓ) ∧
      ¬ InTopK k μ j ∧ InTopK k μ' j := by
  obtain ⟨μ', β, β', h1, h2, heq, h3, h4⟩ := bias_limited_indistinguishable hbmin hj hij hgap
  exact ⟨μ', fun l _ => β l, fun l _ => β' l, fun l ℓ => (h1 l).trans (hle l ℓ),
    fun l ℓ => (h2 l).trans (hle l ℓ), fun l _ => heq l, h3, h4⟩

/-- **δ-correct procedures essentially never certify below the bias floor.** The observation
record of a procedure has a law depending only on the table of biased means
`(μ l + β l ℓ)_{l, ℓ}` (this covers any adaptive choice of candidates, levels and shot counts).
Let `Din`/`Dout` be the events "the procedure certifies `j` in / out". Assume the procedure is
`δ`-correct for `j`: on every instance `(μ₀, β₀)` with admissible biases, a wrong certified label
for `j` has probability at most `δ`. Under the bias-floor condition there is an admissible
instance `(μ, β)` on which the probability of certifying `j` at all is at most `2 δ` (and the same
holds on the alternative instance, which has the same law). -/
theorem bias_limited_certify_prob_le {Ω : Type*} [MeasurableSpace Ω] {L : ℕ}
    (law : (Fin n → Fin L → ℝ) → Measure Ω) {Din Dout : Set Ω}
    {b : Fin n → Fin L → ℝ} {bmin : Fin n → ℝ} (hbmin : ∀ l, 0 ≤ bmin l)
    (hle : ∀ l ℓ, bmin l ≤ b l ℓ) {k : ℕ} {δ : ENNReal}
    (hcorrect : ∀ (μ₀ : Fin n → ℝ) (β₀ : Fin n → Fin L → ℝ), (∀ l ℓ, |β₀ l ℓ| ≤ b l ℓ) →
      ∀ j, (¬ InTopK k μ₀ j → law (fun l ℓ => μ₀ l + β₀ l ℓ) Din ≤ δ) ∧
        (InTopK k μ₀ j → law (fun l ℓ => μ₀ l + β₀ l ℓ) Dout ≤ δ))
    {μ : Fin n → ℝ} {i j : Fin n}
    (hj : (univ.filter (fun l => μ j < μ l)).card = k) (hij : μ j < μ i)
    (hgap : μ i - μ j ≤ 2 * (bmin i + bmin j)) :
    ∃ μ' : Fin n → ℝ, ∃ β β' : Fin n → Fin L → ℝ, (∀ l ℓ, |β l ℓ| ≤ b l ℓ) ∧
      (∀ l ℓ, |β' l ℓ| ≤ b l ℓ) ∧ ¬ InTopK k μ j ∧ InTopK k μ' j ∧
      law (fun l ℓ => μ l + β l ℓ) = law (fun l ℓ => μ' l + β' l ℓ) ∧
      law (fun l ℓ => μ l + β l ℓ) (Din ∪ Dout) ≤ 2 * δ := by
  obtain ⟨μ', β, β', h1, h2, heq, h3, h4⟩ :=
    bias_limited_indistinguishable_multilevel hbmin hle hj hij hgap
  have hsame : (fun l ℓ => μ l + β l ℓ) = (fun l ℓ => μ' l + β' l ℓ) := by
    funext l ℓ; exact heq l ℓ
  refine ⟨μ', β, β', h1, h2, h3, h4, congrArg law hsame, ?_⟩
  have hA := (hcorrect μ β h1 j).1 h3
  have hB := (hcorrect μ' β' h2 j).2 h4
  rw [← hsame] at hB
  calc law (fun l ℓ => μ l + β l ℓ) (Din ∪ Dout)
      ≤ law (fun l ℓ => μ l + β l ℓ) Din + law (fun l ℓ => μ l + β l ℓ) Dout :=
        measure_union_le _ _
    _ ≤ δ + δ := add_le_add hA hB
    _ = 2 * δ := (two_mul δ).symm

/-- **Midpoint versus an arbitrary feasible threshold.** Let `a < c` be the `(k+1)`-th and `k`-th
scores, `t` a threshold with `t - a > 2b` and `c - t > 2b` (feasible for bias floor `b`), and `x` a
score outside `(a, c)`, with `b ≥ 0`. Then the statistical radius required at `t`, `|x - t|/2 - b`, is at most
twice the radius required at the midpoint, `|x - (a+c)/2|/2 - b`. Hence (shots scaling as the
inverse square of the radius) the midpoint allocation costs at most `4` times the allocation at any
feasible threshold. -/
theorem midpoint_radius_vs_threshold {a c t x b : ℝ} (hb0 : 0 ≤ b) (hat : 2 * b < t - a) (htc : 2 * b < c - t)
    (hx : x ≤ a ∨ c ≤ x) :
    |x - t| / 2 - b ≤ 2 * (|x - (a + c) / 2| / 2 - b) := by
  rcases hx with hx | hx
  · rw [abs_of_neg (by linarith : x - t < 0),
      abs_of_neg (by linarith : x - (a + c) / 2 < 0)]
    linarith
  · rw [abs_of_pos (by linarith : 0 < x - t), abs_of_pos (by linarith : 0 < x - (a + c) / 2)]
    linarith

/-- With the same bias bound `b` for both members of a boundary pair, the bias-limited
threshold `μ i - μ j > 2 (b + b)` reads `μ i - μ j > 4 b`. -/
theorem equal_bias_threshold (b g : ℝ) : 2 * (b + b) < g ↔ 4 * b < g := by
  constructor <;> intro h <;> linarith

/-- **Instance-level (not worst-case) feasibility.** Let `ν` be the vector of biased means actually
produced by the fidelity in use and `b ≥ 0` its bias bounds, so that `[ν - b, ν + b]` is the
evidence available in the infinite-shot limit. If candidate `j` is ambiguous for this limit box,
there are two score vectors, both reproducing `ν` exactly with admissible biases, under which `j`
is respectively selected and rejected: no number of shots at these fidelities can settle `j`. -/
theorem limit_ambiguous_indistinguishable {ν b : Fin n → ℝ} (hb : ∀ l, 0 ≤ b l) {k : ℕ}
    {j : Fin n} (hamb : Ambiguous (boxOf ν b) k j) :
    ∃ μ₁ μ₂ β₁ β₂ : Fin n → ℝ, (∀ l, |β₁ l| ≤ b l) ∧ (∀ l, |β₂ l| ≤ b l) ∧
      (∀ l, μ₁ l + β₁ l = ν l) ∧ (∀ l, μ₂ l + β₂ l = ν l) ∧
      InTopK k μ₁ j ∧ ¬ InTopK k μ₂ j := by
  have hwf : (boxOf ν b).WellFormed := fun l => by simp only [boxOf]; linarith [hb l]
  obtain ⟨μ₁, μ₂, h1, h2, hin, hout⟩ := (canFlip_iff_ambiguous hwf k j).2 hamb
  refine ⟨μ₁, μ₂, fun l => ν l - μ₁ l, fun l => ν l - μ₂ l, fun l => ?_, fun l => ?_,
    fun l => by ring, fun l => by ring, hin, hout⟩
  · have := h1 l; simp only [boxOf] at this; rw [abs_le]; constructor <;> linarith [this.1, this.2]
  · have := h2 l; simp only [boxOf] at this; rw [abs_le]; constructor <;> linarith [this.1, this.2]

/-- **The worst-case threshold is not an instance-level barrier.** Two candidates, `k = 1`, true
scores `(1, 0)`, equal bias bounds `0.3`: the gap `1` is below the worst-case threshold
`2 (0.3 + 0.3) = 1.2`, yet with the (favourable) realised biases `(+0.3, -0.3)` the infinite-shot
limit box `[1.0, 1.6] × [-0.6, 0.0]` certifies both candidates. The bias-floor theorem is a
statement about the worst admissible bias, not about every instance below the threshold. -/
theorem favourable_bias_certifies_below_threshold :
    let μ : Fin 2 → ℝ := ![1, 0]
    let b : Fin 2 → ℝ := ![0.3, 0.3]
    let ν : Fin 2 → ℝ := ![1.3, -0.3]
    μ 0 - μ 1 ≤ 2 * (b 0 + b 1) ∧ (∀ l, |ν l - μ l| ≤ b l) ∧
      CertainIn (boxOf ν b) 1 0 ∧ CertainOut (boxOf ν b) 1 1 := by
  intro μ b ν
  refine ⟨by norm_num [μ, b], fun l => ?_, ?_, ?_⟩
  · fin_cases l <;> norm_num [μ, b, ν, abs_le]
  · unfold CertainIn
    have : (univ.filter (fun j : Fin 2 => j ≠ 0 ∧ (boxOf ν b).lo 0 < (boxOf ν b).hi j)) = ∅ := by
      ext j; fin_cases j <;> norm_num [boxOf, b, ν]
    rw [this]; simp
  · unfold CertainOut
    have : (univ.filter (fun j : Fin 2 => j ≠ 1 ∧ (boxOf ν b).hi 1 < (boxOf ν b).lo j)) = {0} := by
      ext j; fin_cases j <;> norm_num [boxOf, b, ν]
    rw [this]; simp

lemma inTopK_of_above {μ : Fin n → ℝ} {k : ℕ} {m : ℝ}
    (hk : (univ.filter (fun l => m < μ l)).card = k) {i : Fin n} (hi : m < μ i) :
    InTopK k μ i := by
  unfold InTopK
  have hsub : univ.filter (fun x => μ i < μ x) ⊆ (univ.filter (fun l => m < μ l)).erase i := by
    intro x hx
    simp only [mem_filter, mem_univ, true_and, mem_erase] at hx ⊢
    exact ⟨fun h => by rw [h] at hx; exact lt_irrefl _ hx, by linarith⟩
  have hmem : i ∈ univ.filter (fun l => m < μ l) := by simp [hi]
  have := card_le_card hsub
  rw [card_erase_of_mem hmem, hk] at this
  have : 0 < k := by rw [← hk]; exact card_pos.2 ⟨i, hmem⟩
  omega

lemma not_inTopK_of_below {μ : Fin n → ℝ} {k : ℕ} {m : ℝ}
    (hk : (univ.filter (fun l => m < μ l)).card = k) {j : Fin n} (hj : ¬ m < μ j) :
    ¬ InTopK k μ j := by
  unfold InTopK
  push_neg at hj ⊢
  rw [← hk]
  apply card_le_card
  intro x hx
  simp only [mem_filter, mem_univ, true_and] at hx ⊢
  linarith

/-- **Per-box assembly, selected side.** Valid evidence `B` in which every candidate is either
already certified (in or out) or has width at most `2r` (the synchronized-budget invariant of
DRQR-S). Then every true insider `i` with `2r < μ i - m` and `4r < μ i - μ j` for every true
outsider `j` is certified in. -/
theorem box_certifies_insider {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ) {k : ℕ} {m r : ℝ}
    (hk : (univ.filter (fun l => m < μ l)).card = k)
    (hlive : ∀ l, CertainIn B k l ∨ CertainOut B k l ∨ B.hi l - B.lo l ≤ 2 * r)
    {i : Fin n} (hi : m < μ i) (hfar : 2 * r < μ i - m)
    (hgap : ∀ j, ¬ m < μ j → 4 * r < μ i - μ j) : CertainIn B k i := by
  rcases hlive i with h | h | hw
  · exact h
  · exact absurd (inTopK_of_above hk hi) (certainOut_sound hμ h)
  · refine round_certifies_in hμ hk hi hw hfar (fun j hj => ?_)
    rcases hlive j with h | h | hwj
    · exact absurd (certainIn_sound hμ h) (not_inTopK_of_below hk hj)
    · exact Or.inr (stale_certainOut_separated hμ hk hi h)
    · exact Or.inl ⟨hwj, hgap j hj⟩

/-- **Per-box assembly, rejected side.** Same invariant. Every true outsider `j` with
`2r < m - μ j` and `4r < μ l - μ j` for every true insider `l` is certified out, provided the
knife-edge equality `B.hi j = B.lo l` does not occur for an already certified-in `l` (an equality
between two real-valued random quantities; probability zero under continuous noise). -/
theorem box_certifies_outsider {B : Box n} {μ : Fin n → ℝ} (hμ : Consistent B μ) {k : ℕ}
    {m r : ℝ} (hk : (univ.filter (fun l => m < μ l)).card = k)
    (hlive : ∀ l, CertainIn B k l ∨ CertainOut B k l ∨ B.hi l - B.lo l ≤ 2 * r)
    {j : Fin n} (hj : ¬ m < μ j) (hfar : 2 * r < m - μ j)
    (hgap : ∀ l, m < μ l → 4 * r < μ l - μ j)
    (hknife : ∀ l, CertainIn B k l → B.hi j ≠ B.lo l) : CertainOut B k j := by
  rcases hlive j with h | h | hw
  · exact absurd (certainIn_sound hμ h) (not_inTopK_of_below hk hj)
  · exact h
  · refine round_certifies_out hμ hk hw hfar (fun l hl => ?_)
    rcases hlive l with h | h | hwl
    · rcases stale_certainIn_separated hμ hk hj h with h' | h'
      · exact Or.inr (Or.inl h')
      · exact Or.inr (Or.inr (lt_of_le_of_ne h' (hknife l h)))
    · exact absurd (inTopK_of_above hk hl) (certainOut_sound hμ h)
    · exact Or.inl ⟨hwl, hgap l hl⟩

/-- **Pairwise bias-floor indistinguishability (any insider/outsider pair).** Let `i` be a true
insider and `j` a true outsider (inclusive-tie top-`k`) with `μ i - μ j ≤ 2 (b i + b j)`. Then there
is a second score vector and admissible biases giving the **same biased mean at every
(candidate, level)** under which the membership of `i` or of `j` is different. Unlike
`bias_limited_indistinguishable`, `j` need not be the first outsider, so this covers heterogeneous
bias bounds, where the binding pair need not be adjacent at the boundary. -/
theorem bias_limited_pair_indistinguishable {L : ℕ} {μ : Fin n → ℝ}
    {b : Fin n → Fin L → ℝ} {bmin : Fin n → ℝ} (hbmin : ∀ l, 0 ≤ bmin l)
    (hle : ∀ l ℓ, bmin l ≤ b l ℓ) {k : ℕ} {i j : Fin n} (hi : InTopK k μ i)
    (hj : ¬ InTopK k μ j) (hgap : μ i - μ j ≤ 2 * (bmin i + bmin j)) :
    ∃ μ' : Fin n → ℝ, ∃ β β' : Fin n → Fin L → ℝ, (∀ l ℓ, |β l ℓ| ≤ b l ℓ) ∧
      (∀ l ℓ, |β' l ℓ| ≤ b l ℓ) ∧ (∀ l ℓ, μ l + β l ℓ = μ' l + β' l ℓ) ∧
      (¬ InTopK k μ' i ∨ InTopK k μ' j) := by
  classical
  have hne : i ≠ j := fun h => hj (h ▸ hi)
  set β : Fin n → ℝ := fun l => if l = i then -bmin i else if l = j then bmin j else 0 with hβ
  set β' : Fin n → ℝ := fun l => if l = i then bmin i else if l = j then -bmin j else 0 with hβ'
  set μ' : Fin n → ℝ := fun l => μ l + β l - β' l with hμ'
  have hβb : ∀ l, |β l| ≤ bmin l := by
    intro l; simp only [hβ]; split_ifs <;> subst_vars <;> simp [abs_of_nonneg (hbmin _), hbmin]
  have hβ'b : ∀ l, |β' l| ≤ bmin l := by
    intro l; simp only [hβ']; split_ifs <;> subst_vars <;> simp [abs_of_nonneg (hbmin _), hbmin]
  refine ⟨μ', fun l _ => β l, fun l _ => β' l, fun l ℓ => (hβb l).trans (hle l ℓ),
    fun l ℓ => (hβ'b l).trans (hle l ℓ), fun l _ => by simp [hμ'], ?_⟩
  have hμ'i : μ' i = μ i - 2 * bmin i := by simp [hμ', hβ, hβ']; ring
  have hμ'j : μ' j = μ j + 2 * bmin j := by simp [hμ', hβ, hβ', hne.symm]; ring
  by_contra hcon
  push_neg at hcon
  obtain ⟨hi', hj'⟩ := hcon
  unfold InTopK at hi' hj'
  push_neg at hj'
  have hsub : univ.filter (fun x => μ' j < μ' x) ⊆ univ.filter (fun x => μ' i < μ' x) := by
    intro x hx
    simp only [mem_filter, mem_univ, true_and] at hx ⊢
    rw [hμ'i]; rw [hμ'j] at hx; linarith
  have := card_le_card hsub
  omega

/-- **Below the pairwise bias floor, full certification has probability at most `δ`.** With
the notation of `bias_limited_certify_prob_le`, let `Din i` / `Dout j` be the events "the procedure
certifies `i` in" / "certifies `j` out". If the procedure is `δ`-correct on every admissible
instance and an insider/outsider pair violates the pairwise threshold, then on some admissible
instance (true scores `μ`, adversarial biases) the probability of certifying *both* `i` in and `j`
out, which is necessary for a complete certificate, is at most `δ`. -/
theorem bias_limited_joint_certify_le {Ω : Type*} [MeasurableSpace Ω] {L : ℕ}
    (law : (Fin n → Fin L → ℝ) → Measure Ω) {Din Dout : Fin n → Set Ω}
    {b : Fin n → Fin L → ℝ} {bmin : Fin n → ℝ} (hbmin : ∀ l, 0 ≤ bmin l)
    (hle : ∀ l ℓ, bmin l ≤ b l ℓ) {k : ℕ} {δ : ENNReal}
    (hcorrect : ∀ (μ₀ : Fin n → ℝ) (β₀ : Fin n → Fin L → ℝ), (∀ l ℓ, |β₀ l ℓ| ≤ b l ℓ) →
      ∀ x, (¬ InTopK k μ₀ x → law (fun l ℓ => μ₀ l + β₀ l ℓ) (Din x) ≤ δ) ∧
        (InTopK k μ₀ x → law (fun l ℓ => μ₀ l + β₀ l ℓ) (Dout x) ≤ δ))
    {μ : Fin n → ℝ} {i j : Fin n} (hi : InTopK k μ i) (hj : ¬ InTopK k μ j)
    (hgap : μ i - μ j ≤ 2 * (bmin i + bmin j)) :
    ∃ β : Fin n → Fin L → ℝ, (∀ l ℓ, |β l ℓ| ≤ b l ℓ) ∧
      law (fun l ℓ => μ l + β l ℓ) (Din i ∩ Dout j) ≤ δ := by
  obtain ⟨μ', β, β', h1, h2, heq, hflip⟩ :=
    bias_limited_pair_indistinguishable hbmin hle hi hj hgap
  have hsame : (fun l ℓ => μ l + β l ℓ) = (fun l ℓ => μ' l + β' l ℓ) := by
    funext l ℓ; exact heq l ℓ
  refine ⟨β, h1, ?_⟩
  rw [hsame]
  rcases hflip with h | h
  · exact (measure_mono Set.inter_subset_left).trans ((hcorrect μ' β' h2 i).1 h)
  · exact (measure_mono Set.inter_subset_right).trans ((hcorrect μ' β' h2 j).2 h)

/-- **Top-`k` is shift-invariant.** Adding the same constant to every score does not change any
membership. -/
theorem inTopK_add_const (k : ℕ) (μ : Fin n → ℝ) (c : ℝ) (i : Fin n) :
    InTopK k (fun l => μ l + c) i ↔ InTopK k μ i := by
  unfold InTopK
  simp only [add_lt_add_iff_right]

/-- **A shared protein energy does not affect the ranking.** When every candidate ligand is scored
against the same protein, the top-`k` decision for `E_complex i - E_protein - E_ligand i` is the
decision for `E_complex i - E_ligand i`. Hence the protein energy (and any error in a single shared
estimate of it) is irrelevant to the decision; the per-candidate bias bound for ranking is
`b_complex + b_ligand`, not `b_complex + b_protein + b_ligand`. -/
theorem binding_rank_protein_invariant (k : ℕ) (Ec El : Fin n → ℝ) (Ep : ℝ) (i : Fin n) :
    InTopK k (fun l => Ec l - Ep - El l) i ↔ InTopK k (fun l => Ec l - El l) i := by
  have : (fun l => Ec l - Ep - El l) = (fun l => (Ec l - El l) + (-Ep)) := by
    funext l; ring
  rw [this, inTopK_add_const]

end DRQR

end
