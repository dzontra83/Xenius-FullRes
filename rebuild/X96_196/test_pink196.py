#!/usr/bin/env python3
"""Host test of native/pink194.c (built for the host with gcc): mask, size checks, frame cap, colour rule, dilation."""
import ctypes, subprocess, sys, numpy as np
from pathlib import Path
here = Path(__file__).resolve().parent; so = '/tmp/pk_test.so'
subprocess.check_call(['gcc', '-O2', '-shared', '-fPIC', '-o', so, str(here / 'native/pink194.c')])
L = ctypes.CDLL(so); P = lambda a: a.ctypes.data_as(ctypes.c_void_p)
n = 0
def check(d, c):
    global n; assert c, d; n += 1
W, H = 8192, 6144
raw = np.full((H, W), 500, np.uint16); raw[1600:1632, 3200:3232] = 1023   # 2x2 clipped blocks at block (100,200)
L.pk_clear(); check('mask 4 blocks', L.pk_mask(P(raw), W, H, W * 2, 990) == 4)
check('wrong size refused', L.pk_mask(P(raw), 4096, 3072, 8192, 990) == -3)
for i in range(5): L.pk_mask(P(raw), W, H, W * 2, 990)
check('frame cap 6', L.pk_mask(P(raw), W, H, W * 2, 990) == -4)
img = np.zeros((H, W, 3), np.uint8); img[:] = (150, 100, 160)      # magenta everywhere
img[1600:1632, 3264:3296] = (200, 182, 160)                         # warm white next to it
out = img.copy(); cnt = L.pk_apply(P(out), W, H, 3, W * 3, 1, 3, 256)
check('only near the mask changed', (out != img).any(2).sum() == cnt and cnt > 0)
ys, xs = np.nonzero((out != img).any(2))
check('change confined to +-4 blocks', ys.min() >= 1600 - 64 and ys.max() < 1632 + 64 and xs.min() >= 3200 - 64 and xs.max() < 3232 + 64)
c = out[1610, 3210]; r2 = out[1610, 3232 + 30]; check('3rd block full strength', abs(int(r2[0]) - int(r2[1])) < 6)
check('core pixel neutral', abs(int(c[0]) - int(c[1])) < 6 and abs(int(c[2]) - int(c[1])) < 6)
r = out[1610, 3232 + 48 + 8]; check('outer ring half strength', 0 < abs(int(r[0]) - int(r[1])) < 50)
check('warm white untouched', (out[1600:1632, 3264:3296] == (200, 182, 160)).all())
check('other size refused', L.pk_apply(P(out), 4096, 3072, 3, 4096 * 3, 1, 3, 256) == -3)
L.pk_clear(); o2 = img.copy(); check('cleared: nothing', L.pk_apply(P(o2), W, H, 3, W * 3, 1, 3, 256) == 0 and (o2 == img).all())
print(n, 'pink194.c (196) host checks PASS')
