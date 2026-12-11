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

# Test 1: bbox_inches='tight' (default behavior)
pdf_path = '/tmp/test_tight.pdf'
plt.savefig(pdf_path, format="pdf", dpi=DPI, bbox_inches="tight", facecolor="white")
plt.close()

with open(pdf_path, 'rb') as f:
    data = f.read()
    for m in re.finditer(b'/MediaBox\s+\[([^\]]+)\]', data):
        print(f'Test 1 - bbox_inches=tight: MediaBox={m.group(1).decode().strip()}')
        parts = m.group(1).decode().split()
        w_points = float(parts[0])
        h_points = float(parts[2])
        w_mm = w_points * 25.4 / 72
        h_mm = h_points * 25.4 / 72
        print(f'  Dimensions: {w_mm:.2f} x {h_mm:.2f} mm (A0: 841 x 1189 mm)')

# Test 2: no bbox_inches specified (uses default)
pdf_path2 = '/tmp/test_default.pdf'
plt.figure(figsize=(A0_W, A0_H), dpi=DPI)
plt.savefig(pdf_path2, format="pdf", dpi=DPI, facecolor="white")
plt.close()

with open(pdf_path2, 'rb') as f:
    data = f.read()
    for m in re.finditer(b'/MediaBox\s+\[([^\]]+)\]', data):
        print(f'Test 2 - default bbox: MediaBox={m.group(1).decode().strip()}')
        parts = m.group(1).decode().split()
        w_points = float(parts[0])
        h_points = float(parts[2])
        w_mm = w_points * 25.4 / 72
        h_mm = h_points * 25.4 / 72
        print(f'  Dimensions: {w_mm:.2f} x {h_mm:.2f} mm (A0: 841 x 1189 mm)')

# Test 3: explicit figure size in points, no bbox_inches adjustments
pdf_path3 = '/tmp/test_points.pdf'
plt.figure(figsize=(A0_W, A0_H), dpi=DPI)
plt.savefig(pdf_path3, format="pdf", bbox_inches=plt.Bbox([[0, 0], [A0_W * 72, A0_H * 72]]), facecolor="white")
plt.close()

with open(pdf_path3, 'rb') as f:
    data = f.read()
    for m in re.finditer(b'/MediaBox\s+\[([^\]]+)\]', data):
        print(f'Test 3 - explicit bbox: MediaBox={m.group(1).decode().strip()}')
        parts = m.group(1).decode().split()
        w_points = float(parts[0])
        h_points = float(parts[2])
        w_mm = w_points * 25.4 / 72
        h_mm = h_points * 25.4 / 72
        print(f'  Dimensions: {w_mm:.2f} x {h_mm:.2f} mm (A0: 841 x 1189 mm)')

os.unlink('/tmp/test_tight.pdf')
os.unlink('/tmp/test_default.pdf')
os.unlink('/tmp/test_points.pdf')