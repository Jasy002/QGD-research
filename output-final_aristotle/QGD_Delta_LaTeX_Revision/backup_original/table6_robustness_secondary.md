**Table 6. Robustness and secondary energy-level analysis.**

*Panel A — frozen evaluation at all four approximate levels (same Δ-models, same split).*

| Approximate level   |   B0 |   QGD-Δ |   Mean-field | QGD-Δ − B0 [95% CI]   |   Holm p (exact) |   Holm p (10⁴ MC, historical procedure) | QGD-Δ − MF [95% CI]   |
|:--------------------|-----:|--------:|-------------:|:----------------------|-----------------:|----------------------------------------:|:----------------------|
| GFN2-xTB            |  287 |     352 |          358 | +65 [39, 92]          |          4.4e-06 |                                  0.0005 | -6 [-26, 14]          |
| PBE/SZ              |   41 |      66 |           74 | +25 [9, 42]           |          0.009   |                                  0.01   | -8 [-21, 5]           |
| PBE/DZP             |  679 |     731 |          750 | +52 [30, 74]          |          1.4e-05 |                                  0.0005 | -19 [-37, -2]         |
| B3LYP/TZP           |  830 |     806 |          851 | -24 [-45, -3]         |          0.037   |                                  0.036  | -45 [-63, -28]        |

At B3LYP/TZP the direction reverses: QGD-Δ certifies fewer pairs than B0. The mean-field control certifies at least as many pairs as QGD-Δ at every level.

*Panel B — robustness analyses.*

| Analysis                                                        | Result                                                         | Note                                                                                       |
|:----------------------------------------------------------------|:---------------------------------------------------------------|:-------------------------------------------------------------------------------------------|
| 7 training subsamples (frozen grid, MSE-CV; Stage 1)            | QGD-Δ 352, 335, 272, 233, 136, 257, 252                        | mean 262.4 ± 71.1; above B0 in 2 of 7                                                      |
| Same 7 subsamples, mean-field                                   | 358, 319, 316, 328, 376, 366, 200                              | above B0 in 6 of 7                                                                         |
| 200 CAL/TEST re-splits, frozen models                           | QGD-Δ 380 ± 37; B0 255 ± 53; MF 338 ± 37                       | conditional on the frozen training subsample                                               |
| Calibration-graph bootstrap (2,000)                             | QGD-Δ − B0 mean +93 [-25, 244]                                 | QGD-Δ − MF mean -2 [-118, 115]                                                             |
| External X1 (40 graphs, 79 pairs, 10–14 heavy atoms)            | B0 4, Q1 3, B5MF 17, B5WL 8, B4 7, B3 11                       | MF coverage 0.75 with 2 wrong; underpowered                                                |
| External X2 (C8H8, single graph, W1-F12 reference)              | B0 180/2, Q1 211/1, B5MF 403/8, B5WL 552/1, B4 535/1, B3 531/0 | certified/wrong; single formula graph                                                      |
| GFN2-xTB level identity (tblite vs MultiXC; classical S2 stage) | median |Δ| 0.0016 kcal/mol, RMS 0.021                          | 34,593 TRAIN-formula molecules; energies centred within formula (not a pair-gap statistic) |

Sources: results/statistics/main_tests.json, results/main_results/main_results.json, results/controls/controls.json, results/provenance/xtb_level_check.json, analysis/QML/results/qml_external.json.
