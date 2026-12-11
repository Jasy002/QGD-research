## Track A: per-decision results (kcal/mol; Δ = E(A) − E(B); truth = frozen-core FCI/cc-pVDZ)

| id | decision | FCI Δ | HF | MP2 | CCSD(T) | NEVPT2(k_C) | QPE-CAS(k_Q) | model error of QPE | ladder stops at | QPE b_Q | QPE status | ε needed (per energy) | adaptive/uniform QPE cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D01 | CH2: is the triplet (3B1) below the singlet (1A1)? | -11.77 | -25.91 | -15.49 | -12.06 | -13.10 | -7.60 | 4.16 | MP2 | 5.31 | certified | 1.15 | 2.58 |
| D02 | SiH2: is the triplet below the singlet? | 18.60 | 5.44 | 15.40 | 18.56 | 17.73 | 18.84 | 0.24 | MP2 | 5.31 | certified | 6.76 | 0.45 |
| D03 | NH2+: is the triplet below the singlet? | -31.09 | -44.63 | -33.74 | -31.45 | -32.88 | -26.11 | 4.97 | MP2 | 5.31 | certified | 10.40 | 0.12 |
| D04 | PH2+: is the triplet below the singlet? | 15.18 | 2.06 | 12.31 | 15.17 | 14.46 | 16.08 | 0.90 | CCSD(T) | 5.31 | certified | 5.39 | 0.45 |
| D05 | triplet CH2: is the bent minimum below the linear (D-inf-h) structure? (barrier to linearity) | -6.82 | -11.88 | -8.94 | -6.86 | -6.57 | -12.13 | -5.31 | CCSD(T) | 4.97 | certified | 3.58 | 1.14 |
| D06 | triplet NH2+: bent below linear? (barrier to linearity) | -0.83 | -2.86 | -1.75 | -0.85 | -0.69 | -0.63 | 0.20 | unresolved | 5.31 | floor-limited | ∞ | 1.14 |
| D07 | BH2: bent 2A1 below linear 2Pi_u? (barrier to linearity) | -9.07 | -11.97 | -10.01 | -9.08 | -8.53 | -10.44 | -1.38 | CCSD(T) | 5.31 | certified | 2.57 | 1.14 |
| D08 | NH: 3Sigma- below 1Delta? (open-shell singlet) | -42.82 | – | – | – | -43.44 | -36.18 | 6.65 | NEVPT2_C | 4.97 | certified | 15.60 | 0.12 |
| D09 | BH: 1Sigma+ below 3Pi? | -29.97 | -9.08 | -22.21 | -29.83 | -29.43 | -34.91 | -4.95 | MP2 | 5.31 | certified | 14.80 | 0.12 |
| D10 | AlH: 1Sigma+ below 3Pi? | -42.37 | -27.90 | -38.83 | -42.46 | -42.82 | -45.95 | -3.57 | MP2 | 5.31 | certified | 20.32 | 0.12 |
| D11 | C2: 1Sigma_g+ below 3Pi_u? (strongly multireference) | -0.81 | 53.77 | -3.79 | -1.60 | -1.99 | -5.75 | -4.94 | NEVPT2_C | 5.31 | certified | 0.22 | 24.25 |
| D12 | C2: 1Sigma_g+ below 3Sigma_g-? | -18.32 | 66.14 | -27.41 | -18.60 | -20.48 | -18.75 | -0.42 | MP2 | 5.31 | certified | 6.72 | 0.45 |
| D13 | C2: 3Pi_u below 3Sigma_g-? | -17.52 | 12.36 | -23.62 | -17.00 | -18.48 | -13.00 | 4.52 | MP2 | 5.31 | certified | 3.84 | 1.14 |
| D14 | B2: 3Sigma_g- below 5Sigma_u-? | -6.02 | 49.54 | 9.07 | -4.58 | -5.35 | -2.40 | 3.63 | CCSD(T) | 5.31 | floor-limited | ∞ | 2.58 |
| D15 | Si2: 3Sigma_g- below 3Pi_u? | -0.40 | -13.48 | 0.67 | -0.81 | 0.54 | 0.29 | 0.69 | unresolved | 5.31 | floor-limited | ∞ | 1.14 |
| D16 | BN: 3Pi below 1Sigma+? (near-degenerate) | -1.13 | -65.21 | 6.82 | 0.26 | -0.41 | 0.34 | 1.47 | unresolved | 5.31 | floor-limited | ∞ | 1.14 |
| D17 | CN+: 3Pi below 1Sigma+? | 0.67 | -74.91 | 12.56 | 3.41 | 1.89 | 1.20 | 0.54 | CCSD(T) | 5.31 | floor-limited | ∞ | 1.14 |
| D18 | BeO: 3Pi below 1Sigma+? | 16.53 | -28.07 | 24.72 | 15.48 | 15.20 | 15.44 | -1.09 | MP2 | 5.31 | certified | 5.06 | 0.45 |
| D19 | SiC: 3Pi below 3Sigma-? | -12.08 | -2.35 | -7.77 | -11.71 | -12.97 | -10.00 | 2.08 | CCSD(T) | 5.31 | certified | 2.34 | 1.14 |
| D20 | CH2 at the singlet geometry: is the triplet below the singlet (vertical ordering)? | 0.42 | -13.27 | -3.23 | 0.14 | -0.87 | 4.63 | 4.21 | unresolved | 5.31 | floor-limited | ∞ | 11.70 |

## Track A: calibrated floors (90% split-conformal quantile over all decisions; kcal/mol)

| method | n | MAE | median | max | 90% floor | sign errors |
|---|---|---|---|---|---|---|
| HF | 19 | 28.66 | 14.14 | 84.46 | 75.57 | 7 |
| MP2 | 19 | 5.16 | 3.65 | 15.10 | 11.90 | 4 |
| CCSD(T) | 19 | 0.54 | 0.30 | 2.75 | 1.45 | 1 |
| CASSCF_C | 20 | 3.37 | 1.84 | 11.89 | 9.48 | 3 |
| NEVPT2_C | 20 | 0.93 | 0.88 | 2.16 | 1.79 | 2 |
| CASSCF_M | 20 | 2.71 | 2.05 | 8.68 | 6.68 | 2 |
| CASSCF_Q | 20 | 2.80 | 2.83 | 6.65 | 5.31 | 2 |
| NEVPT2_Q | 11 | 0.70 | 0.61 | 1.70 | 1.70 | 0 |

## Track A: main fractions

* frac_settled_initial: 0/20 = 0% [95% CI 0–17%]
* frac_needing_refinement: 16/20 = 80% [95% CI 56–94%]
* frac_unresolved_after_ladder: 4/20 = 20% [95% CI 6–44%]
* frac_quantum_certifiable: 14/20 = 70% [95% CI 46–88%]
* frac_quantum_only_correct: 0/20 = 0% [95% CI 0–17%]
* frac_floor_limited: 6/20 = 30% [95% CI 12–54%]
* one-sided 95% upper bound of quantum-only fraction (KC1): 13.9%
* adaptive/uniform QPE cost (certified decisions): median 0.45, range (0.125, 24.249175410313903)
* adaptive classical / FCI wall time: median 0.012, range (0.00013785865131998078, 1.143088567685018)
* wrong classical certifications: []; wrong QPE certifications: []

## Track A: precision sweep (deterministic, worst-case ±2ε on the energy difference)

| ε per energy | certified with floor | of which correct | certified ignoring floor | of which WRONG |
|---|---|---|---|---|
| 8 | 4 | 4 | 7 | 0 |
| 4 | 8 | 8 | 12 | 0 |
| 2 | 12 | 12 | 15 | 0 |
| 1 | 13 | 13 | 16 | 0 |
| 0.5 | 13 | 13 | 17 | 0 |
| 0.25 | 13 | 13 | 18 | 0 |
| 0.1 | 14 | 14 | 20 | 2 |
| 0.05 | 14 | 14 | 20 | 2 |
| 0.01 | 14 | 14 | 20 | 2 |
| 0.0 | 14 | 14 | 20 | 2 |

## g > b boundary test: {'g>b': [14, 0], 'g<=b': [4, 2]}

## Floor versus active-space size (|error| of the energy difference, kcal/mol)

* CASSCF_C: n=20, median 1.84, mean 3.37, max 11.89
* CASSCF_M: n=20, median 2.05, mean 2.71, max 8.68
* CASSCF_Q: n=20, median 2.83, mean 2.80, max 6.65
* NEVPT2_C: n=20, median 0.88, mean 0.93, max 2.16
* NEVPT2_Q: n=11, median 0.61, mean 0.70, max 1.70
* CCSD(T): n=19, median 0.30, mean 0.54, max 2.75

## Coverage checks

* CASSCF_Q: {'loo_coverage': 0.9, 'hydrides_to_diatomics': (1.0, 6.6462286045548495), 'diatomics_to_hydrides': (0.6363636363636364, 4.9439431193617605)}
* CCSD(T): {'loo_coverage': 0.9473684210526315, 'hydrides_to_diatomics': (0.1111111111111111, 0.36449848791119166), 'diatomics_to_hydrides': (1.0, 2.7480296686633805)}
* NEVPT2_C: {'loo_coverage': 0.9, 'hydrides_to_diatomics': (0.8888888888888888, 1.793434424262415), 'diatomics_to_hydrides': (1.0, 2.1555940130335713)}
* MP2: {'loo_coverage': 0.9473684210526315, 'hydrides_to_diatomics': (0.4444444444444444, 7.756067341916648), 'diatomics_to_hydrides': (1.0, 15.097841410233732)}
* HF: {'loo_coverage': 0.9473684210526315, 'hydrides_to_diatomics': (0.2222222222222222, 20.890225383480313), 'diatomics_to_hydrides': (1.0, 84.45710789192852)}

## Sensitivity (quantum-only correct count per variant)

| coverage | τ | quantum treatment | ε_min | n | unresolved by ladder | QPE-certified | quantum-only (correct) | wrong classical | wrong QPE |
|---|---|---|---|---|---|---|---|---|---|
| 0.8 | 0.0 | CASSCF_M | 0.1 | 20 | 3 | 14 | 1 | 3 | 0 |
| 0.8 | 0.0 | CASSCF_M | 0.5 | 20 | 3 | 14 | 1 | 3 | 0 |
| 0.8 | 0.0 | CASSCF_Q | 0.1 | 20 | 3 | 14 | 0 | 3 | 0 |
| 0.8 | 0.0 | CASSCF_Q | 0.5 | 20 | 3 | 13 | 0 | 3 | 0 |
| 0.8 | 0.0 | NEVPT2_Q | 0.1 | 11 | 1 | 9 | 0 | 0 | 0 |
| 0.8 | 0.0 | NEVPT2_Q | 0.5 | 11 | 1 | 9 | 0 | 0 | 0 |
| 0.8 | 0.5 | CASSCF_M | 0.1 | 20 | 3 | 14 | 1 | 3 | 0 |
| 0.8 | 0.5 | CASSCF_M | 0.5 | 20 | 3 | 14 | 1 | 3 | 0 |
| 0.8 | 0.5 | CASSCF_Q | 0.1 | 20 | 3 | 14 | 0 | 3 | 0 |
| 0.8 | 0.5 | CASSCF_Q | 0.5 | 20 | 3 | 13 | 0 | 3 | 0 |
| 0.8 | 0.5 | NEVPT2_Q | 0.1 | 11 | 1 | 9 | 0 | 0 | 0 |
| 0.8 | 0.5 | NEVPT2_Q | 0.5 | 11 | 1 | 9 | 0 | 0 | 0 |
| 0.8 | 1.0 | CASSCF_M | 0.1 | 20 | 4 | 14 | 1 | 2 | 0 |
| 0.8 | 1.0 | CASSCF_M | 0.5 | 20 | 4 | 12 | 0 | 2 | 0 |
| 0.8 | 1.0 | CASSCF_Q | 0.1 | 20 | 4 | 13 | 0 | 2 | 0 |
| 0.8 | 1.0 | CASSCF_Q | 0.5 | 20 | 4 | 13 | 0 | 2 | 0 |
| 0.8 | 1.0 | NEVPT2_Q | 0.1 | 11 | 2 | 9 | 0 | 0 | 0 |
| 0.8 | 1.0 | NEVPT2_Q | 0.5 | 11 | 2 | 9 | 0 | 0 | 0 |
| 0.9 | 0.0 | CASSCF_M | 0.1 | 20 | 4 | 12 | 0 | 0 | 0 |
| 0.9 | 0.0 | CASSCF_M | 0.5 | 20 | 4 | 12 | 0 | 0 | 0 |
| 0.9 | 0.0 | CASSCF_Q | 0.1 | 20 | 4 | 14 | 0 | 0 | 0 |
| 0.9 | 0.0 | CASSCF_Q | 0.5 | 20 | 4 | 13 | 0 | 0 | 0 |
| 0.9 | 0.0 | NEVPT2_Q | 0.1 | 11 | 1 | 9 | 0 | 0 | 0 |
| 0.9 | 0.0 | NEVPT2_Q | 0.5 | 11 | 1 | 9 | 0 | 0 | 0 |
| 0.9 | 0.5 | CASSCF_M | 0.1 | 20 | 5 | 12 | 0 | 0 | 0 |
| 0.9 | 0.5 | CASSCF_M | 0.5 | 20 | 5 | 12 | 0 | 0 | 0 |
| 0.9 | 0.5 | CASSCF_Q | 0.1 | 20 | 5 | 13 | 0 | 0 | 0 |
| 0.9 | 0.5 | CASSCF_Q | 0.5 | 20 | 5 | 13 | 0 | 0 | 0 |
| 0.9 | 0.5 | NEVPT2_Q | 0.1 | 11 | 2 | 9 | 0 | 0 | 0 |
| 0.9 | 0.5 | NEVPT2_Q | 0.5 | 11 | 2 | 9 | 0 | 0 | 0 |
| 0.9 | 1.0 | CASSCF_M | 0.1 | 20 | 5 | 12 | 0 | 0 | 0 |
| 0.9 | 1.0 | CASSCF_M | 0.5 | 20 | 5 | 10 | 0 | 0 | 0 |
| 0.9 | 1.0 | CASSCF_Q | 0.1 | 20 | 5 | 13 | 0 | 0 | 0 |
| 0.9 | 1.0 | CASSCF_Q | 0.5 | 20 | 5 | 13 | 0 | 0 | 0 |
| 0.9 | 1.0 | NEVPT2_Q | 0.1 | 11 | 2 | 9 | 0 | 0 | 0 |
| 0.9 | 1.0 | NEVPT2_Q | 0.5 | 11 | 2 | 9 | 0 | 0 | 0 |
| 1.0 | 0.0 | CASSCF_M | 0.1 | 20 | 5 | 10 | 0 | 0 | 0 |
| 1.0 | 0.0 | CASSCF_M | 0.5 | 20 | 5 | 9 | 0 | 0 | 0 |
| 1.0 | 0.0 | CASSCF_Q | 0.1 | 20 | 5 | 13 | 0 | 0 | 0 |
| 1.0 | 0.0 | CASSCF_Q | 0.5 | 20 | 5 | 12 | 0 | 0 | 0 |
| 1.0 | 0.0 | NEVPT2_Q | 0.1 | 11 | 1 | 9 | 0 | 0 | 0 |
| 1.0 | 0.0 | NEVPT2_Q | 0.5 | 11 | 1 | 9 | 0 | 0 | 0 |
| 1.0 | 0.5 | CASSCF_M | 0.1 | 20 | 5 | 10 | 0 | 0 | 0 |
| 1.0 | 0.5 | CASSCF_M | 0.5 | 20 | 5 | 8 | 0 | 0 | 0 |
| 1.0 | 0.5 | CASSCF_Q | 0.1 | 20 | 5 | 13 | 0 | 0 | 0 |
| 1.0 | 0.5 | CASSCF_Q | 0.5 | 20 | 5 | 12 | 0 | 0 | 0 |
| 1.0 | 0.5 | NEVPT2_Q | 0.1 | 11 | 2 | 9 | 0 | 0 | 0 |
| 1.0 | 0.5 | NEVPT2_Q | 0.5 | 11 | 2 | 9 | 0 | 0 | 0 |
| 1.0 | 1.0 | CASSCF_M | 0.1 | 20 | 5 | 8 | 0 | 0 | 0 |
| 1.0 | 1.0 | CASSCF_M | 0.5 | 20 | 5 | 8 | 0 | 0 | 0 |
| 1.0 | 1.0 | CASSCF_Q | 0.1 | 20 | 5 | 12 | 0 | 0 | 0 |
| 1.0 | 1.0 | CASSCF_Q | 0.5 | 20 | 5 | 12 | 0 | 0 | 0 |
| 1.0 | 1.0 | NEVPT2_Q | 0.1 | 11 | 2 | 9 | 0 | 0 | 0 |
| 1.0 | 1.0 | NEVPT2_Q | 0.5 | 11 | 2 | 9 | 0 | 0 | 0 |

| family dropped | n | unresolved | QPE-certified | quantum-only |
|---|---|---|---|---|
| XH2 | 12 | 3 | 7 | 0 |
| XH | 17 | 5 | 11 | 1 |
| A2 | 15 | 3 | 11 | 0 |
| AB | 16 | 3 | 11 | 0 |
| (keep only hard) | 13 | 4 | 7 | 0 |

## Track B (SSE17, published): per-method floors and certified decisions (90% LOO floors)

| method | MAE | max | 90% floor | certified (of 17) | certified correct | sign errors | unresolved |
|---|---|---|---|---|---|---|---|
| CCSD(T) | 1.48 | 3.50 | 3.50 | 13 | 13 | 1 | A1,A6,A7,A9 |
| PBE0-CCSD(T) | 1.89 | 4.00 | 4.00 | 15 | 15 | 0 | A1,A7 |
| PBE-CCSD(T) | 3.02 | 6.60 | 6.60 | 13 | 13 | 0 | A1,A7,A8,A9 |
| CASPT2 | 4.12 | 7.30 | 7.30 | 9 | 9 | 4 | A1,A2,A3,A4,A5,A6,A7,A9 |
| CASPT2/CC | 2.75 | 6.20 | 6.20 | 13 | 13 | 1 | A1,A4,A5,A7 |
| CASPT2+dMRCI | 3.02 | 10.60 | 10.60 | 11 | 11 | 0 | A1,A3,A4,A5,A6,A7 |
| MRCI+Q(DSS) | 4.12 | 8.90 | 8.90 | 8 | 8 | 5 | A1,A2,A3,A4,A5,A6,A7,A8,A9 |
| MRCI+Q(PC) | 4.49 | 9.70 | 9.70 | 8 | 8 | 7 | A1,A2,A3,A4,A5,A6,A7,A8,A9 |
| MRCI+Q(RDC) | 8.04 | 18.20 | 18.20 | 8 | 8 | 8 | A1,A2,A3,A4,A5,A6,A7,A8,A9 |
| MRCI+Q(DC) | 9.61 | 21.40 | 21.40 | 8 | 8 | 8 | A1,A2,A3,A4,A5,A6,A7,A8,A9 |
| MP2 | 5.99 | 14.00 | 14.00 | 8 | 8 | 5 | A1,A2,A3,A4,A5,A6,A7,A8,A9 |

## Exact-spectrum QPE emulation (1000 repetitions per decision)

| id | b_Q | P(certified) | P(floor-limited) | P(unresolved) | P(wrong vs exact CAS) | P(wrong vs FCI) | mean rounds | mean adaptive/uniform cost | λ_A, λ_B (Ha) | uniform walk queries per shot (both states) |
|---|---|---|---|---|---|---|---|---|---|---|
| D01 | 5.31 | 0.994 | 0.006 | 0.000 | 0.003 | 0.003 | 4.03 | 3.15 | 113.1, 114.9 | 2.25e+05 |
| D02 | 5.31 | 1.000 | 0.000 | 0.000 | 0.001 | 0.001 | 1.75 | 0.46 | 81.3, 77.9 | 1.57e+05 |
| D03 | 5.31 | 1.000 | 0.000 | 0.000 | 0.002 | 0.002 | 1.11 | 0.22 | 125.0, 130.7 | 2.52e+05 |
| D04 | 5.31 | 1.000 | 0.000 | 0.000 | 0.001 | 0.001 | 1.99 | 0.57 | 87.2, 85.4 | 1.70e+05 |
| D05 | 4.97 | 1.000 | 0.000 | 0.000 | 0.005 | 0.005 | 2.61 | 1.00 | 113.1, 105.9 | 2.16e+05 |
| D06 | 5.31 | 0.024 | 0.976 | 0.000 | 0.015 | 0.015 | 3.24 | 1.62 | 125.0, 115.1 | 2.37e+05 |
| D07 | 5.31 | 1.000 | 0.000 | 0.000 | 0.007 | 0.007 | 2.93 | 1.29 | 104.5, 91.0 | 1.93e+05 |
| D08 | 4.97 | 1.000 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 | 0.18 | 87.5, 87.5 | 1.73e+05 |
| D09 | 5.31 | 1.000 | 0.000 | 0.000 | 0.001 | 0.001 | 1.03 | 0.19 | 70.7, 69.5 | 1.38e+05 |
| D10 | 5.31 | 1.000 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 | 0.18 | 57.8, 59.5 | 1.16e+05 |
| D11 | 5.31 | 0.960 | 0.025 | 0.015 | 0.007 | 0.007 | 6.39 | 17.79 | 176.4, 189.5 | 3.61e+05 |
| D12 | 5.31 | 1.000 | 0.000 | 0.000 | 0.002 | 0.002 | 1.77 | 0.46 | 176.4, 190.6 | 3.62e+05 |
| D13 | 5.31 | 1.000 | 0.000 | 0.000 | 0.000 | 0.000 | 2.56 | 0.96 | 189.5, 190.6 | 3.75e+05 |
| D14 | 5.31 | 0.023 | 0.977 | 0.000 | 0.012 | 0.012 | 3.88 | 2.60 | 151.1, 152.2 | 2.99e+05 |
| D15 | 5.31 | 0.017 | 0.983 | 0.000 | 0.010 | 0.007 | 3.19 | 1.54 | 109.6, 111.9 | 2.18e+05 |
| D16 | 5.31 | 0.022 | 0.978 | 0.000 | 0.013 | 0.009 | 3.17 | 1.51 | 222.4, 232.9 | 4.49e+05 |
| D17 | 5.31 | 0.023 | 0.977 | 0.000 | 0.014 | 0.014 | 3.42 | 1.88 | 225.1, 227.6 | 4.46e+05 |
| D18 | 5.31 | 1.000 | 0.000 | 0.000 | 0.002 | 0.002 | 2.06 | 0.60 | 246.7, 289.3 | 5.28e+05 |
| D19 | 5.31 | 0.999 | 0.001 | 0.000 | 0.003 | 0.003 | 3.13 | 1.52 | 184.2, 180.2 | 3.59e+05 |
| D20 | 5.31 | 0.060 | 0.940 | 0.000 | 0.006 | 0.006 | 5.63 | 10.43 | 112.5, 114.9 | 2.24e+05 |
