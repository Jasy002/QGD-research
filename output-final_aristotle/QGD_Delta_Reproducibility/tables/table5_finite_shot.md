**Table 5. Finite-shot results (two separate experimental setups).**

| Setup   | Protocol                                             |   Shots per time point |   Seeded realisations | Certificates mean ± SD   | Range   | Wrong certificates (pooled rate)   | Realisations below B0 (287)   |
|:--------|:-----------------------------------------------------|-----------------------:|----------------------:|:-------------------------|:--------|:-----------------------------------|:------------------------------|
| A       | trained AND deployed on shot features                |                   1000 |                    10 | 242.9 ± 26.0             | 196–281 | 6 (0.2%)                           | 10/10                         |
| B       | trained on EXACT features, deployed on shot features |                   1000 |                    20 | 19.15 ± 7.8              | 3–34    | 58 (15.1%)                         | 20/20                         |
| B       | trained on EXACT features, deployed on shot features |                  10000 |                    10 | 39.9 ± 15.4              | 21–74   | 24 (6.0%)                          | 10/10                         |

Setups A and B answer different questions and must not be pooled. Noiseless reference: 352 certificates (both code paths). Mean graph coverage of setup B: 0.946 (1,000 shots) and 0.967 (10,000 shots); nominal 137/144 ≈ 0.951. The historical conference-abstract draft's single unseeded setup-A value (246) lies inside the setup-A range; it cannot be regenerated because the original sampler seed used Python's salted str hash. Source: results/finite_shot/finite_shot_setupA.json, finite_shot_setupB.json.
