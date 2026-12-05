#!/usr/bin/env python3
"""Host execution of X96_207 darkISO207 / darkET207 (dark ZSL: ISO > 1600 -> longer ET <= 100 ms, same ET*ISO).
Reuses test_200.py's Dalvik interpreter. Usage: python3 test_207.py [classes5_207.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'int-to-long': R[r[0]] = R[r[1]]\n",
                  "        elif op in ('int-to-long', 'long-to-int'): R[r[0]] = R[r[1]]\n"
                  "        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])\n")
assert 'div-long/2addr' in src
g = {'__file__': str(here / 'test_200.py'), '__name__': 't207', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_207.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World = g['run'], g['World']
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
def both(et, iso, markers=()):
    w = World({}, markers=set(markers)); i = run(w, 'darkISO207', [et, None, iso]); e = run(w, 'darkET207', [et, None, iso]); return e, i, w.logs
e, i, logs = both(50_000_000, 3200)
check('main dark 50 ms ISO 3200 -> 100 ms ISO 1600', (e, i) == (100_000_000, 1600) and 'X96_207 DARK_ZSL' in logs[0])
e, i, _ = both(50_000_000, 2063); check('50 ms ISO 2063 -> 64.5 ms ISO 1600', e == 64_468_750 and i == 1600)
e, i, _ = both(50_000_000, 2040); check('tele 205-capped ISO 2040 -> 63.75 ms ISO 1600', e == 63_750_000 and i == 1600)
e, i, _ = both(50_000_000, 6400); check('ISO 6400 -> capped 100 ms, ISO 3200', (e, i) == (100_000_000, 3200))
e, i, logs = both(50_000_000, 1600); check('ISO 1600 unchanged, no log', (e, i, logs) == (50_000_000, 1600, []))
e, i, _ = both(20_000_000, 900); check('bright scene unchanged', (e, i) == (20_000_000, 900))
e, i, logs = both(50_000_000, 3200, {'x96_dark_zsl207_off.txt'}); check('off marker: unchanged', (e, i, logs) == (50_000_000, 3200, []))
print(n, 'X96_207 checks PASS')
