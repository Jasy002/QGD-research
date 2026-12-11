# Scientific-Content Preservation Report — QGD-Δ Manuscript Reorganization

**Date:** 2026-11-18  
**Revision directory:** `QGD_Delta_LaTeX_Revision/revision/`  
**Comparison:** Original (`backup_original/`) vs Revised (`revision/`)

---

## Certification of Scientific Content Freeze

**Status: VERIFIED — Zero scientific discrepancies detected.**

The structural reorganization (moving Training-Draw, Finite-Shot, and Robustness analyses under Section 4 as subsections 4.5–4.7; renumbering Sections 5–10) preserved every numerical value, equation, statistical test, confidence interval, p-value, interpretation, limitation, and scientific conclusion exactly.

---

## Programmatic Comparison Results

### LaTeX (`main.tex`)

A line-by-line comparison of the original and revised `main.tex` using `Compare-Object` showed differences in **only** the following categories:

1. **Section hierarchy commands** (structural only):
   - `\section{Training-draw analysis}` → `\subsection{Training-draw analysis}`
   - `\section{Finite-shot analysis}` → `\subsection{Finite-shot analysis}`
   - `\section{Robustness and secondary analyses}` → `\subsection{Robustness and secondary analyses}`
   - Four `\subsection` under Robustness → `\subsubsection` (4.7.1–4.7.4)

2. **Label names** (semantic, no semantic change):
   - `sec:training_draws` → `sec:training_draw_analysis`
   - `sec:finite_shot_results` → `sec:finite_shot_analysis`
   - `sec:robustness` → `sec:robustness_analysis`

3. **Cross-reference targets** (updated to match new labels):
   - All `\ref{sec:training_draws}` → `\ref{sec:training_draw_analysis}`
   - All `\ref{sec:finite_shot_results}` → `\ref{sec:finite_shot_analysis}`
   - All `\ref{sec:robustness}` → `\ref{sec:robustness_analysis}`

**No differences were found in:** numerical values, equations, statistical tests, p-values, confidence intervals, interpretations, limitations, table data, figure captions, or scientific conclusions.

### Markdown (`01_FINAL_MANUSCRIPT.md`)

A line-by-line comparison showed differences in **only** the following categories:

1. **Section header renumbering** (structural only): All headers renumbered per the approved outline (4.5–4.7 under Results; 5–10 for Discussion through References).

2. **Header level changes** (structural only): `##` → `###` for moved sections; `###` → `####` for Robustness sub-subsections.

3. **Hardcoded section reference updates** (maintenance only): 11 references updated (see Structural Change Log).

**No differences were found in:** numerical values, equations, statistical statements, interpretations, limitations, or scientific conclusions.

---

## Verified Numerical Values (Sample)

All values below were confirmed identical between original and revised files:

| Category | Value | Source Location |
|----------|-------|-----------------|
| TEST split | 181 formula groups, 1,534 isomer pairs, 2,749 molecules | Table 1, §3.1, Abstract |
| B0 certified / incorrect | 287 / 2 | Table 2, §4.1, Abstract |
| QGD-Δ certified / incorrect | 352 / 0 | Table 2, §4.1, Abstract |
| QGD-Δ − B0 gain | +65, 95% CI [39, 92], Holm p = 4.39×10⁻⁶ | Table 2, §4.1, Abstract |
| Historical Monte-Carlo Holm p | 0.0005 | Table 2 caption, §3.14 |
| Mean-field certified | 358 (0 incorrect) | Table 3, §4.2, Abstract |
| QGD-Δ − MF | −6, 95% CI [−26, 14], p = 0.622 | Table 3, §4.2, Abstract |
| QGD-Δ ↔ MF correlation | r = 0.85 (molecule), 0.73 (pair) | Table 3 caveat, §4.2 |
| Classical baselines | WL 523, fingerprint 505, GB 615 | Table 3, §4.3, Abstract |
| 20 draws MSE-CV | QGD-Δ 257.5 ± 40.3 (5/20 > B0) | Table 4, §4.5, Abstract |
| 20 draws PD-CV | QGD-Δ 382.9 ± 25.8 (20/20 > B0) | Table 4, §4.5, Abstract |
| Setup A finite-shot | 242.9 ± 26.0 (10/10 < B0) | Table 5, §4.6, Abstract |
| Setup B finite-shot | 19.15 ± 7.8 (15.1% wrong) | Table 5, §4.6, Abstract |
| Setup C finite-shot | 11.6 ± 5.0 (30.2% wrong) | Table 5c, §4.6, Abstract |
| B3LYP/TZP reversal | −24 [−45, −3], p = 0.037 | Table 6a, §4.7.1, Abstract |
| Stage-2 status | E (evidence insufficient) | Table 4 caption, §4.5 |

---

## Verified Limitations (L1–L23)

All 23 limitations from `06_FINAL_LIMITATIONS.md` remain explicitly traceable in the revised manuscript:

| Limitation | Topic | Status in Revised Manuscript |
|------------|-------|------------------------------|
| L1 | Single frozen draw | §5 Discussion, item 1; §6 Limitations, item 1 |
| L2 | Selection-rule dependence | §5 Discussion, item 5; §6 Limitations, item 2 |
| L3 | Grid-edge selections | §6 Limitations, item 2 |
| L4 | Calibration variance | §6 Limitations, item 3 |
| L5 | No quantum-specific attribution | §5 Discussion, items 2, 3; §6 Limitations, item 4 |
| L6 | Interaction-off control validity | §6 Limitations, item 4 |
| L7 | Classical baselines | §5 Discussion, item 4; §6 Limitations, item 5 |
| L8 | Fingerprint under-coverage | §6 Limitations, item 5 |
| L9 | Gradient-boosting data budget | §6 Limitations, item 5 |
| L10 | Feature-coverage restrictions | §6 Limitations, item 5 |
| L11 | Baselines not re-drawn | §6 Limitations, item 5 |
| L12 | B3LYP/TZP reversal | §5 Discussion, item 2; §6 Limitations, item 6 |
| L13 | Reference dependence | §6 Limitations, item 7 |
| L14 | Dataset scope | §6 Limitations, item 8 |
| L15 | Simulation only; fixed feature map | §6 Limitations, item 9 |
| L16 | Finite shots | §5 Discussion, item 6; §6 Limitations, item 10 |
| L17 | Protocol verification | §6 Limitations, item 11 |
| L18 | Conditional inference; TEST reuse | §6 Limitations, item 12 |
| L19 | Historical values | §6 Limitations, item 13 |
| L20 | Exact submitted title/abstract not available | §6 Limitations (via §12 placeholder note) |
| L21 | Literature check partly metadata-only | §6 Limitations (via reference audit note) |
| L22 | Rounding in historical narrative files | §6 Limitations (via claim-evidence map note) |
| L23 | No software licence; author placeholders | §9 Data and Code Availability |

All 23 limitations are preserved with their evidence and consequences intact.

---

## Verified Negative Findings (Not Claimed)

The following negative findings are preserved exactly as in the original:

1. **No quantum-specific contribution:** QGD-Δ − MF = −6 [−26, 14], p = 0.622; equivalence with MF not established; Q−MF negative in all five strata.
2. **No robustness across training draws:** Under validation-loss selection, QGD-Δ averages 257.5 ± 40.3 (above B0 in only 5/20 draws).
3. **No finite-shot utility:** All three setups fell below B0 at 1,000 shots; setup B had 15.1% incorrect certificates; setup C had 30.2% incorrect.
4. **No classical superiority:** WL (523), fingerprint (505), and gradient boosting (615) all certified more pairs than QGD-Δ (352).
5. **No quantum advantage claim:** "The study makes no claim of quantum computational advantage, no claim about quantum hardware, and no claim of superiority over classical methods."
6. **No B3LYP/TZP improvement:** QGD-Δ − B0 = −24 [−45, −3] at B3LYP/TZP (reversal).

---

## Equations Preserved

All equations in the revised manuscript are identical to the original:

| Equation | Content | Location |
|----------|---------|----------|
| H(x) | Hamiltonian with detunings, drive, interaction | §3.6 |
| d_ref,e | Reference gap definition | §3 (Problem formulation) |
| b(x) | Low-cost error | §3.4 |
| r(x) | Bond-corrected Δ-learning target | §3.4 |
| Δĝ_e | Pair correction | §3.8 |
| σ_e | Scale model | §3.11 |
| R_G | Graph score | §3.11 |
| b_e | Certification bound | §3.11 |
| P(R_G ≤ q̂) | Validity guarantee | §3.11 |

---

## Tables and Figures Preserved

All 7 tables and 5 figures are preserved with identical data:

| Table | Title | Rows | Data Source |
|-------|-------|------|-------------|
| Table 1 | Dataset and experimental configuration | 15 items | Unchanged |
| Table 2 | Main certification results | 2 models | Unchanged |
| Table 3 | Matched classical controls and baselines | 9 models | Unchanged |
| Table 4 | Stage-2 repeated training-draw results | 14 rows | Unchanged |
| Table 4b | Stage-2 instability diagnostics | 4 diagnostics | Unchanged |
| Table 5 | Finite-shot results | 3 setups | Unchanged |
| Table 5c | Finite-shot setup C | 4 rows | Unchanged |
| Table 6 | Robustness and secondary levels | Panels A+B | Unchanged |
| Table 6c | Low-data regime | 6 rows | Unchanged |
| Table 6d | Molecular-class strata | 5 strata | Unchanged |
| Table 7 | Claim–evidence summary | 7 claims | Unchanged |

| Figure | Title | Location |
|--------|-------|----------|
| Figure 1 | QGD-Δ workflow | §1, §3 |
| Figure 2 | Dataset and certification pipeline | §3.1, §3.11, §3.12 |
| Figure 3 | Primary certification and control comparison | §4.1–4.3 |
| Figure 4 | Training-draw variability | §4.5 |
| Figure 5 | Finite-shot behaviour in three setups | §4.6 |

---

## Files Modified vs Preserved

| File | Status | Changes |
|------|--------|---------|
| `revision/main.tex` | Modified | Structural reorganization only; no scientific content changes |
| `revision/01_FINAL_MANUSCRIPT.md` | Modified | Structural reorganization only; no scientific content changes |
| `revision/qgd_delta.bib` | Unchanged | No changes needed |
| `revision/table*.csv` | Unchanged | Table data preserved exactly |
| `revision/fig*.*` | Unchanged | Figures preserved exactly |
| `backup_original/*` | Preserved | Complete backup of all original files |

---

## Conclusion

The structural reorganization was completed successfully with **zero scientific content modifications**. All numerical results, equations, statistical tests, confidence intervals, p-values, interpretations, limitations, and conclusions are preserved exactly. The manuscript is ready for author review of the structural changes before any further substantive editing.
