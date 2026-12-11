module

public import RequestProject.S1Data

/-!
# Stage 1: applying the pre-registered rule to the recorded statistics

The rule is `RequestProject/S1Rule.lean`; the data are `RequestProject/S1Data.lean`. Each theorem is a finite,
kernel-checked evaluation of the rule on the recorded numbers.

What this does and does not establish. It shows that the Stage-1 status and each per-criterion outcome follow
from the recorded summary statistics by exactly the pre-registered thresholds. It does **not** verify the
statistics (quantiles, Clopper–Pearson limits, graph counts were computed by `analysis/S1/scripts`), and it says
nothing about chemistry beyond those numbers. In particular the pre-registered rule does not encode the
reference-margin graph coverage, the prior-art assessment or the domain restriction to QM9; those are reported
separately in `analysis/S1/S1_REPORT.md`.
-/

@[expose] public section

namespace DRQR.S1

/-- **Stage-1 status.** Under the pre-registered rule the recorded statistics give SURVIVES. -/
theorem s1_status_observed : s1Status s1Observed = .survives := by decide +kernel

/-- All three layers PASS under the pre-registered rule. -/
theorem s1_layers_observed :
    layer1 s1Observed = .pass ∧ layer2 s1Observed = .pass ∧ layer3 s1Observed = .pass := by decide +kernel

/-- Graph validity (S1-A), graph safety (S1-C), tightness (S1-D), adaptive-protocol validity (S1-G), artifact
control (S1-H), reference-robust gain (S1-I) and power (S1-P) hold at all four primary levels. -/
theorem s1_criteria_all_levels :
    [Crit.A, .C, .D, .G, .H, .I, .P].all (fun c => s1Observed.levels.all (sTest c)) = true := by decide +kernel

/-- The gain criterion (S1-E) fails at PBE/SZ: only about 2 % of TEST edges are newly certified there. -/
theorem s1_gain_fails_PBE_SZ :
    (s1Observed.levels.filter (fun L => !sTest .E L)).map SLevel.name = ["PBE/SZ"] := by decide +kernel

/-- Chemical generalization (S1-F) fails at PBE/SZ: the aromatic-holdout graph coverage is 2/3. -/
theorem s1_generalization_fails_PBE_SZ :
    (s1Observed.levels.filter (fun L => !sTest .F L)).map SLevel.name = ["PBE/SZ"] := by decide +kernel

/-- An artificial level passing every criterion except, when `aromCov < 17/20`, generalization. Used only to
show the rule is not degenerate. -/
def testLevel (aromCov gcov : ℚ) : SLevel :=
  { name := "x", gcov := gcov, gcovHi := 1, gwrong := 0, gwrongHi := 0, medianR := 0, fracNew := 1,
    fracWrongNew := some 0, loeo := [1], aromCov := aromCov, adaptCov := 1, adaptCovHi := 1, medDP1 := 0,
    medDP2 := 1, medRatoms := 0, robustNew := 1, power090 := 1 }

/-- The rule is not degenerate: it can return each of the three statuses. -/
theorem s1Status_nontrivial :
    (∃ I, s1Status I = .survives) ∧ (∃ I, s1Status I = .narrowed) ∧ (∃ I, s1Status I = .fails) :=
  ⟨⟨s1Observed, by decide +kernel⟩,
    ⟨{ s1Observed with levels := List.replicate 4 (testLevel 0 1) }, by decide +kernel⟩,
    ⟨{ s1Observed with levels := List.replicate 4 (testLevel 1 0) }, by decide +kernel⟩⟩

end DRQR.S1
