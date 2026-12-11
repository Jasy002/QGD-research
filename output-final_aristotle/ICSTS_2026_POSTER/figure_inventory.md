# Figure Inventory — ICSTS 2026 QGD Poster (Paper CS-0033)

All figures extracted from `QGD_Delta_LaTeX/figures/` (PDF + PNG pairs) and copied to `ICSTS_2026_POSTER/extracted_figures/`. Original manuscript figures are NOT modified; copies are used for the poster.

**Traceability reference:** `QGD_Delta_Traceability/FIGURE_TRACEABILITY.md` — all figures VERIFIED or PARTIALLY TRACEABLE (hand-typed values in generator match evidence exactly).

---

## Figure 1 — QGD-Δ Workflow (Central Visual)

| Attribute | Value |
|---|---|
| Filename | `fig1_workflow.pdf` / `fig1_workflow.png` |
| Source path | `QGD_Delta_LaTeX/figures/fig1_workflow.{pdf,png}` |
| Poster copy | `ICSTS_2026_POSTER/extracted_figures/fig1_workflow.{pdf,png}` |
| Scientific purpose | End-to-end QGD-Δ pipeline: molecule → heavy-atom graph → QGD feature map (Hamiltonian, exact classical simulation, 144 features) → Δ-model → pair gap → split-conformal certification → certified/unresolved ordering |
| Manuscript page / section | §1 Intro, §3 Methods; Figure 1 caption on p. ~5-6 |
| Figure number | Figure 1 |
| Caption | "QGD-Δ workflow. Each molecule's heavy-atom graph defines a Hamiltonian; exact classical simulation of its dynamics gives 144 per-molecule features; a kernel ridge Δ-model predicts the bond-corrected GFN2-xTB error; pair corrections are differences of per-molecule predictions; the unchanged split-conformal procedure (B0) certifies a pair when its corrected gap exceeds its graph-calibrated bound. The mean-field control replaces only the dynamics." |
| Relevance to poster | CRITICAL — central visual, substantial visual emphasis required |
| Readability at A0 | PDF vector version is fully scalable; PNG at 237 KB is adequate but PDF preferred |
| Vector quality | PDF available — preserve vector quality |
| Modification necessary | No — use as-is; poster will feature a reconstructed SVG workflow (QGD_workflow.svg) with identical scientific content |
| Source and verification | PARTIALLY TRACEABLE — 2 hand-typed scientific values (143 CAL graphs, 1–9 qubit range, α=0.05), all matching evidence (FIGURE_TRACEABILITY.md §4) |
| Poster placement | Center-left or center panel, largest visual element |

---

## Figure 2 — Dataset Split & Certification Rule

| Attribute | Value |
|---|---|
| Filename | `fig2_split_certification.pdf` / `fig2_split_certification.png` |
| Source path | `QGD_Delta_LaTeX/figures/fig2_split_certification.{pdf,png}` |
| Poster copy | `ICSTS_2026_POSTER/extracted_figures/fig2_split_certification.{pdf,png}` |
| Scientific purpose | (a) Formula-level TRAIN/CAL/TEST split: TRAIN 127 formulas/34,610 molecules/88 graphs/742 pairs; CAL 219 formulas/52,532 molecules/143 graphs/1,197 pairs; TEST 271 formulas/45,913 molecules/181 graphs/1,534 pairs. (b) QGD-Δ test pairs: |predicted gap| vs calibrated bound; points above diagonal certified (352 green), below not certified (1182 grey). |
| Manuscript page / section | §3.11, §3.12; Figure 2 caption on p. ~8-9 |
| Figure number | Figure 2 |
| Caption | "Dataset and certification pipeline. (a) Formula-disjoint TRAIN/CAL/TEST partition with the numbers of formulas, molecules, graphs and pairs. (b) QGD-Δ test pairs: absolute corrected gap against calibrated bound; pairs above the diagonal are certified." |
| Relevance to poster | HIGH — supports dataset and certification methodology sections |
| Readability at A0 | PDF vector version fully scalable |
| Vector quality | PDF available |
| Modification necessary | No |
| Source and verification | VERIFIED (FIGURE_TRACEABILITY.md §4) |
| Poster placement | Methodology section, supporting Figure 1 |

---

## Figure 3 — Main Certification Comparison (Key Result)

| Attribute | Value |
|---|---|
| Filename | `fig3_main_certificates.pdf` / `fig3_main_certificates.png` |
| Source path | `QGD_Delta_LaTeX/figures/fig3_main_certificates.{pdf,png}` |
| Poster copy | `ICSTS_2026_POSTER/extracted_figures/fig3_main_certificates.{pdf,png}` |
| Scientific purpose | Bar chart of certified pairs (of 1,534): B0 287 (2 wrong), QGD-Δ 352 (0 wrong), Mean-field 358 (0 wrong), WL 523 (0 wrong), Fingerprint 505 (1 wrong†), Gradient boosting 615 (0 wrong‡). Bracket: QGD-Δ − B0 = +65 [39, 92], exact Holm p = 4.4e-06. |
| Manuscript page / section | §4.1–§4.3; Figure 3 caption on p. ~12-13 |
| Figure number | Figure 3 |
| Caption | "Primary certification and control comparison (frozen evaluation, GFN2-xTB → electronic G4(MP2)). Certified pairs (of 1,534) with the number of incorrect certificates. The bracket gives the QGD-Δ − B0 difference with its graph-cluster bootstrap CI and exact Holm-adjusted p-value. † The fingerprint kernel under-covers on this split. ‡ Gradient boosting was trained on about 4.3 times more molecules." |
| Relevance to poster | CRITICAL — main experimental finding |
| Readability at A0 | PDF vector version fully scalable |
| Vector quality | PDF available |
| Modification necessary | No |
| Source and verification | PARTIALLY TRACEABLE — 2 hand-typed values (181/1,534 in title; 8,000 in footnote), all matching evidence (FIGURE_TRACEABILITY.md §4) |
| Poster placement | Results section, prominent position |

---

## Figure 4 — Training-Draw Variability (Stage 2)

| Attribute | Value |
|---|---|
| Filename | `fig4_stage2_draws.pdf` / `fig4_stage2_draws.png` |
| Source path | `QGD_Delta_LaTeX/figures/fig4_stage2_draws.{pdf,png}` |
| Poster copy | `ICSTS_2026_POSTER/extracted_figures/fig4_stage2_draws.{pdf,png}` |
| Scientific purpose | Box plots of certified pairs over 20 training draws for QGD-Δ, mean-field, C11 under validation-loss and decision-aligned selection. B0 = 287 (dashed line), frozen QGD-Δ draw = 352 (dotted line). * Fails coverage gate. |
| Manuscript page / section | §5 Training-draw analysis; Figure 4 caption on p. ~15-16 |
| Figure number | Figure 4 |
| Caption | "Training-draw variability (Stage 2). Certified pairs over 20 training draws for QGD-Δ, the mean-field control and the C11 descriptor model under validation-loss and decision-aligned selection (boxes, individual draws, mean ± SD and number of draws above B0). Dashed line: B0; dotted line: the frozen QGD-Δ draw. * Fails the coverage gate. The decision-aligned rule is a model-selection effect, not a quantum-specific improvement." |
| Relevance to poster | MEDIUM-HIGH — supports limitations (training-draw variability) |
| Readability at A0 | PDF vector version fully scalable |
| Vector quality | PDF available |
| Modification necessary | No |
| Source and verification | VERIFIED (FIGURE_TRACEABILITY.md §4) |
| Poster placement | Limitations or robustness section |

---

## Figure 5 — Finite-Shot Behaviour (Three Setups)

| Attribute | Value |
|---|---|
| Filename | `fig5_finite_shot_three_setups.pdf` / `fig5_finite_shot_three_setups.png` |
| Source path | `QGD_Delta_LaTeX/figures/fig5_finite_shot_three_setups.{pdf,png}` |
| Poster copy | `ICSTS_2026_POSTER/extracted_figures/fig5_finite_shot_three_setups.{pdf,png}` |
| Scientific purpose | (a) Setup A: trained AND deployed on 1,000-shot features, 10 seeded runs: 242.9 ± 26.0. (b) Setup B: frozen exact-feature model on shot features: 1,000 shots 19.15 ± 7.8 (15.1% wrong), 10,000 shots 39.9 ± 15.4 (6.0% wrong). (c) Setup C: each draw's exact-feature model on one 1,000-shot realisation: val-loss 11.6 ± 5.0 (30.2% wrong), PD-CV 19.6 ± 9.7 (12.2% wrong). Reference lines: B0 = 287, noiseless QGD-Δ = 352. Setups never pooled. |
| Manuscript page / section | §6 Finite-shot analysis; Figure 5 caption on p. ~17-18 |
| Figure number | Figure 5 |
| Caption | "Finite-shot behaviour in three separate setups. (a) Setup A: trained and deployed on shot-estimated features (1,000 shots per time, 10 seeded realisations). (b) Setup B: frozen exact-feature model deployed on shot-estimated features (1,000 shots, 20 realisations; 10,000 shots, 10 realisations) with incorrect-certificate rates. (c) Setup C: each Stage-2 training draw's exact-feature QGD-Δ model deployed on one 1,000-shot realisation, under validation-loss and decision-aligned selection. The setups answer different questions and are not pooled. Reference lines: noiseless frozen QGD-Δ (352) and B0 (287)." |
| Relevance to poster | MEDIUM — supports limitations (finite-shot sensitivity) |
| Readability at A0 | PDF vector version fully scalable |
| Vector quality | PDF available |
| Modification necessary | No |
| Source and verification | VERIFIED (FIGURE_TRACEABILITY.md §4) |
| Poster placement | Limitations section |

---

## Reconstructed Figure — QGD Workflow SVG

| Attribute | Value |
|---|---|
| Filename | `QGD_workflow.svg` |
| Source path | Newly created (not extracted) |
| Scientific purpose | Vector workflow diagram identical in scientific content to Figure 1, optimized for A0 poster readability with larger text and clearer stage color-coding |
| Relationship to Figure 1 | Scientifically equivalent reconstruction for poster-scale readability |
| Modification necessary | N/A (newly created) |
| Source and verification | Reconstructed from Figure 1 and manuscript §3 Methods; scientifically equivalent, no new claims |
| Poster placement | Central panel, replacing Figure 1 at poster scale |

---

## Poster Figure Selection Summary

| Priority | Figure | Poster Placement | Reason |
|---|---|---|---|
| 1 | QGD_workflow.svg (reconstructed from Fig. 1) | Central panel | Central scientific component, largest visual emphasis |
| 2 | fig3_main_certificates | Results section | Main experimental finding, immediately understandable |
| 3 | fig2_split_certification | Methodology section | Dataset split + certification rule |
| 4 | fig4_stage2_draws | Limitations section | Training-draw variability evidence |
| 5 | fig5_finite_shot_three_setups | Limitations section | Finite-shot sensitivity evidence |

**Note:** The original PNG figures are preserved in `extracted_figures/` for reference. The poster will use the PDF vector versions where possible for print quality, plus the reconstructed SVG workflow for the central diagram.