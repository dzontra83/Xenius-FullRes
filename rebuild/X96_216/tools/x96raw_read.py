#!/usr/bin/env python3
"""Read an X96_214 RAW dump (Download/X96RAW_<ts>_id<cam>_<w>x<h>_rs<rs>_q<quad>_m<mode>.raw16): 16-bit LE, 10-bit samples,
black 64. Prints per-CFA-phase stats and writes a quick half-size preview PNG (per-phase averaged, black subtracted, gamma).
Usage: python3 x96raw_read.py FILE.raw16 [preview.png]"""
import re, sys, numpy as np
f = sys.argv[1]
m = re.search(r'_id(\w+?)_(\d+)x(\d+)_rs(\d+)_q(\d)_m(\d)', f)
cam, w, h, rs, quad, mode = m.group(1), *map(int, m.groups()[1:])
raw = np.fromfile(f, dtype='<u2')[: rs // 2 * h].reshape(h, rs // 2)[:, :w].astype(np.int32)
print('camera', cam, 'size', w, h, 'quad', quad, 'mode', mode, 'min/max', raw.min(), raw.max())
step = 4 if quad else 2
names = ('R', 'Gr', 'Gb', 'B')
for ph in range(4):
    py, px = ph >> 1, ph & 1
    if quad: sub = np.concatenate([raw[(2 * py + dy)::4, (2 * px + dx)::4].ravel() for dy in (0, 1) for dx in (0, 1)])
    else: sub = raw[py::2, px::2].ravel()
    print('%-2s mean %.2f p0.5 %d p50 %d p99.9 %d' % (names[ph], sub.mean(), np.percentile(sub, 0.5), np.percentile(sub, 50), np.percentile(sub, 99.9)))
if len(sys.argv) > 2:
    from PIL import Image
    def plane(py, px):
        if quad: return sum(raw[(2 * py + dy)::4, (2 * px + dx)::4] for dy in (0, 1) for dx in (0, 1)) / 4.0
        return raw[py::2, px::2].astype(float)
    R, G, B = plane(0, 0), (plane(0, 1) + plane(1, 0)) / 2, plane(1, 1)
    img = np.stack([R, G, B], -1) - 64
    img = np.clip(img / np.percentile(img, 99.5), 0, 1) ** (1 / 2.2)
    Image.fromarray((img * 255).astype(np.uint8)).save(sys.argv[2]); print('preview', sys.argv[2])
