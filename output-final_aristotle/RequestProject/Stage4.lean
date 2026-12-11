module

public import Mathlib

/-!
# Stage 4: certification under partially shared (cancelling) systematic error

Model. Candidate `i` evaluated at fidelity level `m` returns, in the infinite-shot limit,
`y i m = μ i + b i m`. The admissible biases at level `m` satisfy

* an absolute bound `|b i m| ≤ B m` (the only information DRQR used), and
* a *differential* bound `|b i m - b k m| ≤ d m i k` (partial error cancellation between
  candidates evaluated at the **same** level; e.g. `d m i k = L m * dist i k`).

Biases at different levels are unrelated. Every pair of evaluations gives a difference constraint
on `μ` (one reference node `none` carries the absolute constraints), so a *certificate* that
`i` beats `j` is a chain of constraints from `i` to `j` of negative total weight — a
shortest-path computation. Main results:

* `chain_bound`, `certificate_sound` : soundness of chain (shortest-path) certificates.
* `exists_potential_of_no_negative_chain`, `consOf_complete`, `certified_iff_negative_chain` :
  exactness. With symmetric differential bounds and consistent data, an order is certified for
  every admissible instance **iff** a negative chain exists (identifiability = negative
  certification distance).
* `negative_cycle_refutes` : a negative cycle refutes the bias model itself.
* `widen_admissible` : finite-shot version (widen `B` by `r` and `d` by `r i + r k`).
* `pair_reversal` : at a single level, a pair with `y i - y j ≤ min (d, 2B)` admits an
  admissible reversal (converse for a single pair).
* `cancellation_beats_absolute_floor` : an instance certified through cancellation although the
  absolute (DRQR) evidence admits a reversal.
* `bridge_certifies`, `bridge_necessary` : two candidates that never share a level are certified
  through a third candidate evaluated at both levels; removing the bridge evaluation destroys the
  certificate.
* `level_need_is_pairwise` : the level a candidate needs depends on a *pair* quantity, so no
  per-candidate routing rule can be optimal.
* `gadget_certified_iff`, `gadD_triangle`, `gadget_plan_cost_ge`, `gadget_plan_of_hitting_set` :
  a polynomial reduction from HITTING SET (a pseudometric Lipschitz-type bias class in which the
  minimum cost of a certifying plan equals minimum hitting-set size plus the number of leaves), so
  minimum-cost certification planning is NP-hard.
-/

@[expose] public section

namespace DRQR.Stage4

open Finset

/-! ## Part 1. Difference constraints and chain certificates -/

/-- A difference constraint `μ head - μ tail ≤ wt`. -/
structure Con (α : Type*) where
  tail : α
  head : α
  wt : ℝ

variable {α : Type*}

/-- `μ` satisfies the constraint `c`. -/
def Holds (μ : α → ℝ) (c : Con α) : Prop := μ c.head - μ c.tail ≤ c.wt

/-- `cs` is a chain of constraints leading from `u` to `v`. -/
def IsChain : α → List (Con α) → α → Prop
  | u, [], v => u = v
  | u, c :: cs, v => c.tail = u ∧ IsChain c.head cs v

/-- Total weight of a chain. -/
def wsum (cs : List (Con α)) : ℝ := (cs.map Con.wt).sum

@[simp] lemma wsum_nil : wsum ([] : List (Con α)) = 0 := rfl
@[simp] lemma wsum_cons (c : Con α) (cs : List (Con α)) : wsum (c :: cs) = c.wt + wsum cs := by
  simp [wsum]

/-- **Chain bound.** Along any chain of satisfied constraints the potential difference is bounded
by the total weight. -/
theorem chain_bound {C : Set (Con α)} {μ : α → ℝ} (hμ : ∀ c ∈ C, Holds μ c) :
    ∀ (cs : List (Con α)) (u v : α), (∀ c ∈ cs, c ∈ C) → IsChain u cs v →
      μ v - μ u ≤ wsum cs := by
  intro cs
  induction cs with
  | nil => intro u v _ h; simp [IsChain] at h; subst h; simp
  | cons c cs ih =>
    intro u v hC h
    obtain ⟨ht, hrest⟩ := h
    have h1 := hμ c (hC c (by simp))
    have h2 := ih c.head v (fun c' hc' => hC c' (by simp [hc'])) hrest
    unfold Holds at h1
    rw [wsum_cons]
    rw [← ht]
    linarith

/-- **Certificate soundness.** A chain from `i` to `j` of negative weight proves `μ j < μ i`
for every `μ` satisfying the constraints. -/
theorem chain_certifies {C : Set (Con α)} {μ : α → ℝ} (hμ : ∀ c ∈ C, Holds μ c)
    {cs : List (Con α)} {i j : α} (hC : ∀ c ∈ cs, c ∈ C) (h : IsChain i cs j)
    (hneg : wsum cs < 0) : μ j < μ i := by
  have := chain_bound hμ cs i j hC h
  linarith

/-- **Model falsification.** A cycle of negative weight means no `μ` satisfies the constraints:
the stated bias bounds are contradicted by the data. -/
theorem negative_cycle_refutes {C : Set (Con α)} {cs : List (Con α)} {u : α}
    (hC : ∀ c ∈ cs, c ∈ C) (h : IsChain u cs u) (hneg : wsum cs < 0) :
    ¬ ∃ μ : α → ℝ, ∀ c ∈ C, Holds μ c := by
  rintro ⟨μ, hμ⟩
  have := chain_bound hμ cs u u hC h
  simp at this
  linarith

lemma isChain_append {u v : α} {cs : List (Con α)} (h : IsChain u cs v) {c : Con α}
    (hc : c.tail = v) : IsChain u (cs ++ [c]) c.head := by
  induction cs generalizing u with
  | nil => simp only [IsChain] at h; subst h; exact ⟨hc, rfl⟩
  | cons d ds ih => exact ⟨h.1, ih h.2⟩

lemma wsum_append (cs ds : List (Con α)) : wsum (cs ++ ds) = wsum cs + wsum ds := by
  simp [wsum]

/-- **Exactness of chain certificates (LP duality for difference constraints).** If a system of
difference constraints is feasible and every chain from `i` to `j` has non-negative weight, then
some feasible potential has `φ i ≤ φ j`. No finiteness is needed: the potential is
`min (inf of chain weights from i) (μ₀ + C)`. -/
theorem exists_potential_of_no_negative_chain {C : Set (Con α)} {μ₀ : α → ℝ}
    (hfeas : ∀ c ∈ C, Holds μ₀ c) (i j : α)
    (hnn : ∀ cs : List (Con α), (∀ c ∈ cs, c ∈ C) → IsChain i cs j → 0 ≤ wsum cs) :
    ∃ φ : α → ℝ, (∀ c ∈ C, Holds φ c) ∧ φ i ≤ φ j := by
  classical
  -- chain weights from `i` to `v`
  let W : α → Set ℝ := fun v => {x | ∃ cs : List (Con α), (∀ c ∈ cs, c ∈ C) ∧ IsChain i cs v ∧
    x = wsum cs}
  have hbdd : ∀ v, BddBelow (W v) := fun v => ⟨μ₀ v - μ₀ i, by
    rintro x ⟨cs, hC, hch, rfl⟩
    exact chain_bound hfeas cs i v hC hch⟩
  let T : α → ℝ := fun v => μ₀ v + |μ₀ i| + |μ₀ j|
  let D : α → ℝ := fun v => if (W v).Nonempty then sInf (W v) else T v
  refine ⟨fun v => min (D v) (T v), fun c hc => ?_, ?_⟩
  · -- feasibility of the minimum of two potentials
    have hT : T c.head - T c.tail ≤ c.wt := by
      have := hfeas c hc; simp only [Holds] at this; simp only [T]; linarith
    have hD : min (D c.head) (T c.head) ≤ D c.tail + c.wt := by
      by_cases hne : (W c.tail).Nonempty
      · have hne' : (W c.head).Nonempty := by
          obtain ⟨x, cs, hC, hch, rfl⟩ := hne
          exact ⟨_, cs ++ [c], fun c' hc' => by
            rcases List.mem_append.1 hc' with h | h
            · exact hC c' h
            · simp at h; subst h; exact hc, isChain_append hch rfl, rfl⟩
        have : D c.head - c.wt ≤ D c.tail := by
          simp only [D, if_pos hne, if_pos hne']
          apply le_csInf hne
          rintro x ⟨cs, hC, hch, rfl⟩
          have hmem : wsum cs + c.wt ∈ W c.head := ⟨cs ++ [c], fun c' hc' => by
            rcases List.mem_append.1 hc' with h | h
            · exact hC c' h
            · simp at h; subst h; exact hc, isChain_append hch rfl, by
              rw [wsum_append]; simp⟩
          have := csInf_le (hbdd c.head) hmem
          linarith
        exact (min_le_left _ _).trans (by linarith)
      · simp only [D, if_neg hne]
        exact (min_le_right _ _).trans (by linarith)
    simp only [Holds]
    rcases min_cases (D c.tail) (T c.tail) with ⟨h1, -⟩ | ⟨h1, -⟩ <;> rw [h1]
    · linarith
    · linarith [min_le_right (D c.head) (T c.head)]
  · -- compare the values at `i` and `j`
    have hi0 : (W i).Nonempty := ⟨0, [], by simp, rfl, by simp⟩
    have hDi : D i ≤ 0 := by
      simp only [D, if_pos hi0]
      exact csInf_le (hbdd i) ⟨[], by simp, rfl, by simp⟩
    have hTi : 0 ≤ T i := by
      simp only [T]; linarith [neg_abs_le (μ₀ i), abs_nonneg (μ₀ j)]
    have hTj : 0 ≤ T j := by
      simp only [T]; linarith [neg_abs_le (μ₀ j), abs_nonneg (μ₀ i)]
    have hDj : 0 ≤ D j := by
      by_cases hne : (W j).Nonempty
      · simp only [D, if_pos hne]
        apply le_csInf hne
        rintro x ⟨cs, hC, hch, rfl⟩
        exact hnn cs hC hch
      · simp only [D, if_neg hne]; exact hTj
    have : min (D i) (T i) ≤ 0 := (min_le_left _ _).trans hDi
    exact this.trans (le_min hDj hTj)

/-! ## Part 2. The multi-level cancellation model -/

variable {n M : ℕ}

/-- Bias information of a fidelity ladder: absolute bounds `B m` and differential bounds
`d m i k` for candidates evaluated at the same level. -/
structure Ladder (n M : ℕ) where
  B : Fin M → ℝ
  d : Fin M → Fin n → Fin n → ℝ

/-- Admissible biases on the evaluated set `S` of (candidate, level) pairs. -/
def Admissible (Λ : Ladder n M) (S : Set (Fin n × Fin M)) (b : Fin n → Fin M → ℝ) : Prop :=
  (∀ i m, (i, m) ∈ S → |b i m| ≤ Λ.B m) ∧
  (∀ i k m, (i, m) ∈ S → (k, m) ∈ S → |b i m - b k m| ≤ Λ.d m i k)

/-- The data `y` are reproduced by scores `μ` and biases `b` on the evaluated set. -/
def Reproduces (S : Set (Fin n × Fin M)) (y : Fin n → Fin M → ℝ) (μ : Fin n → ℝ)
    (b : Fin n → Fin M → ℝ) : Prop :=
  ∀ i m, (i, m) ∈ S → y i m = μ i + b i m

/-- Scores extended by the reference node `none` (score `0`) carrying absolute constraints. -/
def ext (μ : Fin n → ℝ) : Option (Fin n) → ℝ
  | none => 0
  | some i => μ i

/-- The difference constraints generated by the evaluations `S` with data `y`. -/
def consOf (Λ : Ladder n M) (S : Set (Fin n × Fin M)) (y : Fin n → Fin M → ℝ) :
    Set (Con (Option (Fin n))) :=
  {c | (∃ i k m, (i, m) ∈ S ∧ (k, m) ∈ S ∧ c = ⟨some i, some k, y k m - y i m + Λ.d m i k⟩) ∨
       (∃ i m, (i, m) ∈ S ∧ c = ⟨none, some i, y i m + Λ.B m⟩) ∨
       (∃ i m, (i, m) ∈ S ∧ c = ⟨some i, none, Λ.B m - y i m⟩)}

/-- Every admissible instance reproducing the data satisfies all generated constraints. -/
theorem consOf_sound {Λ : Ladder n M} {S : Set (Fin n × Fin M)} {y : Fin n → Fin M → ℝ}
    {μ : Fin n → ℝ} {b : Fin n → Fin M → ℝ} (hb : Admissible Λ S b) (hy : Reproduces S y μ b) :
    ∀ c ∈ consOf Λ S y, Holds (ext μ) c := by
  intro c hc
  rcases hc with ⟨i, k, m, hi, hk, rfl⟩ | ⟨i, m, hi, rfl⟩ | ⟨i, m, hi, rfl⟩
  · have h1 := (abs_le.1 (hb.2 i k m hi hk)).2
    simp only [Holds, ext]
    rw [hy i m hi, hy k m hk]; linarith
  · have h1 := (abs_le.1 (hb.1 i m hi)).1
    simp only [Holds, ext]
    rw [hy i m hi]; linarith
  · have h1 := (abs_le.1 (hb.1 i m hi)).2
    simp only [Holds, ext]
    rw [hy i m hi]; linarith

/-- **Exactness of the encoding.** Conversely, if the extended scores satisfy every generated
constraint and the differential bounds are symmetric, then the biases `y - μ` are admissible and reproduce the data. Hence the certification
graph describes the admissible score set *exactly*; what remains for exact identifiability is the
standard linear-programming fact that, for a feasible system of difference constraints, the maximum
of `μ j - μ i` equals the shortest-path weight from `i` to `j`. -/
theorem consOf_complete {Λ : Ladder n M} {S : Set (Fin n × Fin M)} {y : Fin n → Fin M → ℝ}
    {μ : Fin n → ℝ} (hsym : ∀ m i k, Λ.d m i k = Λ.d m k i)
    (h : ∀ c ∈ consOf Λ S y, Holds (ext μ) c) :
    Admissible Λ S (fun i m => y i m - μ i) ∧ Reproduces S y μ (fun i m => y i m - μ i) := by
  refine ⟨⟨fun i m hi => ?_, fun i k m hi hk => ?_⟩, fun i m _ => by ring⟩
  · have h1 := h ⟨none, some i, y i m + Λ.B m⟩ (Or.inr (Or.inl ⟨i, m, hi, rfl⟩))
    have h2 := h ⟨some i, none, Λ.B m - y i m⟩ (Or.inr (Or.inr ⟨i, m, hi, rfl⟩))
    simp only [Holds, ext] at h1 h2
    rw [abs_le]; constructor <;> linarith
  · have h1 := h ⟨some i, some k, y k m - y i m + Λ.d m i k⟩ (Or.inl ⟨i, k, m, hi, hk, rfl⟩)
    simp only [Holds, ext] at h1
    have h2 := h ⟨some k, some i, y i m - y k m + Λ.d m k i⟩ (Or.inl ⟨k, i, m, hk, hi, rfl⟩)
    simp only [Holds, ext] at h2
    rw [hsym m k i] at h2
    rw [abs_le]; constructor <;> linarith

/-- **Theorem 1 (soundness of shortest-path certificates).** If a chain of generated
constraints from `i` to `j` has negative weight, then `μ j < μ i` for **every** admissible
instance reproducing the data: the order of `i` above `j` is certified. -/
theorem certificate_sound {Λ : Ladder n M} {S : Set (Fin n × Fin M)} {y : Fin n → Fin M → ℝ}
    {μ : Fin n → ℝ} {b : Fin n → Fin M → ℝ} (hb : Admissible Λ S b) (hy : Reproduces S y μ b)
    {cs : List (Con (Option (Fin n)))} {i j : Fin n} (hC : ∀ c ∈ cs, c ∈ consOf Λ S y)
    (h : IsChain (some i) cs (some j)) (hneg : wsum cs < 0) : μ j < μ i := by
  have := chain_certifies (consOf_sound hb hy) hC h hneg
  simpa [ext] using this

/-- **Theorem 1 (exact identifiability).** Assume symmetric differential bounds and data that are
consistent with the bias model (some admissible instance reproduces them). Then the order `i` above
`j` holds for **every** admissible instance reproducing the data **iff** some chain of generated
constraints from `i` to `j` has negative weight, i.e. iff the certification distance from `i` to
`j` is negative. -/
theorem certified_iff_negative_chain {Λ : Ladder n M} {S : Set (Fin n × Fin M)}
    {y : Fin n → Fin M → ℝ} (hsym : ∀ m i k, Λ.d m i k = Λ.d m k i)
    (hcons : ∃ μ b, Admissible Λ S b ∧ Reproduces S y μ b) (i j : Fin n) :
    (∀ μ b, Admissible Λ S b → Reproduces S y μ b → μ j < μ i) ↔
      ∃ cs : List (Con (Option (Fin n))), (∀ c ∈ cs, c ∈ consOf Λ S y) ∧
        IsChain (some i) cs (some j) ∧ wsum cs < 0 := by
  constructor
  · intro hcert
    by_contra hno
    push_neg at hno
    obtain ⟨μ₀, b₀, hb₀, hy₀⟩ := hcons
    obtain ⟨φ, hφ, hij⟩ := exists_potential_of_no_negative_chain (consOf_sound hb₀ hy₀)
      (some i) (some j) hno
    -- normalise the reference node to `0`
    set μ : Fin n → ℝ := fun v => φ (some v) - φ none with hμ
    have hext : ∀ c ∈ consOf Λ S y, Holds (ext μ) c := by
      intro c hc
      have := hφ c hc
      simp only [Holds] at this ⊢
      rcases hc with ⟨_, _, _, _, _, rfl⟩ | ⟨_, _, _, rfl⟩ | ⟨_, _, _, rfl⟩ <;>
        simp only [ext, hμ] at this ⊢ <;> linarith
    obtain ⟨hadm, hrep⟩ := consOf_complete hsym hext
    have := hcert μ _ hadm hrep
    simp only [hμ] at this
    linarith
  · rintro ⟨cs, hC, hch, hneg⟩ μ b hb hy
    exact certificate_sound hb hy hC hch hneg

/-- **Falsification of the bias model.** A negative cycle of generated constraints shows that no
admissible instance reproduces the data. -/
theorem data_refute_model {Λ : Ladder n M} {S : Set (Fin n × Fin M)} {y : Fin n → Fin M → ℝ}
    {cs : List (Con (Option (Fin n)))} {u : Option (Fin n)} (hC : ∀ c ∈ cs, c ∈ consOf Λ S y)
    (h : IsChain u cs u) (hneg : wsum cs < 0) :
    ¬ ∃ μ b, Admissible Λ S b ∧ Reproduces S y μ b := by
  rintro ⟨μ, b, hb, hy⟩
  exact negative_cycle_refutes hC h hneg ⟨ext μ, consOf_sound hb hy⟩

/-- **Finite shots.** If the observed averages `ŷ` are within `r i m` of the limits `y`, then the
effective biases `ŷ - μ` are admissible for the ladder widened by the statistical radii:
absolute bounds `B m + r i m` are handled by replacing `B` with `B + rmax` and differential
bounds `d m i k` with `d m i k + r i m + r k m`. Certificates computed from `ŷ` with the
widened ladder are therefore sound on the coverage event. -/
theorem widen_admissible {Λ : Ladder n M} {S : Set (Fin n × Fin M)} {b : Fin n → Fin M → ℝ}
    (hb : Admissible Λ S b) {r : Fin n → Fin M → ℝ} {rmax : Fin M → ℝ}
    (hr : ∀ i m, (i, m) ∈ S → r i m ≤ rmax m) {ε : Fin n → Fin M → ℝ}
    (hε : ∀ i m, (i, m) ∈ S → |ε i m| ≤ r i m) :
    Admissible ⟨fun m => Λ.B m + rmax m, fun m i k => Λ.d m i k + r i m + r k m⟩ S
      (fun i m => b i m + ε i m) := by
  refine ⟨fun i m hi => ?_, fun i k m hi hk => ?_⟩
  · calc |b i m + ε i m| ≤ |b i m| + |ε i m| := abs_add_le _ _
      _ ≤ Λ.B m + rmax m := by linarith [hb.1 i m hi, hε i m hi, hr i m hi]
  · calc |b i m + ε i m - (b k m + ε k m)| = |(b i m - b k m) + (ε i m - ε k m)| := by ring_nf
      _ ≤ |b i m - b k m| + |ε i m - ε k m| := abs_add_le _ _
      _ ≤ |b i m - b k m| + (|ε i m| + |ε k m|) := by gcongr; exact abs_sub _ _
      _ ≤ Λ.d m i k + r i m + r k m := by linarith [hb.2 i k m hi hk, hε i m hi, hε k m hk]

/-! ## Part 3. Converse for a pair, and the separation from the absolute (DRQR) floor -/

/-- **Pair converse at one level.** Two candidates evaluated at a single level `m` with
`y i m - y j m ≤ β`, where `β ≤ d` and `β ≤ 2B` (so `β = min (d, 2B)` is allowed), admit an
admissible instance reproducing the data in which `j` scores at least as high as `i`. The
order is therefore not identified by these evaluations. -/
theorem pair_reversal {Λ : Ladder n M} {i j : Fin n} {m : Fin M} (hij : i ≠ j)
    {y : Fin n → Fin M → ℝ} {β : ℝ} (hβ0 : 0 ≤ β) (hβd : β ≤ Λ.d m i j) (hβd' : β ≤ Λ.d m j i)
    (hdi : 0 ≤ Λ.d m i i) (hdj : 0 ≤ Λ.d m j j) (hβB : β ≤ 2 * Λ.B m) (hgap : y i m - y j m ≤ β) :
    ∃ μ b, Admissible Λ {(i, m), (j, m)} b ∧ Reproduces {(i, m), (j, m)} y μ b ∧ μ i ≤ μ j := by
  set b : Fin n → Fin M → ℝ := fun k _ => if k = i then β / 2 else -(β / 2) with hbdef
  refine ⟨fun k => y k m - b k m, b, ⟨?_, ?_⟩, ?_, ?_⟩
  · intro k m' hk
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff, Prod.mk.injEq] at hk
    rcases hk with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · simp [hbdef, abs_of_nonneg (by linarith : (0:ℝ) ≤ β / 2)]; linarith
    · simp [hbdef, Ne.symm hij, abs_of_nonneg (by linarith : (0:ℝ) ≤ β / 2)]; linarith
  · intro k l m' hk hl
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff, Prod.mk.injEq] at hk hl
    rcases hk with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> rcases hl with ⟨rfl, h2⟩ | ⟨rfl, h2⟩
    · simpa using hdi
    · simp [hbdef, Ne.symm hij]
      rw [abs_of_nonneg (by linarith)]; linarith
    · simp [hbdef, Ne.symm hij]
      rw [abs_of_nonpos (by linarith)]; linarith
    · simpa using hdj
  · intro k m' hk
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff, Prod.mk.injEq] at hk
    rcases hk with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> ring
  · simp [hbdef, Ne.symm hij]; linarith

/-- A concrete two-candidate, one-level ladder: absolute bias bound `1`, differential bound `dd`. -/
def ladder1 (dd : ℝ) : Ladder 2 1 := ⟨fun _ => 1, fun _ i k => if i = k then 0 else dd⟩

/-- Data of the separation example: candidate `0` is `1` unit above candidate `1`. -/
def ySep : Fin 2 → Fin 1 → ℝ := fun i _ => if i = 0 then 1 else 0

/-- **Separation from the absolute bias floor.**
* With differential bound `0.2` (strong cancellation) the order `0 > 1` is certified for every
  admissible instance.
* With only the absolute information (differential bound `2 = 2B`, i.e. no cancellation
  information, the DRQR model) there is an admissible reversal: the gap `1` is below the
  absolute floor `2 (B + B) = 4` of Stage 2/3 and also below `2B`. -/
theorem cancellation_beats_absolute_floor :
    (∀ μ b, Admissible (ladder1 0.2) {(0, 0), (1, 0)} b → Reproduces {(0, 0), (1, 0)} ySep μ b →
        μ 1 < μ 0) ∧
    (∃ μ b, Admissible (ladder1 2) {(0, 0), (1, 0)} b ∧ Reproduces {(0, 0), (1, 0)} ySep μ b ∧
        μ 0 ≤ μ 1) := by
  constructor
  · intro μ b hb hy
    have h01 := (abs_le.1 (hb.2 0 1 0 (by simp) (by simp))).2
    have e0 := hy 0 0 (by simp)
    have e1 := hy 1 0 (by simp)
    simp [ladder1, ySep] at h01 e0 e1
    norm_num at h01
    linarith
  · exact pair_reversal (i := 0) (j := 1) (by decide) (β := 1) (by norm_num)
      (by norm_num [ladder1]) (by norm_num [ladder1]) (by norm_num [ladder1])
      (by norm_num [ladder1]) (by norm_num [ladder1]) (by simp [ySep])

/-! ## Part 4. Bridging across levels -/

/-- Three candidates, two levels. Absolute bounds are large (`10`); same-level differential
bounds are `0.3`. -/
def ladderBr : Ladder 3 2 := ⟨fun _ => 10, fun _ i k => if i = k then 0 else 0.3⟩

/-- Level-0 data for candidates 0 and 1, level-1 data for candidates 1 and 2. -/
def yBr : Fin 3 → Fin 2 → ℝ := fun i m =>
  if m = 0 then (if i = 0 then 1 else 0.5) else (if i = 1 then 0 else -0.5)

/-- The evaluations: candidate 1 is the bridge, evaluated at both levels. -/
def SBr : Set (Fin 3 × Fin 2) := {(0, 0), (1, 0), (1, 1), (2, 1)}

/-- **Bridge certificate.** Candidates `0` and `2` are never evaluated at a common level, yet
`0 > 2` is certified: `μ 0 - μ 1 ≥ 0.5 - 0.3` from level 0 and `μ 1 - μ 2 ≥ 0.5 - 0.3` from
level 1. -/
theorem bridge_certifies :
    ∀ μ b, Admissible ladderBr SBr b → Reproduces SBr yBr μ b → μ 2 < μ 0 := by
  intro μ b hb hy
  have h01 := (abs_le.1 (hb.2 0 1 0 (by simp [SBr]) (by simp [SBr]))).2
  have h12 := (abs_le.1 (hb.2 1 2 1 (by simp [SBr]) (by simp [SBr]))).2
  have e00 := hy 0 0 (by simp [SBr])
  have e10 := hy 1 0 (by simp [SBr])
  have e11 := hy 1 1 (by simp [SBr])
  have e21 := hy 2 1 (by simp [SBr])
  simp [ladderBr, yBr] at h01 h12 e00 e10 e11 e21
  norm_num at h01 h12 e00 e10 e11 e21
  linarith

/-- **The bridge is necessary.** Without the level-1 evaluation of the bridge candidate, the
same data admit an admissible instance with `μ 2 > μ 0`. -/
theorem bridge_necessary :
    ∃ μ b, Admissible ladderBr {(0, 0), (1, 0), (2, 1)} b ∧
      Reproduces {(0, 0), (1, 0), (2, 1)} yBr μ b ∧ μ 0 < μ 2 := by
  refine ⟨fun i => if i = 0 then 1 else if i = 1 then 0.5 else 1.5,
    fun i m => if i = 2 then -2 else 0, ⟨?_, ?_⟩, ?_, ?_⟩
  · intro i m h
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff, Prod.mk.injEq] at h
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> norm_num [ladderBr, Fin.ext_iff]
  · intro i k m hi hk
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff, Prod.mk.injEq] at hi hk
    rcases hi with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;>
      rcases hk with ⟨rfl, h⟩ | ⟨rfl, h⟩ | ⟨rfl, h⟩ <;> simp_all [ladderBr] <;> norm_num
  · intro i m h
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff, Prod.mk.injEq] at h
    rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> norm_num [yBr, Fin.ext_iff]
  · simp only [Fin.isValue, show (2 : Fin 3) ≠ 0 by decide, show (2 : Fin 3) ≠ 1 by decide,
      if_false, if_true]
    norm_num

/-! ## Part 5. The level a candidate needs is a pair quantity -/

/-- Two-candidate ladders that agree on everything about candidate `1` taken alone (absolute
bound `1` at the cheap level, same data), and differ only in the differential bound `dd`
between the two candidates. -/
theorem level_need_is_pairwise :
    -- similar pair: the cheap level certifies `0 > 1`
    (∀ μ b, Admissible (ladder1 0.2) {(0, 0), (1, 0)} b →
        Reproduces {(0, 0), (1, 0)} ySep μ b → μ 1 < μ 0) ∧
    -- dissimilar pair: the cheap level cannot certify it, whatever the number of shots
    (∃ μ b, Admissible (ladder1 1.5) {(0, 0), (1, 0)} b ∧
        Reproduces {(0, 0), (1, 0)} ySep μ b ∧ μ 0 ≤ μ 1) := by
  refine ⟨cancellation_beats_absolute_floor.1, ?_⟩
  exact pair_reversal (i := 0) (j := 1) (by decide) (β := 1) (by norm_num)
    (by norm_num [ladder1]) (by norm_num [ladder1]) (by norm_num [ladder1])
    (by norm_num [ladder1]) (by norm_num [ladder1]) (by simp [ySep])

/-! ## Part 6. Combinatorial core of the NP-hardness reduction (star gadget)

A hub candidate `h` must be certified above every leaf `e`. The pair `(h, e)` can be certified
only at the levels `A e`: every indirect chain has weight above the gap and the absolute bounds are
useless (`gadget_certified_iff`). A *plan* is a finite set of (candidate, level) evaluations at unit
cost. A plan certifies all pairs iff its hub levels hit every `A e`, so minimum-cost planning
encodes HITTING SET. -/


/-! ### The gadget as an instance of the cancellation model

Candidates `Fin (N+1)`: hub `0`, leaves `e.succ`. Absolute bound `10` at every level. Differential
bounds at level `m`: hub–leaf `1` if `m ∈ A e` and `10` otherwise; leaf–leaf `2` if `m` is allowed
for both leaves and `10` otherwise. Data: hub `2`, leaves `0` at every level. -/

section Gadget

variable {N M : ℕ}

/-- Differential bias bounds of the gadget. -/
def gadD (A : Fin N → Finset (Fin M)) (m : Fin M) (i k : Fin (N + 1)) : ℝ :=
  if i = k then 0 else
  Fin.cases (motive := fun _ => ℝ)
    (Fin.cases (motive := fun _ => ℝ) 0 (fun f => if m ∈ A f then 1 else 10) k)
    (fun e => Fin.cases (motive := fun _ => ℝ) (if m ∈ A e then 1 else 10)
      (fun f => if m ∈ A e ∧ m ∈ A f then 2 else 10) k) i

/-- The gadget ladder. -/
def gadget (A : Fin N → Finset (Fin M)) : Ladder (N + 1) M := ⟨fun _ => 10, gadD A⟩

/-- Gadget data: the hub is `2` above every leaf at every level. -/
def gadY : Fin (N + 1) → Fin M → ℝ := fun i _ => if i = 0 then 2 else 0

lemma gadD_bounds (A : Fin N → Finset (Fin M)) (m : Fin M) (i k : Fin (N + 1)) :
    0 ≤ gadD A m i k ∧ (i ≠ k → 1 ≤ gadD A m i k) := by
  unfold gadD
  split_ifs with h
  · exact ⟨le_rfl, fun h' => absurd h h'⟩
  · rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨e, rfl⟩ <;>
      rcases Fin.eq_zero_or_eq_succ k with rfl | ⟨f, rfl⟩
    · exact absurd rfl h
    all_goals simp only [Fin.cases_zero, Fin.cases_succ]
    all_goals split_ifs <;> norm_num

/-- The gadget's differential bounds are symmetric. -/
lemma gadD_symm (A : Fin N → Finset (Fin M)) (m : Fin M) (i k : Fin (N + 1)) :
    gadD A m i k = gadD A m k i := by
  unfold gadD
  rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨e, rfl⟩ <;>
    rcases Fin.eq_zero_or_eq_succ k with rfl | ⟨f, rfl⟩ <;>
    simp only [Fin.cases_zero, Fin.cases_succ, eq_comm, and_comm]

/-- The gadget's differential bounds satisfy the triangle inequality, so they form a pseudometric
at each level and the gadget is a genuine Lipschitz-type bias class (`d = 1 · dist`). -/
lemma gadD_triangle (A : Fin N → Finset (Fin M)) (m : Fin M) (i j k : Fin (N + 1)) :
    gadD A m i k ≤ gadD A m i j + gadD A m j k := by
  unfold gadD
  rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨e, rfl⟩ <;>
    rcases Fin.eq_zero_or_eq_succ j with rfl | ⟨f, rfl⟩ <;>
    rcases Fin.eq_zero_or_eq_succ k with rfl | ⟨g, rfl⟩ <;>
    simp only [Fin.cases_zero, Fin.cases_succ, Fin.succ_inj, Fin.succ_ne_zero,
      (Fin.succ_ne_zero _).symm] <;>
    split_ifs <;> simp_all <;> norm_num

/-- **Gadget certification.** In the gadget, the hub is certified above leaf `e` (for every
admissible instance reproducing the data) **iff** the plan `S` evaluates the hub and the leaf at a
common level of `A e`. Indirect chains and absolute bounds never help. -/
theorem gadget_certified_iff (A : Fin N → Finset (Fin M)) (S : Set (Fin (N + 1) × Fin M))
    (e : Fin N) :
    (∀ μ b, Admissible (gadget A) S b → Reproduces S gadY μ b → μ e.succ < μ 0) ↔
      ∃ m ∈ A e, ((0 : Fin (N + 1)), m) ∈ S ∧ (e.succ, m) ∈ S := by
  have hne' : (0 : Fin (N + 1)) ≠ e.succ := (Fin.succ_ne_zero e).symm
  constructor
  · intro hcert
    by_contra hno
    push_neg at hno
    -- explicit reversal: hub and leaf `e` both score `1`, all other leaves score `0`
    set μ : Fin (N + 1) → ℝ := fun i => if i = 0 then 1 else if i = e.succ then 1 else 0 with hμ
    set b : Fin (N + 1) → Fin M → ℝ := fun i m => gadY i m - μ i with hb
    have hbv : ∀ i m, b i m = if i = 0 then 1 else if i = e.succ then -1 else 0 := by
      intro i m
      simp only [hb, hμ, gadY]
      split_ifs <;> norm_num
    have key : Admissible (gadget A) S b := by
      refine ⟨fun i m _ => ?_, fun i k m hi hk => ?_⟩
      · rw [hbv]; simp only [gadget]; split_ifs <;> norm_num
      · rw [hbv, hbv]
        simp only [gadget]
        by_cases hik : i = k
        · subst hik; simp [gadD]
        · have h1 := (gadD_bounds A m i k).2 hik
          -- the only pair with bias gap 2 is hub–leaf `e` (or reversed)
          by_cases hc : (i = 0 ∧ k = e.succ) ∨ (i = e.succ ∧ k = 0)
          · rcases hc with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
            · have hm : m ∉ A e := fun hm => hno m hm hi hk
              simp [gadD, hm, Fin.succ_ne_zero, hne']; norm_num
            · have hm : m ∉ A e := fun hm => hno m hm hk hi
              simp [gadD, hm, Fin.succ_ne_zero]; norm_num
          · push_neg at hc
            have hne := Fin.succ_ne_zero e
            split_ifs <;> (simp_all; try linarith)
    have := hcert μ b key (fun i m _ => by simp [hb])
    simp [hμ, Fin.succ_ne_zero] at this
  · rintro ⟨m, hm, h0, he⟩ μ b hb hy
    have hd := (abs_le.1 (hb.2 0 e.succ m h0 he)).2
    have e0 := hy 0 m h0
    have e1 := hy e.succ m he
    simp [gadget, gadD, gadY, hm, Fin.succ_ne_zero, hne'] at hd e0 e1
    linarith


/-- Hub levels of a plan. -/
def hubLevels (S : Finset (Fin (N + 1) × Fin M)) : Finset (Fin M) :=
  (S.filter (fun p => p.1 = 0)).image Prod.snd

/-- **Reduction, first half.** A plan certifying the hub above every leaf has hub levels
forming a hitting set of `A`, and costs at least `|hub levels| + N`. -/
theorem gadget_plan_cost_ge (A : Fin N → Finset (Fin M)) (S : Finset (Fin (N + 1) × Fin M))
    (hS : ∀ e : Fin N, ∀ μ b, Admissible (gadget A) (S : Set _) b →
      Reproduces (S : Set _) gadY μ b → μ e.succ < μ 0) :
    (∀ e, (A e ∩ hubLevels S).Nonempty) ∧ (hubLevels S).card + N ≤ S.card := by
  have hw : ∀ e, ∃ m ∈ A e, ((0 : Fin (N + 1)), m) ∈ S ∧ (e.succ, m) ∈ S := fun e =>
    (gadget_certified_iff A (S : Set _) e).1 (hS e)
  refine ⟨fun e => ?_, ?_⟩
  · obtain ⟨m, hm, h0, -⟩ := hw e
    exact ⟨m, mem_inter.2 ⟨hm, mem_image.2 ⟨(0, m), mem_filter.2 ⟨h0, rfl⟩, rfl⟩⟩⟩
  · have h1 : (hubLevels S).card ≤ (S.filter (fun p => p.1 = 0)).card := card_image_le
    have h2 : N ≤ (S.filter (fun p => ¬ p.1 = 0)).card := by
      have hsub : (univ : Finset (Fin N)).map (Fin.succEmb N) ⊆
          (S.filter (fun p => ¬ p.1 = 0)).image Prod.fst := by
        intro x hx
        obtain ⟨e, -, rfl⟩ := mem_map.1 hx
        obtain ⟨m, -, -, he⟩ := hw e
        exact mem_image.2 ⟨(e.succ, m), mem_filter.2 ⟨he, Fin.succ_ne_zero e⟩, rfl⟩
      have := card_le_card hsub
      simp only [card_map, card_univ, Fintype.card_fin] at this
      exact this.trans card_image_le
    have h3 := card_filter_add_card_filter_not (s := S) (fun p => p.1 = 0)
    omega

/-- **Reduction, second half.** From any hitting set `H` of `A` one builds a certifying plan of
cost at most `|H| + N`. Together with `gadget_plan_cost_ge`, the minimum cost of a certifying
plan is exactly `(minimum hitting-set size) + N`; since the gadget has polynomial size, minimum-cost
certification planning is NP-hard. -/
theorem gadget_plan_of_hitting_set (A : Fin N → Finset (Fin M)) (H : Finset (Fin M))
    (hH : ∀ e, (A e ∩ H).Nonempty) :
    ∃ S : Finset (Fin (N + 1) × Fin M), S.card ≤ H.card + N ∧
      ∀ e : Fin N, ∀ μ b, Admissible (gadget A) (S : Set _) b →
        Reproduces (S : Set _) gadY μ b → μ e.succ < μ 0 := by
  classical
  let pick : Fin N → Fin M := fun e => (hH e).choose
  have hpick : ∀ e, pick e ∈ A e ∧ pick e ∈ H := fun e => mem_inter.1 (hH e).choose_spec
  refine ⟨H.image (fun m => ((0 : Fin (N + 1)), m)) ∪ univ.image (fun e => (e.succ, pick e)),
    ?_, fun e => ?_⟩
  · calc _ ≤ (H.image (fun m => ((0 : Fin (N + 1)), m))).card +
          (univ.image (fun e : Fin N => (e.succ, pick e))).card := card_union_le _ _
      _ ≤ H.card + (univ : Finset (Fin N)).card := add_le_add card_image_le card_image_le
      _ = H.card + N := by simp
  · refine (gadget_certified_iff A _ e).2 ⟨pick e, (hpick e).1, ?_, ?_⟩
    · simp only [coe_union, coe_image, Set.mem_union, Set.mem_image, mem_coe]
      exact Or.inl ⟨pick e, (hpick e).2, rfl⟩
    · simp only [coe_union, coe_image, Set.mem_union, Set.mem_image, mem_coe, coe_univ,
        Set.mem_univ, true_and]
      exact Or.inr ⟨e, rfl⟩

end Gadget

end DRQR.Stage4
