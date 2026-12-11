#!/usr/bin/env python
"""Tables and the three-panel finite-shot figure used only by the final manuscript in ../QGD_Delta_Manuscript/.

Reads results/stage2/stage2_supplementary.json (scripts/extract_stage2_supplementary.py) and the existing package
result files. No scientific number is typed by hand.

usage (from QGD_Delta_Reproducibility/):  python scripts/generate_manuscript_supplement.py
output: tables/table4b_stage2_instability.md/.csv, tables/table5c_finite_shot_setupC.md/.csv,
        tables/table6c_lowdata.md/.csv, tables/table6d_strata.md/.csv,
        figures/fig5_finite_shot_three_setups.png/.pdf
"""
import os

import _bootstrap  # noqa: F401
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from utilities import FIGURES, RESULTS, TABLES, load_json

J = lambda *p: load_json(os.path.join(RESULTS, *p))  # noqa: E731
SUP = J("stage2", "stage2_supplementary.json")
S2 = J("stage2", "stage2_summary.json")
FA = J("finite_shot", "finite_shot_setupA.json")
FB = J("finite_shot", "finite_shot_setupB.json")
MR = J("main_results", "main_results.json")
B0 = MR["models"]["B0"]["GFN2-xTB"]["n_cert"]
NOISELESS = FB["noiseless_same_code_path"]
ARM = {"MSE": "validation-loss (MSE-CV; primary)", "PD": "decision-aligned (PD-CV; secondary)"}
REPN = {"Q": "QGD-Δ (Q)", "C11+Q": "C11 ⊕ Q", "MF": "Mean-field (MF)", "C11": "C11", "U0": "U0", "ND24": "ND24"}


def ci(c, nd=0):
    return f"[{c[0]:.{nd}f}, {c[1]:.{nd}f}]".replace("[-", "[−").replace(", -", ", −")


def sgn(x, nd=1):
    return f"{x:+.{nd}f}".replace("-", "−")


def p(x):
    return f"{x:.2g}" if x < 1e-3 else f"{x:.3f}"


def write(df, name, title, notes):
    df.to_csv(os.path.join(TABLES, name + ".csv"), index=False)
    with open(os.path.join(TABLES, name + ".md"), "w") as f:
        f.write(f"**{title}**\n\n{df.to_markdown(index=False)}\n\n{notes}\n")


# ---------------------------------------------------------------- Table 4b: instability diagnostics (QGD-Δ)
I = SUP["instability_Q"]
t4b = pd.DataFrame([
    ("D1 hyper-parameter fixing", "SD(fixed modal hp) / SD(validation-loss selection)",
     f"{I['D1_sd_fix_over_sd_mse']['ratio']:.2f} {ci(I['D1_sd_fix_over_sd_mse']['ci95'], 2)}", "fixing the selected hyper-parameters barely reduces between-draw SD"),
    ("D2 ridge sensitivity (diagnostic only)", "range of test certificates over the 6 λ values at the selected m (mean over draws)",
     f"{I['D2_lambda_profile_range']['mean']:.0f} (min {I['D2_lambda_profile_range']['min']:.0f}, max {I['D2_lambda_profile_range']['max']:.0f})",
     "certification is very sensitive to the ridge level; never used for selection"),
    ("D3 calibration-sample size", "within-draw SD (500 CAL-graph bootstraps) vs across-draw SD",
     f"{I['D3_calibration']['within_sd']:.1f} vs {I['D3_calibration']['across_sd']:.1f}", "calibration-quantile variance is at least as large as training-draw variance"),
    ("H6 decision-aligned selection", "SD(PD-CV) / SD(MSE-CV); mean change PD − MSE",
     f"{I['H6_sd_pd_over_sd_mse']['ratio']:.2f} {ci(I['H6_sd_pd_over_sd_mse']['ci95'], 2)}; "
     f"{sgn(I['H6_sd_pd_over_sd_mse']['mean_change_pd_minus_mse'])} {ci(I['H6_sd_pd_over_sd_mse']['ci95_mean_change'], 1)}",
     "a property of the selection rule, applied identically to every representation"),
], columns=["Diagnostic (Stage-2 protocol §8)", "Quantity", "QGD-Δ value [95% CI]", "Reading"])
write(t4b, "table4b_stage2_instability", "Table 4b. Stage-2 instability diagnostics for QGD-Δ (pre-specified).",
      "Source: results/stage2/stage2_supplementary.json (instability_Q), re-derived from analysis/STAGE2/results/s2_summary.json.")

# ---------------------------------------------------------------- Table 5c: setup C (Stage-2 FS2)
rows = []
for arm in ("MSE", "PD"):
    for rep in ("Q", "C11+Q"):
        s = SUP["FS2"][f"{arm}_{rep}"]
        rows.append((REPN[rep], ARM[arm], 1000, s["shot_cert"]["n"], f"{s['noiseless']['mean']:.1f}",
                     f"{s['shot_cert']['mean']:.1f} ± {s['shot_cert']['sd']:.1f}", f"{s['shot_cert']['min']:.0f}–{s['shot_cert']['max']:.0f}",
                     f"{s['wrong_total']} ({100 * s['wrong_rate']:.1f}%)", f"{s['coverage_mean']:.3f}", f"{s['n_below_B0']}/{s['shot_cert']['n']}"))
t5c = pd.DataFrame(rows, columns=["Model", "Selection criterion", "Shots per time point", "Training draws (1 realisation each)",
                                  "Noiseless mean (same draws)", "Certificates mean ± SD", "Range", "Wrong certificates (pooled rate)",
                                  "Mean graph coverage", "Draws below B0 (287)"])
c = SUP["FS2"]
notes5c = ("Setup C is the pre-specified Stage-2 experiment FS2: for each of the 20 training draws, that draw's model trained on EXACT "
           f"features is deployed on one 1,000-shot realisation (seed policy: {SUP['FS2']['seed_policy']}). It is reported separately from "
           "setups A and B and never pooled with them. Recorded paired contrasts (Holm over four tests): Q(shot) − C11 "
           f"{sgn(c['MSE_Q(shot)-C11']['mean'])} {ci(c['MSE_Q(shot)-C11']['ci95'], 1)} (validation-loss) and "
           f"{sgn(c['PD_Q(shot)-C11']['mean'])} {ci(c['PD_Q(shot)-C11']['ci95'], 1)} (decision-aligned), both negative. "
           "Source: results/stage2/stage2_supplementary.json (FS2), re-derived from analysis/STAGE2/results/main/d*_Q.json and d*_C11+Q.json.")
write(t5c, "table5c_finite_shot_setupC", "Table 5c. Finite-shot setup C: per-training-draw deployment on shot-estimated features (Stage-2 FS2).", notes5c)

# ---------------------------------------------------------------- Table 6c: low-data regime
rows = []
for n in ("800", "2000", "4000"):
    for arm in ("MSE", "PD"):
        r = SUP["lowdata"][n][arm]
        rows.append((f"{int(n):,}", "validation-loss" if arm == "MSE" else "decision-aligned",
                     f"{r['Q']['cert']['mean']:.1f} ({r['Q']['cert']['sd']:.0f})", f"{r['MF']['cert']['mean']:.1f} ({r['MF']['cert']['sd']:.0f})",
                     f"{r['C11']['cert']['mean']:.1f} ({r['C11']['cert']['sd']:.0f})",
                     f"{sgn(r['Q-MF']['mean'])} {ci(r['Q-MF']['ci95'])}; p_Holm {p(r['Q-MF']['p_holm'])}; {r['Q-MF']['decision']}",
                     f"{sgn(r['Q-C11']['mean'])} {ci(r['Q-C11']['ci95'])}; p_Holm {p(r['Q-C11']['p_holm'])}; {r['Q-C11']['decision']}"))
t6c = pd.DataFrame(rows, columns=["Training molecules n", "Selection", "QGD-Δ mean (SD)", "Mean-field mean (SD)", "C11 mean (SD)",
                                  "Q − MF [95% CI]", "Q − C11 [95% CI]"])
write(t6c, "table6c_lowdata", "Table 6c. Low-data regime (Stage-2 E6, pre-specified; 20 nested subsets per size).",
      "Pre-specified criterion for a quantum-specific low-data benefit: Q − C11 and Q − MF both supported at ≥ 2 of 3 sizes. "
      f"Recorded Stage-2 status reasons: \"{SUP['status']['reasons'][1]}\". Q − MF is never supported. "
      "Source: results/stage2/stage2_supplementary.json (lowdata), re-derived from analysis/STAGE2/results/lowdata/.")

# ---------------------------------------------------------------- Table 6d: molecular strata
rows = []
names = {"CH": "CH only", "CHN": "CHN", "CHO": "CHO", "CHNO": "CHNO", "F": "F-containing"}
for s, v in SUP["strata"].items():
    m = v["mean_cert"]
    rows.append((names[s], v["n_pairs"], f"{m['Q']:.1f} / {m['MF']:.1f} / {m['C11']:.1f} / {m['C11+Q']:.1f}",
                 f"{sgn(v['Q-MF']['mean'], 2)} {ci(v['Q-MF']['ci95'], 1)}; p_Holm {p(v['Q-MF']['p_holm'])}",
                 f"{sgn(v['Q-C11']['mean'], 2)}; p_Holm {p(v['Q-C11']['p_holm'])}",
                 f"{sgn(v['C11+Q-C11']['mean'], 2)}; p_Holm {p(v['C11+Q-C11']['p_holm'])}",
                 "no" if not any(v[k]["supported"] for k in ("Q-MF", "Q-C11", "C11+Q-C11")) else "yes"))
t6d = pd.DataFrame(rows, columns=["Stratum (formula elements)", "TEST pairs", "Mean certificates Q / MF / C11 / C11⊕Q",
                                  "Q − MF [95% CI]", "Q − C11", "C11⊕Q − C11", "Supported regime"])
write(t6d, "table6d_strata", "Table 6d. Molecular-class strata (Stage-2 E7, pre-specified; validation-loss selection, 20 draws).",
      "A stratum counts as supported only if the contrast is Holm-significant (15 tests), its mean is ≥ max(5, 5% of the comparator) and its CI "
      "excludes 0. Q − MF is negative in point estimate in every stratum; no stratum is supported. "
      "Source: results/stage2/stage2_supplementary.json (strata) = analysis/STAGE2/results/s2_summary.json (strata).")

# ---------------------------------------------------------------- Figure 5 (three separate setups)
plt.rcParams.update({"font.size": 9, "font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})
fig, axs = plt.subplots(1, 3, figsize=(10.2, 3.2), sharey=True)
ax = axs[0]
ya = np.array(FA["per_run_cert"])
ax.scatter(np.arange(len(ya)), ya, c="#e07b39", s=18, zorder=3)
ax.axhline(FA["mean"], color="#e07b39", lw=0.8)
ax.set_title(f"a  Setup A: trained AND deployed on\n{FA['shots']:,}-shot features; {FA['n_realisations']} seeded runs:\n"
             f"{FA['mean']:.1f} ± {FA['sd']:.1f}", fontsize=7.5, loc="left")
ax.set_xlabel("seeded realisation"); ax.set_ylabel("certified pairs")
ax = axs[1]
for shots, col in (("1000", "#c62828"), ("10000", "#8e24aa")):
    s = FB["by_shots"][shots]
    y = np.array(s["per_run_cert"])
    ax.scatter(np.arange(len(y)), y, c=col, s=18, zorder=3,
               label=f"{int(shots):,} shots: {round(s['mean'], 2):g} ± {s['sd']:.1f} ({100 * s['wrong_rate']:.1f}% wrong)")
ax.set_title("b  Setup B: frozen model trained on EXACT\nfeatures, deployed on shot features\n(seeded realisations)", fontsize=7.5, loc="left")
ax.set_xlabel("seeded realisation"); ax.legend(fontsize=6.3, frameon=False, loc="center right")
ax = axs[2]
for k, (arm, col) in enumerate((("MSE", "#00838f"), ("PD", "#6a1b9a"))):
    s = SUP["FS2"][f"{arm}_Q"]
    y = np.array(s["per_draw_shot"])
    ax.scatter(np.arange(len(y)) + 0.15 * k, y, c=col, s=18, zorder=3,
               label=f"{'validation-loss' if arm == 'MSE' else 'decision-aligned'}: {s['shot_cert']['mean']:.1f} ± {s['shot_cert']['sd']:.1f} "
                     f"({100 * s['wrong_rate']:.1f}% wrong)")
ax.set_title("c  Setup C: each training draw's EXACT-\nfeature QGD-Δ model, one 1,000-shot\nrealisation per draw (Stage-2 FS2)", fontsize=7.5, loc="left")
ax.set_xlabel("training draw"); ax.legend(fontsize=6.3, frameon=False, loc="center right")
for ax in axs:
    ax.axhline(NOISELESS, color="k", ls=":", lw=0.8); ax.text(0, NOISELESS + 5, "noiseless frozen QGD-Δ", fontsize=6.3)
    ax.axhline(B0, color="#607d8b", ls="--", lw=0.8); ax.text(0, B0 + 5, f"B0 = {B0}", fontsize=6.3, color="#607d8b")
    ax.set_ylim(0, NOISELESS * 1.12)
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(FIGURES, f"fig5_finite_shot_three_setups.{ext}"), dpi=300, bbox_inches="tight")
plt.close(fig)
print("written: table4b, table5c, table6c, table6d, fig5_finite_shot_three_setups")
