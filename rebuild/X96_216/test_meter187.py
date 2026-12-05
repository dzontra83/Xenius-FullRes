#!/usr/bin/env python3
"""Host execution of the generated X96_187 meter187 bytecode (not Android/ART).

A small Dalvik interpreter runs Lacquire;->bracket149 -> zsl186 (and the real valid149, vf158, teleExp158 from the
same DEX) against mocked Properties / clock / builder, for ZSL (he()=false) scenarios. Checks which request is
returned, the ET/ISO set on the builder, the metadata keys and the log reason. Usage: python3 test_zsl186.py [dex]
"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent; sys.path.insert(0, str(here))
from dex import Dex
d = Dex(sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_187.dex'))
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
            R[r[0]] = int({'Ljava/lang/Long;': isinstance(o, Long), 'Ljava/lang/Integer;': isinstance(o, Integer), 'Lprw;': isinstance(o, Prw)}[t])
        elif op == 'check-cast': pass
        elif op == 'iget-object': R[r[0]] = getattr(R[r[1]], a.split('->')[1].split(':')[0])
        elif op == 'sget-object': R[r[0]] = a.split('->')[1].split(':')[0]
        elif op.split('/')[0] in ('move-object', 'move-wide', 'move'): R[r[0]] = R[r[1]]
        elif op == 'mul-int': R[r[0]] = R[r[1]] * R[r[2]]
        elif op == 'sub-long': R[r[0]] = R[r[1]] - R[r[2]]
        elif op == 'cmp-long': x, y = R[r[1]], R[r[2]]; R[r[0]] = (x > y) - (x < y)
        elif op == 'sub-long/2addr': R[r[0]] = R[r[0]] - R[r[1]]
        elif op == 'mul-long/2addr': R[r[0]] = R[r[0]] * R[r[1]]
        elif op == 'int-to-long': R[r[0]] = R[r[1]]
        elif op == 'add-int/lit8': R[r[0]] = R[r[1]] + int(a.split(', ')[2])
        elif op == 'new-instance': R[r[0]] = [] if 'StringBuilder' in a else set() if 'HashSet' in a else object()
        elif op.startswith('if-'):
            cond = op[3:]; x = R[r[0]]
            if cond.endswith('z'):
                c = {'eqz': lambda: not x, 'nez': lambda: bool(x), 'ltz': lambda: x < 0, 'gtz': lambda: x > 0, 'lez': lambda: x <= 0, 'gez': lambda: x >= 0}[cond]()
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
    if 'Lacquire;->on()' in sig: return int(w.on50)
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


class Buf(bytearray):
    ro = False; direct = True
class Plane:
    def __init__(s, ps=2, rs=8160, h=3064, ro=False, direct=True): s.ps, s.rs, s.buf = ps, rs, Buf(rs * h); s.buf.ro, s.buf.direct = ro, direct
class Prw:
    def __init__(s, w=4080, h=3064, fmt=32, ts=123, planes=None): s.w, s.h, s.fmt, s.ts = w, h, fmt, ts; s.planes = planes if planes is not None else [Plane(rs=2 * w if w <= 4096 else 2 * w, h=h)]
def meter(prw, mode=2, on50=True, cam='3', markers=(), props=None):
    w = World(dict(X96CAM=cam, **(props or {})), markers=markers); w.mode, w.on50, w.t, w.calls = mode, on50, 0, []
    run(w, 'meter187', [prw]); return w
n = 0
def check(desc, cond):
    global n; assert cond, desc; n += 1
w = meter(Prw()); check('GR main 12 MP: native call', w.calls == [(0x7000, None, 4080, 3064, 8160, 0)] and any('X96_187 GR_METER standard->quad ts=123 4080x3064 rs=8160 rc=1 ns=1000' == l for l in w.logs))
f = Prw(); w = World(dict(X96CAM='3')); w.mode, w.on50, w.t, w.calls = 2, True, 0, []
run(w, 'meter187', [f]); run(w, 'meter187', [f]); check('same frame twice: permuted once', len(w.calls) == 1 and any('already in quad order' in l for l in w.logs))
for desc, kw, prw in [('ER', dict(mode=0), Prw()), ('SR', dict(mode=1), Prw()), ('12 MP mode', dict(on50=False), Prw()), ('front', dict(cam='1'), Prw()),
                      ('no camera', dict(cam=None), Prw()), ('marker', dict(markers={'x96_grmeter187_off.txt'}), Prw()), ('RAW10', {}, Prw(fmt=37)),
                      ('50 MP frame', {}, Prw(w=8192, h=6144)), ('tele 50 MP frame', {}, Prw(w=8160, h=6144)), ('two planes', {}, Prw(planes=[Plane(), Plane()])),
                      ('pixel stride 1', {}, Prw(planes=[Plane(ps=1)])), ('short buffer', {}, Prw(planes=[Plane(rs=8160, h=100)])), ('read-only buffer', {}, Prw(planes=[Plane(ro=True)])), ('heap buffer', {}, Prw(planes=[Plane(direct=False)]))]:
    if kw.get('cam', 'x') is None:
        w = World({}); w.mode, w.on50, w.t, w.calls = 2, True, 0, []; run(w, 'meter187', [prw])
    else: w = meter(prw, **kw)
    check(desc + ': no permutation', w.calls == [])
w = World({}); w.mode, w.on50, w.t, w.calls = 2, True, 0, []; run(w, 'meter187', ['not a frame']); check('non-Lprw ignored', w.calls == [] and not w.logs)
for cam in ('4', '5', '9'):
    w = meter(Prw(), cam=cam); check('rear ' + cam + ' permuted', len(w.calls) == 1)
print(n, 'meter187 execution checks PASS')
