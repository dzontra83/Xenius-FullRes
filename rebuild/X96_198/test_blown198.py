#!/usr/bin/env python3
"""Host test of native/blown198.c: intersection mask over frames, >= 2 frames, colour rule, 1-block dilation."""
import ctypes, subprocess, numpy as np
from pathlib import Path
here = Path(__file__).resolve().parent; so = '/tmp/blown_test.so'
subprocess.check_call(['gcc', '-O2', '-shared', '-fPIC', '-o', so, str(here / 'native/blown198.c')])
L = ctypes.CDLL(so); P = lambda a: a.ctypes.data_as(ctypes.c_void_p)
n = 0
def check(d, c):
    global n; assert c, d; n += 1
W, H = 8192, 6144
longf = np.full((H, W), 500, np.uint16); longf[1600:1664, 3200:3264] = 1023       # 4x4 blocks clipped in the long frames
short = np.full((H, W), 200, np.uint16); short[1600:1632, 3200:3232] = 1023      # the short frame still clipped in 2x2 of them
img = np.zeros((H, W, 3), np.uint8); img[:] = (150, 100, 160)
L.pk_clear(); check('first frame sets 16 blocks', L.pk_mask(P(longf), W, H, W * 2, 990) == 16)
o = img.copy(); check('one frame: no fix', L.pk_apply(P(o), W, H, 3, W * 3, 1, 3, 256) == 0)
check('long again: 16', L.pk_mask(P(longf), W, H, W * 2, 990) == 16)
check('short frame clears to 4', L.pk_mask(P(short), W, H, W * 2, 990) == 4)
check('later long frame cannot add back', L.pk_mask(P(longf), W, H, W * 2, 990) == 4)
o = img.copy(); cnt = L.pk_apply(P(o), W, H, 3, W * 3, 1, 3, 256)
ys, xs = np.nonzero((o != img).any(2))
check('fix only within 1 block of the every-frame area', cnt > 0 and ys.min() >= 1584 and ys.max() < 1648 and xs.min() >= 3184 and xs.max() < 3248)
c = o[1610, 3210]; check('core neutral', abs(int(c[0]) - int(c[1])) < 6 and abs(int(c[2]) - int(c[1])) < 6)
check('area the short frame saw: untouched', (o[1650, 3250] == img[1650, 3250]).all())
w2 = img.copy(); w2[1600:1632, 3200:3232] = (200, 182, 160); o = w2.copy(); L.pk_apply(P(o), W, H, 3, W * 3, 1, 3, 256)
check('warm white untouched', (o[1600:1632, 3200:3232] == (200, 182, 160)).all())
check('other size refused', L.pk_apply(P(o), 4096, 3072, 3, 4096 * 3, 1, 3, 256) == -3)
L.pk_clear(); o = img.copy(); check('cleared: nothing', L.pk_apply(P(o), W, H, 3, W * 3, 1, 3, 256) == 0)
print(n, 'blown198.c host checks PASS')
