**Table 4. Stage-2 repeated training-draw results.**

| Representation                 | Selection criterion                 | Certificates mean ± SD (20 draws)   | Range   | Draws above B0 (287)   |   Mean graph coverage | Coverage gate   |
|:-------------------------------|:------------------------------------|:------------------------------------|:--------|:-----------------------|----------------------:|:----------------|
| QGD-Δ (Q)                      | validation-loss (MSE-CV; primary)   | 257.5 ± 40.3                        | 173–315 | 5/20                   |                 0.959 | passes          |
| QGD-Δ (Q)                      | decision-aligned (PD-CV; secondary) | 382.9 ± 25.8                        | 329–423 | 20/20                  |                 0.946 | passes          |
| Mean-field (MF)                | validation-loss (MSE-CV; primary)   | 275.3 ± 75.4                        | 159–408 | 9/20                   |                 0.943 | passes          |
| Mean-field (MF)                | decision-aligned (PD-CV; secondary) | 377.9 ± 58.6                        | 244–450 | 19/20                  |                 0.922 | fails           |
| QGD, interaction off (U0)      | validation-loss (MSE-CV; primary)   | 437.8 ± 21.5                        | 395–471 | 20/20                  |                 0.904 | fails           |
| QGD, interaction off (U0)      | decision-aligned (PD-CV; secondary) | 429.1 ± 24.4                        | 382–470 | 20/20                  |                 0.905 | fails           |
| No-dynamics descriptors (ND24) | validation-loss (MSE-CV; primary)   | 494.6 ± 46.2                        | 328–537 | 20/20                  |                 0.882 | fails           |
| No-dynamics descriptors (ND24) | decision-aligned (PD-CV; secondary) | 480.4 ± 30.5                        | 429–523 | 20/20                  |                 0.907 | fails           |
| Composition/bond counts (C11)  | validation-loss (MSE-CV; primary)   | 324.6 ± 23.9                        | 257–352 | 18/20                  |                 0.94  | passes          |
| Composition/bond counts (C11)  | decision-aligned (PD-CV; secondary) | 328.1 ± 17.1                        | 293–352 | 20/20                  |                 0.939 | passes          |
| C11 ⊕ Q                        | validation-loss (MSE-CV; primary)   | 344.9 ± 81.9                        | 94–479  | 17/20                  |                 0.951 | passes          |
| C11 ⊕ Q                        | decision-aligned (PD-CV; secondary) | 403.4 ± 57.8                        | 296–506 | 20/20                  |                 0.95  | passes          |
| C11 ⊕ MF                       | validation-loss (MSE-CV; primary)   | 400.9 ± 91.2                        | 219–517 | 17/20                  |                 0.945 | passes          |
| C11 ⊕ MF                       | decision-aligned (PD-CV; secondary) | 418.8 ± 59.2                        | 294–517 | 20/20                  |                 0.951 | passes          |
| C11 ⊕ U0                       | validation-loss (MSE-CV; primary)   | 465.3 ± 37.2                        | 370–523 | 20/20                  |                 0.932 | passes          |
| C11 ⊕ U0                       | decision-aligned (PD-CV; secondary) | 457.4 ± 40.5                        | 364–520 | 20/20                  |                 0.936 | passes          |

20 pre-specified training draws (seeds default_rng([20261001, 1, j])), frozen CAL/TEST split, common extended grid. The decision-aligned (PD-CV) criterion changes only model selection and is applied identically to every representation: it is a pipeline-selection result, NOT evidence of a quantum-specific improvement. Under PD-CV the QGD-Δ bandwidth sits on the lower grid edge in 95% of draws. Rows marked 'fails' did not meet the pre-specified coverage gate and are diagnostic only. Recorded pre-specified status: E (evidence insufficient for a quantum-specific contribution). Source: results/stage2/stage2_summary.json.
