# E0 pre-registered protocol (written and committed BEFORE any pairwise statistic was computed)

Status at the time of writing: the two data sources below were downloaded and their *format* was checked
(column names; that MultiXC-QM9 molecule indices and chemical formulas agree 1:1 with the QM9-G4(MP2) data
for all 133,055 MultiXC molecules; the HTML table layout of one GMTKN55 result page, PBE/ISO34, and the first
five rows of the MultiXC energy table were looked at while writing the parsers). No bias difference, pair,
similarity score, envelope, ratio or correlation had been computed. This file is committed to git before the
analysis script exists; the commit timestamp is the pre-registration record. Any later deviation is listed in
`E0_REPORT.md`, section R, as a deviation.

## 1. Hypothesis under test (H1) and what would falsify it

H1: for chemically similar items i, k evaluated at the same level m, the empirical differential bias
`|b_i,m - b_k,m|` is systematically and reproducibly much smaller than the independent envelope `2 B_m`,
and this is caused by similarity, not by composition, size or energy scale.

## 2. Data

| dataset | items | reference | levels |
|---|---|---|---|
| GMTKN55 (Goerigk et al. 2017), public web tables | 1,505 reaction / relative energies in 55 subsets, 5 categories | the benchmark values adopted by GMTKN55 (literature source per subset in `data/gmtkn55_reference.csv`) | 84 density functionals, each without dispersion and/or with D3(0), D3(BJ) (as published) |
| MultiXC-QM9 (Nandi, Vegge, Bhowmik 2023) atomization energies | 133,055 QM9 molecules | G4(MP2) of QM9-G4(MP2) (Kim, Park, Choi 2019), same B3LYP/6-31G(2df,p) geometries | 76 functionals x {SZ, DZP, TZP} Slater basis (ADF, post-SCF), GFN2-xTB |

Bias definitions (kcal/mol throughout; 1 eV = 23.0605 kcal/mol; 1 Eh = 627.5095 kcal/mol):
* GMTKN55: `b_i,m` = published deviation (result - reference) of reaction i for functional/variant m.
* MultiXC-QM9: the reference electronic atomization energy is `AE_ref = AE_G4MP2(0 K) + 0.9854 * ZPE`
  (G4(MP2) at 0 K contains the scaled B3LYP zero-point energy; adding it back gives an electronic,
  vibrationless reference comparable with the single-point DFT atomization energies).
  `b_i,m = AE_i,m - AE_i,ref` with AE taken positive (MultiXC stores it with a negative sign).
  Sensitivity: ZPE unscaled.

## 3. Primary fidelity levels (fixed now; all other levels are reported only as a descriptive sweep)

* GMTKN55: PBE-D3(BJ) (GGA), TPSS-D3(BJ) (meta-GGA), B3LYP-D3(BJ), PBE0-D3(BJ) (hybrids),
  B2PLYP-D3(BJ) (double hybrid). Sensitivity: the same five without dispersion correction.
* MultiXC-QM9: GFN2-xTB (semi-empirical), PBE/SZ, PBE/DZP (GGA, small and medium basis),
  B3LYP(VWN5)/TZP (hybrid, largest basis). Secondary (not decision-bearing): all 228 DFT columns; and, from
  the G4(MP2) data, MP2/6-31G(d) and CCSD(T)/6-31G(d) (flagged: these are components of the G4(MP2)
  reference, so their bias is partly its correction terms by construction).

## 4. Calibration / test split (leakage control)

* Seed 20260927 for everything.
* MultiXC-QM9: group molecules by generic Bemis-Murcko scaffold (acyclic molecules: by molecular formula);
  assign whole groups to calibration or test with probability 1/2. Envelopes `B_m`, edge bounds `d` and any
  composition correction are fitted on calibration molecules only; all reported pair statistics are on
  test-test pairs.
* GMTKN55: within every subset, reactions are split 1/2 calibration / 1/2 test. Additionally,
  leave-one-subset-out: `B_m` and `d` refitted without the subset being evaluated.

## 5. Envelopes (empirical, never called theorems)

* Global envelope `B_m` = 99th percentile of `|b_i,m|` over calibration items (sensitivity: q95, max).
* Local (family) envelope `B_m,f` = 99th percentile of `|b|` over calibration items in family f
  (max if fewer than 20 items). The pairwise independent bound with local envelopes is `B_m,f(i) + B_m,f(k)`.
* Families. GMTKN55: the subset. MultiXC-QM9: element class {CH, CHO, CHN, CHNO, F-containing} x ring class
  {acyclic, non-aromatic ring, aromatic}.
* `rho = |b_i - b_k| / (2 B_m)` (global) and `rho_loc = |b_i - b_k| / (B_m,f(i) + B_m,f(k))`.

## 6. Pair groups and similarity metrics

MultiXC-QM9 (4,000 random test anchors and, separately, 4,000 calibration anchors; neighbours searched within
the same half):
* Metrics: S1 Morgan (radius 2, 2048 bit) Tanimoto [primary]; S2 MACCS Tanimoto; S3 negative Euclidean
  distance in a standardized descriptor space (counts of C, N, O, F, H; rings; aromatic rings; rotatable
  bonds; HBD; HBA; fraction sp3; counts of single, double, triple, aromatic bonds).
* For each anchor and metric: A = nearest neighbour; B = uniform among similarity ranks 11-100;
  C = uniform among the least similar half; D = uniform random molecule. Pairs with identical canonical
  SMILES are dropped; unordered duplicate pairs are removed.
* Composition control (isomers): anchors whose formula has >= 10 isomers in the same half:
  A_iso = most S1-similar isomer; C_iso = least S1-similar isomer; D_iso = random isomer.

GMTKN55 (all unordered pairs of test reactions):
* A = same subset and at least one shared species; B = same subset, no shared species;
  C = same category, different subset; D = random pairs over all reactions (all pairs).
* Metrics: S1 the A/B/C/D hierarchy [primary]; S2 species-set Jaccard; S3 cosine similarity of the
  stoichiometry-weighted element-count vectors of the reactions (from the published geometries).
  Confound variable only: energy-scale ratio `|log(|ref_i| / |ref_k|)|`.
* Scale-matched control: D_scale = random pairs from different categories whose |ref| agree within 25%.

## 7. Statistics

Medians, means, IQR, q90, q95, q99 of `|Δb|`, `rho`, `rho_loc`; Spearman rank correlation of similarity with
`|Δb|`; effect size `R_A = median|Δb|_A / median|Δb|_D`; Cliff's delta A vs D. Confidence intervals: 95%
percentile bootstrap, 2,000 resamples, clustered by anchor (MultiXC) or by subset (GMTKN55).
Edge bound: `d_A` = q95 of `|Δb|` over calibration A pairs; held-out coverage = fraction of test A pairs with
`|Δb| <= d_A`; edge tightness `tau_g = d_A / (2 B_m)`, `tau_l` = median over test A pairs of
`d_A / (B_f(i) + B_f(k))`.

## 8. Outliers (rule fixed now)

Item-level: robust z = 0.6745 (b - median b)/MAD > 5 at the given level -> flagged. Pair-level:
`|Δb|` > Q3 + 3 IQR of the group-D distribution. Sensitivity analyses: all; minus flagged items;
minus flagged pairs; leave-one-family-out.

## 9. Decision rule (fixed now)

For each dataset, with majority = at least 3 of 4 (MultiXC) / 4 of 5 (GMTKN55) primary levels:

| id | criterion | "supports" if |
|---|---|---|
| S1 | global edge tightness | `tau_g <= 0.5` on a majority |
| S2 | similar vs random | upper 95% CI of `R_A` < 0.7 on a majority |
| S3 | held-out validity of the edge bound | coverage >= 0.90 on a majority |
| S4 | similarity trend | upper CI of Spearman(similarity, `|Δb|`) < 0 on a majority |
| S5 | metric robustness | point `R_A` < 0.7 for all three metrics (PBE-type primary level: PBE/DZP resp. PBE-D3(BJ)) |
| S6 | family robustness | `R_A` < 0.7 in >= 75% of families with >= 30 A pairs, and in every leave-one-family-out run |
| S7 | confound control | MultiXC: upper CI of `R_iso = median|Δb|(A_iso)/median|Δb|(D_iso)` < 0.85; GMTKN55: upper CI of `median|Δb|(A)/median|Δb|(D_scale)` < 0.85 (majority) |
| S8 | tightness against local envelopes | `tau_l <= 0.7` on a majority |

A dataset **fails** if (a) `tau_g >= 0.7` on a majority, or (b) lower CI of `R_A` >= 0.85 on a majority, or
(c) the S7 ratio has CI containing 1 on a majority.

* **PASS**: both datasets satisfy S1-S8.
* **FAIL**: both datasets fail.
* **CONDITIONAL PASS**: anything else; the justified narrower claim is the set of criteria, datasets,
  families and levels that pass.

The 0.7 and 0.5 thresholds are pilot decision criteria inherited from Stage 4, not derived constants.

## 10. Decision-impact analysis (descriptive bridge to E1)

For test A pairs (and A_iso pairs) the hypothetical decision gap is the reference gap
`Δ = |μ_i - μ_k|` (reference values). Report the fraction certifiable under the independent bound
(`Δ > 2 B_m`, and `Δ > B_f(i) + B_f(k)`) and under the calibrated edge (`Δ > d_A`), and the fraction newly
certifiable (`d_A < Δ <= bound`), together with the fraction of those pairs whose edge is violated
(`|Δb| > d_A`) — i.e. the rate at which such a "certificate" would be wrong. These are not certification
guarantees.
