# QGD-Delta — Stage 4.4 Results, Discussion, and Conclusion Audit

**Project root:** `C:\AristotleProjects\drug000_full\output-final_aristotle\`
**Authoritative manuscript:** `QGD_Delta_Manuscript/01_FINAL_MANUSCRIPT.md`
**Audit type:** READ-ONLY editorial audit
**Date:** 2026-11-15

---

## A. Results Audit (§4, Lines 355-408)

### Results Sequence and Clarity

| Subsection | Lines | Content | Supporting Table/Figure | Units/Metrics Defined? |
|------------|-------|---------|------------------------|------------------------|
| 4.1 Primary certification results | 357-366 | Table 2, Figure 3 | Table 2, Figure 3 | Yes (pairs, wrong certificates, coverage, MAE, bound) |
| 4.2 Matched mean-field result | 368-382 | Table 3 | Table 3 | Yes (pairs, CI, p-value, correlation) |
| 4.3 Classical controls | 384-404 | Table 3 | Table 3 | Yes (differences, CIs, p-values) |
| 4.4 Feature-block ablations | 406-408 | Text only | None | Yes (counts only, no inferential test) |

### Result Verification Against Tables

| Claim in Narrative | Table Value | Match? | Location |
|-------------------|-------------|--------|----------|
| B0 certified 287, 2 incorrect | Table 2: 287, 2 | Yes | Line 359 |
| QGD-Δ certified 352, 0 incorrect | Table 2: 352, 0 | Yes | Line 360 |
| +65 certificates, CI [39,92] | Table 2 caption | Yes | Line 361 |
| Exact raw p = 2.2×10⁻⁶, Holm p = 4.39×10⁻⁶ | Table 2 caption | Yes | Line 362 |
| Graph coverage 0.934 (B0), 0.961 (QGD-Δ) | Table 2 | Yes | Line 362 |
| TEST molecules 2,256 → 2,155 | Table 2 | Yes | Line 363 |
| Pair-residual MAE 3.39 → 2.72 | Table 2 | Yes | Line 364 |
| Median bound 10.56 → 11.49 | Table 2 | Yes | Line 364 |
| MF 358, QGD-Δ 352, QGD-Δ − MF = −6 | Table 3 | Yes | Line 370 |
| WL 523, fingerprint 505, GB 615 | Table 3 | Yes | Line 386 |
| Differences 171, 153, 263 | Table 3 | Yes | Line 387 |
| p < 10⁻¹⁹ for all three | Table 3 | Yes | Line 387 |

### Feature-Block Ablations (§4.4, Line 408)

**Issue:** Reported in text only, no table.

| Block | QGD-Δ | Mean-field | Source |
|-------|-------|------------|--------|
| Excitation-number (PN) | 76 | 230 | `results/controls/controls.json` |
| Element (EL) | 349 | 302 | `results/controls/controls.json` |
| Bond-order (BO) | 307 | 299 | `results/controls/controls.json` |

**Recommendation:** Add feature-block ablation results to Table 6 Panel B or as a supplementary table for completeness and citability.

### Negative Findings / Failure Cases

| Finding | Location | Appropriately Reported? |
|---------|----------|------------------------|
| U0 (interaction off) 418 > QGD-Δ 352 | §4.2 line 375 | Yes, disclosed as not at nominal validity |
| Classical baselines certified more (WL 523, FP 505, GB 615) | §4.3 line 386 | Yes, with caveats |
| Fingerprint under-coverage 0.906 | §4.3 line 390 | Yes, disclosed |
| Gradient boosting 4.3× more data | §4.3 line 393 | Yes, disclosed |
| Finite-shot all fell below B0 | §6 (line 447) | Yes, in §6 not §4 |

### Results vs Discussion Separation

**Assessment:** Appropriate separation. §4 reports findings; §8 provides interpretation. No speculative interpretation in Results.

---

## B. Discussion Audit (§8, Lines 514-564)

### Discussion Questions and Responses

| Question | Lines | Answer | Supported by Results? |
|----------|-------|--------|----------------------|
| 1. What does the study establish? | 516-519 | Pipeline improvement (287→352) | Yes (§4.1) |
| 2. What does it not establish? | 521-524 | Quantum attribution, generalizability, hardware | Yes (§4, §6, §9) |
| 3. Mean-field comparison implication | 526-532 | r=0.85 correlation, no supported difference | Yes (§4.2, §5) |
| 4. Classical controls implication | 534-539 | WL 523, GB 615 certified more | Yes (§4.3) |
| 5. Training variability implication | 541-545 | Calibration variance ≥ training draw variance | Yes (§5, Table 4b) |
| 6. Finite-shot implication | 547-551 | All setups below B0, high error rates | Yes (§6) |
| 7. Useful scientific contribution | 553-557 | Evaluation template separates pipeline from quantum | Yes (synthesis) |
| 8. Required experiment | 559-564 | Pre-specified contrast, equivalence margin, nested replication | Yes (future work) |

### Discussion vs Results Repetition

**Assessment:** Discussion does not merely repeat Results. It synthesizes findings into interpretive questions. Appropriate separation.

### Unsupported Explanations

None detected. All claims in Discussion are qualified:
- "did not contribute detectably" (line 529) — appropriately qualified
- "a small effect in either direction cannot be excluded" (line 531) — appropriately qualified
- "gave a positive mean QGD-Δ − MF difference whose range included zero" (line 532) — accurately reports uncertainty

### Quantum Component Attribution

**Assessment:** The manuscript correctly concludes that no quantum-specific contribution was detected. The mean-field control (358) exceeded QGD-Δ (352), and interaction-off (418) exceeded both. This is honestly reported.

---

## C. Conclusion Audit (§11, Lines 617-625)

| Criterion | Assessment | Evidence | Location |
|-----------|-----------|----------|----------|
| Answers research objective | Yes | Pipeline improvement yes, quantum attribution no | Line 619 |
| Summarizes demonstrated findings | Yes | 352 vs 282, no incorrect certificate | Lines 619-620 |
| Reflects actual results | Yes | All numbers match §4 Results | Lines 619-620 |
| No new experimental claims | Yes | No new claims introduced | Lines 619-625 |
| No unsupported quantum advantage | Yes | Explicitly disclaimed | Lines 621-622 |
| Precise contribution | Yes | Evaluation template, matched controls | Lines 623-625 |
| Acknowledges limitations | Yes | Training draw, selection rule, level, finite-shot, classical baselines | Lines 621-622 |
| Realistic future directions | Implied | §8.8 discusses required experiment | Referenced, not in conclusion |

**Issue:** Conclusion does not explicitly mention future work directions (§8.8 contains this content). The conclusion ends at line 625 without referencing the future experiment discussion.

**Recommendation:** Consider adding one sentence to conclusion referencing the future experiment requirements from §8.8, or leave as-is since §8.8 already covers this.

---

## D. Cross-Section Consistency

| Cross-Reference | Location | Target | Consistent? |
|-----------------|----------|--------|-------------|
| "Sections 5 and 7" | §4.1 line 366 | §5 Training-draw, §7 Robustness | Yes |
| "Table 4" | §4.2 line 376 | §5 Table 4 | Yes |
| "Section 3.13" | §4.3 line 396 | §3.13 Hyperparameters | Yes |
| "Section 9" | §3.13 line 281 | §9 Limitations | Yes |
| "Section 6" | §3.15 line 351 | §6 Finite-shot | Yes |
| "Section 9" | §7.4 line 512 | §9 Limitations | Yes |

**Assessment:** All cross-references are accurate and consistent.

---

## E. Editorial Recommendations

1. **Feature-block ablations table:** Add the PN/EL/BO ablation results (currently text-only at line 408) to Table 6 Panel B or as a supplementary table.
2. **Conclusion future work:** Consider adding one sentence referencing future experiment requirements from §8.8.
3. **No substantive changes needed** to Results, Discussion, or Conclusion. All findings are appropriately supported, qualified, and separated from speculation.
