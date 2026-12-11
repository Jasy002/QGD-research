module

public import RequestProject.S2Data

/-!
# Stage 2: applying the pre-registered rule to the recorded statistics

Each theorem is a finite, kernel-checked evaluation of the rule of `RequestProject/S2Rule.lean` on the numbers
of `RequestProject/S2Data.lean`.

What this does and does not establish. It shows that the Stage-2 status and each criterion outcome follow from
the recorded summary statistics by exactly the pre-registered thresholds. It does not verify the statistics
themselves (GFN2-xTB energies, graph construction, Clopper–Pearson limits and the W1-F12 / experimental
comparisons were computed by `analysis/S2/scripts`).
-/

@[expose] public section

namespace DRQR.S2

/-- **Stage-2 status.** Under the pre-registered rule the recorded statistics give status B (narrow conditional
method), i.e. the answer PARTIALLY to the final central question. -/
theorem s2_status_observed : s2Status s2Observed = .B_narrowConditional := by decide +kernel

theorem s2_central_answer : centralAnswer (s2Status s2Observed) = "PARTIALLY" := by decide +kernel

/-- External coverage does not fail materially (K1 is false): graph coverage, edge coverage, graph safety,
tightness, adaptive-selection coverage, reference resolution and leakage criteria hold. -/
theorem s2_criteria_hold :
    k1 s2Observed = false ∧
    [XCrit.A, .E, .C, .D, .S, .U, .B].all (xTest s2Observed) = true := by decide +kernel

/-- The criteria that fail: certification gain (X-G, 3 of 79 edges newly certified), higher-reference survival
(X-H, two certificates on strained C8H8 isomers reversed), statistical power (X-P, 40 graphs) and the
adversarial C8H8 all-pairs edge coverage (X-2). -/
theorem s2_criteria_fail :
    [XCrit.A, .E, .C, .D, .G, .S, .H, .U, .B, .P, .two].filter (fun c => !xTest s2Observed c) =
      [.G, .H, .P, .two] := by decide +kernel

/-- The rule is not rigged: it returns every non-void status on suitable inputs. -/
theorem s2Status_nontrivial :
    (∃ I, s2Status I = .A_abandon) ∧ (∃ I, s2Status I = .B_narrowConditional) ∧
      (∃ I, s2Status I = .C_robustLimitedDomain) := by
  refine ⟨⟨{ s2Observed with gcov := 1 / 2, gwrong := 1 / 2 }, by decide +kernel⟩,
    ⟨s2Observed, s2_status_observed⟩,
    ⟨{ s2Observed with fracNew := 1 / 5, nRevHigher := 0, nRobustRev := 0, power090 := 9 / 10 }, by decide +kernel⟩⟩

end DRQR.S2
