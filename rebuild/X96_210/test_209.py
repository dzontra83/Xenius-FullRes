#!/usr/bin/env python3
"""Host execution of X96_209 balISO209 / balET209 (dark ZSL: ISO > 1600 -> longer ET <= 100 ms, same ET*ISO).
Reuses test_200.py's Dalvik interpreter. Usage: python3 test_207.py [classes5_209.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'int-to-long': R[r[0]] = R[r[1]]\n",
                  "        elif op in ('int-to-long', 'long-to-int'): R[r[0]] = R[r[1]]\n"
                  "        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])\n")
assert 'div-long/2addr' in src
g = {'__file__': str(here / 'test_200.py'), '__name__': 't207', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_209.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World = g['run'], g['World']
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
def both(et, iso, cam='3', mode=0, markers=()):
    w = World({'X96ID': cam}, markers=set(markers)); i = run(w, 'balISO209', [et, None, iso, mode]); e = run(w, 'balET209', [et, None, iso, mode]); return e, i, w.logs
e, i, logs = both(50_000_000, 3200)
check('main ZSL 50 ms ISO 3200 -> 100 ms ISO 1600', (e, i) == (100_000_000, 1600) and 'X96_209 ISO_CAP main<=1600 ZSL' in logs[0])
e, i, _ = both(50_000_000, 2063); check('main ZSL ISO 2063 -> 64.5 ms ISO 1600', e == 64_468_750 and i == 1600)
e, i, _ = both(50_000_000, 6400); check('main ZSL ISO 6400 -> 100 ms cap, ISO 3200', (e, i) == (100_000_000, 3200))
e, i, logs = both(50_000_000, 1600); check('main ISO 1600 unchanged, no log', (e, i, logs) == (50_000_000, 1600, []))
e, i, logs = both(50_000_000, 3200, cam='5'); check('tele ZSL 50 ms ISO 3200 -> 66.7 ms cap, ISO 2399', e == 66_666_667 and i == 2399 and 'tele<=800 ZSL' in logs[0])
e, i, _ = both(30_000_000, 1200, cam='5'); check('tele ZSL 30 ms ISO 1200 -> 45 ms ISO 800', (e, i) == (45_000_000, 800))
e, i, _ = both(20_000_000, 800, cam='5'); check('tele ISO 800 unchanged', (e, i) == (20_000_000, 800))
e, i, logs = both(100_000_000, 3200, cam='5', mode=1); check('tele HDR+E 100 ms ISO 3200 -> 200 ms ISO 1600', (e, i) == (200_000_000, 1600) and 'HDR+E' in logs[0])
e, i, _ = both(40_000_000, 2400, cam='5', mode=1); check('tele HDR+E 40 ms ISO 2400 -> 120 ms ISO 800', (e, i) == (120_000_000, 800))
e, i, _ = both(200_000_000, 3200, cam='5', mode=1); check('tele HDR+E already at 200 ms cap: unchanged', (e, i) == (200_000_000, 3200))
e, i, _ = both(80_000_000, 3200, cam='3', mode=1); check('main HDR+E 80 ms ISO 3200 -> 160 ms ISO 1600', (e, i) == (160_000_000, 1600))
e, i, logs = both(50_000_000, 3200, markers={'x96_iso_cap209_off.txt'}); check('off marker: unchanged', (e, i, logs) == (50_000_000, 3200, []))
print(n, 'X96_209 checks PASS')
