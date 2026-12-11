# QGD-Delta — Stage 4.4 Figure, Table, Equation, and Citation Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Current LaTeX source:** `QGD_Delta_LaTeX/main.tex`
**Audit type:** READ-ONLY editorial audit
**Date:** 2026-11-15

---

## A. Figure Audit

### Figure Inventory

| Figure | Lines | Caption | First Mention | Script | Data Source | Location |
|--------|-------|---------|---------------|--------|-------------|----------|
| Figure 1 | 842-848 | QGD-Δ workflow | §1 line 64 | generate_figures.py | Schematic (no data) | §1, §3 |
| Figure 2 | 850-856 | Dataset and certification pipeline | §3.11 line 264, §3.12 line 272 | generate_figures.py | main_results.json, test_edge_certificates.csv | §3.11, §3.12 |
| Figure 3 | 858-865 | Primary certification and control comparison | §4.1 line 359 | generate_figures.py | main_results.json, controls.json, main_tests.json | §4.1–4.3 |
| Figure 4 | 867-873 | Training-draw variability (Stage 2) | §5 line 412 | generate_figures.py | stage2_summary.json | §5 |
| Figure 5 | 875-884 | Finite-shot behaviour in three separate setups | §6 line 447 | generate_manuscript_supplement.py | finite_shot_setupA/B.json, stage2_supplementary.json | §6 |

### Figure First-Mention Order

| Figure | First Mention Line | Figure Placement Line | Order Correct? |
|--------|-------------------|----------------------|----------------|
| Figure 1 | Line 64 (§1) | Line 842 | Yes |
| Figure 2 | Line 264 (§3.11) | Line 850 | Yes |
| Figure 3 | Line 359 (§4.1) | Line 858 | Yes |
| Figure 4 | Line 412 (§5) | Line 867 | Yes |
| Figure 5 | Line 447 (§6) | Line 875 | Yes |

**Assessment:** All figures are first-mentioned in the text before appearing in the Figures section. Correct order.

### Figure Caption Quality

| Figure | Self-Contained? | Explains Scientific Purpose? | Units Defined? | Symbols Defined? |
|--------|----------------|------------------------------|----------------|------------------|
| Figure 1 | Yes | Yes (workflow description) | N/A (schematic) | N/A |
| Figure 2 | Yes | Yes (TRAIN/CAL/TEST split, certification geometry) | Yes (formulas, molecules, graphs, pairs) | Yes |
| Figure 3 | Yes | Yes (certified pairs, incorrect certificates) | Yes (of 1,534 pairs) | Yes (†, ‡ defined) |
| Figure 4 | Yes | Yes (training-draw variability) | Yes (certified pairs) | Yes (* defined) |
| Figure 5 | Yes | Yes (three setups, reference lines) | Yes (shots per time) | Yes |

**Assessment:** All figure captions are self-contained and explain scientific purpose.

### Figure Placement

All figures are placed at the end of the manuscript (lines 842-884), after Tables and before Supplementary Information. This is a common journal-neutral layout. Figures are referenced in the text before their placement location.

### Redundant Figure Check

No redundant figures detected. Each figure presents distinct information:
- Fig 1: Workflow schematic
- Fig 2: Dataset split + certification geometry
- Fig 3: Certificate counts comparison
- Fig 4: Training-draw variability
- Fig 5: Finite-shot behaviour (3 setups)

---

## B. Table Audit

### Table Inventory

| Table | Lines | Title | First Mention | Columns | Rows | Location |
|-------|-------|-------|---------------|---------|------|----------|
| Table 1 | 673-692 | Dataset and experimental configuration | §3.1 line 148 | 2 | 15 items | §3.1 |
| Table 2 | 694-701 | Main certification results | §4.1 line 359 | 7 | 2 models | §4.1 |
| Table 3 | 703-717 | Matched classical controls | §4.2 line 369 | 8 | 9 models | §4.2 |
| Table 4 | 719-740 | Stage-2 repeated training-draw results | §5 line 412 | 7 | 16 rows | §5 |
| Table 4b | 742-751 | Stage-2 instability diagnostics | §5 line 438 | 4 | 4 diagnostics | §5 |
| Table 5 | 753-761 | Finite-shot results (setups A+B) | §6 line 447 | 8 | 3 setup rows | §6 |
| Table 5c | 763-772 | Finite-shot setup C | §6 line 447 | 10 | 4 rows | §6 |
| Table 6 | 774-799 | Robustness and secondary analysis | §7.1 line 474 | 6 (Panel A) + 3 (Panel B) | 4 levels + 7 analyses | §7.1 |
| Table 6c | 801-812 | Low-data regime | §7.3 line 499 | 7 | 6 rows | §7.3 |
| Table 6d | 814-823 | Molecular-class strata | §7.3 line 503 | 7 | 5 strata | §7.3 |
| Table 7 | 826-838 | Claim–evidence summary | §9 line 599 | 4 | 7 claims | §9 |

### Table First-Mention Order

| Table | First Mention Line | Table Placement Line | Order Correct? |
|-------|-------------------|----------------------|----------------|
| Table 1 | Line 148 (§3.1) | Line 673 | Yes |
| Table 2 | Line 359 (§4.1) | Line 694 | Yes |
| Table 3 | Line 369 (§4.2) | Line 703 | Yes |
| Table 4 | Line 412 (§5) | Line 719 | Yes |
| Table 4b | Line 438 (§5) | Line 742 | Yes |
| Table 5 | Line 447 (§6) | Line 753 | Yes |
| Table 5c | Line 447 (§6) | Line 763 | Yes |
| Table 6 | Line 474 (§7.1) | Line 774 | Yes |
| Table 6c | Line 499 (§7.3) | Line 801 | Yes |
| Table 6d | Line 503 (§7.3) | Line 814 | Yes |
| Table 7 | Line 599 (§9) | Line 826 | Yes |

**Assessment:** All tables are first-mentioned in the text before appearing in the Tables section. Correct order.

### Table Caption and Column Quality

| Table | Caption Self-Contained? | Columns Defined? | Units Defined? | Uncertainty Reported? | Sample Sizes Reported? |
|-------|------------------------|------------------|----------------|----------------------|----------------------|
| Table 1 | Yes | Yes | N/A (settings) | N/A | Yes (counts) |
| Table 2 | Yes | Yes | Yes (kcal/mol) | Yes (CI, CP) | Yes (of 1,534, of 2,749) |
| Table 3 | Yes | Yes | Yes (kcal/mol) | Yes (CI, Holm p) | Yes (training molecules) |
| Table 4 | Yes | Yes | Yes (certificates) | Yes (SD, range) | Yes (20 draws) |
| Table 4b | Yes | Yes | Yes (CI) | Yes (CI) | Yes |
| Table 5 | Yes | Yes | Yes (shots) | Yes (pooled rate) | Yes (realisations) |
| Table 5c | Yes | Yes | Yes (shots) | Yes (pooled rate) | Yes (20 draws) |
| Table 6 | Yes | Yes | Yes (kcal/mol) | Yes (CI) | Yes |
| Table 6c | Yes | Yes | Yes (molecules) | Yes (CI, Holm p) | Yes (20 subsets) |
| Table 6d | Yes | Yes | Yes (pairs) | Yes (CI, Holm p) | Yes (TEST pairs) |
| Table 7 | Yes | Yes | N/A | N/A | N/A |

**Assessment:** All tables have appropriate column definitions, units, uncertainty reporting, and sample sizes.

### Table Notes and Caveats

All tables include appropriate notes, caveats, and source attributions:
- Table 2: Historical p-value, frozen evaluation caveat
- Table 3: Fingerprint under-coverage, gradient boosting data asymmetry, correlation values
- Table 4: PD-CV criterion, coverage gate, pre-specified status E
- Table 5: Setups not pooled, historical value 246, graph coverage
- Table 6: Panel A/B distinction, B3LYP/TZP reversal, sources
- Table 7: Full ledger reference to claim-evidence map

---

## C. Equation Audit

### Equations in Manuscript

| Equation | Lines | Content | Section | Used Later? | Explained in Prose? |
|----------|-------|---------|-----------|-------------|---------------------|
| d_ref,e = AE_ref(i) − AE_ref(k) | Line 131 | Reference gap definition | §3 | Yes (§3.11) | Yes |
| sign(d̂_e) = sign(d_ref,e) | Line 131 | Ordering correctness | §3 | Yes | Yes |
| AE_ref = [AE_G4(MP2),0K + 0.9854 · ZPE] × 627.5095 | Line 161 | Reference energy | §3.3 | Yes | Yes |
| b(x) = AE_level(x) − AE_ref(x) | Line 169 | Low-cost error | §3.4 | Yes (§3.8) | Yes |
| r(x) = b(x) − ĉᵀz(x) | Line 170 | Δ-learning target | §3.4 | Yes (§3.8) | Yes |
| H(x) = (Ω/2) Σ X_u − Σ δ_u n_u + U Σ w_uv n_u n_v | Line 189 | Hamiltonian | §3.6 | Yes | Yes |
| δ_u = δ_el(u) + η · nH(u) | Line 191 | Detuning | §3.6 | Yes | Yes |
| n_u = (1 − Z_u)/2 | Line 180 | Occupation operator | §3.5 | Yes (§3.6) | Yes |
| K(x, x′) = exp(−γ ‖φ̃(x) − φ̃(x′)‖²) | Line 210 | RBF kernel | §3.8 | Yes | Yes |
| γ = m / (median squared training distance) | Line 210 | Bandwidth | §3.8 | Yes | Yes |
| Δĝ_e = g(i) − g(k) | Line 211 | Pair correction | §3.8 | Yes (§3.11) | Yes |
| dS_u/dt = B_u × S_u | Line 217 | Mean-field dynamics | §3.9 | No | Yes |
| h_u = δ_u − U Σ w_uv ⟨n_v⟩ | Line 218 | Local field | §3.9 | No | Yes |
| d̂⁰_e = [AE_level(i) − AE_level(k)] − ĉᵀ[z(i) − z(k)] | Line 251 | Bond-corrected gap | §3.11 | Yes | Yes |
| d̂_e = d̂⁰_e − Δĝ_e | Line 252 | Corrected gap | §3.11 | Yes | Yes |
| ε_e = d̂_e − d_ref,e | Line 252 | Residual | §3.11 | Yes | Yes |
| σ_e = exp(θ̂ᵀψ_e) | Line 253 | Scale model | §3.11 | Yes | Yes |
| R_G = max_(e∈G) |ε_e| / σ_e | Line 255 | Graph score | §3.11 | Yes | Yes |
| q̂ = ⌈(n + 1)(1 − α)⌉ = 137 | Line 255 | Calibration quantile | §3.11 | Yes | Yes |
| b_e = q̂ σ_e | Line 257 | Certification bound | §3.11 | Yes | Yes |
| certify e iff |d̂_e| > b_e | Line 257 | Certification rule | §3.11 | Yes | Yes |
| P(R_G ≤ q̂) ≥ 137/144 | Line 260 | Conformal guarantee | §3.11 | Yes | Yes |
| P(incorrect certificate) ≤ 7/144 ≈ 0.049 | Line 262 | Validity bound | §3.11 | Yes | Yes |

### Equation Numbering

**Issue:** Equations are NOT numbered in the manuscript. They appear as inline or display math without equation numbers (e.g., line 189 H(x), line 251-257 certification steps).

**Impact:** Equations cannot be cross-referenced by number (e.g., "Equation 1"). This is a minor formatting issue but limits precise citation of individual equations.

**Recommendation:** Consider adding equation numbers for key equations (Hamiltonian, certification rule, conformal guarantee) if targeting a journal that requires numbered equations.

### Symbol Introduction Before Use

All symbols are defined before or at the point of use. No undefined symbols detected.

### Mathematical Assumptions

| Assumption | Stated? | Location |
|------------|---------|----------|
| Exchangeability of CAL and TEST graphs | Yes | §3.11 line 260 |
| ĉ, g, θ̂ depend only on TRAIN data | Yes | §3.11 line 260 |
| Graph coverage definition | Yes | §3.11 line 263 |
| Guarantee is marginal over calibration draw | Yes | §3.11 line 263 |
| Guarantee holds for any Δ-model g | Yes | §3.11 line 263 |

---

## D. Citation Audit

### Citation Placement

| Citation Group | Lines | Appropriate Placement? | Citation Stacking? |
|---------------|-------|----------------------|-------------------|
| [1] GFN2-xTB | Line 43 | Yes | No |
| [2,3,4,5] Split conformal | Line 50 | Yes | No (4 citations, related topic) |
| [6] Δ-learning | Line 54 | Yes | No |
| [7,8] Graph-dynamics feature maps | Line 59 | Yes | No |
| [9] Classical emulation | Line 67 | Yes | No |
| [10] Kernel concentration | Line 68 | Yes | No |
| [11] Systematic benchmark | Line 68 | Yes | No |
| [6] Δ-learning (§2) | Line 97 | Yes | No |
| [12]-[15] Reference data | Lines 98-101 | Yes | No |
| [16,17] UQ | Line 103 | Yes | No |
| [2], [3,4,5] Conformal (§2) | Lines 104-105 | Yes | No |
| [18] Grouped conformal | Line 107 | Yes | No |
| [7], [8] Graph-dynamics (§2) | Lines 110-111 | Yes | No |
| [19], [20] Node attributes, reservoir | Lines 111-112 | Yes | No |
| [21,22] Quantum feature maps | Line 113 | Yes | No |
| [9], [10], [11] Classical emulation, concentration, benchmark | Lines 114-116 | Yes | No |
| [23] Quantum-kernel Δ-learning | Line 117 | Yes | No |
| [26] WL kernel | Line 235 | Yes | No |
| [27] Morgan fingerprints | Line 238 | Yes | No |
| [28] Gradient boosting | Line 241 | Yes | No |
| [4,5] Conformal guarantee | Line 262 | Yes | No |
| [29] Clopper-Pearson | Line 264 | Yes | No |
| [30] Holm adjustment | Line 295 | Yes | No |

### Citation Stacking Assessment

No excessive citation stacking. The largest group is [2,3,4,5] at line 50, which cites four related conformal prediction references together — appropriate for a general statement about conformal prediction.

### Citation-to-Claim Support

All citations are appropriately placed at the sentence level and support the specific claim being made. No unsupported factual claims detected.

### Reference List Completeness

All 30 references are listed in §13 (lines 635-669) with complete bibliographic information. Verification levels documented in `07_FINAL_REFERENCE_AUDIT.md`.

### Unsupported Claims from Citation Titles Alone

None detected. The manuscript does not claim support from citations based solely on title relevance; citations are used for definitional and methodological support.

---

## E. Editorial Recommendations

1. **Equation numbering:** Consider adding equation numbers for key equations (Hamiltonian, certification rule, conformal guarantee) to enable precise cross-referencing.
2. **Feature-block ablation table:** Add PN/EL/BO ablation results (currently §4.4 text-only) to a table for citability.
3. **Figure/table placement:** Current end-of-manuscript placement is acceptable for journal-neutral submission. Individual journals may require different placement.
4. **No citation issues detected.** All citations are appropriate, well-placed, and supported.
