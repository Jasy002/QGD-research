# EXTENSION_GAP_AUDIT

Starting state (frozen): **B — narrow conditional method**. It is a classical conservative filter for isomer
energy-order comparison relative to G4(MP2), with a Lean-checked graph-level guarantee under formula-graph
exchangeability. Every gap was run through the novelty kill test (Part IV, Q1–Q6) and the survival rules
(`EXTENSION_PROTOCOL.md` §5).

| gap | question | kill test (Q1 known? / Q2 domain only? / Q3 immediate? / Q4 new difficulty? / Q5 new capability? / Q6 falsifiable?) | what was done | outcome | class |
|---|---|---|---|---|---|
| G1 distribution shift | relax or quantify exchangeability | yes (weighted / robust / LP conformal) / yes / yes / partly (no support overlap across molecular size) / no (vacuous) / yes | impossibility proved; LP coupling bound and density-ratio transfer proved; B_w and B_tv run | **not closed**; impossibility and support-overlap failure documented | analysis only (no surviving method) |
| G2 conditional validity | group-wise validity for pre-specified chemical groups | yes (Mondrian) / yes / yes / small groups (CH: 8 graphs) / yes, in distribution / yes | C_comp, C_size run; trade-off quantified; marginal ⇏ group proved | **partially closed**: size-band validity within QM9 support (C_size survives); composition classes fail | **E** |
| G3 reference uncertainty | combine model and reference error | yes (triangle + union) / yes / yes / no / no (data insufficient) / yes | composition + tightness proved; 15-pair impossibility proved; D_ref, D_emp run | **not closed**; certification stays relative to G4(MP2) | analysis only |
| G4 decision-aware certification | minimise reference cost under graph risk α | yes (risk control, selective prediction) / yes / yes (T5a) / no / no / yes | optimality of frozen rule in valid class proved; adaptive allocation counterexample proved and observed | **closed negatively**: the frozen rule is already the valid optimum; no new method | analysis only |
| G5 graph-wide risk | tighter-than-Bonferroni bound from graph structure | yes (max-T, hierarchical CP) / yes / yes / no / no / yes | Bonferroni tightness proved; within-graph dependence measured (ICC 0.056–0.063, m_eff ≈ graph size) | **closed negatively**: no meaningful gain on these data | analysis only |
| G6 cost-aware graph construction | which pairs to compute under budget | knapsack / clique-type / yes / changes frozen graph rule / — / — | complexity stated (prose) | **not pursued** (would change the paradigm's frozen graph rule) | — |
| G7 failure-aware applicability | calibrated abstention in high-risk regions | yes (selective classification, Mondrian) / yes / yes / yes (failure chemistry absent from calibration) / no / yes | E_flag, E_sigma, E_support run | **not closed**; the calibrated chemical flag *worsens* X2ALL (4 vs 2 wrong) | analysis only |
| G8 broad transferability | validity beyond QM9 chemistry | — | no method can fix a calibration-population limit (T1a) | **not closed** | — |
| G9 theoretical distinction from existing conformal methods | is there a new theorem? | all candidate theorems are known or elementary | literature audit + theory | **no new conformal theorem**; distinction remains the application (class D) | — |
| G10 practical necessity | is the method needed beyond simpler baselines? | — | utility re-analysis | vs 2B: yes (432 more molecules avoided on QM9T); vs Bonferroni: not established (X1A favours BF) | — |

**Summary.** One gap is partially closed with a known method (G2, Mondrian by size band, class E). Two are closed
negatively with proofs (G4, G5). The rest remain open as documented limitations, and each has an impossibility or
data-insufficiency result.
