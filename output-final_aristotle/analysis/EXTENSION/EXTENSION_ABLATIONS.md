# EXTENSION_ABLATIONS (Part XVI)

One component at a time against the frozen baseline A. The rows follow the requested ablation matrix. Numbers come
from `EXTENSION_TABLES.md` Table 1. "Δcert" is the change in certificates relative to A; "Δgraph cov" is the change
in graph coverage.

| row | configuration | QM9T Δcert / Δgraph cov | X1A Δcert / Δcov | X3A Δcert / Δcov | X2ALL (post hoc) Δwrong | measurable benefit? | kept? |
|---|---|---|---|---|---|---|---|
| A | existing Certification Graph | 287 / 0.934 | 4 / 0.950 | 11 / 0.875 | 2 wrong | reference | yes (frozen) |
| B | + shift awareness: B_w (weighted) | −54 / +0.022 | −4 / +0.050 (vacuous) | −11 / +0.125 (vacuous) | −2 (vacuous) | no: coverage gains come only from abstaining on everything shifted | **removed** |
| B′ | + shift awareness: B_tv (ρ = 0.025) | −134 / +0.050 | −1 / 0 | −1 / 0 | 0 | no: X3A coverage unchanged | **removed** |
| C | + conditional calibration: C_comp | −44 / +0.028 | −3 / +0.025 | −4 / +0.063 | −2 (abstains, CH class) | no: CHO class coverage falls to 0.833 | **removed** |
| C′ | + conditional calibration: C_size | −97 / +0.039 | −4 / +0.050 (abstains) | −11 / +0.125 (abstains) | 0 | **yes, in distribution only**: size-band coverage 0.925–0.944 → 0.964–0.981 | **kept as optional variant** |
| D | + reference uncertainty: D_ref | −287 / +0.066 | −4 | −11 | −2 | no: bound is +∞ (15 pairs) | **removed** |
| D′ | D_emp (uncalibrated sensitivity) | −53 / +0.017 | −1 / 0 | 0 / 0 | 0 | not a guarantee | **excluded** |
| E | + failure-aware abstention: E_flag | −13 / +0.011 | 0 / 0 | −1 / 0 | **+2** | no: harms X2ALL | **removed** |
| E′ | E_sigma (calibration-only risk score) | −121 / +0.044 | −1 / 0 | −1 / 0 | 0 | no | **removed** |
| E″ | E_support (hard applicability domain) | −34 / +0.011 | −4 (abstains) | −11 (abstains) | −2 (abstains) | no external certificates | **removed** |
| F | + decision-aware cost optimisation: F_bf | −102 / +0.028 | +3 / −0.025 | 0 / −0.063 | −2 (abstains) | no: ≡ Bonferroni | **removed** |
| F′ | F_adapt (data-adaptive) | +194 / n.a. | +7 | +8 | −2 | invalid; +3 wrong on QM9T | **excluded** |
| G | full combination (B_w ∧ C_comp ∧ E_flag) | −137 / +0.055 | −4 (abstains) | −11 (abstains) | −2 (abstains) | not retained (< 2 surviving components) | **removed** |

## Reading

* Every "coverage improvement" outside QM9 is obtained by **abstaining on the entire shifted population** (B_w, C_size,
  E_support, G), or on whole composition classes (C_comp on CH). Such coverage is vacuous: a method that certifies
  nothing is trivially covered.
* In distribution, every valid component trades certificates for coverage along roughly the same frontier as a
  uniformly more conservative threshold (compare BF and B_tv). C_size is the only component that met its
  pre-registered benefit criterion. Its specific value is a formal per-size-band guarantee.
* The two components designed to address the known failure regimes fail. E_flag makes X2ALL worse, and D cannot be
  calibrated.
* Final retained configuration: **A** (frozen). **C′ = C_size** is kept only as an optional in-distribution variant
  for users who need size-stratified validity within the QM9 size range.
