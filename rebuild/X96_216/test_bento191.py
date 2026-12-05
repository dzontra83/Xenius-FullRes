#!/usr/bin/env python3
"""Host execution of the generated X96_191 Bento ultrashort bytecode (not Android/ART).

A small Dalvik interpreter runs Lacquire;->bracket149 -> zsl186 (and the real valid149, vf158, teleExp158 from the
same DEX) against mocked Properties / clock / builder, for ZSL (he()=false) scenarios. Checks which request is
returned, the ET/ISO set on the builder, the metadata keys and the log reason. Usage: python3 test_zsl186.py [dex]
"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent; sys.path.insert(0, str(here))
from dex import Dex
d = Dex(sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_191.dex'))
METHODS = {}
for mi in d.code:
    name = d.mname(mi); text = d.dis(mi); head = text.splitlines()[0]
    regs, ins = map(int, re.search(r'regs=(\d+) ins=(\d+)', head).groups())
    code = {}
    for l in text.splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: code[int(m.group(1))] = (m.group(2), m.group(3))
    METHODS[name.split('->')[1].split('(')[0] if name.startswith('Lacquire;') else name] = (name, regs, ins, code)

class Long(int): pass
class Integer(int): pass
class Pair:
    def __init__(s, a, b): s.first, s.second = a, b
class Builder:
    def __init__(s): s.vals = {}; s.built = 0
class Req:
    def __init__(s, vals): s.vals = dict(vals)

class World:
    def __init__(s, props, now=10_000, markers=(), he=False):
        s.props, s.now, s.markers, s.he, s.logs, s.sleeps = dict(props), now, set(markers), he, [], 0

def run(w, mname, args):
    name, regs, ins, code = METHODS[mname]
    R = [None] * regs; R[regs - ins:] = args
    pcs = sorted(code); nxt = {p: pcs[i + 1] for i, p in enumerate(pcs[:-1])}
    pc, last, steps = 0, None, 0
    def rv(s): return [int(x) for x in re.findall(r'v(\d+)', s)]
    def tgt(s): return int(re.search(r'-> (\d+)', s).group(1))
    while True:
        steps += 1; assert steps < 10000, 'loop'
        op, a = code[pc]; r = rv(a.split('}')[0] if '{' in a else a)
        if '/range' in op:
            lo, hi = map(int, re.search(r'\{v(\d+) \.\. v(\d+)\}', a).groups()); r = list(range(lo, hi + 1))
        if op.startswith('invoke'):
            sig = a.split('}, ')[1]; argv = []
            regs_ = r
            if 'J)' in sig or '(J' in sig:   # wide args: pass pairs as single values
                pass
            vals = [R[i] for i in regs_]
            last = call(w, sig, vals)
        elif op.startswith('move-result'): R[r[0]] = last
        elif op == 'const-string': R[r[0]] = re.search(r"'(.*)'", a).group(1)
        elif op in ('const/4', 'const/16', 'const', 'const-wide/16', 'const-wide/32', 'const-wide') or op.startswith('const/'):
            R[r[0]] = int(a.split(', ')[1])
        elif op == 'instance-of':
            t = a.split(', ')[2]; o = R[r[1]]
            R[r[0]] = int({'Ljava/lang/Long;': isinstance(o, Long), 'Ljava/lang/Integer;': isinstance(o, Integer), 'Lprw;': isinstance(o, Prw), 'Landroid/hardware/camera2/CaptureRequest;': True}[t])
        elif op == 'check-cast': pass
        elif op == 'iget-object': R[r[0]] = getattr(R[r[1]], a.split('->')[1].split(':')[0])
        elif op == 'sget-object': R[r[0]] = a.split('->')[1].split(':')[0]
        elif op.split('/')[0] in ('move-object', 'move-wide', 'move'): R[r[0]] = R[r[1]]
        elif op == 'mul-int': R[r[0]] = R[r[1]] * R[r[2]]
        elif op == 'sub-long': R[r[0]] = R[r[1]] - R[r[2]]
        elif op == 'cmp-long': x, y = R[r[1]], R[r[2]]; R[r[0]] = (x > y) - (x < y)
        elif op == 'sub-long/2addr': R[r[0]] = R[r[0]] - R[r[1]]
        elif op == 'shr-long/2addr': R[r[0]] = R[r[0]] >> R[r[1]]   # X96_191
        elif op == 'add-long/2addr': R[r[0]] = R[r[0]] + R[r[1]]
        elif op == 'mul-long/2addr': R[r[0]] = R[r[0]] * R[r[1]]
        elif op == 'or-int/2addr': R[r[0]] = R[r[0]] | R[r[1]]   # X96_212 bal212
        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])
        elif op == 'long-to-int': R[r[0]] = R[r[1]]
        elif op == 'int-to-long': R[r[0]] = R[r[1]]
        elif op == 'add-int/lit8': R[r[0]] = R[r[1]] + int(a.split(', ')[2])
        elif op == 'new-instance': R[r[0]] = [] if 'StringBuilder' in a else {} if 'ConcurrentHashMap' in a else object()
        elif op.startswith('if-'):
            cond = op[3:]; x = R[r[0]]
            if cond.endswith('z'):
                nul = (x is None or (isinstance(x, int) and not isinstance(x, bool) and x == 0) or x is False)
                c = {'eqz': lambda: nul, 'nez': lambda: not nul, 'ltz': lambda: x < 0, 'gtz': lambda: x > 0, 'lez': lambda: x <= 0, 'gez': lambda: x >= 0}[cond]()
            else:
                y = R[r[1]]; c = {'eq': lambda: x is y or x == y, 'ne': lambda: not (x is y or x == y), 'lt': lambda: x < y, 'gt': lambda: x > y, 'le': lambda: x <= y, 'ge': lambda: x >= y}[cond]()
            if c: pc = tgt(a); continue
        elif op.startswith('goto'): pc = tgt(a); continue
        elif op.startswith('return'):
            return None if op == 'return-void' else R[r[0]]
        elif op == 'move-exception': raise AssertionError('exception path reached')
        else: raise AssertionError('unsupported ' + op + ' ' + a)
        pc = nxt[pc]

def call(w, sig, v):
    if 'stopRepeating' in sig: w.stops = getattr(w, 'stops', 0) + 1; return None
    if 'LX96V;->ri()' in sig: w.ris = getattr(w, 'ris', 0) + 1; return None
    if sig.startswith('LX96V;->') and '()LX96V;' in sig: return object()
    if 'Lacquire;->on()' in sig: return int(w.on50)
    if 'Lacquire;->map148(' in sig: w.mapped.append((v[0], v[1])); return None
    if 'Ljava/util/Iterator;->hasNext' in sig: return int(v[0][1] < len(v[0][0]))
    if 'Ljava/util/Iterator;->next' in sig: x = v[0][0][v[0][1]]; v[0][1] += 1; return x
    if 'ConcurrentLinkedQueue;->iterator' in sig: return [list(v[0]), 0]
    if 'ConcurrentLinkedQueue;->remove' in sig:
        if v[1] in v[0]: v[0].remove(v[1]); return 1
        return 0
    if 'ConcurrentLinkedQueue;->poll' in sig: return v[0].pop(0) if v[0] else None
    if 'ConcurrentHashMap;-><init>' in sig: return None
    if 'ConcurrentHashMap;->containsKey' in sig: return int(int(v[1]) in v[0])
    if 'ConcurrentHashMap;->put' in sig: v[0][int(v[1])] = v[2]; return None
    if 'Lpng;->d()' in sig: return v[0].ts
    if 'Lprw;->d()' in sig: return v[0].ts
    if 'SystemClock;->elapsedRealtime' in sig: return w.now_ms
    if 'CaptureResult;->get' in sig: return v[0].get(v[1])
    if 'CaptureRequest$Builder;->set' in sig: v[0].vals[v[1]] = v[2]; return None
    if sig.startswith('Lacquire;->'):
        m = sig.split('->')[1].split('(')[0]
        if m == 'flag154': return int(v[0] in w.markers)
        if m == 'lg': w.logs.append(v[0]); return None
        if m == 'he': return int(w.he)
        if m in METHODS: return run(w, m, v)
        raise AssertionError('unmocked ' + sig)
    if 'getProperties' in sig: return w.props
    if 'Pref;->MenuValue(' in sig: return w.mode
    if 'Lacquire;->on()' in sig: return int(w.on50)
    if 'Lprw;->a()' in sig: return v[0].fmt
    if 'Lprw;->b()' in sig: return v[0].h
    if 'Lprw;->c()' in sig: return v[0].w
    if 'Lprw;->d()' in sig: return v[0].ts
    if 'Lprw;->g()' in sig: return v[0].planes
    if 'List;->size()' in sig: return len(v[0])
    if 'List;->get(' in sig: return v[0][v[1]]
    if 'getPixelStride' in sig: return v[0].ps
    if 'getRowStride' in sig: return v[0].rs
    if 'getBuffer' in sig: return v[0].buf
    if 'ByteBuffer;->remaining' in sig: return len(v[0])
    if 'isReadOnly' in sig: return int(v[0].ro)
    if 'isDirect' in sig: return int(v[0].direct)
    if 'Long;->valueOf' in sig: return Long(v[0])
    if 'Integer;->valueOf' in sig: return Integer(v[0])   # X96_209: zsl186 re-boxes the balanced ISO
    if 'HashSet;-><init>' in sig: return None
    if 'HashSet;->size' in sig: return len(v[0])
    if 'HashSet;->clear' in sig: v[0].clear(); return None
    if 'HashSet;->add' in sig: n = len(v[0]); v[0].add(int(v[1])); return int(len(v[0]) > n)
    if 'BufferUtils;->a' in sig: return 0x7000
    if 'nanoTime' in sig: w.t += 1000; return w.t
    if 'X96Cfa187;->q' in sig: w.calls.append(tuple(v)); return 1   # v = (addr, high half of the wide pair, w, h, rowStride, inv)
    if 'currentTimeMillis' in sig: return w.now
    if 'Thread;->sleep' in sig: w.sleeps += 1; return None
    if 'Map;->get' in sig: return w.props.get(v[1])
    if 'Map;->put' in sig: w.props[v[1]] = v[2]; return None
    if 'Map;->remove' in sig: return w.props.pop(v[1], None)
    if 'longValue' in sig or 'intValue' in sig: return int(v[0])
    if 'Object;->equals' in sig: return int(v[0] == v[1])
    if 'Builder;->set' in sig: v[0].vals[v[1]] = v[2]; return None
    if 'Builder;->build' in sig: v[0].built += 1; return Req(v[0].vals)
    if 'StringBuilder;-><init>' in sig: return None
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    if 'StringBuilder;->toString' in sig: return ''.join(v[0])
    raise AssertionError('unmocked ' + sig)



class Prw:
    def __init__(s, ts): s.ts = ts
class Png:
    def __init__(s, ts): s.ts = ts
    def __repr__(s): return 'Png(%d)' % s.ts
class Res(dict): pass
def world(props):
    w = World(dict(props), markers={'x96_bento16_on197.txt'}); w.mode, w.on50, w.t, w.calls, w.mapped, w.now_ms = 2, True, 0, [], [], 0; return w
n = 0
def check(desc, cond):
    global n; assert cond, desc; n += 1
ms = 1_000_000
GEN, CB = object(), object()
# --- zsl186 builds the ultra request (187 device plan: 5.23 ms ISO50 first, 9.22 ms ISO233 second) ---
base = dict(X96PT=Long(9_800), X96PSZ=Long(2), X96VET=Long(10 * ms), X96VISO=Integer(155), X96ID='3', X96MTS189=Long(5000))
plan = dict(X96PET=Long(5_233_329), X96PISO=Integer(50), X96P2=Pair(Long(9_224_935), Integer(233)))
w = world({**base, **plan}); w.now = 10_000; b = Builder(); bl = Req({})
out = run(w, 'zsl186', [b, bl])
ureq = w.props.get('X96UREQ189')
check('191: ultra request = regular ET/16, regular ISO', ureq is not None and ureq.vals['SENSOR_EXPOSURE_TIME'] == 9_224_935 >> 4 and ureq.vals['SENSOR_SENSITIVITY'] == 233)
w2 = world({**base, **plan}); w2.now = 10_000; w2.markers = set(); run(w2, 'zsl186', [Builder(), Req({})])
check('197 default (no marker): GCam plan ultrashort', w2.props['X96UREQ189'].vals['SENSOR_EXPOSURE_TIME'] == 5_233_329 and w2.props['X96UREQ189'].vals['SENSOR_SENSITIVITY'] == 50)
w3 = world({**base, **plan, 'X96PET': Long(300_000), 'X96PISO': Integer(50)}); w3.now = 10_000; run(w3, 'zsl186', [Builder(), Req({})])
check('191: GCam plan already darker -> kept', w3.props['X96UREQ189'].vals['SENSOR_EXPOSURE_TIME'] == 300_000 and any('kept GCam ultrashort' in l for l in w3.logs))
w4 = world({**base, 'X96PET': Long(1_000_000), 'X96PISO': Integer(200), 'X96P2': Pair(Long(1_200_000), Integer(800))}); w4.now = 10_000; run(w4, 'zsl186', [Builder(), Req({})])
check('191: ET floor 0.1 ms', w4.props['X96UREQ189'].vals['SENSOR_EXPOSURE_TIME'] == 100_000 and w4.props['X96UREQ189'].vals['SENSOR_SENSITIVITY'] == 800)
check('regular request still the larger group', out.vals['SENSOR_EXPOSURE_TIME'] == 9_224_935 and out.vals['SENSOR_SENSITIVITY'] == 233)
check('190: no fire snapshot in zsl186, empty set', 'X96FIRETS189' not in w.props and w.props['X96USET189'] == {})
w = world({**base, **plan}); w.now = 10_000; w.markers = {'x96_bento189_off.txt'}; out = run(w, 'zsl186', [Builder(), Req({})])
check('marker: no ultra', 'X96UREQ189' not in w.props and out.vals['SENSOR_SENSITIVITY'] == 233)
w = world({**base, 'X96PET': Long(9_224_935), 'X96PISO': Integer(233), 'X96P2': Pair(Long(5_233_329), Integer(50))}); w.now = 10_000; run(w, 'zsl186', [Builder(), Req({})])
check('regular-first plan: no ultra', 'X96UREQ189' not in w.props and any('not ultrashort-first' in l for l in w.logs))
w = world({**base, 'X96PSZ': Long(1), 'X96PET': Long(9_224_935), 'X96PISO': Integer(233)}); w.now = 10_000; run(w, 'zsl186', [Builder(), Req({})])
check('single group: no ultra', 'X96UREQ189' not in w.props)
w = world({k: v for k, v in {**base, **plan}.items() if k != 'X96MTS189'}); w.now = 10_000; run(w, 'zsl186', [Builder(), Req({})])
check('190: ultra built without any Lila.d timestamp', 'X96UREQ189' in w.props)
# --- ultra189 recorder ---
U, R = Req({}), Req({})
w = world({'X96UREQ189': U, 'X96USET189': {}}); run(w, 'ultra189', [U, Res({'SENSOR_TIMESTAMP': Long(777)})]); run(w, 'ultra189', [R, Res({'SENSOR_TIMESTAMP': Long(778)})])
check('only the ultra request recorded', w.props['X96USET189'] == {777: Long(777)})
check('190: first ultra result sets the Bento boundary', w.props['X96FIRETS189'] == 777)
run(w, 'ultra189', [U, Res({'SENSOR_TIMESTAMP': Long(900)})])
check('190: retried ultra result keeps the first boundary', w.props['X96FIRETS189'] == 777 and 900 in w.props['X96USET189'])
w = world({'X96UREQ189': U, 'X96USET189': {}}); run(w, 'ultra189', [R, Res({'SENSOR_TIMESTAMP': Long(5)})])
check('190: regular result never sets the boundary', 'X96FIRETS189' not in w.props)
# --- takeInner150 ---
def take(props, q, orig_ts, now_ms=0):
    w = world({'X96GEN150': GEN, 'X96CB148': CB, 'X96Q': q, **props}); w.now_ms = now_ms
    return w, run(w, 'takeInner150', [GEN, Prw(orig_ts)])
q = [Png(1), Png(2), Png(3)]; w, got = take({}, q, 100)
check('no ultra: FIFO', got.ts == 1 and [p.ts for p in q] == [2, 3])
st = {'X96USET189': {20: 1}, 'X96FIRETS189': Long(1000)}
q = [Png(20), Png(21), Png(22)]; w, got = take(dict(st), q, 900)
check('reference slot skips the ultra frame', got.ts == 21 and [p.ts for p in q] == [20, 22])
q = [Png(21), Png(20), Png(22)]; w, got = take(dict(st), q, 1500)
check('first PSL slot takes the ultra frame', got.ts == 20 and w.props['X96UGIVEN189'] == 20 and any('BENTO_ULTRA slot' in l for l in w.logs))
q = [Png(21), Png(22)]; w, got = take({**st, 'X96UGIVEN189': Long(20)}, q, 1600)
check('second PSL slot: regular', got.ts == 21)
q = [Png(21)]; w, got = take(dict(st), q, 1500, now_ms=10_000)
check('ultra not yet there: wait (no frame), timer started', got in (None, 0) and w.props['X96UWAIT189'] == 10_000 and q[0].ts == 21)
q = [Png(21)]; w, got = take({**st, 'X96UWAIT189': Long(10_000)}, q, 1500, now_ms=11_000)
check('still within 1.5 s: wait', got in (None, 0))
q = [Png(21)]; w, got = take({**st, 'X96UWAIT189': Long(10_000)}, q, 1500, now_ms=11_600)
check('after 1.5 s: regular fallback', got.ts == 21 and w.props['X96UGIVEN189'] == 'fallback')
q = [Png(20)]; w, got = take(dict(st), q, 900)
check('only the ultra frame queued: reference slot waits', got in (None, 0) and q[0].ts == 20)
w = world({'X96GEN150': object(), 'X96CB148': CB, 'X96Q': [Png(1)]}); got = run(w, 'takeInner150', [GEN, Prw(1)])
check('other generation: none', got in (None, 0))
# 189 device case: ring frames given newest-first before the ultra result; GCam's own Bento capture comes last.
ring = [251780147140352 - 33_330_208 * i for i in range(14)]
st0 = {'X96USET189': {}}
q = [Png(251780644375169 + 33_330_000 * i) for i in range(3)]; w, got = take(dict(st0), q, ring[0])
check('190 device case: no ultra result yet -> newest ring frame is regular (189 waited 1.5 s here)', got.ts == 251780644375169 and not w.logs)
ULT = 251780611045169; st1 = {'X96USET189': {ULT: 1}, 'X96FIRETS189': Long(ULT)}
q = [Png(ULT), Png(251780644375169)]; w, got = take(dict(st1), q, ring[5])
check('190 device case: older ring frame regular, ultra kept', got.ts == 251780644375169 and [p.ts for p in q] == [ULT])
q = [Png(ULT), Png(251782077565169)]; w, got = take(dict(st1), q, 251782867717937)
check('190 device case: GCam post-shutter Bento frame gets the ultra frame', got.ts == ULT and w.props['X96UGIVEN189'] == ULT)
# --- 191 preview pause probe ---
SESS = object()
w = world({}); w.now = 50_000; run(w, 'vparm191', [SESS])
check('pause off by default', 'X96VPU191' not in w.props and getattr(w, 'stops', 0) == 0)
w = world({}); w.now = 50_000; w.markers = {'x96_vfpause191_on.txt'}; run(w, 'vparm191', [SESS])
check('pause armed: deadline +1.5 s, preview stopped', w.props['X96VPU191'] == 51_500 and w.stops == 1)
w.now = 50_600; run(w, 'pause191', [SESS]); run(w, 'pause191', [SESS])
check('inside window: GCam repeating stopped again, logged once', w.stops == 3 and sum('VF_PAUSE preview stopped' in l for l in w.logs) == 1)
w.now = 51_600; run(w, 'pause191', [SESS])
check('after window: one re-send, window closed', getattr(w, 'ris', 0) == 1 and 'X96VPU191' not in w.props)
run(w, 'pause191', [SESS])
check('closed window: nothing more', w.ris == 1 and w.stops == 3)
print(n, 'X96_191 Bento + pause execution checks PASS')
