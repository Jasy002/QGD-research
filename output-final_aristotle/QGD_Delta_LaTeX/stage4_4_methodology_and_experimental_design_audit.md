# QGD-Delta — Stage 4.4 Methodology and Experimental Design Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Audit type:** READ-ONLY editorial audit
**Date:** 2026-11-15

---

## A. Methodology Status Classification

| Element | Classification | Adequacy | Location | Notes |
|---------|---------------|----------|----------|-------|
| Dataset description | PRESENT AND ADEQUATE | QM9, MultiXC-QM9, G4(MP2), 133,055 molecules | §3.1 (lines 139-148) | Complete |
| Data sources and provenance | PRESENT AND ADEQUATE | Figshare DOIs, join on QM9 index | §3.1, §3.3, §12 | DOIs provided |
| Molecular preprocessing | PRESENT BUT INSUFFICIENTLY DESCRIBED | RDKit SMILES, stereo-aware (corrected from stereo-agnostic) | §3.1, §3.2 | Stereo-aware correction documented in traceability repair |
| Molecular graph construction | PRESENT AND ADEQUATE | Heavy-atom graph, bond weights by order (1, 1.5, 2, 3) | §3.2 (lines 150-156) | Complete |
| Molecular feature representation | PRESENT AND ADEQUATE | 144 features (18 × 8), 3 blocks | §3.5-3.7 (lines 178-204) | Complete |
| Quantum graph-dynamics formulation | PRESENT AND ADEQUATE | Hamiltonian H(x), detuning, fixed parameters | §3.5-3.6 (lines 178-195) | All constants specified |
| Hamiltonian specification | PRESENT AND ADEQUATE | Full equation with all parameter values | §3.6 (line 189) | Ω=1, U=1, η=0.25, δ_C=0, δ_N=0.5, δ_O=1.0, δ_F=1.5 |
| Quantum feature-map construction | PRESENT AND ADEQUATE | P_t(N=k), ⟨n_u⟩, ⟨n_u n_v⟩ blocks | §3.7 (lines 197-204) | 18 features/time, 8 times = 144 |
| Quantum measurement | PRESENT AND ADEQUATE | Z-basis readout, Born distribution | §3.5, §3.7 | Exact classical simulation stated |
| Delta-learning formulation | PRESENT AND ADEQUATE | KRR of bond-corrected error r(x) | §3.8 (lines 206-212) | Complete |
| Kernel construction | PRESENT AND ADEQUATE | RBF kernel, γ formula, hyperparameter grid | §3.8, §3.13 | Complete |
| Classical baselines | PRESENT AND ADEQUATE | B0, WL, fingerprint, gradient boosting + controls | §3.10 (lines 232-245) | All 4 baselines + 5 controls |
| Training procedure | PRESENT AND ADEQUATE | 8,000 subsample, seed 20260929 | §3.8, §3.13 | Seed specified |
| Train/calibration/test splitting | PRESENT AND ADEQUATE | Formula-level, seed 20260928 | §3.12 (lines 266-273) | 127/219/271 formulas |
| Hyperparameter selection | PRESENT AND ADEQUATE | MSE-CV, frozen grid, Stage 2 extended grid | §3.13 (lines 275-289) | Both criteria disclosed |
| Conformal certification | PRESENT AND ADEQUATE | B0, graph-maximum split-conformal, α=0.05 | §3.11 (lines 247-264) | Complete procedure enumerated |
| Statistical testing | PRESENT AND ADEQUATE | Exact sign-flip, Holm adjustment, bootstrap | §3.14 (lines 291-318) | Complete |
| Computational environment | PRESENT | Python 3.11.14, package versions | §10 (lines 601-615) | Versions pinned |
| Software versions | PRESENT | Python 3.11.14, numpy 2.4.6, scipy 1.17.1, pandas 3.0.6, scikit-learn 1.9.1, rdkit 2026.3.6 | §10 (lines 607-608) | RDKit version not recorded originally (disclosed) |
| Reproducibility details | PRESENT AND ADEQUATE | Evidence registry, deep re-executions | §10 (lines 601-615) | Four values not regenerated disclosed |

---

## B. Symbol Definition Order

| Symbol | First Defined | First Used | Order Issue? |
|--------|--------------|------------|--------------|
| 𝒢 (formula graphs) | §3 line 129 | §3 line 129 | No |
| d_ref,e | §3 line 131 | §3 line 131 | No |
| d̂_e | §3 line 131 | §3.11 line 251 | No (defined before use) |
| ε_e | §3 line 252 | §3 line 252 | No |
| σ_e | §3.11 line 253 | §3.11 line 253 | No |
| R_G | §3.11 line 255 | §3.11 line 255 | No |
| q̂ | §3.11 line 255 | §3.11 line 255 | No |
| b_e | §3.11 line 257 | §3.11 line 257 | No |
| H(x) | §3.6 line 189 | §3.5 line 180 (implicit) | Minor — H referenced before equation |
| n_u | §3.5 line 180 | §3.6 line 189 | No |
| δ_u | §3.6 line 191 | §3.6 line 189 | Inline definition |
| γ | §3.8 line 210 | §3.8 line 210 | No |
| ψ_e | §3.11 line 253 | §3.11 line 253 | No |

**Notation table:** NOT present. Symbols are defined inline where used. A notation table would improve readability but is not strictly required.

---

## C. Component Separation

| Component | Clearly Separated? | Evidence |
|-----------|-------------------|----------|
| Classical preprocessing (RDKit graph, bond weights) | Yes | §3.2 (lines 150-156) |
| Quantum representation (Hamiltonian, simulation, features) | Yes | §3.5-3.7 (lines 178-204) |
| Classical learning (KRR) | Yes | §3.8 (lines 206-212) |
| Statistical certification (B0, conformal) | Yes | §3.11 (lines 247-264) |

**Assessment:** Excellent separation of concerns. A reader can clearly distinguish what is quantum (feature map), what is classical (learner), and what is statistical (certification).

---

## D. Reproducibility Chain

A researcher can reproduce the complete workflow from the methodology section given:

1. Access to the reproducibility package (`QGD_Delta_Reproducibility/`)
2. Access to the original research code (`analysis/`)
3. The stored data files (`analysis/E0/data/qm9_molecules.csv`)

**Four values NOT regenerated by package scripts** (disclosed in §10, lines 603-607):
1. Descriptive exact binomial p = 0.5 (§3.14)
2. Weisfeiler–Lehman re-split means (§4.3)
3. External-set results X1 and X2 (§7.2)

**RDKit version caveat:** Original runs did not record RDKit version; pinned version (2026.3.6) regenerates cached features identically in a 200-molecule check (§10, line 612).

---

## D. Experimental Design Audit

| Element | Assessment | Evidence | Location |
|---------|-----------|----------|----------|
| Dataset selection | Present | QM9 inner-joined with G4(MP2), 133,055 molecules | §3.1 |
| Inclusion/exclusion criteria | Present | Formulas ≥5 molecules, ≤10 anchors, stereo-aware | §3.1 |
| Target variables | Present | Atomisation energy error, GFN2-xTB → G4(MP2) | §3.4 |
| Baseline selection | Present | B0, WL, fingerprint, gradient boosting + 5 controls | §3.10 |
| Fair comparison conditions | Partially disclosed | Gradient boosting uses 4.3× more data (34,610 vs 8,000) | §3.10, §4.3 |
| Data leakage prevention | Present | Formula-level split, no molecule in multiple partitions | §3.12 |
| Calibration procedure | Present | Graph-maximum split-conformal, α=0.05, rank 137/144 | §3.11 |
| Hyperparameter tuning | Present | MSE-CV, frozen grid, Stage 2 extended grid | §3.13 |
| Evaluation metrics | Present | Certified pairs, incorrect certificates, coverage, MAE, bound | §4 |
| Repeated runs/seeds | Present | Seeds 20260928, 20260929, Stage 2 seeds | §3.12-3.13 |
| Statistical significance | Present | Exact sign-flip, Holm over 5 comparators, bootstrap | §3.14 |
| Computational cost | Not quantified | No runtime or resource estimates provided | Not found |

### Disclosed Asymmetries (§4.3, lines 388-400)

| Asymmetry | Disclosed? | Impact |
|-----------|-----------|--------|
| Validity (fingerprint under-coverage 0.906) | Yes | Count not at nominal validity level |
| Training-data size (GB 4.3× more) | Yes | Not data-matched comparison |
| Hyper-parameter grid (same small grid) | Yes | All on lower edge |
| Feature coverage (WL restricted, fingerprint 2,048 bits) | Yes | Different feature spaces |
| Draw coverage (classical baselines not over 20 draws) | Yes | Limited generalizability |

### Missing Controls / Potential Confounders

1. **Gradient boosting data asymmetry:** 34,610 vs 8,000 molecules — disclosed but not remediated. This is a known limitation (§9.5).
2. **Classical baselines not re-run over Stage-2 draws** — disclosed (§4.3, §9.5).
3. **Test split reuse** — test split used by earlier project stages (§3.12 line 273, §9.12 line 593).
4. **No computational cost data** — runtime, memory, or energy consumption not reported.

### Fair Comparison Assessment

The design supports the claims made:
- QGD-Δ vs B0: Fair (same procedure, same data, only Δ-model added)
- QGD-Δ vs MF: Fair (matched control, same features/kernel/data/decision layer)
- QGD-Δ vs WL: Fair (data-matched, 8,000 molecules each)
- QGD-Δ vs Fingerprint: Fair on data, but fingerprint under-covers (disclosed)
- QGD-Δ vs Gradient Boosting: NOT data-matched (4.3× data) — appropriately disclosed as not a fair comparison

---

## C. Definition-Before-Use Check

| Concept | Definition Location | First Use | Order Correct? |
|---------|------------------|-----------|----------------|
| Formula graph 𝒢 | §3 line 129 | §3 line 129 | Yes |
| Reference gap d_ref,e | §3 line 131 | §3 line 131 | Yes |
| Predicted ordering correctness | §3 line 131 | §3 line 131 | Yes |
| Certification procedure | §3 lines 132-134 | §3.11 line 249 | Yes |
| QGD-Δ method | §1 line 60 | §1 line 60 | Yes |
| Hamiltonian H(x) | §3.6 line 189 | §3.5 line 180 (implicit reference) | Minor |
| Detuning parameters δ_u | §3.6 line 191 | §3.6 line 189 (equation) | Inline |
| Occupation operator n_u | §3.5 line 180 | §3.6 line 189 | Yes |
| Feature vector (144-d) | §3.7 line 202 | §3.8 line 209 | Yes |
| Δ-model KRR | §3.8 line 208 | §3.8 line 208 | Yes |
| Pair correction Δĝ_e | §3.8 line 211 | §3.8 line 211 | Yes |
| Mean-field Bloch dynamics | §3.9 lines 216-219 | §3.9 line 216 | Yes |
| Conformal certification B0 | §3.11 line 249 | §3.11 line 249 | Yes |
| Scale model σ_e | §3.11 line 253 | §3.11 line 253 | Yes |
| Graph score R_G | §3.11 line 255 | §3.11 line 255 | Yes |
| Calibration quantile q̂ | §3.11 line 255 | §3.11 line 255 | Yes |
| Certification bound b_e | §3.11 line 257 | §3.11 line 257 | Yes |

**Overall:** Definitions generally precede or coincide with use. Minor issue: H(x) equation at line 189 appears after the QGD representation section (§3.5, line 180) references the Hamiltonian conceptually, but the equation is provided in §3.6 immediately after.

---

## D. Methodology Completeness for Reproduction

A researcher can reproduce the complete workflow from the methodology + reproducibility package. Missing elements:

| Missing Element | Impact | Can be obtained from? |
|-----------------|--------|----------------------|
| RDKit version used in original runs | Low (200-molecule check confirms reproducibility) | §10 discloses this |
| Exact random seed for all sub-components | Mostly provided | §3.12-3.13 |
| Computational runtime/resources | Low | Not essential for scientific reproduction |
| Original raw data downloads | Medium (public sources cited) | §12 provides DOIs |

---

## Editorial Recommendations

1. **Add a notation table** defining all symbols (d_ref,e, d̂_e, ε_e, σ_e, R_G, q̂, b_e, ĉ, g, θ̂, ψ_e) — currently scattered across §3.
2. **Add computational cost estimates** (runtime, memory) to §10 or §3.13.
3. **The stereochemistry correction** (lines 143-146) is correctly placed and important — keep as-is.
4. **No missing controls** invalidate the study; all asymmetries are appropriately disclosed.