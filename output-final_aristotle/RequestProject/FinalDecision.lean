module

public import RequestProject.FinalData

/-!
# FINAL stage: applying the pre-registered (Stage-2) rule to the recorded statistics

Each theorem is a finite, kernel-checked evaluation of the unchanged Stage-2 rule (`RequestProject/S2Rule.lean`) on
the numbers of `RequestProject/FinalData.lean` (generated from `analysis/FINAL/results/final.json`), as fixed in
`analysis/FINAL/FINAL_PROTOCOL.md` §11.

What this does and does not establish. It shows that the final status and each criterion outcome follow from the
recorded summary statistics by exactly the pre-registered thresholds. It does not verify the statistics themselves
(GFN2-xTB energies, graph construction, Clopper–Pearson limits, binomial power); those were computed by
`analysis/FINAL/scripts/final_main.py`.
-/

@[expose] public section

namespace DRQR.Final

open DRQR.S2

/-- **Final status.** Under the pre-registered rule the recorded statistics give status B (research established
only as a narrow conditional method). -/
theorem final_status_observed : s2Status finalObserved = .B_narrowConditional := by decide +kernel

theorem final_central_answer : centralAnswer (s2Status finalObserved) = "PARTIALLY" := by decide +kernel

/-- On X3-A, external coverage does not fail materially (K1 is false). Graph coverage, edge coverage, graph
safety, tightness, certification gain, adaptive coverage, reference resolution and the leakage criteria all hold. -/
theorem final_criteria_hold :
    k1 finalObserved = false ∧
    [XCrit.A, .E, .C, .D, .G, .S, .U, .B].all (xTest finalObserved) = true := by decide +kernel

/-- The criteria that fail:
* statistical power (X-P; 16 graphs instead of the required 180);
* the inherited higher-reference criterion (X-H);
* the inherited adversarial C8H8 criterion (X-2). -/
theorem final_criteria_fail :
    [XCrit.A, .E, .C, .D, .G, .S, .H, .U, .B, .P, .two].filter (fun c => !xTest finalObserved c) =
      [.H, .P, .two] := by decide +kernel

/-- The power requirement is not met: the number of external formula graphs is below the pre-registered 180. -/
theorem final_sample_below_target : finalGraphs < requiredGraphs := by decide

/-- Even with every other criterion passing, status C needs power ≥ 0.8. With the recorded power the rule cannot
return C, whatever the other inputs are. -/
theorem final_status_not_C_without_power (I : S2Input) (hP : I.power090 = finalObserved.power090) :
    s2Status I ≠ .C_robustLimitedDomain := by
  unfold s2Status
  have hp : xTest I .P = false := by
    simp only [xTest, hP]; decide +kernel
  split_ifs <;> simp_all

end DRQR.Final
