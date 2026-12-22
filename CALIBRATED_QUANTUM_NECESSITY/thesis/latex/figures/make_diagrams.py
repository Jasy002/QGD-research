#!/usr/bin/env python3
"""Thesis diagrams (Pillow, 300 dpi): SES flowchart + eligibility band schematic.

Run: python3 make_diagrams.py  (writes fig_ses_flow.png, fig_band_schematic.png)
Inputs are the census headline floors (cov0.95 full-sample, kcal/mol).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT_CANDIDATES = ["/system/fonts/Roboto-Regular.ttf",
                   "/data/data/com.termux/files/usr/share/fonts/TTF/DejaVuSans.ttf"]


def font(size):
    for p in FONT_CANDIDATES:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size=size)


NAVY = (31, 59, 87)
BLUE = (68, 119, 170)
RED = (204, 102, 119)
GREEN = (34, 136, 51)
LIGHT = (238, 242, 247)


def ses_flow():
    W, H = 1800, 2300
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fT, fB, fS = font(54), font(46), font(36)
    d.text((W // 2, 70), "SES screening algorithm (offline form)", font=fT, fill="black", anchor="mm")
    steps = [
        ("1  CALIBRATE", "conformal floors bhat and bS from calibration errors"),
        ("2  FORM BAND", "A*_lo and A*_hi from classical estimates"),
        ("3  CHECK P7", "if bS <= bhat everywhere: eligible set empty; stop"),
        ("4  CERTIFY", "refine by QPE until |estimate| exceeds bhat + radius"),
        ("5  AUDIT", "coverage, resplits, sensitivities; log deviations"),
        ("6  GATE", "hardware test only if phi_lo lower bound > 0 and resources exist"),
    ]
    x0, x1 = 300, 1500
    y = 170
    bh, gap = 250, 110
    for title, sub in steps:
        d.rounded_rectangle([x0, y, x1, y + bh], radius=28, fill=LIGHT, outline=NAVY, width=5)
        d.text(((x0 + x1) // 2, y + 78), title, font=fB, fill=NAVY, anchor="mm")
        d.text(((x0 + x1) // 2, y + 165), sub, font=fS, fill=(60, 60, 60), anchor="mm")
        y += bh
        if (title, sub) != steps[-1]:
            cx = (x0 + x1) // 2
            d.line([(cx, y), (cx, y + gap - 18)], fill=NAVY, width=8)
            d.polygon([(cx - 26, y + gap - 24), (cx + 26, y + gap - 24), (cx, y + gap + 6)], fill=NAVY)
        y += gap
    img.save(HERE / "fig_ses_flow.png", dpi=(300, 300))
    print("fig_ses_flow.png")


def band_schematic():
    # Census cov0.95 full-sample floors (kcal/mol): bhat=6.65, bS(NEVPT2)=2.16
    bhat, bS = 6.65, 2.16
    W, H = 1800, 900
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fT, fL, fV = font(50), font(40), font(36)
    d.text((W // 2, 60), "Eligibility needs  2*bhat < margin <= 2*bS", font=fT, fill="black", anchor="mm")
    x0, x1, y0, y1, vmax = 200, 1650, 300, 520, 14.0
    def X(m): return x0 + (x1 - x0) * m / vmax
    # zones: neither (margin too small) | classical only | both certify.
    # Eligibility needs margin > 2*bhat AND margin <= 2*bS: empty here.
    d.rectangle([X(0), y0, X(2 * bS), y1], fill=(235, 235, 235))
    d.rectangle([X(2 * bS), y0, X(2 * bhat), y1], fill=(170, 220, 170))
    d.rectangle([X(2 * bhat), y0, X(vmax), y1], fill=(170, 200, 235))
    d.line([(X(2 * bhat), y0 - 30), (X(2 * bhat), y1)], fill=RED, width=7)
    d.line([(X(2 * bS), y0 - 30), (X(2 * bS), y1)], fill=GREEN, width=7)
    d.rectangle([x0, y0, x1, y1], outline="black", width=4)
    for gx in range(0, 15, 2):
        d.line([(X(gx), y1), (X(gx), y1 + 22)], fill="black", width=3)
        d.text((X(gx), y1 + 55), str(gx), font=fV, fill="black", anchor="mm")
    d.text((W // 2, y1 + 130), "margin |g| (kcal/mol)", font=fL, fill="black", anchor="mm")
    d.text(((X(0) + X(2 * bS)) / 2, (y0 + y1) // 2), "neither\ncertifies", font=fL, fill="black", anchor="mm", align="center")
    d.text(((X(2 * bS) + X(2 * bhat)) / 2, (y0 + y1) // 2), "classical only\n(eligible interval\n(2*bhat, 2*bS] EMPTY:\n2*bhat > 2*bS)", font=fL, fill=(140, 20, 20), anchor="mm", align="center")
    d.text((x1 - 18, (y0 + y1) // 2), "both\ncertify", font=fL, fill="black", anchor="rm", align="center")
    d.text((X(2 * bS), y0 - 55), f"2*bS={2*bS:.2f}", font=fL, fill=GREEN, anchor="mm")
    d.text((X(2 * bhat), y0 - 55), f"2*bhat={2*bhat:.2f}", font=fL, fill=RED, anchor="mm")
    d.text((W // 2, y1 + 225), "quantum certifies only to the right of 2*bhat; SOTA to the right of 2*bS", font=fV, fill=(70, 70, 70), anchor="mm")
    img.save(HERE / "fig_band_schematic.png", dpi=(300, 300))
    print("fig_band_schematic.png")


if __name__ == "__main__":
    ses_flow(); band_schematic()
