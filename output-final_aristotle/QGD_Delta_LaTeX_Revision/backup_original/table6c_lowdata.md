**Table 6c. Low-data regime (Stage-2 E6, pre-specified; 20 nested subsets per size).**

|   Training molecules n | Selection        | QGD-Δ mean (SD)   | Mean-field mean (SD)   | C11 mean (SD)   | Q − MF [95% CI]                              | Q − C11 [95% CI]                             |
|-----------------------:|:-----------------|:------------------|:-----------------------|:----------------|:---------------------------------------------|:---------------------------------------------|
|                    800 | validation-loss  | 255.3 (87)        | 314.6 (75)             | 286.8 (53)      | −59.2 [−109, −7]; p_Holm 0.078; inconclusive | −31.5 [−80, 16]; p_Holm 0.243; inconclusive  |
|                    800 | decision-aligned | 343.7 (35)        | 339.2 (19)             | 296.4 (41)      | +4.5 [−12, 21]; p_Holm 1.000; inconclusive   | +47.3 [26, 71]; p_Holm 0.004; supported      |
|                  2,000 | validation-loss  | 265.8 (60)        | 287.4 (69)             | 307.8 (42)      | −21.6 [−48, 8]; p_Holm 0.139; inconclusive   | −42.0 [−71, −14]; p_Holm 0.078; inconclusive |
|                  2,000 | decision-aligned | 367.4 (26)        | 363.2 (29)             | 307.9 (21)      | +4.2 [−12, 19]; p_Holm 1.000; inconclusive   | +59.5 [45, 75]; p_Holm 0.00053; supported    |
|                  4,000 | validation-loss  | 232.2 (58)        | 291.9 (66)             | 313.8 (34)      | −59.8 [−97, −22]; p_Holm 0.032; negative     | −81.5 [−111, −52]; p_Holm 0.003; negative    |
|                  4,000 | decision-aligned | 375.4 (26)        | 380.1 (51)             | 321.8 (21)      | −4.8 [−32, 23]; p_Holm 1.000; inconclusive   | +53.6 [38, 69]; p_Holm 0.00091; supported    |

Pre-specified criterion for a quantum-specific low-data benefit: Q − C11 and Q − MF both supported at ≥ 2 of 3 sizes. Recorded Stage-2 status reasons: "B: low-data sizes with Q>C11 and Q>MF supported = 0; strata with quantum-specific support = []". Q − MF is never supported. Source: results/stage2/stage2_supplementary.json (lowdata), re-derived from analysis/STAGE2/results/lowdata/.
