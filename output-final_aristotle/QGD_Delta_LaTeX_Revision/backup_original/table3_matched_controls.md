**Table 3. Matched classical controls and classical baselines (frozen evaluation).**

| Model                                             |   Training molecules |   Certified |   Wrong | Graph coverage [95% CP]   | Model − QGD-Δ   | 95% CI (model − QGD-Δ)   | Holm p (exact)   |
|:--------------------------------------------------|---------------------:|------------:|--------:|:--------------------------|:----------------|:-------------------------|:-----------------|
| QGD-Δ (Q1)                                        |                8,000 |         352 |       0 | 0.961 [0.922, 0.984]      | —               | —                        | —                |
| Mean-field control (B5-MF)                        |                8,000 |         358 |       0 | 0.928 [0.880, 0.961]      | +6              | [-14, 26]                | 0.622            |
| Weisfeiler–Lehman kernel (B5-WL)                  |                8,000 |         523 |       0 | 0.961 [0.922, 0.984]      | +171            | [141, 201]               | 1.3e-23          |
| Morgan-fingerprint Tanimoto kernel (B4)           |                8,000 |         505 |       1 | 0.906 [0.854, 0.944]      | +153            | [124, 181]               | 2.1e-20          |
| Gradient boosting (B3)                            |               34,610 |         615 |       0 | 0.956 [0.915, 0.981]      | +263            | [229, 298]               | 3e-35            |
| Shuffled-label control                            |                8,000 |         200 |       3 | 0.945 [0.901, 0.973]      | —               | —                        | —                |
| Random-feature control                            |                8,000 |         208 |       2 | 0.945 [0.901, 0.973]      | —               | —                        | —                |
| Composition/bond-count descriptors (C11, Stage-1) |                8,000 |         353 |       2 | 0.934                     | —               | —                        | —                |
| QGD with interaction off (U = 0, Stage-1)         |                8,000 |         418 |       1 | 0.928                     | —               | —                        | —                |

Caveats (disclosed): (i) the fingerprint kernel B4 under-covers on this split (graph coverage 0.906, CP upper limit 0.944 < 0.95; mean over 200 CAL/TEST re-splits 0.952); (ii) gradient boosting B3 used 34,610 training molecules versus 8,000 for every kernel model (≈4.3×). Molecule-level Pearson correlation of QGD-Δ and mean-field predictions 0.85 (2,749 molecules); pair level 0.73 (1,534 pairs). U = 0 and C11 rows are single-draw Stage-1 diagnostics (no paired test recorded in this table). Source: results/controls/controls.json.
