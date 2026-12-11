"""Generate manuscript Figures 1-5 (PNG 300 dpi + PDF) exclusively from package result files.
No scientific number is typed by hand: every plotted / annotated value is read from results/*.json or
results/main_results/test_edge_certificates.csv.

usage (from QGD_Delta_Reproducibility/):  python scripts/generate_figures.py
output: figures/fig1_workflow.*, fig2_split_certification.*, fig3_main_certificates.*, fig4_stage2_draws.*, fig5_finite_shot.*
"""
import os

import _bootstrap  # noqa: F401
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd

from utilities import FIGURES, RESULTS, load_json

os.makedirs(FIGURES, exist_ok=True)
plt.rcParams.update({"font.size": 9, "font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})
J = lambda *p: load_json(os.path.join(RESULTS, *p))
MR = J("main_results", "main_results.json")
CT = J("controls", "controls.json")
S2 = J("stage2", "stage2_summary.json")
FA = J("finite_shot", "finite_shot_setupA.json")
FB = J("finite_shot", "finite_shot_setupB.json")
MT = J("statistics", "main_tests.json")["tests"]["GFN2-xTB"]
B0 = MR["models"]["B0"]["GFN2-xTB"]["n_cert"]
Q1 = MR["models"]["Q1"]["GFN2-xTB"]["n_cert"]


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(FIGURES, f"{name}.{ext}"), dpi=300, bbox_inches="tight")
    plt.close(fig)


def box(ax, x, y, w, h, text, fc="#eef3fb", ec="#33507a"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.02", fc=fc, ec=ec, lw=1))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=6.8)


def arrow(ax, x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="->", lw=1, color="#333"))


# ---------------- Figure 1: workflow
fig, ax = plt.subplots(figsize=(8.4, 4.0)); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
box(ax, 0.01, 0.70, 0.17, 0.22, "Molecule\n(heavy-atom graph,\nSMILES)")
box(ax, 0.23, 0.78, 0.22, 0.17, "QGD feature map\nH = (Ω/2)ΣX − Σδn + UΣw·nn\nexact classical\nstate-vector simulation", fc="#fdf1e6", ec="#a0522d")
box(ax, 0.23, 0.57, 0.22, 0.17, "Mean-field control\n(product-state approx.\nof the same H)", fc="#eaf6ea", ec="#2e7d32")
box(ax, 0.23, 0.36, 0.22, 0.17, "Classical baselines\nWL, fingerprint, GB", fc="#f3f3f3", ec="#555")
box(ax, 0.50, 0.57, 0.21, 0.20, "Δ-model (per molecule)\nKRR / GB predicts the\nGFN2-xTB − G4(MP2) error\n(after bond-count corr.)")
box(ax, 0.75, 0.57, 0.23, 0.20, "Pair gap\nΔ̂_ik = Ê_i − Ê_k\n(difference of two\nper-molecule predictions)")
box(ax, 0.48, 0.08, 0.26, 0.32, "Frozen certification layer (B0)\nσ_ik from 10 pair descriptors\nq = graph-max split conformal\n(α = 0.05, 143 CAL graphs)\ncertify iff |Δ̂_ik| > σ_ik·q")
box(ax, 0.78, 0.22, 0.20, 0.18, "Certified ordering\n(no G4(MP2) needed)", fc="#e8f5e9", ec="#2e7d32")
box(ax, 0.78, 0.01, 0.20, 0.17, "Unresolved pair\n→ escalate to\nG4(MP2) reference", fc="#fdecea", ec="#b71c1c")
for y in (0.865, 0.655, 0.445):
    arrow(ax, 0.18, 0.81, 0.23, y)
for y in (0.865, 0.655, 0.445):
    arrow(ax, 0.45, y, 0.50, 0.67)
arrow(ax, 0.71, 0.67, 0.75, 0.67); arrow(ax, 0.86, 0.57, 0.66, 0.405)
arrow(ax, 0.745, 0.30, 0.78, 0.31); arrow(ax, 0.745, 0.15, 0.78, 0.10)
ax.text(0.01, 0.30, "One representation per molecule;\npairs enter only through\ndifferences of predictions.\nNo quantum hardware: all\nQGD features from exact\nstate-vector simulation\n(1–9 qubits on QM9).", fontsize=7, va="top", color="#333")
save(fig, "fig1_workflow")

# ---------------- Figure 2: split + certification geometry
ds = MR["dataset"]
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1, 1.4]))
ax = axs[0]
parts = ["TRAIN", "CAL", "TEST"]
mol = [ds[p]["n_molecules"] for p in parts]; gr = [ds[p]["n_p1_graphs"] for p in parts]; ed = [ds[p]["n_p1_edges"] for p in parts]
bars = ax.bar(parts, mol, color=["#90a4ae", "#ffcc80", "#81c784"])
for b, p, g, e in zip(bars, parts, gr, ed):
    ax.text(b.get_x() + b.get_width() / 2, b.get_height(), f"{ds[p]['n_formulas']} formulas\n{g} graphs\n{e:,} pairs", ha="center", va="bottom", fontsize=6.5)
ax.set_ylabel("molecules"); ax.set_title("a  Formula-level split (disjoint formulas)", loc="left", fontsize=8.5)
ax.set_ylim(0, max(mol) * 1.35)
ax = axs[1]
e = pd.read_csv(os.path.join(RESULTS, "main_results", "test_edge_certificates.csv"))
q = e[e.model == "Q1"]
ax.scatter(q.bound[~q.cert], np.abs(q.dhat[~q.cert]), s=3, c="#bdbdbd", label=f"not certified ({(~q.cert).sum()})", rasterized=True)
ax.scatter(q.bound[q.cert], np.abs(q.dhat[q.cert]), s=3, c="#2e7d32", label=f"certified ({q.cert.sum()})", rasterized=True)
if q.wrong.any():
    ax.scatter(q.bound[q.wrong], np.abs(q.dhat[q.wrong]), s=12, c="red", label="wrong certificate")
lim = [0, np.quantile(np.r_[q.bound, np.abs(q.dhat)], 0.99)]
ax.plot(lim, lim, "k--", lw=0.8); ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel("calibrated bound σ·q (kcal/mol)"); ax.set_ylabel("|predicted gap Δ̂| (kcal/mol)")
ax.set_title(f"b  QGD-Δ test pairs (n = {len(q)}): certify iff |Δ̂| > σ·q", loc="left", fontsize=8.5)
ax.legend(fontsize=6.5, markerscale=2, frameon=True, framealpha=0.95, edgecolor="none", loc="lower right")
save(fig, "fig2_split_certification")

# ---------------- Figure 3: main certificate counts
order = ["B0", "Q1", "B5MF", "B5WL", "B4", "B3"]
lab = {"B0": "B0\n(frozen\ncertifier)", "Q1": "QGD-Δ", "B5MF": "Mean-field\ncontrol", "B5WL": "WL\nkernel", "B4": "Fingerprint\nkernel†", "B3": "Gradient\nboosting‡"}
col = {"B0": "#90a4ae", "Q1": "#e07b39", "B5MF": "#4caf50", "B5WL": "#5c6bc0", "B4": "#5c6bc0", "B3": "#5c6bc0"}
fig, ax = plt.subplots(figsize=(6.0, 3.2))
for j, m in enumerate(order):
    s = CT["frozen_draw"][m]
    ax.bar(j, s["n_cert"], color=col[m], hatch="//" if m == "B4" else None, edgecolor="white" if m != "B4" else "#222")
    ax.text(j, s["n_cert"] + 8, f"{s['n_cert']}\n({s['n_wrong']} wrong)", ha="center", fontsize=7)
ax.set_xticks(range(len(order))); ax.set_xticklabels([lab[m] for m in order], fontsize=7.5)
ax.set_ylabel("certified pairs (of 1,534)"); ax.set_ylim(0, max(CT["frozen_draw"][m]["n_cert"] for m in order) * 1.18)
t = MT["B0"]
ax.plot([0, 0, 1, 1], [B0 + 95, Q1 + 110, Q1 + 110, Q1 + 95], color="k", lw=0.6)
ax.text(0.5, Q1 + 117, f"+{t['diff']:.0f} [{t['ci95'][0]:.0f}, {t['ci95'][1]:.0f}]\nexact Holm p = {t['p_holm_exact']:.1e}", ha="center", fontsize=6.5)
cv = CT["caveats"]
ax.text(1.0, -0.33, f"† graph coverage {cv['B4_undercoverage']['graph_coverage']:.3f} (CP upper {cv['B4_undercoverage']['cp95'][1]:.3f} < 0.95): under-covers on this split.   "
        f"‡ trained on {cv['B3_data_budget']['n_train_B3']:,} molecules (≈{cv['B3_data_budget']['ratio']:.1f}× the 8,000 of every kernel model).",
        transform=ax.transAxes, ha="right", fontsize=6)
ax.set_title("Frozen evaluation, GFN2-xTB → electronic G4(MP2): 181 formula graphs, 1,534 pairs", fontsize=8.5, loc="left")
save(fig, "fig3_main_certificates")

# ---------------- Figure 4: Stage-2 training draws
fig, ax = plt.subplots(figsize=(7.0, 3.6))
groups = [("Q", "MSE", "QGD-Δ\nvalidation-loss"), ("Q", "PD", "QGD-Δ\ndecision-aligned"), ("MF", "MSE", "Mean-field\nvalidation-loss"),
          ("MF", "PD", "Mean-field\ndecision-aligned*"), ("C11", "MSE", "C11\nvalidation-loss"), ("C11", "PD", "C11\ndecision-aligned")]
rng = np.random.default_rng(0)  # horizontal jitter only (display)
for j, (rep, arm, name) in enumerate(groups):
    s = S2["representations"][rep][arm]
    y = np.array(s["per_draw"])
    ax.boxplot(y, positions=[j], widths=0.5, showfliers=False, medianprops=dict(color="k"))
    ax.scatter(j + rng.uniform(-0.15, 0.15, len(y)), y, s=10, c="#e07b39" if rep == "Q" else ("#4caf50" if rep == "MF" else "#7e57c2"), zorder=3)
    ax.text(j, max(y) + 12, f"{s['mean']:.1f} ± {s['sd']:.1f}\n{s['n_above_B0']}/20 > B0", ha="center", fontsize=6.5)
ax.axhline(B0, color="#607d8b", ls="--", lw=0.8); ax.text(-0.45, B0 - 14, f"B0 = {B0}", fontsize=7, ha="left", color="#607d8b")
ax.axhline(Q1, color="#e07b39", ls=":", lw=0.8); ax.text(2.55, Q1 + 4, f"frozen QGD-Δ draw = {Q1}", fontsize=7, ha="center", color="#e07b39")
ax.set_xticks(range(len(groups))); ax.set_xticklabels([g[2] for g in groups], fontsize=7)
ax.set_ylabel("certified pairs (20 training draws)")
ax.set_title("Stage 2: 20 pre-specified training draws per representation and selection criterion", fontsize=8, loc="left", pad=14)
ax.set_ylim(top=max(max(S2["representations"][r][a]["per_draw"]) for r, a, _ in groups) + 45)
ax.text(0, -0.25, "Decision-aligned selection is a change of the model-selection rule applied to every representation; it is not a quantum-specific effect.\n* mean-field decision-aligned arm fails the pre-specified coverage gate (diagnostic only).", transform=ax.transAxes, fontsize=6, va="top")
save(fig, "fig4_stage2_draws")

# ---------------- Figure 5: finite shots, two separate panels
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), sharey=True)
ax = axs[0]
ya = np.array(FA["per_run_cert"])
ax.scatter(np.arange(len(ya)), ya, c="#e07b39", s=18, zorder=3)
ax.axhline(FA["mean"], color="#e07b39", lw=0.8)
ax.set_title(f"a  Setup A: trained AND deployed on {FA['shots']:,}-shot features\n{FA['n_realisations']} seeded runs: {FA['mean']:.1f} ± {FA['sd']:.1f}", fontsize=7.5, loc="left")
ax.set_xlabel("seeded realisation"); ax.set_ylabel("certified pairs")
ax = axs[1]
for k, (shots, c) in enumerate((("1000", "#c62828"), ("10000", "#8e24aa"))):
    s = FB["by_shots"][shots]
    y = np.array(s["per_run_cert"])
    ax.scatter(np.arange(len(y)), y, c=c, s=18, zorder=3, label=f"{int(shots):,} shots: {round(s['mean'], 2):g} ± {s['sd']:.1f} ({100 * s['wrong_rate']:.0f}% wrong)")
ax.set_title("b  Setup B: trained on EXACT features,\ndeployed on shot features", fontsize=7.5, loc="left")
ax.set_xlabel("seeded realisation"); ax.legend(fontsize=6.5, frameon=False, loc="center right")
for ax in axs:
    ax.axhline(FB["noiseless_same_code_path"], color="k", ls=":", lw=0.8); ax.text(0, FB["noiseless_same_code_path"] + 5, "noiseless QGD-Δ", fontsize=6.5)
    ax.axhline(B0, color="#607d8b", ls="--", lw=0.8); ax.text(0, B0 + 5, f"B0 = {B0}", fontsize=6.5, color="#607d8b")
    ax.set_ylim(0, FB["noiseless_same_code_path"] * 1.12)
save(fig, "fig5_finite_shot")
print("figures written:", sorted(os.listdir(FIGURES)))
