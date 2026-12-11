module

public import RequestProject.E1Data

/-!
# E1: applying the pre-registered rule to the recorded statistics

The rule is `RequestProject/E1Rule.lean`; the data are `RequestProject/E1Data.lean`. Each theorem is a finite,
kernel-checked evaluation of the rule on the recorded numbers.

What this does and does not establish. It shows that the E1 decision and each per-criterion outcome follow from
the recorded summary statistics by exactly the pre-registered thresholds. It does **not** verify the statistics
themselves (conformal quantiles, bootstrap CIs, graph counts were computed by `analysis/E1/scripts`), and it is
not a statement about chemistry beyond those numbers.
-/

@[expose] public section

namespace DRQR.E1

/-- **E1 decision.** Under the pre-registered rule the recorded statistics give REFORMULATE. -/
theorem e1_decision_observed : e1Decision e1Observed = .reformulate := by decide +kernel

/-- Criterion outcomes on MultiXC-QM9 (majority of the 4 primary levels): validity (A), tightness (C), gain (D),
safety (E) and artifact resistance (G) hold; generalization (F) and graph-level validity (H) fail. -/
theorem e1_criteria :
    qHolds e1Observed .A = true ∧ qHolds e1Observed .C = true ∧ qHolds e1Observed .D = true ∧
    qHolds e1Observed .E = true ∧ qHolds e1Observed .F = false ∧ qHolds e1Observed .G = true ∧
    qHolds e1Observed .H = false := by decide +kernel

/-- Validity (E1-A) holds on exactly 3 of the 4 primary levels: at PBE/DZP the whole cluster CI of the
held-out coverage lies below the nominal 0.95. -/
theorem e1_validity_levels :
    e1Observed.qm9.countP (qTest .A) = 3 ∧
    (e1Observed.qm9.filter (fun L => !qTest .A L)).map QLevel.name = ["PBE/DZP"] := by decide +kernel

/-- Graph-level validity (E1-H) fails at **every** primary level: Bonferroni-adjusted graphs still have a
violated edge in more than 5 % of the formula graphs, or lose almost all new certifications. -/
theorem e1_graph_fails_every_level : e1Observed.qm9.all (fun L => !qTest .H L) = true := by decide +kernel

/-- Generalization (E1-F) holds only at GFN2-xTB. -/
theorem e1_generalization_levels :
    (e1Observed.qm9.filter (qTest .F)).map QLevel.name = ["GFN2-xTB"] := by decide +kernel

/-- The GMTKN55 secondary test passes its four pre-registered thresholds. -/
theorem e1_gmtkn55_secondary : gPass e1Observed = true := by decide +kernel

/-- An artificial level passing every QM9 criterion except, when `bonfViol > 1/20`, graph validity (E1-H). Used
only to show the rule is not degenerate. -/
def testLevel (bonfViol : ℚ) : QLevel :=
  { name := "x", covLo := 1, covHi := 1, medianR := 0, fracNew := 1, fcr := some 0, fcrHi := some 0,
    g2N := 1000, g2Cov := 1, lofo := [1], medDP1 := 0, medDP2 := 1, bonfViol := bonfViol, bonfNew := 1 }

/-- The rule is not degenerate: it can return every one of the five decisions. -/
theorem e1Decision_nontrivial :
    (∃ I, e1Decision I = .abandon) ∧ (∃ I, e1Decision I = .reformulate) ∧
    (∃ I, e1Decision I = .continueStatTheory) ∧ (∃ I, e1Decision I = .continueEmpirical) ∧
    (∃ I, e1Decision I = .continueFullGraph) :=
  ⟨⟨{ e1Observed with leakageOk := false }, by decide +kernel⟩, ⟨e1Observed, by decide +kernel⟩,
    ⟨{ e1Observed with qm9 := List.replicate 4 (testLevel 1) }, by decide +kernel⟩,
    ⟨{ e1Observed with qm9 := List.replicate 4 (testLevel 0), gmtkn55 := [] }, by decide +kernel⟩,
    ⟨{ e1Observed with qm9 := List.replicate 4 (testLevel 0) }, by decide +kernel⟩⟩

end DRQR.E1
