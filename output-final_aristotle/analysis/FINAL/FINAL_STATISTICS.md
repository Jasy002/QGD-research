# FINAL_STATISTICS — tests, intervals and power

Source: `results/final.json` → `power`, `x3A_metrics`; FINAL_TABLES §F2, §F11.

## 1. Prespecified test (unchanged from S2; FINAL_PROTOCOL §5)
* **Null hypothesis H0:** graph-level simultaneous coverage of the frozen GM bound on the external population is
  ≥ 0.95.
* **Alternative H1 (for power):** coverage = 0.90 (also reported: 0.93 and 0.85).
* **Test:** exact one-sided binomial test on the number of covered X3-A graphs; α = 0.05.
* **Sample size:** n = 16 formula graphs (72 edges). The target was **n ≥ 180**.
* **Critical region:** reject H0 if covered ≤ 13.
* **Observed:** 14 covered; p = 0.189; H0 **not rejected**.
* **95 % CI for graph coverage:** Clopper–Pearson [0.617, 0.984].
* **Achieved power:**
  * 0.211 at true coverage 0.90;
  * 0.097 at 0.93;
  * 0.439 at 0.85.
* **Minimum detectable coverage (power ≥ 0.8):** 0.751, so the minimum detectable deviation from 0.95 is 0.199.
* **n needed for power ≥ 0.8 at 0.90:** 169 (first n at which the non-monotone exact power reaches 0.8). The
  pre-registered target is 180.
* **Other samples:**
  * X3-P (10 graphs): power 0.070;
  * pooled X1-A ∪ X3-A (56 graphs, descriptive): power 0.326;
  * Stage-2 X1-A (40 graphs, frozen): 0.371.

**The power criterion X-P is FAILED.** The external data can only exclude a gross failure: coverage below about
0.75 would be detected with power 0.8. They **cannot** distinguish 0.95 from 0.90.

## 2. Interval methods (as pre-registered)
| quantity | method |
|---|---|
| graph coverage, share of graphs with a wrong certificate, FCR | Clopper–Pearson exact 95 % |
| edge coverage, median d/(2B) | graph-cluster percentile bootstrap, 2000 resamples, `default_rng(20260928+900)` |

Edges within a graph are dependent, so no edge-level binomial interval is reported. The edge-coverage interval
resamples graphs.

## 3. Confidence intervals, all methods (X3-A)
See FINAL_TABLES §F2.
* The CP intervals of all methods overlap heavily.
* No pairwise difference in graph coverage is statistically resolvable at n = 16. For example, GM [0.617, 0.984]
  vs BF [0.544, 0.960].

## 4. Subgroups
Every chemistry stratum has power ≤ 0.211 (FINAL_TABLES §F4). Stratum results are **descriptive** and
UNDERPOWERED.

## 5. What these statistics do and do not support
* **Support:** on this population, there is no evidence of coverage failure of the magnitude that n = 16 can
  detect. No false certificate occurred among 11 GM certificates (FCR upper 95 % bound 0.285).
* **Do not support:**
  * nominal 0.95 coverage on the external population;
  * any comparison of methods;
  * any subgroup claim;
  * any claim for populations other than PAH/PAF isomers with 16–35 heavy atoms.
