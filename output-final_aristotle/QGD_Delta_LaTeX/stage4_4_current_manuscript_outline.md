# QGD-Delta — Stage 4.4 Current Manuscript Outline

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Current LaTeX source:** `QGD_Delta_LaTeX/main.tex`
**Audit type:** READ-ONLY structural extraction
**Date:** 2026-11-15

---

## Document-Level Elements

| Element | Location | Source File | Details |
|---------|----------|-------------|---------|
| Title | Line 2 | `01_FINAL_MANUSCRIPT.md` | "Quantum Graph-Dynamics Δ-Learning for Certified Isomer Energy Ordering: A Matched-Control Empirical Evaluation" |
| Title note (working title) | Lines 6-8 | `01_FINAL_MANUSCRIPT.md` | Flagged: "Ranking" vs "Ordering" wording unreconciled |
| Author block | Line 4 | `01_FINAL_MANUSCRIPT.md` | "[Author Name(s)] · [Affiliation(s)] · Corresponding author: [e-mail address]" — all placeholders |
| Abstract | Lines 10-35 | `01_FINAL_MANUSCRIPT.md` | ~270 words, includes key numerical results |
| Keywords | Lines 34-35 | `01_FINAL_MANUSCRIPT.md` | "quantum machine learning; matched classical control; Δ-learning; split conformal prediction; isomer energy ordering; selective escalation" |
| Sections | Lines 37-668 | `01_FINAL_MANUSCRIPT.md` | 13 numbered sections |
| Tables | Lines 671-838 | `01_FINAL_MANUSCRIPT.md` | Tables 1-7 embedded as Markdown tables |
| Figures | Lines 840-884 | `01_FINAL_MANUSCRIPT.md` | Figures 1-5 referenced as images |
| Supplementary Information (outline) | Lines 886-900 | `01_FINAL_MANUSCRIPT.md` | S1-S10 listed as outline only |

---

## Section Hierarchy

| # | Heading | Lines | Figures Referenced | Tables Referenced | Equations Referenced | Citation Keys Used |
|---|---------|-------|-------------------|-------------------|---------------------|-------------------|
| 1 | Introduction | 37-93 | Figure 1 (line 64) | None | None | [1], [2-5], [6], [7,8], [9], [10], [11] |
| 2 | Related work | 95-126 | None | None | None | [6], [12], [13], [14], [1], [15], [16,17], [2], [3,4,5], [18], [7], [8], [19], [20], [21,22], [9], [10], [11], [23] |
| 3 | Methods | 127-353 | Figures 1, 2a, 2b | Table 1 (line 148) | Hamiltonian (189), H(x) equation, detuning, d_ref,e, sign(d̂_e), b(x), r(x), σ_e, R_G, q̂, b_e, P(R_G ≤ q̂) | [15], [1], [13,14], [24,25], [1], [26], [27], [28], [29], [4,5], [30] |
| 3.1 | Dataset | 139-148 | None | Table 1 | None | [15], [13] |
| 3.2 | Molecular graph representation | 150-156 | None | None | w_uv values | None |
| 3.3 | Reference electronic-structure calculations | 158-164 | None | None | AE_ref formula | [13,14], [24,25] |
| 3.4 | GFN2-xTB error target | 166-176 | None | None | b(x), ĉᵀz(x), r(x) | [1] |
| 3.5 | QGD representation | 178-183 | None | None | n_u = (1−Z_u)/2 | None |
| 3.6 | Hamiltonian and dynamics | 185-195 | None | None | H(x), δ_u, δ_C/δ_N/δ_O/δ_F, η, Ω, U, t ∈ {0.5,...,4.0} | None |
| 3.7 | Feature extraction | 197-204 | None | None | P_t(N=k), ⟨n_u⟩, ⟨n_u n_v⟩ | None |
| 3.8 | Δ-learning | 206-212 | None | None | K(x,x'), γ formula, Δĝ_e = g(i)−g(k) | None |
| 3.9 | Mean-field control | 214-230 | None | None | dS_u/dt, B_u, h_u, RK4 dt=0.005 | None |
| 3.10 | Classical baselines | 232-245 | None | None | K = Tᵖ, p ∈ {1,2,3,4,6} | [26], [27], [28] |
| 3.11 | Conformal certification | 247-264 | Figure 2b (line 264) | None | d̂⁰_e, d̂_e, ε_e, σ_e, R_G, q̂, b_e, P(R_G ≤ q̂) | [4,5], [29] |
| 3.12 | Data splitting | 266-273 | Figure 2a (line 272) | None | None | None |
| 3.13 | Hyperparameter selection | 275-289 | None | None | m ∈ {0.25,...,4}, λ ∈ {10⁻³,...,1}, m ∈ {2⁻⁶,...,2¹}, λ ∈ {10⁻⁵,...,1} | None |
| 3.14 | Statistical analysis | 291-318 | None | None | Σ_g d_g, Holm adjustment, δ = 15 | [30] |
| 3.15 | Finite-shot evaluation | 320-353 | None | None | S shots, S = 1,000, S = 10,000 | None |
| 4 | Results | 355-408 | Figures 3 | Tables 2, 3 | None | None |
| 4.1 | Primary certification results | 357-366 | Figure 3 | Table 2 | +65, CI [39,92], p values | None |
| 4.2 | Matched mean-field result | 368-382 | None | Table 3 | QGD-Δ − MF = −6, CI [−26,14], p = 0.622, r = 0.85, r = 0.73 | None |
| 4.3 | Classical controls | 384-404 | None | Table 3 | 171 [141,201], 153 [124,181], 263 [229,298], p < 10⁻¹⁹ | None |
| 4.4 | Feature-block ablations | 406-408 | None | None | 76/230, 349/302, 307/299 | None |
| 5 | Training-draw analysis | 410-443 | Figure 4 | Tables 4, 4b | 257.5 ± 40.3, 382.9 ± 25.8, +125.4 [103.9,146.9], −17.8, +4.95, −180.25, −46.2, −120.35, −53.9, −67.10, +54.75, 0.91 [0.73,1.03], 359, 53.4 vs 40.3 | None |
| 6 | Finite-shot analysis | 445-468 | Figure 5 | Tables 5, 5c | 242.9 ± 26.0, 19.15 ± 7.8, 39.9 ± 15.4, 11.6 ± 5.0, 19.6 ± 9.7, 11.7 ± 6.1, 16.8 ± 7.4 | None |
| 7 | Robustness and secondary analyses | 470-512 | None | Table 6 | +25 [9,42], +52 [30,74], −24 [−45,−3], +65 [39,92], −6 [−26,14], −8, −19, −45 | None |
| 7.1 | Secondary low-cost levels | 472-480 | None | Table 6 Panel A | p = 0.0093, p = 1.4×10⁻⁵, p = 0.037 | None |
| 7.2 | Split and calibration resampling | 482-495 | None | Table 6 Panel B | +93 [−25,244], −2 [−118,115], +0.0036, +0.0037, −0.0002, +0.0098, −0.0002 | None |
| 7.3 | Low-data regime and strata | 497-505 | None | Tables 6c, 6d | −59.8 [−97,−22], p = 0.032 | None |
| 7.4 | Dataset and feature-map scope | 507-512 | None | None | None | None |
| 8 | Discussion | 514-564 | None | None | None | None |
| 9 | Limitations | 566-599 | None | Table 7 (line 826) | p = 0.0005, p = 2.2×10⁻⁶, p = 4.39×10⁻⁶ | None |
| 10 | Reproducibility | 601-615 | None | None | p = 0.5 | None |
| 11 | Conclusion | 617-625 | None | None | None | None |
| 12 | Data and code availability | 627-633 | None | None | DOI 10.6084/m9.figshare.7951892, DOI 10.6084/m9.figshare.22976018 | None |
| 13 | References | 635-669 | None | None | None | 30 references |

---

## Tables (embedded in manuscript)

| Table | Lines | Title | Referenced In |
|-------|-------|-------|---------------|
| Table 1 | 673-692 | Dataset and experimental configuration | §3.1 (line 148) |
| Table 2 | 694-701 | Main certification results (frozen evaluation) | §4.1 (line 359) |
| Table 3 | 703-717 | Matched classical controls and classical baselines | §4.2 (line 369) |
| Table 4 | 719-740 | Stage-2 repeated training-draw results | §5 (line 412) |
| Table 4b | 742-751 | Stage-2 instability diagnostics | §5 (line 438) |
| Table 5 | 753-761 | Finite-shot results (two separate experimental setups) | §6 (line 447) |
| Table 5c | 763-772 | Finite-shot setup C | §6 (line 447) |
| Table 6 | 774-799 | Robustness and secondary energy-level analysis | §7.1 (line 474) |
| Table 6c | 801-812 | Low-data regime | §7.3 (line 499) |
| Table 6d | 814-823 | Molecular-class strata | §7.3 (line 503) |
| Table 7 | 826-838 | Claim–evidence and limitation summary | §9 (line 599) |

---

## Figures (embedded as images)

| Figure | Lines | Title | Script | Referenced In |
|--------|-------|-------|--------|---------------|
| Figure 1 | 842-848 | QGD-Δ workflow | generate_figures.py | §1 (line 64) |
| Figure 2 | 850-856 | Dataset and certification pipeline | generate_figures.py | §3.11, §3.12 |
| Figure 3 | 858-865 | Primary certification and control comparison | generate_figures.py | §4.1–4.3 |
| Figure 4 | 867-873 | Training-draw variability (Stage 2) | generate_figures.py | §5 |
| Figure 5 | 875-884 | Finite-shot behaviour in three separate setups | generate_manuscript_supplement.py | §6 |

---

## Supplementary Information (Outline Only)

| Item | Lines | Status | Content Reference |
|------|-------|--------|-------------------|
| S1. Data provenance | 888 | Outline only | data/README.md, data/checksums.txt |
| S2. Certification layer | 889 | Outline only | No dedicated document |
| S3. Feature definitions and ablations | 890 | Outline only | results/controls/controls.json |
| S4. Hyper-parameter grids | 891-892 | Outline only | No dedicated document |
| S5. Complete statistics | 893 | Outline only | docs/STATISTICS_REGISTRY.md |
| S6. Stage-2 results | 894-895 | Outline only | results/stage2/*.json |
| S7. Finite-shot results | 896-897 | Outline only | docs/FINITE_SHOT_REGISTRY.md |
| S8. External sets X1 and X2 | 898 | Outline only | No dedicated document |
| S9. Values removed from record | 899 | Outline only | docs/EXPERIMENT_REGISTRY.md |
| S10. Evidence registry | 900 | Outline only | 04_FINAL_CLAIM_EVIDENCE_MAP.md |

---

## Missing Structural Elements (Confirmed Absent)

| Element | Status | Notes |
|---------|--------|-------|
| Author names | Missing | Placeholder: "[Author Name(s)]" |
| Affiliations | Missing | Placeholder: "[Affiliation(s)]" |
| Corresponding author e-mail | Missing | Placeholder: "[e-mail address]" |
| Repository URL/DOI | Missing | Placeholder: "[Repository URL / archive DOI to be added.]" (line 633) |
| Software licence | Missing | Not chosen (line 632) |
| Competing interests declaration | Missing | Not present |
| Funding statement | Missing | Not present |
| Acknowledgements | Missing | Not present |
| Author contributions | Missing | Not present |
| Ethics statement | Missing | Not present (not applicable for computational study) |
| Title page / running head | Missing | Not in Markdown source |
| Abstract structured headings | Missing | Single paragraph abstract |

---

## LaTeX Representation Status

| Element | LaTeX File | Status | Notes |
|---------|-----------|--------|-------|
| Title | `main.tex` line 37-38 | Present | Uses $\Delta$ in title |
| Author block | `main.tex` line 39 | Present | Placeholders preserved |
| Abstract | `main.tex` lines 46-48 | Present | Full text converted |
| Keywords | `main.tex` line 50 | Present | All 6 keywords |
| Section 1-13 | `main.tex` lines 53-374 | Present | All 13 sections |
| Tables 1-7 + 4b, 5c, 6c, 6d | `main.tex` lines 380-600 | Present | All 11 tables as LaTeX tabular |
| Figures 1-5 | `main.tex` lines 606-638 | Present | All 5 figures |
| Supplementary outline | `main.tex` lines 645-666 | Present | Same outline as manuscript |
| References | `main.tex` line 374 | Present | \bibliography{qgd_delta} |

---

## Discrepancies Between Markdown Manuscript and LaTeX

| # | Element | Markdown | LaTeX | Discrepancy Type |
|---|---------|----------|-------|
| 1 | Citation style | Numeric `[1]..[30]` | Pandoc `[@key]` → `\cite{key}` | Format difference (expected; LaTeX resolves at build) |
| 2 | Citation keys | Not visible (numeric only) | LaTeX keys visible (`bannwarth2019`, etc.) | LaTeX uses keys; Markdown shows resolved numbers |
| 3 | Section numbering | 1-13 | 1-13 | Match |
| 4 | Table/Figure captions | Markdown | LaTeX \caption | Format difference |
| 5 | Equation formatting | Inline Markdown/Unicode | LaTeX math mode | Format difference |
| 6 | Figure paths | `../QGD_Delta_Reproducibility/figures/` | `figures/` | LaTeX copies assets locally |

---

**End of outline. No sections or elements were invented; all extracted from `01_FINAL_MANUSCRIPT.md` lines 1-900.**