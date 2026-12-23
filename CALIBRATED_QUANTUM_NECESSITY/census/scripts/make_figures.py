#!/usr/bin/env python3
"""Generate the two midterm figures as SVG (stdlib only, deterministic).

fig_floors.svg          full-sample conformal floors by method/coverage
fig_margins_decisions.svg  Track-A decision margins vs 2*floor thresholds
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CQN = ROOT / "CALIBRATED_QUANTUM_NECESSITY/census"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def floors_fig(res):
    fs90 = res["full_sample_floors"]["cov90"]
    fs95 = res["full_sample_floors"]["cov95"]
    methods = [("CASCI_Q\n(quantum)", fs90["CASCI_Q"], fs95["CASCI_Q"]),
               ("NEVPT2_C\n(SOTA)", fs90["NEVPT2_C"], fs95["NEVPT2_C"]),
               ("CCSD(T)\n(SOTA)", fs90["CCSD(T)"], fs95["CCSD(T)"])]
    W, H = 760, 420
    x0, y0, pw, ph, vmax = 90, 70, 620, 260, 7.5
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'style="font-family:monospace">',
             f'<text x="380" y="34" text-anchor="middle" font-size="16">'
             f'Full-sample conformal error floors, Track A (kcal/mol)</text>']
    for gx in range(0, 8):
        x = x0 + pw * gx / vmax
        parts.append(f'<line x1="{x:.0f}" y1="{y0}" x2="{x:.0f}" y2="{y0+ph}" stroke="#ddd"/>')
        parts.append(f'<text x="{x:.0f}" y="{y0+ph+18}" text-anchor="middle" font-size="11">{gx}</text>')
    bw = 46
    for i, (label, v90, v95) in enumerate(methods):
        cx = x0 + pw * (i + 0.5) / 3
        for j, (v, col) in enumerate([(v90, "#4477aa"), (v95, "#cc6677")]):
            w = pw * v / vmax
            y = y0 + i * (ph // 3) + 14 + j * (bw + 6)
            parts.append(f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="{bw}" fill="{col}"/>')
            parts.append(f'<text x="{x0+w+6:.1f}" y="{y+bw/2+4}" font-size="12">{v:.2f}</text>')
        parts.append(f'<text x="{cx:.0f}" y="{y0 + i*(ph//3) + ph//3 + 2}" text-anchor="middle" '
                     f'font-size="12">{esc(label).replace(chr(10), " ")}</text>')
    parts.append('<rect x="470" y="14" width="14" height="14" fill="#4477aa"/>'
                 '<text x="490" y="26" font-size="12">cov 0.90</text>')
    parts.append('<rect x="560" y="14" width="14" height="14" fill="#cc6677"/>'
                 '<text x="580" y="26" font-size="12">cov 0.95</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def margins_fig(rows, res):
    fs95 = res["full_sample_floors"]["cov95"]
    lo_line = 2 * fs95["NEVPT2_C"]   # A* needs m <= this
    hi_line = 2 * fs95["CASCI_Q"]    # A* needs m > this  (hi < lo impossible here)
    srt = sorted(rows, key=lambda r: r["m"])
    W, H = 820, 520
    x0, x1, y0, dy = 120, 760, 60, 21
    vmax = 46.0
    def X(m):
        return x0 + (x1 - x0) * m / vmax
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
             f'style="font-family:monospace">',
             f'<text x="410" y="30" text-anchor="middle" font-size="15">'
             f'Track-A decision margins |g| vs 2x floors (cov0.95 full-sample)</text>']
    for gx in range(0, 46, 5):
        parts.append(f'<line x1="{X(gx):.0f}" y1="{y0-8}" x2="{X(gx):.0f}" y2="{y0+len(srt)*dy}" stroke="#ddd"/>')
        parts.append(f'<text x="{X(gx):.0f}" y="{y0+len(srt)*dy+18}" text-anchor="middle" font-size="11">{gx}</text>')
    parts.append(f'<text x="410" y="{y0+len(srt)*dy+38}" text-anchor="middle" font-size="12">'
                 f'margin |g| (kcal/mol); vertical lines: 2·bSOTA={lo_line:.2f} (left), '
                 f'2·bhat={hi_line:.2f} (right)</text>')
    parts.append(f'<text x="{(X(lo_line)+X(hi_line))/2:.0f}" y="{y0-18}" text-anchor="middle" '
                 f'font-size="12" fill="#cc6677">A* would need m &gt; {hi_line:.2f} AND m ≤ {lo_line:.2f}: empty (P7)</text>')
    for i, r in enumerate(srt):
        y = y0 + i * dy
        parts.append(f'<text x="{x0-8}" y="{y+4}" text-anchor="end" font-size="11">{r["id"]}</text>')
        parts.append(f'<circle cx="{X(r["m"]):.1f}" cy="{y}" r="5" fill="#4477aa"/>')
        parts.append(f'<text x="{X(r["m"])+9:.1f}" y="{y+4}" font-size="11">{r["m"]:.2f}</text>')
    parts.append(f'<line x1="{X(lo_line):.1f}" y1="{y0-10}" x2="{X(lo_line):.1f}" y2="{y0+len(srt)*dy}" stroke="#228833" stroke-width="2"/>')
    parts.append(f'<line x1="{X(hi_line):.1f}" y1="{y0-10}" x2="{X(hi_line):.1f}" y2="{y0+len(srt)*dy}" stroke="#cc6677" stroke-width="2"/>')
    parts.append("</svg>")
    return "\n".join(parts)


def main():
    res = json.loads((CQN / "results/census_results.json").read_text())
    rows = []
    for r in csv.DictReader((CQN / "data/census_trackA.csv").open()):
        rows.append({"id": r["id"], "m": abs(float(r["truth_gap_kcal"]))})
    out = CQN / "figures"
    out.mkdir(parents=True, exist_ok=True)
    (out / "fig_floors.svg").write_text(floors_fig(res) + "\n", encoding="utf-8", newline="\n")
    (out / "fig_margins_decisions.svg").write_text(margins_fig(rows, res) + "\n", encoding="utf-8", newline="\n")
    print("wrote figures/floors.svg margins")


if __name__ == "__main__":
    main()
