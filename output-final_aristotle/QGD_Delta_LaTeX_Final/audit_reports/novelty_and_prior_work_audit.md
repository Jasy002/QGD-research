# QGD-Delta — Novelty and Prior Work Positioning Audit

**Project:** QGD-Delta
**Working directory:** `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_LaTeX_Final\`
**Date:** 2026-11-16
**Audit type:** READ-ONLY novelty and prior work positioning review

---

## 1. Kautish et al. (2026) — Quantum-Kernel Delta Learning

### Bibliographic Entry

```
@article{kautish2026,
  author  = {Kautish, A. and Sivakumar, A. and Prasad, V.},
  title   = {Quantum kernel-based delta ($\Delta$)-learning for correcting a semiempirical method in the prediction of reaction barrier heights},
  journal = {The Journal of Chemical Physics},
  year    = {2026},
  volume  = {165},
  pages   = {034110},
  doi     = {10.1063/5.0336022},
}
```

### Manuscript Reference

Line 91 of `main.tex`:
> "A quantum-kernel $\Delta$-learning correction of a semiempirical method has also been reported \cite{kautish2026}."

### Assessment

| Aspect | Assessment |
|--------|------------|
| Reference exists in bibliography | YES |
| Properly cited in manuscript | YES |
| Novelty claim not overstated | YES — manuscript acknowledges prior work |
| QGD-Δ not claimed as "first" | YES |

**Status: PROPERLY POSITIONED — Kautish et al. (2026) is acknowledged as prior work.**

---

## 2. Other Prior Work Positioning

### References Cited in Related Work (§2)

| Reference | Contribution | Manuscript Positioning |
|-----------|-------------|----------------------|
| henry2021qek | Quantum evolution kernel on graphs | Cited as graph kernel work |
| albrecht2023 | Quantum feature maps on neutral atom processor | Cited as hardware execution |
| rydbergattr2025 | Attributed-graph kernel with local detuning | Cited as node attribute encoding |
| qrc2024 | Quantum reservoir learning for molecular properties | Cited as classical readout |
| schuld2019 | Quantum ML in feature Hilbert spaces | Cited as general QM feature maps |
| havlicek2019 | Supervised learning with quantum-enhanced features | Cited as general QM feature maps |
| huang2021power | Power of data in QML | Cited as classical matching of quantum kernels |
| thanasilp2024 | Exponential concentration in quantum kernels | Cited as kernel concentration |
| bowles2024 | Benchmarking QML models | Cited as classical baselines not outperformed |
| ramakrishnan2015 | Δ-Machine Learning approach | Cited as Δ-learning foundation |

### Assessment

| Aspect | Assessment |
|--------|------------|
| Comprehensive literature review claimed | NO — manuscript appropriately avoids this claim |
| Relevant prior work cited | YES |
| QGD-Δ distinctiveness explained | YES — graph-dynamics feature map + conformal certification + matched controls |
| Incremental vs. novel clearly distinguished | YES |
| No fabricated novelty claims | YES |

---

## 3. What Is Genuinely Distinct in QGD-Δ

Based on the manuscript text:

1. **Graph-dynamics feature map with conformal certification**: Combines quantum-derived graph features with split-conformal certification for decision-level isomer energy ordering
2. **Matched classical controls**: Mean-field approximation of the same Hamiltonian passed through identical pipeline
3. **Decision-level endpoint**: Focus on certificates (pairs avoided) rather than raw prediction accuracy
4. **Negative results included**: U0 interaction-off, finite-shot failure, classical baselines outperform

---

## 4. What Is Incremental

1. **Δ-learning**: Established approach (Ramakrishnan et al. 2015)
2. **Quantum kernels**: Established field (Schuld & Killoran 2019, Havlíček et al. 2019)
3. **Conformal prediction**: Established methodology (Vovk et al. 2005, Lei et al. 2018)
4. **Classical baselines**: Standard ML comparison practice

---

## 5. What Is Not Demonstrated

| Claim | Status | Reason |
|-------|--------|--------|
| Quantum advantage | NOT CLAIMED | Classical baselines outperform QGD-Δ |
| Quantum hardware execution | NOT CLAIMED | Exact classical simulation only |
| Formal conformal validity on X1/X2 | NOT CLAIMED | External sets not exchangeable with QM9 CAL |
| First quantum-kernel Δ-learning | NOT CLAIMED | Kautish et al. (2026) acknowledged |
| Hardware noise resilience | NOT TESTED | No hardware experiment performed |

---

## 6. Novelty Claim Wording Assessment

| Wording in manuscript | Assessment | Action required |
|----------------------|------------|-----------------|
| "A quantum-kernel Δ-learning correction of a semiempirical method has also been reported" | Accurate, properly positions Kautish et al. | None |
| No claim of "first" or "novel" quantum-kernel Δ-learning | Appropriate | None |
| No claim of quantum advantage | Appropriate | None |
| All claims qualified with limitations | Appropriate | None |

**Status: NO ACTION REQUIRED — novelty claims are appropriately positioned and worded.**

---

## 7. Overall Novelty Assessment

The QGD-Δ manuscript makes no overstated novelty claims. It:
- Acknowledges Kautish et al. (2026) as prior work in quantum-kernel Δ-learning
- Does not claim quantum advantage
- Does not claim hardware execution
- Does not claim first-in-field status
- Clearly positions its contribution as an evaluation framework with matched controls and negative results

No changes to novelty positioning are required.