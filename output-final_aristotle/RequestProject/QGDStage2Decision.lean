module

public import RequestProject.QGDStage2Data

/-!
# QGD-Δ Stage 2: applying the pre-registered status mapping to the recorded statistics

Kernel-checked evaluations of `stage2Status` (`RequestProject/QGDStage2Rule.lean`) on `stage2Observed`
(`RequestProject/QGDStage2Data.lean`). They show which status the pre-registered thresholds give for the recorded
Stage-2 numbers; they do not verify the numbers themselves (those come from `analysis/STAGE2/results/`).
-/

@[expose] public section

namespace DRQR.QGD2

/-- **Final status.** The recorded Stage-2 statistics give status E (evidence insufficient; new experiment required). -/
theorem stage2_status_observed : stage2Status stage2Observed = .E_insufficientEvidence := by decide

/-- Primary-arm contrast decisions: complementarity (P1) inconclusive; quantum hybrid vs mean-field hybrid (P2) and
QGD-Δ vs mean field (P5) inconclusive; every other rung of the ablation ladder negative. -/
theorem stage2_primary_decisions :
    classify stage2Observed.P1 = .inconclusive ∧ classify stage2Observed.P2 = .inconclusive ∧
    classify stage2Observed.P3 = .negative ∧ classify stage2Observed.P4 = .negative ∧
    classify stage2Observed.P5 = .inconclusive ∧ classify stage2Observed.P6 = .negative ∧
    classify stage2Observed.P7 = .negative ∧ classify stage2Observed.P8 = .negative := by decide

/-- None of the rungs A (robust strengthening), B (conditional regime) or C (complementarity) holds. -/
theorem stage2_rungs_ABC_fail :
    rungA stage2Observed = false ∧ rungB stage2Observed = false ∧ rungC stage2Observed = false := by decide

/-- Status D fails only because the beyond-mean-field contrasts are inconclusive rather than equivalent: the
interaction contrasts (P3, P6) are negative. -/
theorem stage2_D_blocked_by_mean_field :
    eqOrNeg stage2Observed.P2 = false ∧ eqOrNeg stage2Observed.P5 = false ∧
    eqOrNeg stage2Observed.P3 = true ∧ eqOrNeg stage2Observed.P6 = true ∧
    stage2Status stage2Observed ≠ .D_noQuantumInformation :=
  ⟨by decide, by decide, by decide, by decide, not_D_of_mf_contrasts _ (by decide) (by decide)⟩

end DRQR.QGD2
