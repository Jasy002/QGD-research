**Table 1. Dataset and experimental configuration.**

| Item                                | Setting                                                                                                                                               |
|:------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dataset                             | QM9 (MultiXC-QM9 approximate energies; G4(MP2) reference)                                                                                             |
| Reference energy                    | electronic G4(MP2) atomisation energy (0 K G4(MP2) AE with the scaled B3LYP ZPE added back)                                                           |
| Approximate (primary) level         | GFN2-xTB; secondary levels PBE/SZ, PBE/DZP, B3LYP/TZP                                                                                                 |
| Formula-level split (seed 20260928) | TRAIN 127 formulas / 34,610 molecules; CAL 219 / 52,532; TEST 271 / 45,913                                                                            |
| Calibration graphs (CAL)            | 143 formula graphs, 1,197 pairs                                                                                                                       |
| Test set (TEST)                     | 181 formula graphs, 1,534 similarity-selected isomer pairs, 2,749 molecules                                                                           |
| TRAIN pairs (σ-model fit)           | 742 pairs in 88 graphs                                                                                                                                |
| Pair rule                           | ≤ 10 anchors per formula (formulas with ≥ 5 molecules); each anchor paired with its most Tanimoto-similar isomer                                      |
| Δ-model training set                | 8,000 TRAIN molecules (seed 20260929) for every kernel model; gradient boosting: all 34,610 TRAIN molecules                                           |
| Δ-learning target                   | per-molecule GFN2-xTB − G4(MP2) atomisation-energy error after a TRAIN-fitted linear bond-count correction                                            |
| Kernel model                        | kernel ridge regression; RBF γ = m / median sq. distance, m ∈ {0.25, 0.5, 1, 2, 4}; λ ∈ {10⁻³, 10⁻², 10⁻¹, 1}; 5-fold formula-grouped MSE-CV          |
| Certification                       | graph-maximum split-conformal bound, α = 0.05, rank ⌈144 × 0.95⌉ = 137 of 143 CAL graphs                                                              |
| QGD representation                  | 1 qubit per heavy atom (1–9 qubits on QM9); exact classical state-vector simulation; 144 features per molecule                                        |
| Statistical tests                   | graph-level paired sign-flip test (exact enumeration; historical 10⁴-permutation Monte Carlo), graph-cluster bootstrap (10⁴), Holm over 5 comparators |

Source: results/main_results/main_results.json (counts recomputed from the raw QM9 table), config/main_config.yaml.
