# EXTENSION_LEAN_AUDIT

* **File:** `RequestProject/ExtensionTheory.lean` (module `RequestProject.ExtensionTheory`, namespace `DRQR.Ext`).
  It imports `RequestProject.S2Theory` and re-uses frozen definitions (`DRQR.S2.unresolved`). **No frozen Lean file
  was modified.**
* **Toolchain:** Lean `v4.28.0`, Mathlib `v4.28.0` (rev `8f9d9cff…`), as pinned by `lean-toolchain` and
  `lake-manifest.json`.
* **Build:** `lake build RequestProject.ExtensionTheory` succeeds with no warnings. It is also part of the default
  target (`globs = ["RequestProject.+"]`).
* **`sorry`:** none (`grep -c sorry` = 0). There are no `axiom` declarations and no `@[implemented_by]`.
* **Axioms** (`results/ExtAxiomAudit.lean`, output `results/ext_axiom_audit_output.txt`): every theorem depends only
  on `propext`, `Classical.choice` and `Quot.sound`, or a subset of them. `decide` proofs use kernel reduction, not
  `native_decide`.

## Theorems (16) and what they establish

| Lean name | type | statement (informal) | assumptions explicit in the signature |
|---|---|---|---|
| `arbitrary_shift_impossible` | impossibility | any rule that certifies something is wrong w.p. 1 under some deployment law | a certified `x₀` with `g x₀ ≠ 0` |
| `shift_coupling_bound` | inequality | `μ(RQ > q+ε) ≤ μ(RP > q) + μ(|RQ−RP| > ε)` | none |
| `shift_coupling_coverage` | bound | LP-type coupling `(ε, ρ)` ⇒ failure ≤ `α + ρ` at threshold `q + ε` | `hα`, `hρ` |
| `density_ratio_transfer` | bound | `Q ≤ w·P` ⇒ `Q(A) ≤ wα` | `hw`, measurability |
| `mondrian_marginal` | bound | group-wise miss ≤ α ⇒ marginal miss ≤ α | disjoint measurable groups covering the miss event |
| `marginal_not_groupwise` | counterexample | 40 graphs, 2 misses in a 4-graph family (0.95 marginal, 0.5 in family) | — (decidable) |
| `conformal_rank_exceeds` | impossibility | `(n+1)α < 1` ⇒ conformal rank > n (threshold `+∞`) | `h` |
| `fifteen_pairs_insufficient` | impossibility (instance) | 15 pairs cannot calibrate at `α < 1/16` | `hα` |
| `reference_composition` | bound | target error > a+b ⇒ model error > a or reference error > b; probabilities add; no independence | none |
| `composition_tight` | counterexample | 1/20 + 1/20 attained as 2/20 | — (decidable) |
| `certified_sign_vs_target` | deterministic | model ≤ a, reference ≤ b, `|δ̂| > a+b` ⇒ target sign certified | `ha`, `hb`, `hgap` |
| `bonferroni_tight` | counterexample family | `m` events of prob `1/n` with union `m/n` | `m ≤ n` |
| `certify_all_resolvable_min_evaluations` | optimality within valid class | certify-all-resolvable leaves the fewest molecules | `C ⊆ resolvable` |
| `sdiff_resolvable_eq_unresolved` | link to frozen definitions | complement of resolvable = frozen `unresolved` | — |
| `wrong_subset_of_certified_subset` | monotonicity | fewer certificates ⇒ subset of wrong certificates | `C ⊆ R` |
| `adaptive_allocation_invalid` | counterexample | static 39/400 ≤ 40/400 vs adaptive 76/400 | — (decidable) |

## What Lean does NOT check

* The Python statistics (weighted quantiles, Mondrian thresholds, coverage counts) are not re-verified in Lean.
* The modelling assumptions (exchangeability within groups, the coupling in T1b, the independence of the uniform
  p-values in the counterexample's interpretation) are stated, not verified.
* T5c (NP-hardness) and T6 are prose propositions and are **not** formalised.
* The per-band validity of C_size uses the frozen theorem `DRQR.S1.graph_max_simultaneous_coverage` applied to the
  band sub-population. No separate Lean instantiation for the bands was written.

## Relation to frozen Lean results (not duplicated)

`DRQR.E1.bonferroni_graph`, `DRQR.S2.coverage_transfer`, `DRQR.S1.certify_sound_with_reference_margin`,
`DRQR.S1.reference_margin_needed`, `DRQR.S2.evaluations_mono`, `DRQR.S2.evaluations_not_mono_in_general` and
`DRQR.S1.graph_max_simultaneous_coverage` are cited where relevant.
