#!/usr/bin/env python3
"""
Build ICSTS 2026 QGD Poster (A0 portrait) — Conference quality.
Design:
- Full-width deep navy title banner
- Blue section-header bars with white text
- Three-column layout
- White/light-grey content backgrounds
- Restrained teal and muted gold accents
- Large typography (title 72pt, headings 34pt, body 24pt)
- Native vector workflow diagram
- Integrated manuscript figures
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# ---------------------------------------------------------------------------
# Canvas: A0 portrait = 841 x 1189 mm = 33.11 x 46.81 inches
# y range: 0 (bottom) to 1 (top)
# ---------------------------------------------------------------------------
MM_TO_IN = 1 / 25.4
A0_W = 841 * MM_TO_IN   # 33.1102 in
A0_H = 1189 * MM_TO_IN  # 46.8110 in

DPI = 100

fig = plt.figure(figsize=(A0_W, A0_H), dpi=DPI)
fig.patch.set_facecolor("white")

# ---------------------------------------------------------------------------
# Typography targets for A0 (pt)
# ---------------------------------------------------------------------------
S_TITLE   = 72   # main title (two lines)
S_AUTHOR  = 28   # author line
S_HEAD    = 34   # section headings
S_BODY    = 24   # body text
S_CAP     = 20   # figure captions
S_REF     = 16   # references / footer
S_WF      = 15   # workflow step text

# ---------------------------------------------------------------------------
# Color palette (deep navy, blue headers, restrained accents)
# ---------------------------------------------------------------------------
C_NAVY   = "#1a3a5c"   # title banner / headings
C_BLUE   = "#1565c0"   # section header bars
C_WHITE  = "#ffffff"
C_PANEL  = "#fbfcfd"   # content background
C_LINE   = "#b9c4cf"   # panel borders
C_QGD    = "#1b5e20"   # QGD-Δ accent (dark green)
C_CTRL   = "#7b1fa2"   # mean-field control (purple)
C_BASE   = "#5e97d6"   # classical baseline (blue)
C_B0     = "#9e9e9e"   # B0 neutral grey
C_GOLD   = "#e65100"   # muted gold accent
C_TEAL   = "#00838f"   # teal accent
C_INK    = "#222222"   # body text
C_GREY   = "#555555"   # secondary text

# Step colours for workflow
C_STEP_C = ["#c8d9e6", "#bbdef7", "#90caf9", "#81c784", "#aed581",
            "#ffe0b2", "#ce93d8", "#ba68c8"]
C_CTRLBG = "#e8ecee"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def T(x, y, text, size=S_BODY, weight="normal", color=C_INK,
      ha="left", va="center", style="normal"):
    ax.text(x, y, text, fontsize=size, fontweight=weight, color=color,
            ha=ha, va=va, style=style, transform=ax.transAxes)

def header_bar(x, y, w, text, size=S_HEAD, barcolor=C_BLUE):
    """Blue section header bar with white text. Returns y below header."""
    h = 0.036
    bar = FancyBboxPatch((x, y), w, h,
                         boxstyle="round,pad=0.002,rounding_size=0.005",
                         transform=ax.transAxes,
                         facecolor=barcolor, edgecolor="none")
    ax.add_patch(bar)
    T(x + 0.010, y + h/2, text, size=size, weight="bold", color=C_WHITE,
      ha="left", va="center")
    return y - h  # y just below header

def panel(x, y, w, h, fc=C_PANEL, ec=C_LINE, lw=1.5):
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle="round,pad=0.006,rounding_size=0.008",
                       transform=ax.transAxes,
                       facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(p)
    return p

def body_lines(x, y, text, w, size=S_BODY, color=C_INK, weight="normal",
               lh_factor=1.35):
    """Manually break text into lines for precise layout."""
    words = text.split()
    lines = []
    cur = ""
    max_chars = max(8, int(w * A0_W / (size * 0.0115)))
    for word in words:
        t = (cur + " " + word) if cur else word
        if len(t) <= max_chars:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    lh = size * lh_factor / 72 / A0_H
    for i, line in enumerate(lines):
        T(x, y - i * lh, line, size=size, color=color, weight=weight,
          ha="left", va="top")
    return y - len(lines) * lh  # y below text block

# ---------------------------------------------------------------------------
# Main axes
# ---------------------------------------------------------------------------
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

# ---------------------------------------------------------------------------
# HEADER — Full width navy banner
# ---------------------------------------------------------------------------
hdr_top = 1.0
hdr_h   = 0.105   # banner height (10.5%)
banner_y = hdr_top - hdr_h
banner = FancyBboxPatch((0, banner_y), 1.0, hdr_h,
                        boxstyle="round,pad=0,rounding_size=0",
                        transform=ax.transAxes,
                        facecolor=C_NAVY, edgecolor="none")
ax.add_patch(banner)

# Title (two lines)
T(0.5, banner_y + hdr_h - 0.032,
  "Quantum Graph-Dynamics $\\Delta$-Learning for Certified Isomer Energy Ordering:",
  size=S_TITLE, weight="bold", color=C_WHITE, ha="center", va="center")
T(0.5, banner_y + hdr_h - 0.068,
  "A Matched-Control Empirical Evaluation",
  size=S_TITLE, weight="bold", color=C_WHITE, ha="center", va="center")

# Author / conference line
T(0.5, banner_y + 0.022,
  "ICSTS 2026  $\\cdot$  Paper ID: CS-0033  $\\cdot$  [Author Name(s)]  $\\cdot$  [Affiliation(s)]  $\\cdot$  Corresponding author: [e-mail]",
  size=S_AUTHOR, color=C_WHITE, ha="center", va="center")

# ---------------------------------------------------------------------------
# THREE COLUMN LAYOUT
# ---------------------------------------------------------------------------
col_top = 0.865   # below author line
col_bottom = 0.055
col_h = col_top - col_bottom   # 0.810

c1_x, c1_w = 0.015, 0.300
c2_x, c2_w = 0.335, 0.330
c3_x, c3_w = 0.685, 0.300

# ========================================================================
# LEFT COLUMN — Research Foundation
# ========================================================================
x, w = c1_x, c1_w
cy = col_top

# --- Panel 1: Research Motivation & Problem ---
cy = header_bar(x, cy, w, "1. Research Motivation & Problem")
cy = cy - 0.010
mot_text = ("Many screening decisions in computational chemistry compare isomer energies: "
            "which is lower, hence which should be carried forward. High-accuracy "
            "electronic-structure methods (e.g. G4(MP2)) are reliable but too expensive "
            "for uniform screening across a library.")
cy = body_lines(x, cy - 0.014, mot_text, w, size=S_BODY) - 0.012

mot_text2 = ("Low-cost GFN2-xTB errors can match isomer energy gaps — an ordering is "
             "trustworthy only when the predicted gap exceeds its possible error. "
             "Certification declares an ordering correct only when the corrected gap "
             "exceeds a graph-calibrated bound; unresolved pairs escalate to the reference "
             "calculation.")
cy = body_lines(x, cy - 0.014, mot_text2, w, size=S_BODY)
panel_bottom = cy - 0.018
panel(x, panel_bottom, w, cy - panel_bottom)
cy = panel_bottom - 0.016

# --- Panel 2: Research Gap & Objectives ---
cy = header_bar(x, cy, w, "2. Research Gap & Objective")
cy = cy - 0.010
gap_text = ("A quantum-derived representation does not by itself show the quantum "
            "component is responsible. Matched classical controls are required: a "
            "mean-field approximation of the same Hamiltonian through an identical "
            "pipeline.")
cy = body_lines(x, cy - 0.014, gap_text, w, size=S_BODY) - 0.012

obj_text = ("Objective: does QGD-$\Delta$ improve certified isomer ordering, and can "
            "any gain be attributed to the quantum interaction term?")
cy = body_lines(x, cy - 0.014, obj_text, w, size=S_BODY)
panel_bottom = cy - 0.018
panel(x, panel_bottom, w, cy - panel_bottom)
cy = panel_bottom - 0.016

# --- Panel 3: Dataset & Experimental Setup ---
cy = header_bar(x, cy, w, "3. Dataset & Experimental Setup")
cy = cy - 0.010
ds_text = ("QM9: MultiXC-QM9 $\\cap$ QM9-G4(MP2), 133,055 molecules (C,H,N,O,F; "
           "1-9 heavy atoms, none dropped). Formula-level split (seed 20260928): "
           "TRAIN 127 formulas / 34,610 molecules; CAL 219 / 52,532 (143 graphs, "
           "1,197 pairs); TEST 271 / 45,913 (181 graphs, 1,534 pairs, 2,749 molecules).")
cy = body_lines(x, cy - 0.014, ds_text, w, size=S_BODY) - 0.012
ds_text2 = ("Reference: electronic G4(MP2) atomisation energy. Primary level: GFN2-xTB. "
            "$\\Delta$-target: bond-corrected error $r(x) = b(x) - \\hat{c}^T z(x)$. "
            "$\\Delta$-model: kernel ridge, 8,000 TRAIN molecules, seed 20260929, RBF "
            "kernel, 5-fold formula-grouped MSE-CV.")
cy = body_lines(x, cy - 0.014, ds_text2, w, size=S_BODY) - 0.012
ds_text3 = ("Certification: graph-max split-conformal, $\\alpha=0.05$, 137th of "
            "143 CAL graphs. Certify iff $|\\hat{d}_e| > b_e$.")
cy = body_lines(x, cy - 0.014, ds_text3, w, size=S_BODY)
panel_bottom = cy - 0.018
panel(x, panel_bottom, w, cy - panel_bottom)
cy = panel_bottom - 0.016

# --- Panel 4: Key Takeaway ---
cy = header_bar(x, cy, w, "Key Takeaway", barcolor=C_QGD)
cy = cy - 0.010
kt_text = ("QGD-$\Delta$ improves the original pipeline (352 vs 287 certified) but "
           "the gain is not attributable to the quantum interaction component.")
cy = body_lines(x, cy - 0.014, kt_text, w, size=S_BODY, weight="bold", color=C_NAVY)
panel_bottom = cy - 0.012
panel(x, panel_bottom, w, cy - panel_bottom, fc="#e8f1f8", ec="#1a5f7a", lw=1.5)

# ========================================================================
# CENTER COLUMN — QGD Methodology + Principal Results
# ========================================================================
x, w = c2_x, c2_w
wf_bottom = col_bottom
wf_h = col_h - 0.030
wf_y = wf_bottom
panel(x, wf_y, w, wf_h)  # background panel for workflow area

ph = header_bar(x, wf_y + wf_h - 0.040, w, "Central Workflow — QGD-$\Delta$ Pipeline (Fig. 1)")
workflow_top = wf_y + wf_h - 0.040 - ph

# Draw 8 steps stacked vertically (Step 1 at top)
step_w = w - 0.050
step_h = 0.068
step_x = x + 0.020
arrow_h = 0.011

steps = [
    ("STEP 1", "Molecular Dataset", "QM9 molecular structures & isomer pairs\\n133,055 molecules; C,H,N,O,F; 1-9 heavy atoms", C_STEP_C[0]),
    ("STEP 2", "Molecular Graph", "Heavy-atom graph from SMILES\\nOne qubit per heavy atom (1-9 qubits)", C_STEP_C[1]),
    ("STEP 3", "Quantum Graph Dynamics", "H(x) = (\\Omega/2)\\Sigma X_u - \\Sigma\\delta_u n_u + U\\Sigma w_{uv} n_u n_v\\nExact classical state-vector simulation (no quantum hardware)", C_STEP_C[2]),
    ("STEP 4", "Feature Representation", "144 features per molecule (18 per time \\\times 8 times)\\nExcitation-number + element + bond-order blocks", C_STEP_C[3]),
    ("STEP 5", "Kernel $\\Delta$-Learning", "Predicts GFN2-xTB error vs G4(MP2)\\nKernel ridge, 8,000 TRAIN molecules", C_STEP_C[4]),
    ("STEP 6", "Pairwise Correction", "\\Delta\\hat{g}_e = g(i) - g(k)\\nDifference of per-molecule predictions", C_STEP_C[5]),
    ("STEP 7", "Uncertainty Quant.", "Graph-calibrated split-conformal bound\\n\\alpha = 0.05; 137th of 143 CAL graphs", C_STEP_C[6]),
    ("STEP 8", "Certified Ordering", "Certified vs Uncertain ordering\\nUncertainty decides whether ordering can be certified", C_STEP_C[7]),
]

n_steps = len(steps)
start_y = workflow_top - 0.008   # top of first step box

for i, (step_num, title, body, color) in enumerate(steps):
    sy = start_y - i * (step_h + arrow_h)
    box = FancyBboxPatch((step_x, sy), step_w, step_h,
                         boxstyle="round,pad=0.004,rounding_size=0.008",
                         transform=ax.transAxes,
                         facecolor=color, edgecolor="#333333", linewidth=1.5)
    ax.add_patch(box)
    T(step_x + 0.012, sy + step_h - 0.016, step_num, size=11, weight="bold",
      color="#1a1a1a", va="center")
    T(step_x + 0.012, sy + step_h - 0.030, title, size=10.5, weight="bold",
      color="#1a1a1a", va="center")
    body_lines2 = body.split("\\n")
    T(step_x + 0.012, sy + step_h/2 - 0.014, body_lines2[0], size=9, color="#1a1a1a",
      va="center")
    if len(body_lines2) > 1:
        T(step_x + 0.012, sy + step_h/2 - 0.026, body_lines2[1], size=9,
          color="#1a1a1a", va="center")
    if i < n_steps - 1:
        ay = sy - step_h - arrow_h/2
        arr = FancyArrowPatch((step_x + step_w/2, ay), (step_x + step_w/2, ay - arrow_h),
                              transform=ax.transAxes, arrowstyle="-|>",
                              mutation_scale=14, color="#333333", linewidth=2)
        ax.add_patch(arr)

# Control branches inside center column (right side)
branch_x = x + w - 0.145
branch_w = 0.140
branch_h = 0.050

# Mean-field branch (right of step 3)
mf_i = 2
mf_sy = start_y - mf_i * (step_h + arrow_h) + step_h/2 - 0.025
mf_box = FancyBboxPatch((branch_x, mf_sy), branch_w, branch_h,
                        boxstyle="round,pad=0.004,rounding_size=0.006",
                        transform=ax.transAxes,
                        facecolor=C_CTRLBG, edgecolor="#616161", linewidth=1.2,
                        linestyle=(0, (4, 3)))
ax.add_patch(mf_box)
T(branch_x + branch_w/2, mf_sy + branch_h - 0.010, "Mean-Field Control",
  size=9.5, weight="bold", color="#1a1a1a", ha="center", va="center")
T(branch_x + branch_w/2, mf_sy + branch_h/2 - 0.006, "Same H, product state",
  size=9, color="#1a1a1a", ha="center", va="center")
T(branch_x + branch_w/2, mf_sy + 0.001, "Isolates interaction effect",
  size=8.5, color="#444444", ha="center", va="center")
arr_mf = FancyArrowPatch((step_x + step_w, start_y - mf_i * (step_h + arrow_h) + step_h/2),
                         (branch_x, mf_sy + branch_h/2),
                         transform=ax.transAxes, arrowstyle="-|>",
                         mutation_scale=12, color="#616161", linewidth=1.5,
                         linestyle=(0, (4, 3)))
ax.add_patch(arr_mf)

# Classical baselines branch (right of step 5)
cb_i = 4
cb_sy = start_y - cb_i * (step_h + arrow_h) + step_h/2 - 0.025
cb_box = FancyBboxPatch((branch_x, cb_sy), branch_w, branch_h,
                        boxstyle="round,pad=0.004,rounding_size=0.006",
                        transform=ax.transAxes,
                        facecolor=C_CTRLBG, edgecolor="#616161", linewidth=1.2,
                        linestyle=(0, (4, 3)))
ax.add_patch(cb_box)
T(branch_x + branch_w/2, cb_sy + branch_h - 0.010, "Classical Baselines",
  size=9.5, weight="bold", color="#1a1a1a", ha="center", va="center")
T(branch_x + branch_w/2, cb_sy + branch_h/2 - 0.006, "WL, Fingerprint, GB",
  size=9, color="#1a1a1a", ha="center", va="center")
T(branch_x + branch_w/2, cb_sy + 0.001, "GB: 4.3\\times data",
  size=8.5, color="#444444", ha="center", va="center")
arr_cb = FancyArrowPatch((step_x + step_w, start_y - cb_i * (step_h + arrow_h) + step_h/2),
                         (branch_x, cb_sy + branch_h/2),
                         transform=ax.transAxes, arrowstyle="-|>",
                         mutation_scale=12, color="#616161", linewidth=1.5,
                         linestyle=(0, (4, 3)))
ax.add_patch(arr_cb)

# Workflow footnote
T(x + w/2, wf_y + 0.010,
  "All quantum features computed by exact classical state-vector simulation. No quantum hardware. One representation per molecule; pair quantities are differences of per-molecule predictions.",
  size=10.5, color=C_GREY, ha="center", style="italic")

# --- Panel: Principal Results ---
res_bottom = col_bottom
res_h = 0.200
res_y = res_bottom
panel(x, res_y, w, res_h)
ph = header_bar(x, res_y + res_h - 0.038, w, "Principal Results — Certified Pairs (of 1,534)", barcolor=C_QGD)
chart_top = res_y + res_h - 0.038 - ph

chart_ax = fig.add_axes([x + 0.018, res_y + 0.045, w - 0.036, res_h - 0.140])
methods = ["B0\\n(frozen)", "QGD-$\Delta$", "Mean-field", "WL\\nkernel", "Fingerprint", "Gradient\\nboosting"]
values = [287, 352, 358, 523, 505, 615]
wrong = [2, 0, 0, 0, 1, 0]
colors_bar = [C_B0, C_QGD, C_CTRL, C_BASE, C_BASE, C_BASE]

bars = chart_ax.bar(range(6), values, color=colors_bar, edgecolor="#333333",
                    linewidth=1.0, width=0.60)
for i, (v, wr) in enumerate(zip(values, wrong)):
    chart_ax.text(i, v + 18, f"{v}\\n({wr} wrong)", ha="center", va="bottom",
                  fontsize=10, fontweight="bold", color="#1a1a1a")

chart_ax.axhline(287, color=C_B0, linestyle="--", linewidth=1.2, alpha=0.8)
chart_ax.text(5.5, 310, "B0 = 287", ha="right", va="bottom", fontsize=10,
              color=C_GREY, style="italic")

chart_ax.annotate("", xy=(1, 380), xytext=(0, 310),
                  arrowprops=dict(arrowstyle="<->", color=C_QGD, lw=2.0))
chart_ax.text(0.5, 395, "+65\\nCI [39, 92]\\np = 4.39e-6", ha="center", va="center",
              fontsize=10, fontweight="bold", color=C_QGD)

chart_ax.set_xticks(range(6))
chart_ax.set_xticklabels(methods, fontsize=8.5)
chart_ax.set_ylabel("Certified pairs", fontsize=11)
chart_ax.set_ylim(0, 740)
chart_ax.spines["top"].set_visible(False)
chart_ax.spines["right"].set_visible(False)
chart_ax.tick_params(axis="y", labelsize=10)

T(x + 0.018, res_y + 0.018,
  "* Fingerprint under-covers (0.906 < 0.95).  * Gradient boosting: 34,610 molecules (~4.3\\times data).",
  size=9.5, color=C_GREY, va="bottom")

# ========================================================================
# RIGHT COLUMN — Controls, Robustness, Interpretation
# ========================================================================
x, w = c3_x, c3_w
cy = col_top

# --- Panel: Matched Controls — Quantum Attribution ---
cy = header_bar(x, cy, w, "Matched Controls — Quantum Attribution")
cy = cy - 0.010
ctrl_text = ("Mean-field (same H, product state): 358 certified (0 wrong). "
             "QGD-$\Delta$ - MF = $-6$ [$-26, 14$], $p = 0.622$.")
cy = body_lines(x, cy - 0.014, ctrl_text, w, size=S_BODY) - 0.012

ctrl_text2 = ("Pearson $r$(QGD-$\Delta$, MF) = 0.85 (molecule), 0.73 (pair). "
              "No quantum-specific gain detected.")
cy = body_lines(x, cy - 0.014, ctrl_text2, w, size=S_BODY) - 0.012

ctrl_text3 = ("Interaction off (U=0): 418 certified (1 wrong) — fails coverage gate "
              "in Stage 2.")
cy = body_lines(x, cy - 0.014, ctrl_text3, w, size=S_BODY)
panel_bottom = cy - 0.018
panel(x, panel_bottom, w, cy - panel_bottom)
cy = panel_bottom - 0.016

# --- Panel: Classical Baseline Comparison ---
cy = header_bar(x, cy, w, "Classical Baseline Comparison")
cy = cy - 0.010
bl_text = ("Classical baselines certify more pairs: WL 523, fingerprint 505 "
           "(1 wrong), gradient boosting 615 (0 wrong).")
cy = body_lines(x, cy - 0.014, bl_text, w, size=S_BODY) - 0.012

bl_text2 = ("Fingerprint coverage 0.906 < 0.95 — under-covers; not a comparison "
            "at nominal validity on this split. Gradient boosting used 34,610 "
            "molecules (~4.3\\times data) — not data-matched.")
cy = body_lines(x, cy - 0.014, bl_text2, w, size=S_BODY)
panel_bottom = cy - 0.018
panel(x, panel_bottom, w, cy - panel_bottom)
cy = panel_bottom - 0.016

# --- Panel: Training-Draw Variability ---
cy = header_bar(x, cy, w, "Training-Draw Variability (Stage 2)")
cy = cy - 0.010
td_text = ("QGD-$\Delta$, validation-loss: 257.5 $\\pm$ 40.3 (range 173–315), "
           "above B0 in 5/20 draws.")
cy = body_lines(x, cy - 0.014, td_text, w, size=S_BODY) - 0.012

td_text2 = ("Mean-field validation-loss: 275.3 $\\pm$ 75.4. Calibration-bootstrap "
            "SD (53.4) $\\geq$ across-draw SD (40.3). Decision-aligned rule raises "
            "all models equally — a selection-rule effect, not quantum-specific.")
cy = body_lines(x, cy - 0.014, td_text2, w, size=S_BODY)
panel_bottom = cy - 0.018
panel(x, panel_bottom, w, cy - panel_bottom)
cy = panel_bottom - 0.016

# --- Panel: Finite-Shot Results ---
cy = header_bar(x, cy, w, "Finite-Shot Results (setups never pooled)")
cy = cy - 0.010
fs_text = ("Setup A (trained + deployed on shots): 242.9 $\\pm$ 26.0, below B0 "
           "in 10/10 realisations.")
cy = body_lines(x, cy - 0.014, fs_text, w, size=S_BODY) - 0.012

fs_text2 = ("Setup B (exact model on shots): 19.15 $\\pm$ 7.8 (15.1% wrong). "
            "Setup C: 11.6 $\\pm$ 5.0 (30.2% wrong). All three setups fall below B0.")
cy = body_lines(x, cy - 0.014, fs_text2, w, size=S_BODY)
panel_bottom = cy - 0.018
panel(x, panel_bottom, w, cy - panel_bottom)
cy = panel_bottom - 0.016

# --- Panel: Limitations ---
cy = header_bar(x, cy, w, "Limitations")
cy = cy - 0.010
lim_texts = [
    "Single frozen draw & split; improvement does not hold across training draws (validation-loss).",
    "No quantum-specific attribution: MF matched QGD-$\Delta$; equivalence not established.",
    "Gain depends on low-cost level (reversal at B3LYP/TZP: $-24$).",
    "Simulation only (exact classical, $\\leq$ 9 qubits); no hardware; finite shots reduce performance.",
]
for lt in lim_texts:
    cy = body_lines(x, cy - 0.014, lt, w, size=11, color=C_INK) - 0.006
panel_bottom = cy - 0.010
panel(x, panel_bottom, w, cy - panel_bottom)
cy = panel_bottom - 0.016

# --- Panel: Conclusions ---
cy = header_bar(x, cy, w, "Conclusions", barcolor=C_QGD)
cy = cy - 0.010
conc_text = ("QGD-$\Delta$ improved the original pipeline (352 vs 287, no incorrect "
             "certificates). The gain was not attributable to the quantum interaction "
             "component, depended on the draw and selection rule, did not survive "
             "finite-shot estimation, and was exceeded by classical baselines.")
cy = body_lines(x, cy - 0.014, conc_text, w, size=S_BODY)
panel_bottom = cy - 0.012
panel(x, panel_bottom, w, cy - panel_bottom, fc="#e8f1f8", ec="#1a5f7a", lw=1.5)

# ---------------------------------------------------------------------------
# FOOTER
# ---------------------------------------------------------------------------
ftr_y = 0.0
ftr_h = 0.040
footer = FancyBboxPatch((0, ftr_y), 1.0, ftr_h,
                        boxstyle="round,pad=0,rounding_size=0",
                        transform=ax.transAxes,
                        facecolor=C_NAVY, edgecolor="none")
ax.add_patch(footer)

T(0.5, ftr_y + ftr_h/2 + 0.010,
  "Data: MultiXC-QM9 (figshare 20936530) $\\cdot$ QM9-G4(MP2) (DOI 10.6084/m9.figshare.7951892) $\\cdot$ Split conformal prediction (Vovk et al.; Lei et al.; Angelopoulos & Bates)",
  size=S_REF, color=C_WHITE, ha="center")
T(0.5, ftr_y + ftr_h/2 - 0.010,
  "Reproducibility package: QGD_Delta_Reproducibility/ — all reported values traceable to stored result artifacts.",
  size=S_REF, color=C_WHITE, ha="center")

# ---------------------------------------------------------------------------
# Save outputs
# ---------------------------------------------------------------------------
out_dir = "."
pdf_path = f"{out_dir}/ICSTS_2026_QGD_Poster.pdf"
png_path = f"{out_dir}/poster_preview.png"

plt.savefig(pdf_path, format="pdf", dpi=DPI, facecolor="white")
print(f"Saved PDF: {pdf_path}")

plt.savefig(png_path, format="png", dpi=110, bbox_inches="tight", facecolor="white")
print(f"Saved PNG: {png_path}")

plt.close()
print("Poster build complete.")