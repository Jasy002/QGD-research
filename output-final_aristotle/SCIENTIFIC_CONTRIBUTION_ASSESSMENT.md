# SCIENTIFIC_CONTRIBUTION_ASSESSMENT

**Date:** 2026-11-04  
**Scope:** Read-only assessment. No files modified. No new experiments.  
**Sources:** Corrected manuscript draft, source code (`src/qgd_delta/`), claim-evidence matrix, end-to-end reproducibility audit, mathematical formulation in §6 Methods.

---

## 1. Precise Algorithmic and Mathematical Contribution

**QGD-Δ (quantum graph-dynamics Δ-learning)** is a pipeline for certified molecular property comparison:

**Representation (fixed, not tuned):**
- Each molecule's heavy-atom graph defines a Hamiltonian of interacting two-level systems:
  - H(x) = (Ω/2) Σ_u X_u − Σ_u δ_u n_u + U Σ_(u,v)∈E w_uv n_u n_v
  - n_u = (1 − Z_u)/2, δ_C = 0, δ_N = 0.5, δ_O = 1.0, δ_F = 1.5, η = 0.25, Ω = 1, U = 1
  - Measurement statistics of simulated time evolution serve as per-molecule feature vector
  - Constants fixed a priori; not tuned

**Δ-model:**
- Kernel ridge Δ-model (r(x)) trained on seeded subsample of 8,000 TRAIN molecules
- Predicts GFN2-xTB error relative to electronic G4(MP2) reference
- Pair corrections: Δĝ_e = ĝ(i) − ĝ(k); corrected gap d̂_e = d̂⁰_e − Δĝ_e; residual ε_e = d̂_e − d_ref,e

**Certification (unchanged B0 procedure):**
- Scale model σ_e = exp(θ̂ᵀψ_e) from ten pair descriptors, fitted on TRAIN edges
- Graph score R_G = max_(e∈G) |ε_e| / σ_e; calibration quantile q̂ = 137th smallest of n = 143 CAL graphs
- Bound b_e = q̂ σ_e; certify edge e iff |d̂_e| > b_e

**Key algorithmic point:** The quantum component is the feature map (simulated interacting dynamics). Everything else (kernel ridge Δ-model, conformal certification, conformal quantile, calibration) is classical and unchanged from B0.

---

## 2. What Is Genuinely Distinct from Controls

| Control | Description | Certified pairs (frozen) | vs QGD-Δ (352) |
|---|---|---|---|
| B0 | Original certification, no Δ-model (g ≡ 0) | 287 | QGD-Δ +65 |
| B5MF (mean-field) | Product of single-qubit states; Bloch equations; same Hamiltonian | 358 | QGD-Δ −6 (p = 0.62) |
| U0 (interaction-off) | QGD with U = 0 | 418 | QGD-Δ −66 |
| C11 | Composition and bond-count descriptors, no dynamics | ~353 | comparable |
| WL kernel | Weisfeiler–Lehman graph kernel | 523 | classical, +171 over QGD-Δ |
| Fingerprint | Morgan-2 fingerprints | 505 | classical, +153 over QGD-Δ |
| Gradient boosting | 34,610 training molecules (~4.3× data) | 615 | classical, +263 over QGD-Δ |

**Finding:** QGD-Δ does **not** outperform its own closest controls. The interaction-off control (U0) certifies *more* pairs (418) than QGD-Δ (352). The mean-field control (358) is statistically indistinguishable (p = 0.62). The genuinely distinct element of QGD-Δ is the interacting quantum feature map, but it provides **no measurable advantage** over the non-interacting mean-field approximation within this feature space.

---

## 3. Contribution Without Quantum-Specific Superiority

**Yes.** The meaningful contribution is methodological, not algorithmic-performance:

- **Evaluation template:** A decision-level endpoint (number of certified pairs), an unchanged certification layer, and matched mean-field / interaction-off / descriptor controls passed through the identical pipeline. This cleanly separates "improves the pipeline" from "is quantum-specifically useful."
- **Negative attribution result:** Demonstrating that a quantum-derived graph-dynamics representation does **not** provide quantum-specific advantage over matched classical controls. This is a valid and publishable scientific finding—it prevents the field from overclaiming quantum benefit where none is demonstrated.
- **Matched-control empirical evaluation:** The study pre-specifies four claims (pipeline improvement, classical baseline comparison, quantum-specific attribution, robustness) and assigns each its own evidence. This is a stronger evaluation design than typical QML papers that report only end-to-end accuracy.

---

## 4. Existing Results Demonstrating Practical or Scientific Value

| Result | Evidence | Value |
|---|---|---|
| QGD-Δ improves B0 in frozen evaluation | 352 vs 287 certified pairs (+65), Holm p = 4.39 × 10⁻⁶, CI [39, 92] | Demonstrates the Δ-correction pipeline can improve a certification procedure on a specific data/split |
| Mean-field matches QGD-Δ | 358 vs 352, p = 0.62 | Shows classical mean-field captures the useful signal; quantum interaction adds nothing |
| Interaction-off outperforms QGD-Δ | U0 = 418 vs QGD-Δ = 352 | Shows the interaction term is not beneficial; simplification may be preferable |
| Finite-shot degradation | All setups below B0 at 1,000 shots; Setup B wrong rate 15.1% | Honest assessment of near-term hardware limitations |
| B3LYP/TZP reversal | QGD-Δ − B0 = −24 at B3LYP/TZP | Shows the result is level-dependent, not universal |
| Calibration validity | Graph coverage 0.961 for QGD-Δ (target 0.95) | Certification procedure maintains validity |

---

## 5. Novelty Statements That Are Unsupported or Too Broad

| Unsupported claim | Evidence |
|---|---|
| "Quantum-derived molecular representation provides advantage" | QGD-Δ − MF = −6, p = 0.62; U0 = 418 > QGD-Δ = 352 |
| "Outperforms classical methods" | WL 523, fingerprint 505, gradient boosting 615 all > QGD-Δ 352 |
| "Quantum computational advantage" | No quantum hardware experiment; all features classically simulated; explicitly disclaimed |
| "Generalizes across training draws" | Only 5/20 draws above B0 under validation-loss; 2/7 subsamples above B0 |
| "Novel feature map" without comparison | No comparison to existing graph neural networks or quantum kernel methods on the same task |
| "Improvement holds across levels" | Reversed at B3LYP/TZP (−24) |

The corrected manuscript appropriately removes or qualifies all of these claims.

---

## 6. Strongest Defensible Contribution Statement

> "We present a matched-control empirical evaluation of a quantum graph-dynamics Δ-learning model for certified molecular isomer energy ordering. The evaluation template—a decision-level endpoint, an unchanged split-conformal certification layer, and matched mean-field, interaction-off, and descriptor controls passed through an identical pipeline—separates pipeline improvement from quantum-specific attribution. On a frozen QM9 evaluation, the QGD-Δ correction increased certified pairs from 287 (B0) to 352 (+65; Holm-adjusted p = 4.39 × 10⁻⁶). However, this gain is not attributable to the quantum component: the mean-field approximation of the same Hamiltonian performs equivalently (358 vs 352; p = 0.62), and the interaction-off variant performs better (418). The improvement is not robust to training-draw resampling (5/20 draws above B0 under validation-loss selection) and does not hold under finite-shot measurement. The principal contribution is methodological: a rigorous evaluation design for quantum-enhanced molecular property certification, together with a negative attribution result showing that, within this feature space and task, quantum interactions do not provide a measurable advantage over matched classical controls."

---

## Recommendation

**Reposition the paper as an empirical/negative-result study.**

**Rationale:**
- The data do not support quantum-specific advantage, quantum superiority over classical methods, or robustness across training draws.
- The strongest defensible claims are (a) the evaluation template/methodology and (b) the negative attribution result.
- Retaining the current direction (framing QGD-Δ as a quantum method with potential advantage) would require claims the data do not support and would likely be rejected.
- Substantially redesigning the method (e.g., searching for a feature space where quantum interactions *do* help) would require new experiments not yet performed.
- A negative-result paper—"quantum graph-dynamics Δ-learning does not outperform matched classical controls for certified molecular energy ordering"—is honest, scientifically valuable, and prevents the field from overclaiming quantum benefit. It also provides a template for how such evaluations should be conducted with matched controls and pre-specified claims.

**Evidence base:** All numerical claims in this assessment are drawn from `END_TO_END_REPRODUCIBILITY_AUDIT.md`, `CLAIM_EVIDENCE_MATRIX.md`, `SCIENTIFIC_QUALITY_REVIEW.md`, `STATISTICAL_METHOD_REVIEW.md`, and the underlying data files in `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\data\results\`.
