# 09 — Abstract alignment (the submitted abstract is FROZEN and is not rewritten)

The abstract claims below are taken from the brief's list. Stage 1 recorded two further phrases from the submitted
text: "molecular-pair representations" and mean-field "using the same dynamics". The exact submitted text is not stored
in the project (K1).

| Abstract claim | Later evidence | Consistent? | Action in the full paper |
|---|---|---|---|
| 181 held-out formula groups, 1,534 isomer pairs | Recount: 181 / 1,534 (similarity-selected edges) | Yes | **KEEP / EXPAND** (describe the P1 selection) |
| Classical certification 287, 2 incorrect | Reproduced exactly (reruns, independent layer) | Yes | **KEEP** |
| QGD-Δ 352, 0 incorrect | Reproduced exactly on the frozen draw; other draws 136–335 (Stage 1), 173–315 (Stage 2 MSE) | Yes, as a frozen-draw result | **KEEP + QUALIFY** ("frozen evaluation"); **EXPAND** with the multi-draw results |
| +65, 95 % CI [39, 92] | Reproduced; [39, 91] with 10⁵ resamples; conditional | Yes | **KEEP + QUALIFY** (conditional on the draw and split) |
| Holm-adjusted p = 0.0005 | Resolution floor. Exact Holm p = 4.4 × 10⁻⁶ (this blueprint) | Yes (the exact p is smaller, so the conclusion is unchanged) | **QUALIFY**: footnote the provenance; **DO NOT CONTRADICT** |
| Mean-field 358; difference −6; p = 0.62 | Reproduced; exact p 0.622 | Yes | **KEEP**; correct the description to "mean-field approximation of the same Hamiltonian" (K3) |
| WL 523; fingerprint 505; GB 615 | Reproduced; B4 under-covers (0.906); B3 uses 4.3× the data | Yes | **KEEP + EXPAND** (caveats in the main table) |
| Correlation 0.85 | Molecule level 0.8546; pair level 0.726 | Yes | **KEEP + QUALIFY** ("molecule-level") |
| 1,000 shots → 246 | Unseeded single draw; seeded protocol-matched 242.9 ± 26.0; exact-trained deployment 19.1 ± 7.8 | Yes in direction and magnitude (246 lies within 196–281) | **QUALIFY + EXPAND**: report 242.9 ± 26.0 as the reproducible value of the same protocol, and the second protocol separately; **DO NOT CONTRADICT** |
| "QGD-Δ improves upon the existing certification framework under noiseless simulation" | True on the frozen draw; not robust across draws under the original criterion (5/20); robust under PD-CV (20/20); reversed at B3LYP/TZP | Partially: true as recorded, narrower in scope | **QUALIFY** ("in the frozen evaluation") + **EXPAND** (robustness section). Do not deny the frozen result |
| "The improvement is not attributable to the quantum component" | No quantum-attributable gain detected (MF, U0, ND24, hybrids); equivalence not established | Yes in meaning; the abstract's "showing" is too strong | **QUALIFY** ("no quantum-attributable gain was detected"); **DO NOT CONTRADICT** (the evidence leans the same way) |
| "Stronger classical methods obtain higher certification counts" | Confirmed; robust over 200 re-splits | Yes | **KEEP** |
| "Finite-shot sampling reduces performance" | Confirmed under both protocols | Yes | **KEEP + EXPAND** |
| "Does NOT establish quantum-specific performance advantage" | Strengthened by Stages 1 and 2 | Yes | **KEEP** |
| "Molecular-pair representations" (submitted wording per Stage 1) | Per-molecule representation; pairs by differencing | No (incorrect description) | Use the correct description **without** drawing attention to it as a reversal of a result; it changes no conclusion. Optionally include an erratum-style footnote |
| "Pre-registered" (draft wording) | Timestamps unverifiable | Unverifiable | **QUALIFY** (K9) |

**Net assessment.** No scientific conclusion of the frozen abstract is contradicted by later evidence. The full paper
adds qualifiers (draw dependence, conditional inference, protocol-specific finite-shot results) and corrects two method
descriptions.
