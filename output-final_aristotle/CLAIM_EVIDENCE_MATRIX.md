# CLAIM_EVIDENCE_MATRIX

**Date:** 2026-11-04  
**Scope:** Read-only claim-evidence mapping. No manuscript, code, dataset, or report modified.  
**Manuscripts compared:**  
- A = `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Manuscript\02_FINAL_MANUSCRIPT.docx`  
- B = `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx`  
- C = `C:\tmp\qgd_delta_authenticated_package\FINAL_VERIFIED_MANUSCRIPT\QGD_DELTA_FINAL_VERIFIED.docx`  
- D = `C:\tmp\qgd_delta_authenticated_package\FINAL_VERIFIED_MANUSCRIPT\QGD_DELTA_FINAL_SUBMISSION_CANDIDATE.docx`  

**Classification codes (from END_TO_END_REPRODUCIBILITY_AUDIT.md):**  
- **A** — Independently reproduced from available inputs using actual pipeline code  
- **B** — Independently checked from saved intermediate data (not full pipeline)  
- **C** — Stored-output verified (consistent with saved outputs, not independently recomputed)  
- **D** — Not reproducible (required inputs/code/configuration unavailable)

**Claim classification:** Supported / Supported with qualification / Exploratory (stored-output only) / Unsupported

---

## CLAIM 1: QGD-Δ certifies more pairs than B0 in the frozen evaluation

| Attribute | Value |
|---|---|
| **Exact claim** | "adding the QGD-Δ correction to the original certification procedure increased the number of certified pairs from 287 to 352 without incorrect certificates" (A, Discussion/Results) |
| **Manuscript location** | A: Section 4 Results, Section 8 Discussion; B: Section 7 Results |
| **Supporting experiment** | Frozen evaluation: single training subsample (seed 20260929), frozen grid, MSE-CV selection, one CAL/TEST split |
| **Supporting data** | `data/observations/a2_cert_Q1.npz`, `a2_cert_B0.npz`; `data/results/main_results.json`; `data/results/controls.json` |
| **Supporting code** | `src/qgd_delta/certification.py` (`recompute_decisions()`, `summarize()`); `scripts/reproduce_all.py` |
| **Reproduced value** | Q1 = 352/0 wrong, B0 = 287/2 wrong, diff = +65 |
| **Reproducibility class** | **A** — Independently reproduced |
| **Statistical limitations** | Single frozen draw and single split; not robust across training subsamples (only 2/7 subsamples above B0); 95% graph-cluster bootstrap CI [39, 92] does not include zero, but calibration bootstrap over CAL/TEST splits has q025 = −25.0, q975 = 244.25 (includes zero), frac_le_0 = 0.1405 |
| **Selection/methodological limitations** | Headline result depends on one specific draw/split; exact Holm p = 4.39 × 10⁻⁶ computed over family of 5 comparators |
| **Claim classification** | **Supported** (for frozen evaluation only) |
| **Scientifically accurate wording** | "In the single frozen evaluation (one training subsample, one CAL/TEST split), QGD-Δ certified 352 of 1,534 pairs versus 287 for B0 (+65 certificates; exact sign-flip Holm-adjusted p = 4.39 × 10⁻⁶; 95% graph-cluster bootstrap CI [39, 92]). This result is specific to the frozen draw and split and does not generalize across training subsamples." |

---

## CLAIM 2: The improvement over B0 is robust to the training draw

| Attribute | Value |
|---|---|
| **Exact claim** | Implied by presenting frozen result as headline; A: Section 5 "Training-draw analysis" shows variability; B: does not explicitly claim robustness |
| **Manuscript location** | A: Section 5; B: not explicitly claimed as robustness |
| **Supporting experiment** | 7 training subsample redraws (frozen grid); Stage-2 20 draws (MSE-CV and PD-CV) |
| **Supporting data** | `data/results/controls.json` (`robustness.training_subsample_redraws_frozen_grid`); `data/results/stage2_summary.json` |
| **Reproduced value** | Q1 redraws: [352, 335, 272, 233, 136, 257, 252]; mean 262.4 ± 71.1; n_above_B0 = 2/7. MSE-CV: mean 257.5 ± 40.3, 5/20 above B0. PD-CV: mean 382.9 ± 25.8, 20/20 above B0 |
| **Reproducibility class** | **C** — Stored-output verified |
| **Statistical limitations** | High variability across draws (sd 71.1 across 7 subsamples); only 2/7 subsamples above B0; MSE-CV mean below B0 (257.5 < 287) |
| **Selection/methodological limitations** | PD-CV (decision-aligned) raises MF above its coverage gate (0.922 < 0.95), invalidating the comparison; validity gate recorded as false |
| **Claim classification** | **Unsupported** |
| **Scientifically accurate wording** | "The improvement over B0 is not robust to the training draw: under validation-loss model selection, QGD-Δ certified 257.5 ± 40.3 pairs on average across 20 draws, above B0 in only 5 of 20 draws; across 7 training subsamples, QGD-Δ exceeded B0 in only 2 of 7 cases. Decision-aligned selection raises all representations above B0 but also raises the mean-field control above its validity gate, invalidating that comparison." |

---

## CLAIM 3: QGD-Δ outperforms classical baselines

| Attribute | Value |
|---|---|
| **Exact claim** | Not explicitly claimed as quantum-specific; comparison tables show classical baselines outperform QGD-Δ |
| **Manuscript location** | A: Section 4 Results; B: Section 7 Results; `table6_claim_evidence_map.csv` (Claim: "QGD-Δ outperforms classical baselines" → NOT SUPPORTED) |
| **Supporting experiment** | Frozen evaluation: QGD-Δ (352) vs MF (358), WL (523), fingerprint (505), gradient boosting (615) |
| **Supporting data** | `data/results/main_results.json`; `controls.json`; `outputs/tables/table2_matched_classical_controls.csv` |
| **Reproduced value** | All baselines recomputed (Classification A) |
| **Reproducibility class** | **A** (counts reproduced) / **C** (claim assessment) |
| **Statistical limitations** | B4 under-coverage (graph coverage 0.906 < 0.95; CP upper limit 0.944 < 0.95); B3 has 4.33× more training data (34,610 vs 8,000) |
| **Selection/methodological limitations** | Comparisons not data-matched (B3 training budget); B4 results invalid at nominal coverage |
| **Claim classification** | **Unsupported** |
| **Scientifically accurate wording** | "QGD-Δ (352 certified pairs) is outperformed by mean-field (358), Weisfeiler-Lehmann kernel (523), Morgan-fingerprint kernel (505), and gradient boosting (615) in the frozen evaluation. B4 results should be interpreted with caution due to under-coverage (graph coverage 0.906, 95% CP upper limit 0.944). B3 uses approximately 4.3 times more training data than the kernel models, so the comparison is not data-matched." |

---

## CLAIM 4: The gain is attributable to the quantum (interacting) component

| Attribute | Value |
|---|---|
| **Exact claim** | Not supported; evidence indicates the opposite |
| **Manuscript location** | `table6_claim_evidence_map.csv` (Claim: "The gain is attributable to the quantum (interacting) component" → NOT SUPPORTED); A: Section 8 Discussion |
| **Supporting experiment** | QGD-Δ vs mean-field (B5MF) vs interaction-off (U0) controls |
| **Supporting data** | `data/results/main_results.json`; `controls.json` (`stage1_controls.interaction_off_U0`); `controls.json` (`robustness`) |
| **Reproduced value** | Q1 − MF = −6 (exact p = 0.6224); U0 = 418 > Q1 = 352; Q1 − C11 not supported |
| **Reproducibility class** | **A** (counts recomputed) / **C** (claim assessment) |
| **Statistical limitations** | Q1 − MF difference not statistically significant (p = 0.62); interaction-off model outperforms QGD-Δ by 66 certificates |
| **Selection/methodological limitations** | Equivalence with mean-field was not established; interaction-off control did not meet coverage gate in Stage 2 |
| **Claim classification** | **Unsupported** |
| **Scientifically accurate wording** | "The QGD-Δ improvement over B0 is not attributable to the quantum (interacting) component: QGD-Δ certified 6 fewer pairs than the mean-field approximation (352 vs 358; exact p = 0.62), and the interaction-off control certified 418 pairs (66 more than QGD-Δ). Equivalence between QGD-Δ and mean-field was not established." |

---

## CLAIM 5: QGD-Δ remains useful under finite shots

| Attribute | Value |
|---|---|
| **Exact claim** | Not supported; all finite-shot setups fall below B0 |
| **Manuscript location** | `table6_claim_evidence_map.csv` (Claim: "QGD-Δ remains useful under finite shots" → NOT SUPPORTED); A: Section 6 "Finite-shot analysis" |
| **Supporting experiment** | Setup A (trained AND deployed on 1,000-shot features); Setup B (trained on exact, deployed on shot features) |
| **Supporting data** | `data/results/finite_shot_setupA.json`; `data/results/finite_shot_setupB.json` |
| **Reproduced value** | Setup A: mean 242.9 ± 26.0, 10/10 below B0, 6 wrong (0.2%). Setup B (1000 shots): mean 19.15 ± 7.8, 15.1% wrong, 20/20 below B0. Setup B (10000 shots): mean 39.9 ± 15.4, 6.0% wrong, 10/10 below B0 |
| **Reproducibility class** | **B** — Independently checked from saved per-run arrays |
| **Statistical limitations** | All setups far below B0 (287); high wrong-certificate rates at 1,000 shots |
| **Selection/methodological limitations** | Setup A and Setup B are separate experiments and must not be pooled; historical unseeded single draw (246) is not a current verified result |
| **Claim classification** | **Unsupported** |
| **Scientifically accurate wording** | "QGD-Δ does not remain useful under finite-shot conditions: all three finite-shot setups fell below B0 (287 certified pairs) at 1,000 shots per time point. Setup A (trained and deployed on shot-estimated features) certified 242.9 ± 26.0 pairs on average across 10 realisations (all below B0). Setup B (trained on exact features, deployed on shot-estimated features) certified only 19.15 ± 7.8 pairs across 20 realisations at 1,000 shots, with a 15.1% wrong-certificate rate." |

---

## CLAIM 6: Generalization across molecular strata

| Attribute | Value |
|---|---|
| **Exact claim** | QGD-Δ does not outperform mean-field at stratum level |
| **Manuscript location** | A: Section 7 "Robustness and secondary analyses"; `outputs/tables/table5_stratum_wise.csv` |
| **Supporting experiment** | Stratum-wise analysis by formula elements (CH only, CHN, CHO, CHNO, F-containing) |
| **Supporting data** | `outputs/tables/table5_stratum_wise.csv` |
| **Reproduced value** | CH only: Q − MF = −3.75 [-6.0, −1.5]; CHN: −3.15 [-8.2, 2.5]; CHO: −3.00 [-13.0, 7.0]; CHNO: −4.70 [-18.6, 9.0]; F-containing: −3.20 [-5.8, −0.5]. All strata: QGD-Δ does not outperform MF |
| **Reproducibility class** | **C** — Stored-output verified |
| **Statistical limitations** | All stratum-level Q − MF CIs include zero or are negative; no stratum shows QGD-Δ superiority over MF |
| **Selection/methodological limitations** | "All formula elements" row shows QGD-Δ > B0 (352 vs 287) but this is the aggregate frozen result, not stratum-specific |
| **Claim classification** | **Supported with qualification** (QGD-Δ does not show stratum-level advantage over MF) |
| **Scientifically accurate wording** | "At the molecular-stratum level, QGD-Δ does not outperform the mean-field approximation in any formula-element stratum (CH only, CHN, CHO, CHNO, or F-containing). All stratum-level QGD-Δ − MF confidence intervals include zero or are negative. The aggregate frozen-evaluation advantage (352 vs 287) does not decompose into stratum-level quantum-specific gains." |

---

## CLAIM 7: Computational efficiency or resource advantage

| Attribute | Value |
|---|---|
| **Exact claim** | Not explicitly claimed; no evidence of computational advantage |
| **Manuscript location** | `table6_claim_evidence_map.csv` (Claim: "Performance benefit over classical computation, or on quantum hardware" → NOT CLAIMED); A: Section 8 Discussion |
| **Supporting experiment** | None — no quantum hardware experiment performed |
| **Supporting data** | None |
| **Reproduced value** | N/A |
| **Reproducibility class** | **N/A** — No experiment performed |
| **Statistical limitations** | All quantum features computed by exact classical simulation; no hardware noise model studied |
| **Selection/methodological limitations** | Study does not address regimes hard to simulate classically; no quantum computational advantage claimed |
| **Claim classification** | **Not claimed** (explicitly disclaimed) |
| **Scientifically accurate wording** | "No claim of quantum computational advantage is made. All quantum features were computed exactly on a classical computer; no quantum hardware experiment was performed and no hardware noise model was studied. The study does not address regimes that are hard to simulate classically." |

---

## CLAIM 8: Calibration and conformal validity (n = 143, rank = 137)

| Attribute | Value |
|---|---|
| **Exact claim** | Conformal calibration with n = 143 CAL graphs, conformal rank = 137 |
| **Manuscript location** | A: Section 3 Methods; B: Section 6 Methods |
| **Supporting experiment** | CAL/TEST split; conformal quantile q̂ = ⌈(143+1)(1−0.05)⌉ = 137th smallest CAL graph score |
| **Supporting data** | `data/results/main_results.json` (`dataset.CAL.n_p1_graphs` = 143; every model entry `conformal_rank` = 137) |
| **Reproduced value** | 143 CAL graphs, 181 TEST graphs, 1534 pairs, 2749 molecules |
| **Reproducibility class** | **C** — Stored-output verified |
| **Statistical limitations** | Calibration bootstrap over CAL/TEST resplits shows frac_le_0 = 0.1405 (14% of replicates ≤ 0), qualifying the robustness of the conformal calibration |
| **Selection/methodological limitations** | CAL/TEST split fixed; not re-drawn across the 20 Stage-2 subsamples |
| **Claim classification** | **Supported** (for the stated n and rank values) |
| **Scientifically accurate wording** | "Conformal calibration used n = 143 CAL graphs and 181 TEST graphs (1,534 isomer pairs), with conformal rank q̂ = 137 (= ⌈(143+1) × 0.95⌉). Graph coverage for QGD-Δ was 0.961 (95% CP [0.922, 0.984]). Calibration bootstrap over CAL/TEST resplits shows 14% of replicates with QGD-Δ − B0 ≤ 0, qualifying the robustness of this calibration." |

---

## CLAIM 9: Stage-2 validation-loss selection results

| Attribute | Value |
|---|---|
| **Exact claim** | QGD-Δ certified 257.5 ± 40.3 pairs under validation-loss selection, exceeding B0 in 5 of 20 draws |
| **Manuscript location** | A: Section 3 "Stage 2, validation-loss selection (primary)"; B: not explicitly stated in headings |
| **Supporting experiment** | Stage-2: 20 pre-specified draws (seeds [20261001, 1, j], j = 0,...,19), overlapping subsamples, fixed CAL/TEST split |
| **Supporting data** | `data/results/stage2_summary.json` (`representations.Q.MSE`) |
| **Reproduced value** | Mean 257.5, sd 40.311, 5/20 draws above B0 (287), per-draw counts [223, 250, 315, 245, 315, 259, 287, 241, 263, 257, 243, 187, 301, 224, 282, 249, 303, 308, 173, 225] |
| **Reproducibility class** | **C** — Stored-output verified (mean/sd not recomputed from per_draw arrays by package code) |
| **Statistical limitations** | Mean below B0 (257.5 < 287); only 5/20 draws above B0; improvement not robust |
| **Selection/methodological limitations** | Model selection criterion (validation loss) does not align with decision-level endpoint |
| **Claim classification** | **Supported with qualification** (numbers correct, but conclusion of improvement is not supported) |
| **Scientifically accurate wording** | "Under validation-loss model selection across 20 pre-specified training draws, QGD-Δ certified 257.5 ± 40.3 pairs on average, exceeding B0 (287) in only 5 of 20 draws. The improvement over B0 is not robust under this selection criterion." |

---

## CLAIM 10: Stage-2 decision-aligned selection results

| Attribute | Value |
|---|---|
| **Exact claim** | QGD-Δ certified 382.9 ± 25.8 pairs under decision-aligned selection, exceeding B0 in 20 of 20 draws |
| **Manuscript location** | A: Section 3 "Stage 2, decision-aligned selection (secondary)"; B: not explicitly stated in headings |
| **Supporting experiment** | Same 20 draws, decision-aligned criterion (PD-CV) |
| **Supporting data** | `data/results/stage2_summary.json` (`representations.Q.PD`; `Q_PD_minus_MSE` mean = 125.4) |
| **Reproduced value** | Mean 382.9, sd 25.797, 20/20 draws above B0; MF mean 377.95, sd 58.65, coverage 0.9218 (< 0.95) |
| **Reproducibility class** | **C** — Stored-output verified |
| **Statistical limitations** | MF also rises above its coverage gate under PD-CV; validity gate recorded as false; grid-edge rate for Q under PD = 0.95 (selection instability) |
| **Selection/methodological limitations** | Decision-aligned selection is a post-hoc criterion; comparison with MF invalid because MF fails coverage gate |
| **Claim classification** | **Supported with qualification** (numbers correct, but comparative claim invalid) |
| **Scientifically accurate wording** | "Under decision-aligned selection across the same 20 draws, QGD-Δ certified 382.9 ± 25.8 pairs on average, above B0 in all 20 draws. However, the mean-field control also rose to 377.95 ± 58.65 with mean graph coverage 0.9218 (below the 0.95 nominal gate), and the validity gate for this comparison was recorded as false. The decision-aligned comparison is therefore not valid." |

---

## CLAIM 11: Historical p-value p = 0.0005

| Attribute | Value |
|---|---|
| **Exact claim** | "Historical value (10⁴ Monte-Carlo permutations, as reported in the historical conference-abstract draft): Holm p = 0.0005, which is the Monte-Carlo resolution floor" (A, Section 13/para 152) |
| **Manuscript location** | A: Section 13 (para 152); not in B |
| **Supporting experiment** | 10⁴ Monte-Carlo sign-flip permutations (historical conference-abstract draft) |
| **Supporting data** | `data/results/exact_signflip.json` (`historical_mc.reported_in_abstract` = 0.0005) |
| **Reproduced value** | Historical MC Holm floor = 5/10001 = 0.0004999500049995 ≈ 0.0005 |
| **Reproducibility class** | **C** — Stored-output verified (historical, not current) |
| **Statistical limitations** | Monte-Carlo floor approximation, not exact enumeration; exact Holm p = 4.39e-6 should be used instead |
| **Selection/methodological limitations** | Historical draft value; not the current verified result |
| **Claim classification** | **Supported with qualification** (historical value correctly reported as historical) |
| **Scientifically accurate wording** | "A historical conference-abstract draft reported Holm p = 0.0005 based on 10⁴ Monte-Carlo permutations (Monte-Carlo resolution floor). The current exact enumeration gives Holm-adjusted p = 4.39 × 10⁻⁶, which should be used as the current result." |

---

## CLAIMS UNIQUE TO ONE MANUSCRIPT VERSION

| Claim | Manuscript | Status in other versions | Classification |
|---|---|---|---|
| Abstract (Section 2) | B only | Absent from A, C, D | N/A (structural) |
| Problem formulation (Section 1) | B only | Absent from A | N/A (structural) |
| "13. Historical values" paragraph | A only | Absent from B, C, D | **Supported with qualification** (historical MC p = 0.0005 flagged as historical) |
| "Selection-rule dependence and grid edges" subsection | A only | Different wording in B | **Supported** (grid-edge rate 0.95 for PD confirmed in stage2_summary.json) |
| "7 post-hoc training redraws" detail | A only | Summarized in B | **Supported** (7 redraws confirmed in controls.json) |
| "What does it not establish?" limitations passage | A only | Condensed in C/D | **Supported** (limitations confirmed in table6_claim_evidence_map.csv) |
| "Calibration variance" subsection | A only | Absent from B | **Supported** (calibration_test_resplits_200 in controls.json) |
| Quantum disclaimer (PRESERVED verbatim) | C, D only | Absent from A, B | N/A (declaration, not scientific claim) |
| Author confirmations section | C, D only | Absent from A, B | N/A (administrative) |
| Reference list verification requirement | C, D only | Absent from A, B | N/A (administrative) |

---

## CLAIMS APPEARING IN BOTH A AND B (WITH DIFFERENT WORDING)

| Claim | A wording | B wording | Consistency |
|---|---|---|---|
| "a matched classical control — a mean-field approximation of the same Hamiltonian with identical features, kernel, training data and decision layer" | A (more detailed) | B: "a matched classical control - a mean-field approximation of the same Hamiltonian with identical features, enabling separation..." | Consistent (B slightly abbreviated) |
| "Selection-rule dependence and grid edges" | A: "The decision-aligned result is a pipeline-selection effect" | B: "The frozen QGD-Δ and MF selections lay on the lower bandwidth edge..." | Consistent (same concept, different emphasis) |
| "Reproducibility package" | A: "regenerates every number, table and figure" | B: "reproduces or verifies the reported numerical results, tables and figures" | Consistent |
| "Reproducibility package" (C/D) | N/A | C/D: "reproduces or verifies... from the reproducibility package (DOI/URL to be confirmed by authors)" | C/D add DOI/URL placeholder |

---

## FIVE MOST IMPORTANT SCIENTIFIC CHANGES REQUIRED BEFORE MANUSCRIPT CONSOLIDATION

1. **Reframe the headline claim:** The manuscript must not present QGD-Δ as demonstrating a quantum-specific improvement. The evidence shows QGD-Δ certified 6 *fewer* pairs than mean-field (352 vs 358, p = 0.62), and the interaction-off control outperformed QGD-Δ by 66 pairs. The only verified claim is that QGD-Δ outperformed B0 in a single frozen evaluation (+65 certificates, p = 4.39e-6), which is not robust to training-draw resampling.

2. **Add a comprehensive Limitations section:** Include (a) calibration bootstrap qualification (14% of CAL/TEST resplit replicates show QGD-Δ − B0 ≤ 0), (b) grid-edge instability under decision-aligned selection (95% of draws on grid edge), (c) finite-shot disadvantage (all three setups below B0 at 1,000 shots), (d) B4 under-coverage (0.906 < 0.95), and (e) B3 data asymmetry (4.33× more training data).

3. **Correct the documentation error:** In `SCIENTIFIC_RECONCILIATION_REPORT.md` Section 1.1, change "expected 282" to "expected 287" (already documented as RESOLVED in `B0_CERTIFICATE_FORENSIC_AUDIT.md`). No code or data changes needed — B0 = 287 is independently verified.

4. **Merge unique scientific content from A into B's structure:** A contains unique Results detail (training-draw analysis with 7 redraws, finite-shot quantitative data, robustness analysis, "what does it not establish" limitations) that B lacks. B contains better structure (Abstract, Problem formulation). A true consolidated manuscript should combine B's structure with A's scientific depth, adding Tables 8–10 equivalents where they add unique analysis.

5. **Add required declarations and verify journal guidelines:** Add author confirmations, competing interests, funding, data availability, and quantum disclaimer sections (present in C/D shells but absent from A/B). Manually verify Journal of Cheminformatics author guidelines (official page was inaccessible during this audit) for reference count, recency percentage, DOI formatting, and APC requirements before submission.

---

**Report saved to:** `C:\AristotleProjects\drug000_full\output-final_aristotle\CLAIM_EVIDENCE_MATRIX.md`

**No manuscript, code, dataset, or report files were modified.**
