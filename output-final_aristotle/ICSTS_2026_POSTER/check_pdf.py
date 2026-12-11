import re
with open('ICSTS_2026_QGD_Poster.pdf', 'rb') as f:
    data = f.read()
    for m in re.finditer(b'/MediaBox\s+\[([^\]]+)\]', data):
        print(f'Current PDF MediaBox: {m.group(1)}')
    print(f'File size: {len(data)} bytes')