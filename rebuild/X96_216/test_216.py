#!/usr/bin/env python3
"""Host execution of X96_212..216 bal212 (214: 212 cap opt-in), freeze212, crg212 (final-RGB night pass + 213 shadow tint, native mocked), dlog213, probe213. Reuses test_200.py's Dalvik interpreter. Usage: python3 test_212.py [classes5_216.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'int-to-long': R[r[0]] = R[r[1]]\n",
                  "        elif op in ('int-to-long', 'long-to-int'): R[r[0]] = R[r[1]]\n"
                  "        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])\n"
                  "        elif op == 'or-int/2addr': R[r[0]] = R[r[0]] | R[r[1]]\n"
                  "        elif op == 'add-int': R[r[0]] = R[r[1]] + R[r[2]]\n"
                  "        elif op == 'mul-int': R[r[0]] = R[r[1]] * R[r[2]]\n"
                  "        elif op in ('mul-int/lit8',): R[r[0]] = R[r[1]] * int(a.split(', ')[2])\n"
                  "        elif op in ('add-int/lit16', 'add-int/lit8'): R[r[0]] = R[r[1]] + int(a.split(', ')[2])\n"
                  "        elif op in ('mul-int/lit16', 'mul-int/lit8'): R[r[0]] = R[r[1]] * int(a.split(', ')[2])\n"
                  "        elif op in ('div-int/lit16', 'div-int/lit8'): R[r[0]] = int(R[r[1]] / int(a.split(', ')[2]))\n"
                  "        elif op in ('or-int/lit16', 'or-int/lit8'): R[r[0]] = R[r[1]] | int(a.split(', ')[2])\n")
src = src.replace("    if 'Long;->valueOf' in sig: return Long(v[0])\n",
                  "    if 'Long;->valueOf' in sig: return Long(v[0])\n"
                  "    if 'Integer;->intValue' in sig: return int(v[0])\n"
                  "    if 'Integer;->valueOf' in sig: return Integer(v[0])\n"
                  "    if 'System;->nanoTime' in sig: w.now += 7_000_000; return w.now\n"
                  "    if 'LX96Cfa187;->c(' in sig: w.native.append(tuple(v)); return 123\n"
                  "    if 'LX96Cfa187;->d(' in sig: return 1000 + v[0]\n"
                  "    if 'LX96Cfa187;->e(' in sig: w.native.append(('e',) + tuple(v)); return w.edge_rc\n"
                  "    if 'LX96Cfa187;->p(' in sig: w.native.append(('p',) + tuple(v)); return w.probe_rc\n"
                  "    if 'BufferUtils;->a(' in sig: return 0x5000_0000\n"
                  "    if 'Buffer;->capacity' in sig: return v[0].cap\n"
                  "    if 'currentTimeMillis' in sig: w.now += 1000; return w.now\n"
                  "    if 'Long;->longValue' in sig: return int(v[0])\n"
                  "    if 'Lprw;->g()' in sig: return [v[0].plane]\n"
                  "    if 'Lprv;->getBuffer' in sig: return v[0].buf\n"
                  "    if 'Lprv;->getRowStride' in sig: return v[0].rs\n"
                  "    if 'Pref;->MenuValue' in sig: return 0\n"
                  "    if 'getExternalStoragePublicDirectory' in sig: return '/sdcard/' + v[0]\n"
                  "    if 'Ljava/io/File;-><init>' in sig: v[0].path = v[1] + '/' + v[2]; return None\n"
                  "    if 'ByteBuffer;->duplicate' in sig: return DupBuf(v[0])\n"
                  "    if 'Buffer;->position' in sig: v[0].pos = v[1]; return v[0]\n"
                  "    if 'Buffer;->limit' in sig: v[0].lim = v[1]; return v[0]\n"
                  "    if 'FileOutputStream;-><init>' in sig: v[0].file = v[1].path; w.files.append(v[1].path); return None\n"
                  "    if 'FileOutputStream;->getChannel' in sig: return v[0]\n"
                  "    if 'FileChannel;->write' in sig: n = min(v[1].lim - v[1].pos, 40_000_000); v[1].pos += n; w.written += n; return n\n"
                  "    if 'Buffer;->hasRemaining' in sig: return int(v[1 - 1].pos < v[0].lim)\n"
                  "    if 'FileOutputStream;->close' in sig: w.closed += 1; return None\n"
                  "    if 'Lacquire;->he200' in sig: return 1\n"
                  "    if 'Object;->equals' in sig: return int(v[0] == v[1])\n"
                  "    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]\n"
                  "    if 'StringBuilder;-><init>' in sig: return None\n"
                  "    if 'StringBuilder;->toString' in sig: return ''.join(v[0])\n"
                  "    if 'Map;->put' in sig or 'Properties;->put' in sig: v[0][v[1]] = v[2]; return None\n"
                  "    if 'Map;->get' in sig or 'Properties;->get' in sig: return v[0].get(v[1])\n")
src = src.replace("else {} if 'ConcurrentHashMap' in a else object()", "else {} if 'ConcurrentHashMap' in a else Obj()")
src = src.replace("        elif op == 'const-string':", "        elif op == 'const/high16': R[r[0]] = int(a.split(', ')[1].split('<<')[0], 16) << 16\n        elif op == 'sub-int/2addr': R[r[0]] = R[r[0]] - R[r[1]]\n        elif op == 'const-string':", 1)
assert 'div-long/2addr' in src and 'else Obj()' in src and 'nanoTime' in src
class _O: pass
class DupBuf:
    def __init__(s, b): s.src, s.pos, s.lim = b, 0, b.cap
g = {'Obj': _O, 'DupBuf': DupBuf, '__file__': str(here / 'test_200.py'), '__name__': 't212', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_216.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, Integer = g['run'], g['World'], g['Integer']
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
def both(et, iso, cam='3', mode=0, markers=('x96_ray212_on.txt',)):
    w = World({'X96ID': cam}, markers=set(markers)); i = run(w, 'balISO212', [et, None, iso, mode]); e = run(w, 'balET212', [et, None, iso, mode]); return e, i, w.logs
e, i, logs = both(50_000_000, 3115)
check('main ZSL 50 ms ISO 3115 -> 100 ms cap, ISO 800 (51%)', (e, i) == (100_000_000, 800) and logs[0].startswith('X96_212 RAY_ISO main ZSL ET=50000000 ISO=3115 -> ET=100000000 ISO=800 exposure kept=51%'))
e, i, _ = both(50_000_000, 1200); check('main ZSL ISO 1200 -> 75 ms ISO 800 (same exposure)', (e, i) == (75_000_000, 800))
e, i, logs = both(50_000_000, 800); check('main ISO 800 unchanged, no log', (e, i, logs) == (50_000_000, 800, []))
e, i, logs = both(30_000_000, 600, cam='5'); check('tele ISO 600 unchanged', (e, i, logs) == (30_000_000, 600, []))
e, i, logs = both(50_000_000, 3200, cam='5'); check('tele ZSL 50 ms ISO 3200 -> 66.7 ms cap, ISO 800 (33%)', (e, i) == (66_666_667, 800) and 'RAY_ISO tele ZSL' in logs[0] and logs[0].endswith('kept=33%'))
e, i, _ = both(40_000_000, 1000, cam='5'); check('tele ZSL 40 ms ISO 1000 -> 50 ms ISO 800', (e, i) == (50_000_000, 800))
e, i, logs = both(120_000_000, 2498, cam='3', mode=1); check('main HDR+E 120 ms ISO 2498 -> 200 ms cap ISO 800', (e, i) == (200_000_000, 800) and 'main HDR+E' in logs[0])
e, i, _ = both(60_000_000, 1600, cam='5', mode=1); check('tele HDR+E 60 ms ISO 1600 -> 120 ms ISO 800', (e, i) == (120_000_000, 800))
e, i, _ = both(250_000_000, 1600, cam='3', mode=1); check('ET already above the cap is never shortened', (e, i) == (250_000_000, 800))
e, i, logs = both(50_000_000, 3200, cam='4'); check('UW -> bal209 (1600 ceiling, 100 ms)', (e, i) == (100_000_000, 1600) and 'X96_209' in logs[0])
e, i, logs = both(50_000_000, 3200, markers=()); check('214 default (no x96_ray212_on) -> bal209 (main 1600)', (e, i) == (100_000_000, 1600) and 'X96_209' in logs[0])
e, i, logs = both(50_000_000, 3200, cam='5', markers=()); check('214 default tele -> bal209 (66.7 ms, ISO 2399)', (e, i) == (66_666_667, 2399))
e, i, logs = both(50_000_000, 3200, markers={'x96_iso_cap209_off.txt'}); check('214 default + 209 off -> unchanged', (e, i, logs) == (50_000_000, 3200, []))
# freeze212
w = World({'X96VISO': Integer(3115)}); run(w, 'freeze212', []); check('freeze212 copies X96VISO', w.props.get('X96SVISO212') == 3115)
w = World({}); run(w, 'freeze212', []); check('freeze212 without X96VISO: nothing', 'X96SVISO212' not in w.props)
# crg212 (native c mocked): args (J data, w, h, xs, ys, cs, ch)
def crg(props, markers=(), ch=3, on=True):
    w = World(props, markers=set(markers)); w.on50 = on; w.native = []
    s = run(w, 'crg212', [0x7000_0000, None, 8192, 6144, 3, 24576, 1, ch]); return s, w.native, w.logs
s, nat, logs = crg({'X96ID': '3', 'X96SVISO212': Integer(3115), 'X96VISO': Integer(100)})
check('frozen ISO 3115 -> s 246, chroma NR + pink fix + tint, tint log', s == 246 and nat == [(0x7000_0000, None, 8192, 6144, 3, 24576, 1, 246, 15)] and logs[0].startswith('X96_212 NIGHT_RGB s=246 flags=15 viewfinderISO=3115 changed=123 ms=7') and logs[1] == 'X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied: 1030 1031 1032 1033 1034 1035 1036')
s, nat, _ = crg({'X96ID': '5', 'X96VISO': Integer(6400)}); check('live X96VISO fallback, s clamped 256', s == 256 and nat[0][7:] == (256, 15))
s, nat, _ = crg({'X96ID': '3', 'X96SVISO212': Integer(400)}); check('bright (ISO 400): s 0, pink + tint + deep-shadow NR', s == 0 and nat[0][7:] == (0, 14))
s, nat, logs = crg({'X96ID': '3', 'X96SVISO212': Integer(400)}, markers={'x96_hlpink212_off.txt', 'x96_tint213_off.txt', 'x96_shadowcnr215_off.txt'}); check('bright + pink, tint, shadow off: no native call', (s, nat, logs) == (0, [], []))
s, nat, _ = crg({'X96ID': '3', 'X96SVISO212': Integer(400)}, markers={'x96_hlpink212_off.txt'}); check('bright + pink off: tint + deep-shadow NR', nat[0][7:] == (0, 12))
s, nat, _ = crg({'X96ID': '3', 'X96SVISO212': Integer(3200)}, markers={'x96_cnr212_off.txt'}); check('cnr off: pink + tint + deep-shadow, s kept', s == 256 and nat[0][7:] == (256, 14))
s, nat, _ = crg({'X96ID': '3', 'X96SVISO212': Integer(3200)}, markers={'x96_ray212_off.txt'}); check('ray off: s 0, pink + tint + deep-shadow', s == 0 and nat[0][7:] == (0, 14))
s, nat, logs = crg({'X96ID': '1', 'X96SVISO212': Integer(3200)}); check('front camera: nothing', (s, nat, logs) == (0, [], []))
s, nat, logs = crg({'X96ID': '3', 'X96SVISO212': Integer(3200)}, ch=1); check('1 channel: nothing', (s, nat, logs) == (0, [], []))
s, nat, logs = crg({'X96ID': '3', 'X96SVISO212': Integer(3200)}, on=False); check('X96 off: nothing', (s, nat, logs) == (0, [], []))
# probe213 (ByteBuffer, rs, w, h, quad)
class BBuf:
    def __init__(s, cap, direct=True): s.cap, s.direct = cap, direct
def probe(buf, rs=16384, w=8192, h=6144, quad=1, markers=(), rc=1):
    wd = World({'X96ID': '3'}, markers=set(markers)); wd.native = []; wd.probe_rc = rc
    run(wd, 'probe213', [buf, rs, w, h, quad]); return wd.native, wd.logs
nat, logs = probe(BBuf(16384 * 6144))
check('probe213: native p(addr, w, h, rs, quad) and the 21-value log', nat == [('p', 0x5000_0000, None, 8192, 6144, 16384, 1)] and logs[0].startswith('X96_213 RAW_PROBE id=3 quad=1 |') and logs[0].endswith(' '.join(str(1000 + i) for i in range(2, 23))))
nat, logs = probe(BBuf(16384 * 6144), rc=0); check('probe213: rate-limited -> no log', len(nat) == 1 and logs == [])
nat, logs = probe(BBuf(100)); check('probe213: small buffer -> no native call', (nat, logs) == ([], []))
nat, logs = probe(BBuf(16384 * 6144), rs=1000); check('probe213: row stride < 2w -> no native call', (nat, logs) == ([], []))
nat, logs = probe(BBuf(16384 * 6144, direct=False)); check('probe213: heap buffer -> no native call', (nat, logs) == ([], []))
nat, logs = probe(BBuf(16384 * 6144), markers={'x96_probe213_off.txt'}); check('probe213: off marker', (nat, logs) == ([], []))
# dump214 (frame, w, h, quad)
class Plane:
    def __init__(s, buf, rs): s.buf, s.rs = buf, rs
class Frame:
    def __init__(s, plane, ts): s.plane, s.ts = plane, ts
Prw_ = g['Prw']
def dump(props, markers=('x96_rawdump214_on.txt',), w_=8160, h_=6128, quad=1, cap=16384 * 6128, now=100_000):
    wd = World(props, markers=set(markers)); wd.native = []; wd.files = []; wd.written = 0; wd.closed = 0; wd.now = now; wd.mode = 0
    fr = Prw_(); fr.planes = [Plane(BBuf(cap), 16384)]; fr.ts = 1234567
    run(wd, 'dump214', [fr, w_, h_, quad]); return wd
wd = dump({'X96ID': '3', 'X96ZET': g['Long'](100_000_000), 'X96ZISO': Integer(1600)})
check('dump214: file name, whole frame written in chunks, closed, two log lines',
      wd.files == ['/sdcard/Download/X96RAW_1234567_id3_8160x6128_rs16384_q1_m0.raw16'] and wd.written == 16384 * 6128 and wd.closed == 1
      and wd.logs[0].startswith('X96_214 RAW_DUMP saved Download/X96RAW_1234567_id3_8160x6128_rs16384_q1_m0.raw16 bytes=100401152 ms=1000')
      and wd.logs[1].startswith('X96_214 RAW_DUMP meta X96ZET=100000000 X96ZISO=1600'))
wd = dump({'X96ID': '3', 'X96DUMP214': g['Long'](99_000)}); check('dump214: within 8 s of the last dump -> nothing', wd.files == [] and wd.logs == [])
wd = dump({'X96ID': '3', 'X96DUMP214': g['Long'](80_000)}); check('dump214: 8 s later -> dumps again', len(wd.files) == 1)
wd = dump({'X96ID': '3'}, markers=()); check('dump214: no marker -> nothing', wd.files == [] and wd.logs == [])
wd = dump({'X96ID': '4'}, w_=8192 | (5 << 16)); check('dump214: UW packed width -> nothing', wd.files == [])
wd = dump({'X96ID': '3'}, cap=1000); check('dump214: buffer smaller than rs*h -> nothing', wd.files == [])
# edge215 (ByteBuffer, rs, w, h)
def edge(buf, rc, markers=()):
    wd = World({'X96ID': '5'}, markers=set(markers)); wd.native = []; wd.edge_rc = rc
    run(wd, 'edge215', [buf, 16384, 8192, 6144]); return wd.native, wd.logs
nat, logs = edge(BBuf(16384 * 6144), 65536 + 32)
check('edge215: native e(addr, w, h, rs), log with 32 columns', nat == [('e', 0x5000_0000, None, 8192, 6144, 16384)] and logs == ['X96_216 EDGE_FILL 32 columns, 0 rows filled (RAW smaller than its buffer)'])
nat, logs = edge(BBuf(16384 * 6144), 65536 + 32 + 512 * 16)
check('edge216: main frame -> 32 columns, 16 rows in the log', logs == ['X96_216 EDGE_FILL 32 columns, 16 rows filled (RAW smaller than its buffer)'])
nat, logs = edge(BBuf(16384 * 6144), 65536 + 512 * 16)
check('edge216: rows only', logs == ['X96_216 EDGE_FILL 0 columns, 16 rows filled (RAW smaller than its buffer)'])
hg = (here / 'helper_gen.py').read_text()
check('edge216: called on GR, SR and the ER output', hg.count("'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_215") == 1 and "[6, 7, 9, 10])   # X96_216 (SR)" in hg and "[8, 4, 9, 10])   # X96_216 (ER output)" in hg)
nat, logs = edge(BBuf(16384 * 6144), 32); check('edge215: filled, rate-limited -> no log', len(nat) == 1 and logs == [])
nat, logs = edge(BBuf(16384 * 6144), 0); check('edge215: nothing to fill -> no log', len(nat) == 1 and logs == [])
nat, logs = edge(BBuf(100), 65568); check('edge215: small buffer -> no native call', nat == [])
nat, logs = edge(BBuf(16384 * 6144), 65568, markers={'x96_edge215_off.txt'}); check('edge215: off marker', nat == [])
print(n, 'X96_212..216 checks PASS')
