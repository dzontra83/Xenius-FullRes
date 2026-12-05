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
d = Dex(sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_198.dex'))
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
# ---------------- X96_192 ----------------
_call = call
def call(w, sig, v):
    if 'LX96Pink194;->' in sig:
        m = sig.split('->')[1].split('(')[0]; getattr(w, 'pk', []).append((m, tuple(v))); return 77 if m in ('m', 'p') else None
    if 'GcamModuleJNI;->ShotParams_bento' in sig: w.jni.append((sig.split('->')[1].split('(')[0], v[0], v[2], v[3])); return None
    return _call(w, sig, v)
_run = run
class SP:
    def __init__(s): s.a = 0xABC
n = 0
def check(desc, cond):
    global n; assert cond, desc; n += 1
def w192(markers=(), he=False, mode=2):
    w = World({}, markers=markers, he=he); w.jni = []; w.pk = []; w.mode = mode; return w
# iget-wide support (patch the interpreter by wrapping code tables): replace iget-wide with a synthetic iget-object
for k, (name, regs, ins, code) in list(METHODS.items()):
    for pc, (op, a) in list(code.items()):
        if op == 'iget-wide': code[pc] = ('iget-object', a)
sp = SP()
w = w192(); run(w, 'bento192', [sp])
check('bento193 ON by default (no marker)', len(w.jni) == 2)
w = w192(he=True); run(w, 'bento192', [sp])
check('bento192 off in HDR+E', w.jni == [])
w = w192(markers={'x96_bento_force_off193.txt'}); run(w, 'bento192', [sp]); check('off marker disables', w.jni == [])
w = w192(); run(w, 'bento192', [sp])
check('bento192 ZSL: enabled then force_apply, both true on cPtr', w.jni == [('ShotParams_bento_enabled_set', 0xABC, sp, 1), ('ShotParams_bento_force_apply_set', 0xABC, sp, 1)])
check('bento192 log', any('X96_192 BENTO_FORCE ZSL' in l for l in w.logs))
check('tcr192 ZSL default on', run(w192(), 'tcr192', []) == 1)
check('tcr192 HDR+E off', run(w192(he=True), 'tcr192', []) == 0)
check('tcr192 legacy marker off', run(w192(markers={'x96_tcr_legacy182.txt'}), 'tcr192', []) == 0)
# structure: apply hook calls bento192 right before zs; virt153 j / a reference tcr192
txt = {d.mname(mi): d.dis(mi) for mi in d.code}
ap = [t for nm, t in txt.items() if nm.startswith('Lacquire;->apply(')][0]
i1 = ap.find('Lacquire;->bento192('); i2 = ap.find('Lacquire;->zs(')
check('apply: bento192 before zs', 0 < i1 < i2)
jm = [t for nm, t in txt.items() if nm.endswith('->j()Lpic;') and not nm.startswith('Lpro;')]
check('wrapper j() uses tcr192 + new Lpic', any('tcr192' in t and 'new-instance' in t and 'Lpic;' in t for t in jm))
am = [t for nm, t in txt.items() if '->a(Landroid/hardware/camera2/CaptureResult$Key;)Ljava/lang/Object;' in nm and 'tcr192' in t]
check('wrapper a() has dynamic levels / noise profile behind tcr192', am and all(k in am[0] for k in ('SENSOR_DYNAMIC_BLACK_LEVEL', 'SENSOR_DYNAMIC_WHITE_LEVEL', 'SENSOR_NOISE_PROFILE')))
for m in (0, 1):
    w = w192(mode=m); run(w, 'bento192', [sp]); check('bento off in ER/SR mode %d' % m, w.jni == [])
    check('tcr192 off in ER/SR mode %d' % m, run(w192(mode=m), 'tcr192', []) == 0)
# ---------------- X96_195 pink fix ----------------
_call2 = call
def call(w, sig, v):
    if 'LX96Pink194;->' in sig:
        m = sig.split('->')[1].split('(')[0]; w.pk.append((m, tuple(v))); return 77 if m in ('m', 'p') else None
    if 'BufferUtils;->a' in sig: return 0x7000
    if 'InterleavedImageU8;->e' in sig or 'write_view' in sig or 'read_view' in sig: return 1
    if 'InterleavedReadViewU8_data' in sig: return 0xD000
    for f, val in (('width', 8192), ('height', 6144), ('x_stride', 3), ('y_stride', 24576), ('c_stride', 1), ('channels', 3)):
        if 'InterleavedReadViewU8_' + f + '(' in sig: return val
    return _call2(w, sig, v)
def w195(props=None, markers=(), he=False, mode=2):
    w = World(dict(props or {}), markers=markers, he=he); w.jni = []; w.pk = []; w.mode = mode; return w
w = w195(); run(w, 'bento192', [sp])
check('195 forced GR: mask cleared and X96PK194 set', ('c', ()) in w.pk and 'X96PK194' in w.props and 'X96PKBAD194' not in w.props)
w = w195({'X96PK194': True}); run(w, 'bento192', [sp])
check('195 pending earlier photo -> BAD + new PK', w.props.get('X96PKBAD194') and 'X96PK194' in w.props and len(w.jni) == 2)
w = w195(markers={'x96_blownfix_off198.txt'}); run(w, 'bento192', [sp])
check('195 off marker: no PK, force still on', 'X96PK194' not in w.props and len(w.jni) == 2)
w = w195(mode=0); run(w, 'bento192', [sp]); check('195 ER: no PK', 'X96PK194' not in w.props and w.jni == [])
w = w195({'X96PK194': True}, he=True); run(w, 'bento192', [sp]); check('195 HDR+E after pending: BAD, no new PK', w.props.get('X96PKBAD194') and 'X96PK194' not in w.props)
w = w195({'X96PK194': True}); run(w, 'mk195', ['buf', 16384])
check('mk195 calls m(addr,8192,6144,rs,990)', w.pk and w.pk[0][0] == 'm' and w.pk[0][1][0] == 0x7000 and w.pk[0][1][2:] == (8192, 6144, 16384, 990))
w = w195(); run(w, 'mk195', ['buf', 16384]); check('mk195 idle without PK', w.pk == [])
w = w195({'X96PK194': True}); run(w, 'pk195', ['img'])
check('pk195 applies with strength 256 then clears', [x[0] for x in w.pk] == ['p', 'c'] and w.pk[0][1][0] == 0xD000 and w.pk[0][1][2:] == (8192, 6144, 3, 24576, 1, 3, 256) and 'X96PK194' not in w.props)
w = w195({'X96PK194': True, 'X96PKBAD194': True}); run(w, 'pk195', ['img'])
check('pk195 BAD: skip, keeps the newer shot PK', w.pk == [] and 'X96PK194' in w.props and 'X96PKBAD194' not in w.props)
w = w195(); run(w, 'pk195', ['img']); check('pk195 idle', w.pk == [])
txt = {d.mname(mi): d.dis(mi) for mi in d.code}
mg = [t for nm, t in txt.items() if 'Lacquire;->mk195(' in t]; rg = [t for nm, t in txt.items() if 'Lacquire;->pk195(' in t]
check('hooks present (GR frame + final RGB)', len(mg) >= 1 and len(rg) >= 1)
print(n, 'X96_198 bento/TCR/pink checks PASS')
