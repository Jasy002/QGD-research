# BLOCK 09 — FINAL AUDIT AND COMPLETION REPORT

**Project:** QGD-Δ  
**Status:** COMPLETE WITH DOCUMENTED LIMITATIONS  
**Scope:** Evidence inventory, publication tables/figures, and manuscript consistency audit. No new experiment or model retraining was performed.

## 1. Executive summary

Block 09 assembled evidence from Blocks 04–08, generated publication-oriented tables and figures from stored results, and checked the authoritative manuscript against the available evidence.

In the single frozen evaluation:
- B0: 287 certified pairs, 2 incorrect certificates.
- QGD-Δ (Q1): 352 certified pairs, 0 incorrect certificates.
- Difference: +65 certificates.
- Exact two-sided sign-flip p = 2.1954587318174498 × 10⁻⁶.
- Holm-adjusted exact p across five comparators = 4.3909174636348996 × 10⁻⁶.
- Reported 95% graph-cluster bootstrap interval for the total difference = [39, 92].

This result is specific to one frozen training subsample and one frozen CAL/TEST split. It does not establish robustness across training draws or calibration resampling. Only 2/7 post-hoc training redraws exceeded B0; the calibration-bootstrap interval for QGD-Δ minus B0 included zero.

The evidence does not establish a quantum-specific contribution, superiority over stronger classical baselines, finite-shot usefulness, quantum computational advantage, or performance on quantum hardware. The quantum features were computed by exact classical simulation.

## 2. Scope and reproducibility categories

Block 09 had three work areas:
1. Inventory evidence from Blocks 04–08 and record its provenance.
2. Generate publication tables and figures from stored JSON outputs.
3. Check manuscript claims against stored evidence and document limitations.

Reproducibility categories:
- **Class A:** independently executable/reconstructed from available inputs.
- **Class B:** recomputable from stored intermediate artifacts.
- **Class C:** verified against stored outputs/observations.
- **Class D:** not reconstructable with available inputs.

These categories do not mean that every result was independently reproduced.

## 3. Block 09 deliverables

### Step 1 — evidence inventory
`BLOCK09_STEP1_EVIDENCE_INVENTORY.md`

The inventory records a selected set of source files from Blocks 04–08; it is not an exhaustive catalogue of every project file.

### Step 2 — publication tables
- `tables/Table1_Certificate_Performance.csv`
- `tables/Table2_Graph_Coverage_Uncertainty.csv`
- `tables/Table3_Paired_Graph_Bootstrap.csv`
- `tables/Table4_Holm_Adjusted_Tests.csv`

### Step 2 — publication figures
- `figures/Figure1_Certificate_Counts.png`
- `figures/Figure2_Graph_Coverage.png`
- `figures/Figure3_Paired_Bootstrap.png`

The figures were generated at 300 DPI. The generator and report are `generate_block09.py` and `BLOCK09_STEP2_EVIDENCE_REPORT.md`. These are presentations of existing stored results, not new experiments or independent model validation.

## 4. Main frozen-evaluation findings

| Model | Certified pairs | Incorrect certificates | Graph coverage |
|---|---:|---:|---:|
| QGD-Δ (Q1) | 352 | 0 | 0.9613 |
| Original baseline (B0) | 287 | 2 | 0.9337 |
| Mean-field control (B5MF) | 358 | 0 | 0.9282 |
| Weisfeiler–Lehman kernel (B5WL) | 523 | 0 | 0.9613 |
| Fingerprint kernel (B4) | 505 | 1 | 0.9061 |
| Gradient boosting (B3) | 615 | 0 | 0.9558 |

QGD-Δ exceeded B0 by 65 certificates in the frozen evaluation. B5MF certified six more pairs than QGD-Δ; B5WL and B3 certified substantially more. B4 had graph coverage 0.9061 and its reported Clopper–Pearson upper confidence limit was approximately 0.9443, below the nominal 0.95 level. B3 used about 4.33 times as many training molecules, so it is not a like-for-like training-data comparison.

For QGD-Δ versus B0:
- Exact raw sign-flip p = 2.1954587318174498 × 10⁻⁶.
- Holm-adjusted exact p = 4.3909174636348996 × 10⁻⁶ across five comparators.
- QGD-Δ had more certificates in 67 graphs, fewer in 23, and tied in 91.
- Reported 95% graph-cluster bootstrap interval for the total certificate-count difference = [39, 92].

The historical Monte Carlo Holm value of 0.0005 is a resolution-floor result from 10⁴ permutations; the exact value supersedes it. The total +65 difference and the mean paired difference per graph are different quantities; their confidence intervals must not be interchanged.

The paired graph-level coverage bootstrap used 20,000 resamples of 181 test graphs (seed 12345). Only the QGD-Δ versus B4 coverage-difference interval excluded zero. These intervals do not establish formal conformal validity or statistical independence.

## 5. Robustness and calibration limitations

The +65 result must be described as specific to the frozen evaluation:
- QGD-Δ exceeded B0 in only 2/7 post-hoc training redraws; redraw mean was approximately 262.4 ± 71.1.
- Under Stage-2 validation-loss selection, QGD-Δ exceeded B0 in 5/20 draws; mean approximately 257.5 ± 40.3.
- Under decision-aligned selection, the mean was approximately 382.9 ± 25.8 and all 20 draws exceeded B0, but this was selection-rule dependent; the bandwidth was at the lower grid edge in 95% of draws, and the mean-field comparison did not meet the coverage gate. This is not evidence of quantum-specific improvement.
- The calibration bootstrap for QGD-Δ minus B0 had an approximate 95% interval [−25, 244.25], which includes zero; 14.05% of replicates were at or below zero.

Therefore, robustness across training draws and calibration resampling is not established.

## 6. Quantum-specific attribution and classical controls

B5MF certified 358 pairs versus 352 for QGD-Δ. QGD-Δ minus mean-field was −6, with exact p approximately 0.6224. This does not establish equivalence and does not demonstrate QGD-Δ superiority over the matched mean-field control.

The interaction-off control U0 certified 418 pairs in the frozen comparison, more than QGD-Δ. The stored Stage-2 decision status was **E: evidence insufficient for a quantum-specific contribution**.

The evidence supports improvement over B0 in the frozen evaluation only. It does not establish that the improvement came from the quantum component.

## 7. Finite-shot audit

Setups A, B, and C were checked separately against stored outputs. They must not be pooled.

| Setup | Conditions | Shot setting | Mean certificates | Incorrect certificates |
|---|---|---:|---:|---:|
| A | Trained and deployed on shot-estimated features | 1,000 | 242.9 ± 26.0 (10 realisations) | 6/2,429 (about 0.2%) |
| B | Trained exact; deployed on shot-estimated features | 1,000 | 19.15 ± 7.8 (20 realisations) | 58/383 (15.1%) |
| B | Same Setup B design | 10,000 | 39.9 ± 15.4 (10 realisations) | 24/400 (6.0%) |
| C | Stage-2 exact-trained models deployed on 1,000-shot features | 1,000 | Q: 11.6 ± 5.0 (MSE); 19.6 ± 9.7 (PD) | Q: 30.2% (MSE); 12.2% (PD) |

For Setup C, C11+Q gave 11.65 ± 6.05 certificates with 47/233 incorrect (20.2%) under MSE selection, and 16.8 ± 7.45 with 49/336 incorrect (14.6%) under decision-aligned selection.

A separate 100,000-shot Setup B engineering check gave 131 certificates with one incorrect certificate in a single realisation. It is not a repeated protocol experiment.

The stored results support the manuscript's conclusion that finite-shot usefulness is not established. The graph-level conformal statement concerns the probability that a TEST graph contains any incorrect certificate under stated assumptions; it is not a bound on the fraction of individual certificates that are incorrect.

## 8. Reproducibility and data limitations

Some results can be recomputed from available arrays or stored intermediate artifacts; others are verified only against stored outputs. Per-edge certification indicators were checked against stored `a2_cert_*.npz` files. This is verification against stored observations, not fresh model retraining or independent reconstruction of every bound.

Full raw-data retraining and full end-to-end regeneration are not possible with the currently available project inputs because the required raw MultiXC-QM9 and QM9-G4(MP2) data are not present in the project package.

The manuscript's wording that the package “reproduces or verifies” reported numerical results is more accurate than claiming every result is independently regenerated.

## 9. Remaining documentation and provenance gaps

The traceability repair report's final status is **TRACEABILITY COMPLETE WITH DOCUMENTATION GAPS**. Remaining items include:

1. **G-01 — GFN2-xTB chronology:** protocol inclusion and stored comparison values are documented, but the exact date the underlying comparison was first run relative to the original Stage-1 freeze cannot be confirmed.
2. **G-08 — generator value provenance:** some table/figure values are manually entered in generators. Checked values matched stored sources, but documentation should not imply every value is dynamically read.
3. **G-11 — configuration mirrors:** some configuration files are descriptive mirrors; operative settings are in executing scripts.
4. **G-13 — supplementary information:** supplementary material remains an outline, not a complete supplementary package.
5. **G-15 — pre-specification timestamps:** external timestamps cannot be verified from available repository history.
6. **G-17 — raw data downloads:** raw source datasets needed for full retraining are not stored in the project package.
7. **Stored-result-only provenance:** selected analyses, including F12, K09 Weisfeiler–Lehman, X1, and X2, lack complete package-level rechecks.
8. **Bibliographic verification:** the Holm (1979) reference still requires bibliographic verification.

The traceability repair records corrections to the stereo-aware isomer definition, finite-shot Setup B/C description, X1 heavy-atom range, and ablation cross-reference. These were documentation corrections, not changes to scientific results.

## 10. Authoritative manuscript

The authoritative manuscript source is:

`QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`

The two DOCX versions were compared locally and differ substantially. The older `QGD_Delta_Final/02_FINAL_MANUSCRIPT.docx` contains superseded material and should not be treated as authoritative without reconciliation. The submission DOCX should be generated from, or checked against, the authoritative Markdown.

## 11. Final claim-evidence decisions

| Claim | Decision |
|---|---|
| QGD-Δ improves on B0 | Supported for the frozen evaluation only |
| Improvement is robust across training draws | Not supported |
| QGD-Δ outperforms classical baselines | Not supported |
| Gain is attributable to the quantum component | Not supported |
| QGD-Δ remains useful under finite shots | Not supported |
| Quantum computational advantage or hardware performance | Not demonstrated; no hardware experiment |
| Formal conformal validity without qualification | Not established; assumptions and graph-level scope must be stated |
| Full independent end-to-end reproducibility | Not supported with currently available raw inputs |

## 12. Final Block 09 status

**BLOCK 09: COMPLETE WITH DOCUMENTED LIMITATIONS.**

Completed:
- Step 1 evidence inventory.
- Step 2 four publication tables and three figures.
- Reporting-label correction in the generator/report.
- Local comparison of the two DOCX versions.
- Stored-result verification of finite-shot Setups A, B, and C.
- Verification of main frozen baseline counts, exact sign-flip/Holm tests, and graph-level bootstrap outputs.
- Manuscript claim/limitation consistency review.
- Review of the traceability repair report and remaining gaps.

Not claimed:
- No new scientific experiment or model retraining in Block 09.
- No full raw-data end-to-end regeneration.
- No quantum-specific advantage.
- No quantum hardware advantage.
- No formal conformal guarantee beyond the stated assumptions.

**Recommended administrative next action:** preserve this report with the Block 09 outputs, then perform a final human read-through and reconcile the submission DOCX with `01_FINAL_MANUSCRIPT.md`. Any future quantum-specific experiment should be treated as a separate research phase, not as a prerequisite for closing Block 09.
