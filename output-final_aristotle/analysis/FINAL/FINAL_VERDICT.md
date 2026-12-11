# FINAL_VERDICT

**Final status: B — RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD**

This status comes from the pre-registered Stage-2 decision rule (`RequestProject/S2Rule.lean`, unchanged), applied
to the final external set X3-A (FINAL_PROTOCOL §11). It is evaluated in Lean by `RequestProject/FinalDecision.lean`
on the generated `RequestProject/FinalData.lean`.
* Criteria: X-A, X-B, X-C, X-D, X-E, X-G, X-S and X-U pass. **X-H, X-P and X-2 fail**
  (`results/final.json → criteria`).
* The K1 kill switch (material external coverage failure) did not trigger.
* Status A is excluded. Status C is unreachable because X-P (power) and X-H (higher-level reference) fail, and the
  frozen rule never gives D.

Every number quoted below is checked against the result files in FINAL_ABSTRACT_FACT_SHEET.md.

## Answers to the final questions

**1. What was successfully established?**
* A classical certification filter for isomer energy ordering relative to G4(MP2). It comes with a Lean-checked
  graph-level guarantee: under exchangeability of formula graphs, every certificate in a new graph is correct with
  probability ≥ 0.95. Lean build: no `sorry`, standard axioms only.
* In-distribution empirical support on QM9: graph coverage 0.923–0.967 at four approximate levels, and 0 wrong
  certificates at three of the four levels (2 at GFN2-xTB).
* On two small independent external sets outside the QM9 size range (X1: 40 graphs; X3/PAF64: 16 graphs), no
  certificate contradicted G4(MP2) (0/4 and 0/11).
* X3 graph coverage was 0.875 (CP [0.617, 0.984]). This does not reject the 0.95 target, but it cannot confirm it.
* Everything is reproducible byte for byte in two clean runs.

**2. What was not established?**
* The pre-registered powered external validation: 180 graphs were required and only 16 new graphs were
  obtainable. Power was 0.211, so the power criterion FAILED.
* Nominal coverage under strong distribution shift.
* Validity relative to any higher-level reference on large molecules (NOT EXECUTED; no data).
* External validity for DFT approximate levels (NOT EXECUTED).
* Elements beyond C/H/N/O/F.
* Any practical advantage of max-score calibration over Bonferroni. They were equal on X3; Bonferroni gave more
  certificates on X1.
* Unconditional net computational savings.
* Any quantum role.

**3. What assumptions are required?**
* Exchangeability between calibration (QM9) formula graphs and deployment formula graphs.
* The frozen graph-construction rule.
* Edge selection that uses no test reference information.
* G4(MP2) as the reference against which correctness is defined.
* Vibrationless source isomerization energies for X3.
* For net utility: calibration reference data at no cost (public QM9 G4(MP2)).

**4. What is the strongest defensible contribution?**
Novelty class **D, a methodological adaptation**. Established simultaneous (max-score) split-conformal calibration is
applied to differential isomer-energy errors organised as formula graphs, giving reference-relative order
certificates with a formal graph-level guarantee. The accompanying evidence is audited and pre-registered, and the
failure analysis is documented.

**5. What is the strongest claim the data actually support?**
"Under exchangeability of formula graphs, a calibrated classical filter certified 14–23 % of QM9 isomer pairs beyond
the independent bound at three approximate levels, while keeping graph coverage between 0.923 and 0.967. On two small,
underpowered external benchmarks of larger polycyclic and aromatic isomers (56 formula graphs in total), none of its
15 certificates contradicted G4(MP2)."

**6. What claims must NOT appear in the paper?**
Everything listed in FINAL_CLAIM_FREEZE §2 is excluded, and so are euphemisms that imply the same thing:
* universally valid; broadly generalizable; general chemical-space validity;
* exact molecular energy certification; exactly correct molecular energies; reference-independent certification;
* quantum advantage; quantum-enhanced;
* first;
* guaranteed computational savings;
* superior to Bonferroni;
* new conformal prediction theorem;
* externally validated at the pre-registered power;
* best, optimal, outperforms.

**7. What is the final research status?**
**B — RESEARCH ESTABLISHED ONLY AS A NARROW CONDITIONAL METHOD.**

**8. Is the evidence now sufficient to freeze the manuscript claims?**
**Yes, for the narrow conditional claims in FINAL_CLAIM_FREEZE §1 only.**
* The evidence state is locked: pre-registered protocol, reproducible results, and a Lean-checked decision.
* It is not sufficient for any external-generalization claim. The 180-graph validation remains unresolved because
  the data do not exist in accessible form, and this must be stated as a limitation, not hidden.
* No further stage is proposed.

## Final research statement (foundation for the abstract)

This research established a classical, conservative filter that certifies the energy ordering of molecular isomers
relative to G4(MP2) reference values. It does so by calibrating the maximum normalized differential error of an
approximate method (GFN2-xTB, and on QM9 also three DFT levels) over formula graphs. It carries a Lean-verified
guarantee: if calibration and deployment formula graphs are exchangeable, then with probability at least 0.95 every
certificate in a new graph agrees with the reference.
* On QM9 (molecules with ≤ 9 heavy atoms, C/H/N/O/F), graph coverage was 0.923–0.967, and 14–23 % of isomer pairs
  were certified beyond an independent-bound baseline at three of four levels.
* On two independent benchmarks of larger molecules (40 and 16 formula graphs, including polycyclic aromatic
  hydrocarbons and perfluorinated analogues under strong distribution shift), no certificate contradicted G4(MP2).
  Coverage on the latter was 0.875 (95 % CI 0.617–0.984).

It has **not** established:
* coverage at the pre-registered power (180 external graphs were required; 16 were available);
* validity relative to exact energies or higher-level references for large molecules;
* generalization beyond the tested chemical populations and elements;
* any advantage over Bonferroni calibration;
* computational savings that do not depend on free calibration data;
* any quantum advantage.
