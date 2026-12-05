#!/usr/bin/env python3
"""Host execution of X96_205 helper bytecode: tele205 (tele gain cap), gyro205 (client hand-off + log), stopGyro205.
Reuses the small Dalvik interpreter of test_200.py. Usage: python3 test_205.py [classes5_205.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
g = {'__file__': str(here / 'test_200.py'), '__name__': 't205'}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_206.dex')]
g['Prw'] = type('Prw', (), {})
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, Integer, base = g['run'], g['World'], g['Integer'], g['call']
class Client:
    closed = 0
    def close(s): s.closed += 1
def call(w, sig, v):
    if 'Ljava/lang/Integer;->valueOf' in sig: return Integer(v[0])
    if 'Lppd;->close' in sig: v[0].close(); return None
    return base(w, sig, v)
g['call'] = call
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
def W(props, markers=()): return World(props, markers=set(markers))
ON = {'x96_tele_gain_on206.txt'}
w = W({'X96ID': '5'}, ON); r = run(w, 'tele205', [3200])
check('tele ISO 3200 -> 2040 + log', r == 2040 and any('X96_205 TELE gain cap ISO 3200 -> 2040' in l for l in w.logs))
w = W({'X96ID': '5'}, ON); check('tele ISO 1500 kept', run(w, 'tele205', [1500]) == 1500 and not w.logs)
w = W({'X96ID': '5'}, ON); check('tele ISO 2040 kept', run(w, 'tele205', [2040]) == 2040)
w = W({'X96ID': '3'}, ON); check('main ISO 3200 kept', run(w, 'tele205', [3200]) == 3200 and not w.logs)
w = W({}); check('no camera id: kept', run(w, 'tele205', [3200]) == 3200)
w = W({'X96ID': '5'}); check('206 default (no on-marker): tele 3200 kept', run(w, 'tele205', [3200]) == 3200)
w = W({}); check('gyro205 no client -> null', run(w, 'gyro205', []) is None and not w.logs)
c = Client(); w = W({'X96GYRO205': c})
rs = [run(w, 'gyro205', []) for _ in range(25)]
check('gyro205 returns client every call', all(x is c for x in rs))
check('gyro205 logs first 20 calls only', len(w.logs) == 20 and 'call 1' in w.logs[0] and 'call 20' in w.logs[-1] and int(w.props['X96GYRON205']) == 25)
w = W({'X96GYRO205': c}); run(w, 'stopGyro205', [])
check('stopGyro205 closes + removes', c.closed == 1 and 'X96GYRO205' not in w.props and w.logs == ['X96_205 GYRO client closed'])
w = W({}); run(w, 'stopGyro205', []); check('stopGyro205 without client: no-op', not w.logs)
print(n, 'X96_205/206 checks PASS')
