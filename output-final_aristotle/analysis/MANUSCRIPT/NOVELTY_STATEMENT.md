# FINAL NOVELTY STATEMENT (Phase 3 — frozen)

## Classification

| option | verdict | reason |
|---|---|---|
| A. New statistical theory | **No** | Theorem 1 is the standard split-conformal quantile argument applied to a graph-level maximum [papadopoulos2002, vovk2005, lei2018]; max-score simultaneous calibration exists [diquigiovanni2022, maxrank2023]; the formal limits (C14) are elementary instances of known facts [barber2021limits, tibshirani2019, cauchois2020, barber2023]. |
| B. New statistical algorithm | **No** | Graph-max = max-score calibration with the formula graph as exchangeable unit; Bonferroni performs comparably (C6). |
| **C. New methodological integration / application** | **YES — final category** | The combination of (i) calibrated bounds on *differential* approximate-vs-reference energy errors with a structure-only composition correction and scale model, (ii) formula-graph simultaneous calibration, (iii) order certificates with reference-method fallback for selective expensive evaluation, (iv) a machine-checked statement of the guarantee and its limits, and (v) a pre-registered, systematic map of failure boundaries (shift, reference, chemical subgroups, rejected extensions) was not found in the literature screen (LITERATURE_POSITIONING.md). |
| D. Incremental refinement | applies to the **size-band extension only** | Mondrian calibration by size band is a known device [vovk2005, vovk2012]; exploratory; no advantage over Bonferroni. |
| E. No meaningful novelty | No | The integrated framework, its formal decision-safety analysis and the failure characterisation are a coherent contribution for the application domain. |

(Correspondence note: the FINAL stage used a different lettering in which "D" denoted "new application / adaptation";
that verdict is equivalent to category C here. No scientific conclusion of the frozen stages is changed.)

## NOVELTY CLAIM — SAFE VERSION (to be used)

"We integrate standard split-conformal calibration into a certification framework for isomer energy ordering
relative to G4(MP2): differential approximate-method errors are bounded simultaneously over formula-level
comparison graphs, comparisons whose predicted gap exceeds the bound are certified, and only the remaining
comparisons are sent to the reference method. We state the resulting finite-sample guarantee and its limits
formally (machine-checked in Lean 4), evaluate the framework on QM9 at four approximate levels and on small
shifted external sets, and report systematically where it fails. The statistical ingredients are established;
the contribution lies in their integration for decision-relevant molecular energy comparison and in the
formal and empirical characterisation of when the resulting certificates can and cannot be trusted."

## NOVELTY CLAIM — TOO STRONG / FORBIDDEN VERSION (must not be used)

"We introduce the first graph-level conformal certification theory for molecular energies, a novel statistical
method that is superior to Bonferroni, provides distribution-free guarantees of correct energy ordering under
chemical distribution shift, has been broadly externally validated, guarantees reductions in the cost of quantum
refinement, and enables quantum advantage in drug discovery."

Every element of the forbidden version contradicts the ledger: "first" (not supported; C1, literature screen),
"novel statistical method/theory" (C1, C14), "superior to Bonferroni" (C6), "under shift" (C8, C9, C14),
"correct energy ordering" (C10), "broadly externally validated" (C7, C8), "guarantees cost reductions" (C5),
"quantum" (C15).
