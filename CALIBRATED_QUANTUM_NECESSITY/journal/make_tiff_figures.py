#!/usr/bin/env python3
"""Journal figures as 300-dpi TIFF via Pillow (no matplotlib dependency).

fig1_floors.tiff   grouped bars: full-sample conformal floors cov90/cov95
fig2_margins.tiff  Track-A decision margins vs 2*floor thresholds (cov95)

Run: python3 make_tiff_figures.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
RES = json.loads((HERE.parent / "census/results/census_results.json").read_text())
OUT = HERE / "figures_tiff"
OUT.mkdir(parents=True, exist_ok=True)

FONT_CANDIDATES = ["/system/fonts/Roboto-Regular.ttf",
                   "/data/data/com.termux/files/usr/share/fonts/TTF/DejaVuSans.ttf"]


def font(size):
    for p in FONT_CANDIDATES:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size=size)


def floors_fig():
    fs90, fs95 = RES["full_sample_floors"]["cov90"], RES["full_sample_floors"]["cov95"]
    data = [("CASCI_Q (quantum)", fs90["CASCI_Q"], fs95["CASCI_Q"]),
            ("NEVPT2_C (SOTA)", fs90["NEVPT2_C"], fs95["NEVPT2_C"]),
            ("CCSD(T) (SOTA)", fs90["CCSD(T)"], fs95["CCSD(T)"])]
    W, H = 2480, 1450
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fT, fL, fV = font(52), font(44), font(40)
    d.text((W // 2, 60), "Full-sample conformal floors, Track A (kcal/mol)", font=fT, fill="black", anchor="mm")
    x0, pw, vmax = 620, 1500, 7.5
    for gx in range(8):
        x = x0 + pw * gx / vmax
        d.line([(x, 220), (x, 1150)], fill="#CCCCCC", width=3)
        d.text((x, 1190), str(gx), font=fV, fill="black", anchor="mm")
    cols = [(0x44, 0x77, 0xAA), (0xCC, 0x66, 0x77)]
    for i, (lab, v90, v95) in enumerate(data):
        yb = 300 + i * 290
        d.text((560, yb + 55), lab, font=fL, fill="black", anchor="rm")
        for j, v in enumerate([v90, v95]):
            y = yb + j * 105
            w = pw * v / vmax
            d.rectangle([x0, y, x0 + w, y + 82], fill=cols[j])
            d.text((x0 + w + 25, y + 41), f"{v:.2f}", font=fV, fill="black", anchor="lm")
    d.rectangle([1750, 1260, 1800, 1310], fill=cols[0]); d.text((1820, 1285), "cov 0.90", font=fV, fill="black", anchor="lm")
    d.rectangle([2050, 1260, 2100, 1310], fill=cols[1]); d.text((2120, 1285), "cov 0.95", font=fV, fill="black", anchor="lm")
    img.save(OUT / "fig1_floors.tiff", dpi=(300, 300), compression="tiff_lzw")
    print("fig1_floors.tiff")


def margins_fig():
    fs95 = RES["full_sample_floors"]["cov95"]
    lo2, hi2 = 2 * fs95["NEVPT2_C"], 2 * fs95["CASCI_Q"]
    per = sorted(RES["primary_per_decision"], key=lambda p: p["m"])
    W, H = 2480, 1750
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fT, fL, fV = font(50), font(38), font(36)
    d.text((W // 2, 55), "Track-A margins vs 2x floors (cov0.95 full-sample)", font=fT, fill="black", anchor="mm")
    x0, x1, y0, dy, vmax = 300, 2150, 170, 66, 46.0
    def X(m): return x0 + (x1 - x0) * m / vmax
    for gx in range(0, 46, 5):
        d.line([(X(gx), y0 - 20), (X(gx), y0 + len(per) * dy)], fill="#DDDDDD", width=2)
        d.text((X(gx), y0 + len(per) * dy + 30), str(gx), font=fV, fill="black", anchor="mm")
    for i, p in enumerate(per):
        y = y0 + i * dy
        d.text((x0 - 25, y), p["id"], font=fL, fill="black", anchor="rm")
        x = X(p["m"])
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(0x44, 0x77, 0xAA))
        d.text((x + 28, y), f'{p["m"]:.2f}', font=fL, fill="black", anchor="lm")
    for xv, col, lab in [(lo2, (0x22, 0x88, 0x33), f"2*bSOTA={lo2:.2f}"), (hi2, (0xCC, 0x66, 0x77), f"2*bhat={hi2:.2f}")]:
        d.line([(X(xv), y0 - 30), (X(xv), y0 + len(per) * dy)], fill=col, width=6)
        d.text((X(xv), y0 + len(per) * dy + 95), lab, font=fL, fill=col, anchor="mm")
    d.text((W // 2, y0 + len(per) * dy + 160),
           f"A* needs margin > {hi2:.2f} AND <= {lo2:.2f}: empty (P7)", font=fL, fill=(0xAA, 0x00, 0x00), anchor="mm")
    img.save(OUT / "fig2_margins.tiff", dpi=(300, 300), compression="tiff_lzw")
    print("fig2_margins.tiff")


if __name__ == "__main__":
    floors_fig(); margins_fig()
