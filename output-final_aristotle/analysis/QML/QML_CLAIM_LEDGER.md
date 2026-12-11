# QML CLAIM LEDGER (frozen)

Every claim that may appear in `QML_ABSTRACT.md` (or any later manuscript text about the QML stage) is listed here with its
evidence source. Numerical claims marked **[auto]** are re-checked against the result JSON files by
`scripts/check_ledger.py` (run: `python3 analysis/QML/scripts/check_ledger.py`; it exits non-zero on any mismatch).
The classical frozen package and its own claim ledger are untouched; nothing here modifies them.

Status legend: SUPPORTED = directly established by the cited experiment/test; NEGATIVE = a supported negative finding;
UNSUPPORTED = explicitly not claimable.

## A. Frozen package and setup

| ID | Claim | Evidence | Status |
|---|---|---|---|
| L01 | The frozen classical package was left unchanged; its B0 results (GM/2B/Bonferroni counts at all levels) are reproduced exactly from the unmodified frozen script. | `results/frozen_verification.json` (`all_match: true`); `scripts/frozen_b0.py`; `QML_REPORT.md` §1 | SUPPORTED [auto] |
| L02 | Primary evaluation: frozen QM9 TEST split, 181 formula graphs, 1 534 isomer-pair edges, GFN2-xTB as low-cost method, G4(MP2) reference; frozen seed/split; calibration/test graphs disjoint; all models fitted on TRAIN only. | `results/qml_results.json` (`n_test_graphs`, `n_test_edges`, `models.*.leak`) | SUPPORTED [auto] |

## B. Novelty

| ID | Claim | Evidence | Status |
|---|---|---|---|
| L03 | The five core files contain no QML methodology; their quantum components were shown removable. | `QML_REPORT.md` §1–2 | SUPPORTED |
| L04 | In the literature screen performed (title/abstract level), no retrieved paper reached overlap ≥ 5 with QGD-Δ; the highest overlap found was 3. | `QML_LITERATURE_AUDIT.md` | SUPPORTED (screen-limited) |
| L05 | "First", "novel method" in an absolute sense. | screen was not exhaustive | UNSUPPORTED |
| L06 | Candidates C-A (vector quantum-kernel Δ-learning) and C-C (quantum-kernel uncertainty scale) were rejected before implementation (published classical surrogates / QML-conformal prior art / frozen EXTENSION shows the normaliser does not matter). | `QML_REPORT.md` §4; `QML_LITERATURE_AUDIT.md` | SUPPORTED |

## C. Main comparison (GFN2-xTB, frozen TEST)

| ID | Claim | Evidence | Status |
|---|---|---|---|
| L07 | Certified edges (wrong): B0 287 (2), Q1 352 (0), B5-MF 358 (0), B5-WL 523 (0), B4 505 (1), B3 615 (0). | `qml_results.json` `models.*.GFN2-xTB.GM` | SUPPORTED [auto] |
| L08 | Q1 − B0 = +65 certificates, 95 % CI [39, 92], Holm p = 0.0005. | `qml_results.json` `tests.GFN2-xTB.B0` | SUPPORTED [auto] |
| L09 | Q1 − B5-MF (mean-field classical limit of the same Hamiltonian) = −6, CI [−26, 14], p = 0.62: no significant difference. | `tests.GFN2-xTB.B5MF` | NEGATIVE [auto] |
| L10 | Q1 is significantly below B5-WL (−171), B4 (−153) and B3 (−263), Holm p = 0.0005 each. | `tests.GFN2-xTB.{B5WL,B4,B3}` | NEGATIVE [auto] |
| L11 | Graph-level coverage of Q1 is 0.961 (95 % CP [0.922, 0.984]); the 0.95 target lies inside the CP interval for B0, Q1, B5-MF, B5-WL and B3, but not for B4 (0.906, [0.854, 0.944]), which under-covers on this TEST realisation. Among Q1 and its matched control, validity is not a differentiator. | `models.*.GFN2-xTB.GM.graph_coverage(_cp)` | SUPPORTED [auto] |
| L12 | Molecules still requiring G4(MP2) out of 2 749: B0 2 256, Q1 2 155, B5-MF 2 145, B3 1 719. | `GM.reference_molecules_needed` | SUPPORTED [auto] |
| L13 | Differential-residual MAE (kcal/mol): B0 3.39, Q1 2.72, B5-MF 2.79, B3 1.44. | `models.*.GFN2-xTB.pred.mae_pair_residual` | SUPPORTED [auto] |

## D. Robustness, noise, external, controls

| ID | Claim | Evidence | Status |
|---|---|---|---|
| L14 | Finite shots: 1 000 shots/time point → 246 certificates (below B0); 10 000 → 321; analog noise model → 307. | `models.Q1_shots1000/10000/analog` | NEGATIVE [auto] |
| L15 | Shuffled-label and random-feature controls certify fewer edges than B0 (200 and 208). | `models.CTRL_shuffled/CTRL_randfeat` | SUPPORTED [auto] |
| L16 | External X1 (40 graphs, 79 edges): B0 4, Q1 3 certificates — underpowered, no advantage. | `qml_external.json` `sets.X1A` | NEGATIVE [auto] |
| L17 | External X2 (one graph, 946 edges): B0 180 (2 wrong), Q1 211 (1), B3 531 (0). Single graph: coverage not estimable. | `qml_external.json` `sets.X2ALL` | SUPPORTED (underpowered) [auto] |
| L18 | Post-hoc: at t_max = 1 (grid T2) Q1 exceeds its matched mean-field control (420 vs 385, unadjusted p = 0.0002), but the sign reverses at other settings (8 000 → −6; n=2 000 → −27; extended grid → −44). Exploratory only, not confirmatory. | `qml_secondary_tests.json` | SUPPORTED as exploratory; not a confirmatory claim [auto] |
| L19 | Kernel-target alignment of Q1 (0.041) is no higher than B5-MF (0.043) or B5-WL (0.044); Q1 and B5-MF predictions correlate at 0.85. | `qml_kernel_audit.json` | SUPPORTED [auto] |
| L20 | Qubits 1–9 on QM9 (8–14 on X1); all results come from classical exact/noisy simulation; no hardware was used. | `QML_REPORT.md` §11, §16; `qml_external.json` `qubits_x` | SUPPORTED |

## E. Decision

| ID | Claim | Evidence | Status |
|---|---|---|---|
| L21 | Applying the pre-registered decision rule to the recorded numbers gives outcome **C (QML novel but not empirically better)**; the rule evaluation is machine-checked. | `QML_PROTOCOL.md` §7; Lean: `RequestProject/QMLDecision.lean` (`qml_status_observed`, `qml_not_accepted`) | SUPPORTED |
| L22 | Quantum advantage (any form). | ≤ 14 qubits, exactly simulable; matched classical control equal; classical baselines better | UNSUPPORTED |
| L23 | Hardware performance; molecules > 14 heavy atoms; elements beyond C/H/N/O/F; correctness vs anything other than G4(MP2). | not tested | UNSUPPORTED |
