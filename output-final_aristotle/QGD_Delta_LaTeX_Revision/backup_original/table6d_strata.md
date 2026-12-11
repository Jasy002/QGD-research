**Table 6d. Molecular-class strata (Stage-2 E7, pre-specified; validation-loss selection, 20 draws).**

| Stratum (formula elements)   |   TEST pairs | Mean certificates Q / MF / C11 / C11⊕Q   | Q − MF [95% CI]                  | Q − C11              | C11⊕Q − C11          | Supported regime   |
|:-----------------------------|-------------:|:-----------------------------------------|:---------------------------------|:---------------------|:---------------------|:-------------------|
| CH only                      |          115 | 22.7 / 26.4 / 36.9 / 27.4                | −3.75 [−6.0, −1.5]; p_Holm 0.064 | −14.15; p_Holm 0.001 | −9.50; p_Holm 0.001  | no                 |
| CHN                          |          317 | 55.6 / 58.8 / 61.0 / 65.1                | −3.15 [−8.2, 2.5]; p_Holm 0.404  | −5.35; p_Holm 0.067  | +4.15; p_Holm 0.152  | no                 |
| CHO                          |          359 | 51.0 / 54.0 / 69.7 / 83.5                | −3.00 [−13.0, 7.0]; p_Holm 0.910 | −18.70; p_Holm 0.001 | +13.80; p_Holm 0.057 | no                 |
| CHNO                         |          525 | 104.8 / 109.5 / 120.5 / 138.8            | −4.70 [−18.6, 9.0]; p_Holm 0.910 | −15.65; p_Holm 0.013 | +18.30; p_Holm 0.096 | no                 |
| F-containing                 |          218 | 23.4 / 26.6 / 36.6 / 30.2                | −3.20 [−5.8, −0.5]; p_Holm 0.108 | −13.25; p_Holm 0.001 | −6.40; p_Holm 0.082  | no                 |

A stratum counts as supported only if the contrast is Holm-significant (15 tests), its mean is ≥ max(5, 5% of the comparator) and its CI excludes 0. Q − MF is negative in point estimate in every stratum; no stratum is supported. Source: results/stage2/stage2_supplementary.json (strata) = analysis/STAGE2/results/s2_summary.json (strata).
