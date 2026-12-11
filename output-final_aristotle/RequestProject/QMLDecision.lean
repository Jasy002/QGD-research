module

public import RequestProject.QMLData

/-!
# QML stage: applying the pre-registered rule to the recorded statistics

Finite, kernel-checked evaluations of `qmlStatus` (`RequestProject/QMLRule.lean`) on `qmlObserved`
(`RequestProject/QMLData.lean`). They show which verdict the pre-registered thresholds give for the recorded
numbers; they do not verify the numbers.
-/

@[expose] public section

namespace DRQR.QML

/-- **Verdict.** The recorded statistics give verdict C: QML novel (no prior-art overlap ≥ 5) but not empirically
better. -/
theorem qml_status_observed : qmlStatus qmlObserved = .C_novelNotBetter := by decide

/-- Q1 improves on the frozen certification graph B0 (significant after Holm), but not on the matched mean-field
control, the Weisfeiler–Lehman kernel, the Tanimoto kernel or gradient boosting. -/
theorem qml_comparisons_observed :
    sigBetter qmlObserved.diffB0 qmlObserved.pB0 = true ∧
    sigBetter qmlObserved.diffMF qmlObserved.pMF = false ∧
    sigBetter qmlObserved.diffWL qmlObserved.pWL = false ∧
    sigBetter qmlObserved.diffB4 qmlObserved.pB4 = false ∧
    sigBetter qmlObserved.diffB3 qmlObserved.pB3 = false := by decide

/-- Neither the noise-robustness condition nor the external X1 condition of verdict A holds. -/
theorem qml_noise_and_external_fail :
    noiseRobust qmlObserved = false ∧ x1NotWorse qmlObserved = false := by decide

/-- The matched-control result alone rules out A and B. -/
theorem qml_not_accepted : qmlStatus qmlObserved ≠ .A_accepted ∧ qmlStatus qmlObserved ≠ .B_conditional :=
  not_accepted_without_matched_gain qmlObserved (by decide)

end DRQR.QML
