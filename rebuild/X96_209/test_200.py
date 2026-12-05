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
d = Dex(sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_200.dex'))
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
        elif op == 'NOOP': pass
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
# ---------------- X96_199 paced-capture gate (accept150) ----------------
class Img:
    def __init__(s, ts): s.ts = ts
_call199 = call
def call(w, sig, v):
    if 'Landroid/media/Image;->getWidth' in sig: return 8192
    if 'Landroid/media/Image;->getHeight' in sig: return 6144
    if 'Landroid/media/Image;->getTimestamp' in sig: return v[0].ts
    if 'Ljava/lang/Long;->valueOf' in sig: return Long(v[0])
    if 'Ljava/lang/Integer;->valueOf' in sig: return Integer(v[0])
    if 'Ljava/lang/Integer;->intValue' in sig: return int(v[0])
    if 'ConcurrentLinkedQueue;-><init>' in sig: return None
    if 'ConcurrentLinkedQueue;->offer' in sig: v[0].append(v[1]); return 1
    if 'ConcurrentLinkedQueue;->size' in sig: return len(v[0])
    if 'Lpng;-><init>' in sig: return None
    if 'CameraCaptureSession;->capture(' in sig: w.caps += 1; return 1
    return _call199(w, sig, v)
def w199(lost=0, paced=None, n=8, he=False, markers=()):
    props = {'X96Q': [], 'X96RC': Integer(20), 'X96N': Integer(n), 'X96S': 'ses', 'X96REQ': 'req', 'X96CB148': 'cb', 'X96H': 'h'}
    if lost: props['X96LOST199'] = Integer(lost)
    if paced is not None: props['X96PACED199'] = Integer(paced)
    w = World(props, markers=set(markers), he=he); w.mode, w.on50, w.t, w.calls, w.mapped, w.now_ms = 2, True, 0, [], [], 0; w.caps = 0; return w
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1
w = w199(); run(w, 'accept150', [Img(1)])
check('ZSL no loss: no paced capture, X96N kept', w.caps == 0 and int(w.props['X96N']) == 8 and any('skipped (X96_199' in l for l in w.logs))
w = w199(lost=2); run(w, 'accept150', [Img(1)])
check('ZSL 2 lost: paced capture, PACED=1, N-1', w.caps == 1 and int(w.props['X96PACED199']) == 1 and int(w.props['X96N']) == 7)
w = w199(lost=2, paced=2); run(w, 'accept150', [Img(1)])
check('ZSL 2 lost, 2 replaced: skip', w.caps == 0)
w = w199(he=True); run(w, 'accept150', [Img(1)])
check('HDR+E unchanged: paced capture', w.caps == 1 and int(w.props['X96N']) == 7 and 'X96PACED199' not in w.props)
w = w199(markers={'x96_pace199_off.txt'}); run(w, 'accept150', [Img(1)])
check('rollback marker: 197 pacing', w.caps == 1 and int(w.props['X96N']) == 7)
w = w199(n=0, lost=3); run(w, 'accept150', [Img(1)])
check('X96N exhausted: nothing', w.caps == 0)
w = w199(); run(w, 'lost199', []); run(w, 'lost199', [])
check('lost199 counts', int(w.props['X96LOST199']) == 2)
# ---------------- X96_200 he200 ----------------
class JBool:
    def __init__(s, v): s.v = v
_call200 = call
def call(w, sig, v):
    if 'Boolean;->booleanValue' in sig: return int(v[0].v)
    return _call200(w, sig, v)
w = w199(he=True); check('he200 without stored: live he()', run(w, 'he200', []) == 1)
w = w199(he=True); w.props['X96HE200'] = JBool(False); check('he200 stored ZSL wins over live HDR+E', run(w, 'he200', []) == 0)
w = w199(he=False); w.props['X96HE200'] = JBool(True); check('he200 stored HDR+E', run(w, 'he200', []) == 1)
txt = {d.mname(mi): d.dis(mi) for mi in d.code}
check('rg uses he200', any('he200' in t and 'X96_154 SHADOW_CURVE' in t for t in txt.values()))
check('begin150 stores X96HE200', any("'X96HE200'" in t and 'X96_150 BEGIN' in t for t in txt.values()))
print(n, 'X96_200 checks PASS')
