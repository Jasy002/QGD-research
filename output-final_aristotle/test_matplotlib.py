import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os
import re

MM_TO_IN = 1 / 25.4
A0_W = 841 * MM_TO_IN   # 33.1102 in
A0_H = 1189 * MM_TO_IN  # 46.8110 in
DPI = 100

fig = plt.figure(figsize=(A0_W, A0_H), dpi=DPI)
print(f'Figure size inches: {fig.get_size_inches()}')
print(f'Figure DPI: {fig.dpi}')
print(f'Expected points: {A0_W * 72} x {A0_H * 72}')

pdf_path = '/tmp/test_matplotlib.pdf'
plt.savefig(pdf_path, format="pdf", dpi=DPI, bbox_inches="tight", facecolor="white")
plt.close()

with open(pdf_path, 'rb') as f:
    data = f.read()
    for m in re.finditer(b'/MediaBox\s+\[([^\]]+)\]', data):
        print(f'PDF MediaBox: {m.group(1)}')
        parts = m.group(1).decode().split()
        w_points = float(parts[0])
        h_points = float(parts[2])
        w_mm = w_points * 25.4 / 72
        h_mm = h_points * 25.4 / 72
        print(f'PDF dimensions: {w_mm:.2f} x {h_mm:.2f} mm')

os.unlink(pdf_path)