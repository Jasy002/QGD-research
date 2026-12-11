# E1 pre-registered protocol — calibrated certification-graph edges (held-out validation)

Written and committed **before** any E1 statistic (edge bound, coverage, certification count, tightness ratio)
was computed. Before writing it, only the following were looked at: the E0 protocol, the E0 report and tables,
the E0 scripts, and molecule/formula *counts* per E0 split half (no bias, gap, or pair statistic). The git commit
of this file is the pre-registration time stamp. Every later deviation is listed in `E1_REPORT.md` as a deviation.

E0 stays frozen: nothing here changes an E0 threshold, rule, dataset or verdict.

## 0. Honest status of the data before E1

* The E0 **test half** of MultiXC-QM9 (75,670 molecules) and the E0 GMTKN55 test reactions were already used by
  E0 for descriptive statistics (plain q95 edge coverage, ratios of medians). No conformal, feature-dependent,
  certification-by-approximate-gap, or graph-level statistic has been computed on them. They are therefore
  **previously inspected, not pristine**. E1 treats them as the final test anyway (no E1 fitting touches them) and
  adds a stricter sensitivity set U (section 4) of test pairs whose molecules never appear in any E0 pair file.
* E0's decision-impact table used the **reference gap** `|E_i^ref − E_k^ref|` to decide certification. That quantity
  is not available at deployment. E1 certifies with the **approximate gap** only.

## 1. Target quantities (kcal/mol)

* `b_i = Ê_i − E_i^ref` (QM9: approximate minus reference atomization energy, AE positive; GMTKN55: published deviation).
* Composition correction (QM9, pre-specified, identical to the E0 post-hoc form, now fixed in advance):
  `f(x_i) = Σ_t c_t n_t(i)` with `n_t` = counts of C, H, N, O, F, single/double/triple/aromatic bonds, rings
  (no intercept); `c` fitted by least squares of `b` on TRAIN molecules only, per level.
  Corrected estimate `Ê'_i = Ê_i − f(x_i)` (deployable: needs structure only), corrected error `b'_i = b_i − f(x_i)`.
  QM9 primary analysis uses the corrected quantities; raw quantities are reported as the artifact comparison.
* `s_ij = |b'_i − b'_j|`, `δ̂_ij = Ê'_i − Ê'_j`, `Δ̂_ij = |δ̂_ij|`, true `δ_ij = E_i^ref − E_j^ref`.
* Certification of a pair by bound `D`: declare `sign(δ) = sign(δ̂)` iff `Δ̂ > D`. It is **correct** iff
  `sign(δ̂) = sign(δ)` and `δ ≠ 0` (reference ties certified count as wrong).

## 2. Data and levels

* **Primary: MultiXC-QM9 / G4(MP2)**, levels GFN2-xTB, PBE/SZ, PBE/DZP, B3LYP/TZP (the E0 primary levels).
  Secondary (descriptive): MP2/6-31G(d), CCSD(T)/6-31G(d) (components of the reference).
* **Secondary dataset: GMTKN55**, levels PBE-, TPSS-, B3LYP-, PBE0-, B2PLYP-D3(BJ); `Ê = ref + dev`.

## 3. Splits (seed 20260928 for all E1 randomness)

QM9 (unit = E0 scaffold group `group_key`: generic Bemis–Murcko scaffold, acyclic molecules grouped by formula):
* E0 calibration half → **TRAIN** / **CAL** by hashing `group_key` with the E1 seed (1/2 each).
  TRAIN: composition correction, the scale model `σ̂`. CAL: conformal quantiles and the envelope `B`.
* E0 test half → **TEST**. Never used for fitting, selection or tuning.
* Split G1 (primary) = the above. It is molecule-disjoint and scaffold-group-disjoint.
* Split G2 (formula-disjoint) = TEST pairs whose formula occurs in neither TRAIN nor CAL.
* Split G3 (random-pair baseline) = CAL and TEST type-P1 pairs pooled and re-split 1/2 at random at the pair level;
  calibrate on one half, evaluate on the other. Reported only to show the optimism of random splitting.
* LOFO: for each E0 family (element class × ring class) with ≥ 100 TEST P1 pairs, recalibrate on CAL without that
  family and evaluate on TEST pairs of that family (family = family of the anchor).

GMTKN55: E0 test reactions → TEST; E0 calibration reactions → TRAIN / CAL by hashing the item id (1/2 each).
Cluster unit = subset. Additionally LOSO: calibrate without the subset being evaluated.

## 4. Pairs

QM9, built separately inside TRAIN, CAL and TEST. Eligible anchor: molecule whose formula has ≥ 5 molecules in the
same portion. Anchors sampled without replacement: 6,000 (TRAIN), 6,000 (CAL), 10,000 (TEST); for G2, **every**
eligible TEST molecule of a TEST-only formula is an anchor. Per anchor:
* **P1 (edge candidates)**: the most Morgan-similar isomer (r=2, 2048 bit Tanimoto; ties → lowest index; identical
  canonical SMILES excluded). This is the certification-graph edge type and the primary population.
* **P2 (random isomer)**: uniform random isomer (control, and the "all pairs of a library" use case).
* **P3 (unrelated control)**: uniform random molecule of a different formula in the same portion.
Unordered duplicates are removed within type. Set **U** = TEST P1 pairs with both molecules absent from every E0
pair file.

GMTKN55: P1 = all unordered same-subset pairs (E0 groups A ∪ B); P3 = 20,000 random cross-subset pairs; built in
TRAIN, CAL, TEST separately.

## 5. Features allowed for `d_ij` (information-availability rule)

Only structure and approximate-level quantities. QM9: Morgan Tanimoto, heavy-atom count, |Δ rings|, |Δ aromatic
rings|, Σ |Δ bond-type counts|, |Δ rotatable bonds|, |Δ HBD| + |Δ HBA|, |Δ fsp3|, same-generic-scaffold flag.
GMTKN55: species Jaccard, shared-species flag, element-composition cosine, log(1+|Ê_i|)+log(1+|Ê_k|),
|log((|Ê_i|+0.1)/(|Ê_k|+0.1))|, log of summed gross atom counts. **Forbidden**: b, s, E^ref, the reference gap,
the E0 `scale_logratio` column (it uses reference values), any TEST outcome. The approximate gap `Δ̂` is **not** a
feature of `d` (to keep edge construction separate from the certification decision).

## 6. Methods (α = 0.05 primary; each pair type calibrated separately)

* **M0 independent**: `B` = conformal (1−α/2) quantile of `|b'|` over CAL molecules
  (rank ⌈(n+1)(1−α/2)⌉); bound `2B` (pair coverage ≥ 1−α by a union bound under molecule exchangeability).
  Sensitivity: E0-style `B` = plain q99 of `|b'|`.
* **M1 plain percentile**: `d` = numpy linear-interpolated 0.95 quantile of CAL `s` (empirical, no guarantee claimed).
* **M2 normalized split-conformal (proposed)**: `σ̂(x) = exp(θᵀφ(x))`, θ by least squares of `log(s + 0.1)` on the
  section-5 features over TRAIN pairs of the same type; scores `r = s/σ̂(x)` on CAL; `q̂` = ⌈(n+1)(1−α)⌉-th smallest;
  `d_ij = σ̂(x_ij) · q̂`. Guarantee claimed only under exchangeability of CAL and TEST pairs (marginal).
* **M3 Mondrian by similarity bin** (secondary): M2 scores calibrated separately in Tanimoto bins
  [0, 0.35), [0.35, 0.55), [0.55, 1].
* Tradeoff grid (descriptive): α ∈ {0.01, 0.02, 0.05, 0.10, 0.20}.

## 7. Statistics

* Coverage `Ĉ` on TEST; 95 % CIs: (i) Clopper–Pearson (iid, for comparison only), (ii) cluster bootstrap over
  formulas (QM9) / subsets (GMTKN55), 2,000 resamples, percentile. Design effect and effective n reported.
* Tightness `R = d/(2B)`: median, mean, quartiles, q90, fractions < 1, 0.75, 0.5 (descriptive).
* Certifications: count certified by 2B, by d, **new** (`d < Δ̂ ≤ 2B`); wrong counts; false-certification rate (FCR)
  among certified and among new, with cluster-bootstrap CIs.
* Similarity-stratified coverage and FCR (conditional, descriptive).
* Graph level (QM9 TEST): for every formula with ≥ 2 TEST P1 edges, graph `G_g` = those edges. Report the fraction of
  graphs with any violated edge and with any wrong certification, (a) per-edge α, (b) Bonferroni α/M_g per graph.
  Cycle check of the certified relation in every graph.
* Composition artifact: all QM9 statistics raw vs corrected; ratio median d(P1)/median d(P2).
* Adversarial: TEST P1 pairs with Tanimoto ≥ 0.55 and `d` below the median `d`; violation rate and the 15 largest
  `s/d` listed with SMILES (descriptive).
* Reference uncertainty: fraction of new certifications with `|δ| < 1.0` kcal/mol (below G4(MP2) resolution).
* Distribution shift: CAL vs TEST standardized mean differences of features, family shares, heavy-atom shares.
* Power: exact binomial power to reject coverage 0.95 in favour of 0.90 / 0.85 at the effective n.

## 8. Pre-registered E1 criteria (QM9, P1, corrected, α = 0.05, M2; majority = ≥ 3 of 4 primary levels)

| id | criterion | holds if |
|---|---|---|
| E1-A validity | held-out coverage | cluster-CI upper ≥ 0.95 and cluster-CI lower ≥ 0.92 on a majority |
| E1-B leakage | no leakage | automated split/feature assertions in the script all pass |
| E1-C tightness | median `d/(2B)` | ≤ 0.6 on a majority |
| E1-D gain | new certifications | fraction of TEST P1 pairs with `d < Δ̂ ≤ 2B` ≥ 0.05 on a majority |
| E1-E safety | FCR among M2 certifications | point ≤ 0.05 and cluster-CI upper ≤ 0.10 on a majority |
| E1-F generalization | G2 and LOFO | G2 (≥ 200 pairs) coverage ≥ 0.90 on a majority, and LOFO coverage ≥ 0.85 in every eligible family on a majority; G2 with < 200 pairs = NOT ESTABLISHED = fail |
| E1-G artifact | beyond composition | median d(P1) < 0.85 · median d(P2) on a majority (P2 calibrated the same way) |
| E1-H graph | graph-wide | Bonferroni graphs: fraction with any violated edge ≤ 0.05, and Bonferroni still gives new certifications for ≥ 0.02 of TEST P1 pairs, on a majority |
| E1-I reproducibility | rerun | a second full run gives a byte-identical result JSON |

GMTKN55 secondary (majority 4 of 5): M2 coverage ≥ 0.90, median `d/(2B)` ≤ 0.6, new-certification fraction ≥ 0.05,
FCR ≤ 0.05. Its failure triggers kill switch K13 (dataset-specific) and forbids decision E.

## 9. Decision mapping (applied in this order)

1. E1-A, E1-C or E1-D fails, or E1-B/E1-I fails → **ABANDON** (B/I failure: E1 evidence void).
2. E1-E, E1-F or E1-G fails → **REFORMULATE**.
3. E1-H fails → **CONTINUE — STATISTICAL THEORY**.
4. GMTKN55 secondary fails → **CONTINUE — EMPIRICAL VALIDATION**.
5. Otherwise → **CONTINUE — FULL CERTIFICATION GRAPH**.

## 10. Test-set discipline

The pipeline is developed in `--dev` mode, in which TEST is replaced by a random half of CAL groups and TEST is not
read. The final mode is run once; every further run of the final mode is logged in `results/run_log.txt` and in the
report (section W).
