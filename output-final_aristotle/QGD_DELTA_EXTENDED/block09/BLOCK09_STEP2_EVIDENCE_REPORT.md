# BLOCK 09 — STEP 2
## Publication Tables and Figures

### Source evidence

All numerical outputs were extracted from the following existing files:

- block07_phase2_coverage.json
- block07_phase6_comparison.json
- block08_phase1_formula_counts.json
- block08_phase2_paired_comparison.json

### Certificate comparison

- Edges: 1534
- Formula graphs: 181
- Q1 certificates: 352
- B0 certificates: 287
- Difference: 65

### Graph-level bootstrap for certificate-count difference

- Bootstrap replicates: 20000
- Seed: 12345
- Mean paired certificate-count difference per graph: 0.359849
- 95% CI: [0.215470,
  0.502762]

### Statistical interpretation

The paired graph-level bootstrap interval for the certificate-count
difference excludes zero under its graph-resampling assumptions.

The coverage comparison shows that Q1 and B5MF do not have a
statistically distinguishable paired graph-level coverage difference
under the reported bootstrap intervals.

Q1 has 65 more certificates than B0 in the frozen evaluation.
This is not evidence of quantum computational advantage.

B4 has graph-level coverage below the nominal 95% level, with both
reported confidence intervals having upper bounds below 95%.

### Limitations

- Bootstrap inference assumes graph-level exchangeability.
- Cross-graph dependence may remain through shared features and
  common modelling procedures.
- The bootstrap interval is not a p-value.
- No formal conformal coverage guarantee is claimed.
- No quantum hardware advantage or quantum computational advantage
  is established.
- These tables and figures visualize existing results; they do not
  constitute independent retraining or new experiments.

### Generated files

Tables:
- Table1_Certificate_Performance.csv
- Table2_Graph_Coverage_Uncertainty.csv
- Table3_Paired_Graph_Bootstrap.csv
- Table4_Holm_Adjusted_Tests.csv

Figures:
- Figure1_Certificate_Counts.png
- Figure2_Graph_Coverage.png
- Figure3_Paired_Bootstrap.png

All figures are saved at 300 DPI.
