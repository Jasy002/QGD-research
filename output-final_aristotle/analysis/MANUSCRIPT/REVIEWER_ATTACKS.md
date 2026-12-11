# SIMULATED REVIEWER ATTACKS (Phase 11)

Each attack was evaluated against the frozen ledger. "Revision" entries were applied to `MANUSCRIPT.md`
(revision 2) and are logged in `REVISION_LOG.md`.

---

## REVIEWER 1 — Statistics / conformal prediction

| # | strongest criticism | valid? | evidence addressing it | section | remaining weakness | exact revision required |
|---|---|---|---|---|---|---|
| 1.1 | "Theorem 1 is textbook split-conformal applied to a max; max-score simultaneous calibration already exists (Diquigiovanni et al.; max-rank)." | **Valid** | The manuscript already states this (C1, C14) and positions accordingly | §1, §2, §6, §12.2 | none if wording holds | none beyond confirming no "new theorem" wording (scan: 0 hits) |
| 1.2 | "Your Clopper–Pearson intervals are over graphs for a *fixed* calibration set; the theorem is marginal. Point estimates of 0.923 do not show validity." | Valid | Beta calibration-conditional 5 % quantile 0.919; 200 re-splits (mean 0.950) | §6, §7.4, §8.1 | re-splits only at GFN2-xTB | none (already explicit) |
| 1.3 | "Exchangeability of graphs of *different sizes*: the max over 2 edges and over 10 edges are not comparable; external sets have smaller graphs." | **Valid** | X3 mean 4.50 vs 8.37 edges (FINAL shift) | §6, §9.2 | coverage on shifted size distributions untested | **added**: graph-size distribution is part of exchangeability (§6); X3 size mismatch stated (§9.2); ledger amendment A1 |
| 1.4 | "No multiplicity adjustment across 4 levels × 5 methods × 4 sets; levels share test graphs." | Valid | declared descriptive | §7.4, §13.11 | cannot be fixed without a pre-specified primary analysis beyond the frozen one | none (already disclosed) |
| 1.5 | "Graph-max vs Bonferroni: no paired significance test; 287 vs 185 at GFN2-xTB includes the only 2 wrong certificates." | Valid | C6 NEGATIVE; "not tested for significance" | §8.5, §12.3 | — | none |
| 1.6 | "Validity on QM9 is by design; the 'internal validation' is a consistency check; data were re-used after E1." | Valid | disclosed | §7.1, §8.1, §13.6 | inherent | none |

**Verdict R1:** major revision would be requested if any novelty-theory claim remained; with the current wording,
minor revision (1.3 addressed).

---

## REVIEWER 2 — Computational chemistry

| # | strongest criticism | valid? | evidence addressing it | section | remaining weakness | exact revision required |
|---|---|---|---|---|---|---|
| 2.1 | "G4(MP2) is not truth; your certificates are about agreement with another approximate method (~1 kcal/mol)." | **Valid** | C10: 1.686 kcal/mol 95th pct vs W1-F12 (15 pairs); 1 kcal/mol margin → 0.851–0.939; 13/77 X1 experimental order disagreements | §3, §9.4, §13.1 | exact-energy validity NOT ESTABLISHED | none (explicit) |
| 2.2 | "The 2B baseline is a strawman: nobody bounds isomer differences by adding two independent error bars." | Partly valid | Per-edge and Bonferroni baselines included (Tables 2–3) | §5, §8 | savings are quoted relative to 2B | **added** (§5): 2B is a deliberately simple reference point; PE/BF are the relevant validity comparators |
| 2.3 | "QM9: ≤ 9 heavy atoms, one conformer, electronic energies; irrelevant to drug-sized molecules and to free energies." | Valid | domain limitation | §13.7 | inherent | **added** (§7.2): reference defined as G4(MP2) electronic atomisation energy (ZPE removed); PAF64 assumed vibrationless |
| 2.4 | "Tightness comes from choosing similar pairs; for arbitrary isomers your bound is worse than 2B (C8H8: median ratio 1.534)." | Valid | C4 limitation, C9 | §8.3, §9.3, §13.8 | inherent | none |
| 2.5 | "Strained cages and polyynes break the method — exactly the chemistry where one needs the expensive method." | Valid | C9, C11 (polyyne class now named) | §9.3, §11.1 | no remedy found (failure flags worsened: 4 vs 2 wrong) | **added** (§11.1): polyyne failure class named (ledger clarification A2) |

**Verdict R2:** minor revision; scope must remain "G4(MP2)-relative, small organic molecules, similar-isomer pairs".

---

## REVIEWER 3 — Machine learning / uncertainty quantification

| # | strongest criticism | valid? | evidence addressing it | section | remaining weakness | exact revision required |
|---|---|---|---|---|---|---|
| 3.1 | "No comparison with learned UQ (deep ensembles, GPs, Δ-ML with uncertainty)." | **Valid** | none in frozen evidence | §13.10 | a stronger scale model might tighten bounds | **added** limitation (§13 item 10) — no new experiment (would be a new research stage) |
| 3.2 | "Savings are small at PBE/SZ (1.8 %) and X1 (3.2 %), and ignore 36,801 calibration evaluations." | Valid | C5 conditional; break-even ≈ 2,831 X3-sized deployments | §7.5, §8.4, §13.9 | inherent | none |
| 3.3 | "Selective prediction literature (abstention) and conformal selection (FDR) offer alternative error criteria." | Valid | cited [geifman2017, jin2023, bates2023outliers] | §2 | FDR variant not studied | none |
| 3.4 | "Shift: density-ratio weighting should have been used." | Addressed | C13: classifier accuracy 1.000 → no overlap → weights vacuous; Lean shift results (C14) | §6, §11.3 | no shift guarantee | none |

**Verdict R3:** minor revision (3.1 disclosed).

---

## REVIEWER 4 — Quantum computing

| # | strongest criticism | valid? | evidence addressing it | section | remaining weakness | exact revision required |
|---|---|---|---|---|---|---|
| 4.1 | "The motivation is hybrid quantum–classical resource allocation, but nothing quantum was done." | **Valid** | C15 NOT ESTABLISHED; stated in §1 and §12.4 | §1, §12.4, §13.14 | quantum relevance is motivational only | none |
| 4.2 | "Quantum-computed energies are stochastic (shot noise, hardware error); your fixed-reference framework does not cover them." | **Valid** | reference-composition theorem (C14 iv); 15-pair impossibility (C10) | §6, §9.4, §12.4 | untested | **added** (§12.4): stochastic reference error must enter the composition term and cannot be bounded from 15 pairs |
| 4.3 | "Any claim of quantum advantage?" | — | none made (scan: only a negated occurrence) | §12.4 | — | none |

**Verdict R4:** acceptable only as a classical paper; the manuscript must not be submitted to a quantum venue as a
quantum contribution.

---

## EDITOR — general Q1 editor

| # | strongest criticism | valid? | evidence addressing it | section | remaining weakness | exact revision required |
|---|---|---|---|---|---|---|
| E.1 | "Is the contribution sufficient? The statistics are standard, Bonferroni works as well, external evidence is thin." | Partly valid | contribution framed as integration + formal decision-safety analysis + failure map (C1–C15) | §1, §12 | venue fit: a computational-chemistry-methods or chemical-informatics journal is more appropriate than a statistics journal | none to the text; venue advice in FINAL_STATUS.md |
| E.2 | "Many stages and ten rejected extensions — is the narrative coherent?" | Partly valid | negative results consolidated in §11 and Table 5b | §10–11 | long SI | none |
| E.3 | "Abstract missing; author statements missing." | Valid (by design) | abstract awaits user format; author sections placeholder | front matter | must be completed before submission | none now |
| E.4 | "References: first-author-only formatting." | Valid | registry metadata only; formatting pending | References | must be formatted to journal style from the registry records | none now (documentation item) |

**Editor verdict:** suitable for submission after abstract, author statements and reference formatting are completed.
