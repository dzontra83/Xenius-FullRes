#!/usr/bin/env python3
"""Host execution of the generated X96_186 bytecode (not Android/ART).

A small Dalvik interpreter runs Lacquire;->bracket149 -> zsl186 (and the real valid149, vf158, teleExp158 from the
same DEX) against mocked Properties / clock / builder, for ZSL (he()=false) scenarios. Checks which request is
returned, the ET/ISO set on the builder, the metadata keys and the log reason. Usage: python3 test_zsl186.py [dex]
"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent; sys.path.insert(0, str(here))
from dex import Dex
d = Dex(sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_186.dex'))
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
        s.mode = 2   # X96_202: quick_save (2 = GR)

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
        if op.startswith('invoke'):
            sig = a.split('}, ')[1]; argv = []
            regs_ = r
            if 'J)' in sig or '(J' in sig:   # wide args: pass pairs as single values
                pass
            vals = [R[i] for i in regs_]
            last = call(w, sig, vals)
        elif op.startswith('move-result'): R[r[0]] = last
        elif op == 'const-string': R[r[0]] = re.search(r"'(.*)'", a).group(1)
        elif op in ('const/4', 'const/16', 'const', 'const-wide/16', 'const-wide/32', 'const-wide'):
            R[r[0]] = int(a.split(', ')[1])
        elif op == 'instance-of':
            t = a.split(', ')[2]; o = R[r[1]]
            R[r[0]] = int({'Ljava/lang/Long;': isinstance(o, Long), 'Ljava/lang/Integer;': isinstance(o, Integer)}[t])
        elif op == 'check-cast': pass
        elif op == 'iget-object': R[r[0]] = getattr(R[r[1]], a.split('->')[1].split(':')[0])
        elif op == 'sget-object': R[r[0]] = a.split('->')[1].split(':')[0]
        elif op in ('move-object', 'move-wide', 'move'): R[r[0]] = R[r[1]]
        elif op == 'cmp-long': x, y = R[r[1]], R[r[2]]; R[r[0]] = (x > y) - (x < y)
        elif op == 'sub-long/2addr': R[r[0]] = R[r[0]] - R[r[1]]
        elif op == 'shr-long/2addr': R[r[0]] = R[r[0]] >> R[r[1]]   # X96_191
        elif op == 'add-long/2addr': R[r[0]] = R[r[0]] + R[r[1]]
        elif op == 'mul-long/2addr': R[r[0]] = R[r[0]] * R[r[1]]
        elif op == 'or-int/2addr': R[r[0]] = R[r[0]] | R[r[1]]   # X96_212 bal212
        elif op == 'long-to-int': R[r[0]] = R[r[1]]
        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])
        elif op == 'int-to-long': R[r[0]] = R[r[1]]
        elif op == 'add-int/lit8': R[r[0]] = R[r[1]] + int(a.split(', ')[2])
        elif op == 'new-instance': R[r[0]] = [] if 'StringBuilder' in a else {} if 'ConcurrentHashMap' in a else object()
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
    if sig.startswith('Lacquire;->'):
        m = sig.split('->')[1].split('(')[0]
        if m == 'flag154': return int(v[0] in w.markers)
        if m == 'lg': w.logs.append(v[0]); return None
        if m == 'he': return int(w.he)
        if m in METHODS: return run(w, m, v)
        raise AssertionError('unmocked ' + sig)
    if 'getProperties' in sig: return w.props
    if 'currentTimeMillis' in sig: return w.now
    if 'Thread;->sleep' in sig: w.sleeps += 1; return None
    if 'Map;->get' in sig: return w.props.get(v[1])
    if 'Map;->put' in sig: w.props[v[1]] = v[2]; return None
    if 'Map;->remove' in sig: return w.props.pop(v[1], None)
    if 'longValue' in sig or 'intValue' in sig: return int(v[0])
    if 'Pref;->MenuValue(' in sig: return w.mode
    if 'Object;->equals' in sig: return int(v[0] == v[1])
    if 'Builder;->set' in sig: v[0].vals[v[1]] = v[2]; return None
    if 'Builder;->build' in sig: v[0].built += 1; return Req(v[0].vals)
    if 'StringBuilder;-><init>' in sig: return None
    if 'ConcurrentHashMap;-><init>' in sig: return None
    if 'Long;->valueOf' in sig: return Long(v[0])   # X96_190: zsl186 also builds the Bento ultra set
    if 'Integer;->valueOf' in sig: return Integer(v[0])   # X96_209: zsl186 re-boxes the balanced ISO
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    if 'StringBuilder;->toString' in sig: return ''.join(v[0])
    raise AssertionError('unmocked ' + sig)

ms = 1_000_000
def zsl(props, **kw):
    base = dict(X96PT=Long(9_800), X96PSZ=Long(2), X96VET=Long(20 * ms), X96VISO=Integer(239), X96ID='3', X96SHORT149='old')
    base.update(props); base = {k: v for k, v in base.items() if v is not None}
    w = World(base, **kw); b = Builder(); baseline = Req({'base': 1})
    out = run(w, 'bracket149', [b, baseline])
    return w, b, out, baseline
EXPOSE, ISO = 'SENSOR_EXPOSURE_TIME', 'SENSOR_SENSITIVITY'
n = 0
def check(desc, cond):
    global n; assert cond, desc; n += 1

# 181 lamp scene: short PSL 7.74 ms ISO50 + regular 9.56 ms ISO107, VF 20 ms ISO239 -> regular, either order.
for first, second in (((7_740_000, 50), (9_560_000, 107)), ((9_560_000, 107), (7_740_000, 50))):
    w, b, out, base = zsl(dict(X96PET=Long(first[0]), X96PISO=Integer(first[1]), X96P2=Pair(Long(second[0]), Integer(second[1]))))
    check('lamp: plan request', out is not base and out.vals[EXPOSE] == 9_560_000 and out.vals[ISO] == 107)
    check('lamp: metadata', w.props['X96ZET'] == 9_560_000 and w.props['X96ZISO'] == 107 and w.props['X96RISO'] == 107 and 'X96SHORT149' not in w.props)
    check('lamp: log', any(l.startswith('X96_186 ZSL_PLAN ET=9560000 ISO=107') for l in w.logs))
# second group arrives late: waits (sleep) and still uses the first; with no second group -> single plan after ~10 sleeps
w, b, out, base = zsl(dict(X96PET=Long(9_560_000), X96PISO=Integer(107)))
check('single group after wait', out is not base and out.vals[ISO] == 107 and w.sleeps == 10)
w, b, out, base = zsl(dict(X96PSZ=Long(1), X96PET=Long(9_560_000), X96PISO=Integer(107)))
check('one-frame vector: no wait', out is not base and w.sleeps == 0)
reasons = {
    'disabled': (dict(X96PET=Long(9 * ms), X96PISO=Integer(100)), dict(markers={'x96_zslplan186_off.txt'})),
    'manual': (dict(X96PET=Long(9 * ms), X96PISO=Integer(100), X96MANUALNS=Long(5)), {}),
    'third_group': (dict(X96PET=Long(9 * ms), X96PISO=Integer(100), X96P2BAD=True), {}),
    'missing_time': (dict(X96PT=None, X96PET=Long(9 * ms), X96PISO=Integer(100)), {}),
    'stale': (dict(X96PT=Long(8_000), X96PET=Long(9 * ms), X96PISO=Integer(100)), {}),
    'future_time': (dict(X96PT=Long(10_500), X96PET=Long(9 * ms), X96PISO=Integer(100)), {}),
    'missing_size': (dict(X96PSZ=Long(0), X96PET=Long(9 * ms), X96PISO=Integer(100)), {}),
    'invalid_plan': (dict(X96PET=Long(9 * ms), X96PISO=Integer(6400)), {}),
    'invalid_second': (dict(X96PET=Long(9 * ms), X96PISO=Integer(100), X96P2=Pair(Long(9 * ms), Integer(4000))), {}),
    'long_et': (dict(X96PET=Long(60 * ms), X96PISO=Integer(50), X96VET=Long(100 * ms), X96VISO=Integer(800)), {}),
    'invalid_vf': (dict(X96PET=Long(9 * ms), X96PISO=Integer(100), X96VET=None), {}),
    'above_vf': (dict(X96PET=Long(40 * ms), X96PISO=Integer(300)), {}),   # 2.5x VF
    'dark': (dict(X96PET=Long(10 * ms), X96PISO=Integer(100), X96VET=Long(50 * ms), X96VISO=Integer(3200)), {}),
}
for reason, (props, kw) in reasons.items():
    w, b, out, base = zsl(props, **kw)
    check(reason + ': baseline kept', out is base and b.built == 0 and 'X96ZET' not in w.props)
    check(reason + ': logged', any('reason=' + reason + ';' in l for l in w.logs))
# Bright viewfinder (<= 10 ms*ISO100): no lower bound even at 1/50 of VF.
w, b, out, base = zsl(dict(X96PET=Long(100_000), X96PISO=Integer(50), X96VET=Long(5 * ms), X96VISO=Integer(100)))
check('bright: deep plan accepted', out is not base and out.vals[EXPOSE] == 100_000)
# Dim viewfinder: 174-accepted GR ratios (0.075-0.098 of VF) pass, 1/20 is rejected.
w, b, out, base = zsl(dict(X96PET=Long(14_907_500), X96PISO=Integer(100), X96VET=Long(59_999_986), X96VISO=Integer(329)))
check('dim 0.075: accepted', out is not base)
w, b, out, base = zsl(dict(X96PET=Long(10 * ms), X96PISO=Integer(100), X96VET=Long(50 * ms), X96VISO=Integer(400)))
check('dim 1/20: rejected', out is base)
# 188: 187 device case 1.39x VF and exactly 2x accepted.
w, b, out, base = zsl(dict(X96PET=Long(9224935), X96PISO=Integer(233), X96VET=Long(9999992), X96VISO=Integer(155)))
check('1.39x VF accepted (188)', out is not base and out.vals[ISO] == 233)
w, b, out, base = zsl(dict(X96PET=Long(20 * ms), X96PISO=Integer(478)))
check('2x VF accepted (188)', out is not base)
# Equal to VF: accepted.
w, b, out, base = zsl(dict(X96PET=Long(20 * ms), X96PISO=Integer(239)))
check('plan == VF accepted', out is not base)
# Enhanced is not routed to zsl186.
w, b, out, base = zsl(dict(X96PET=Long(9 * ms), X96PISO=Integer(100)), he=True)
check('enhanced not zsl186', not any('X96_186' in l for l in w.logs))
# X96_202: ER/SR ZSL exposure x0.6 opt-in
def zsl202(mode, markers):
    base = dict(X96PT=Long(9_800), X96PSZ=Long(2), X96VET=Long(20 * ms), X96VISO=Integer(239), X96ID='3', X96SHORT149='old', X96PET=Long(9_560_000), X96PISO=Integer(107), X96P2=Pair(Long(7_740_000), Integer(50)))
    w = World(base, markers=markers); w.mode = mode; b = Builder(); bl = Req({'base': 1}); out = run(w, 'bracket149', [b, bl]); return w, out
w, out = zsl202(1, {'x96_ersr_ev_on215.txt'})
check('215 ER/SR with x96_ersr_ev_on215: ET x0.6, ISO kept', out.vals[EXPOSE] == 5_736_000 and out.vals[ISO] == 107 and w.props['X96ZET'] == 5_736_000 and any('X96_202' in l for l in w.logs))
w, out = zsl202(0, set()); check('215 ER/SR default: plan ET (202 reduction opt-in)', out.vals[EXPOSE] == 9_560_000)
w, out = zsl202(2, {'x96_ersr_ev_on215.txt'}); check('203 GR: plan ET', out.vals[EXPOSE] == 9_560_000)
print(n, 'zsl186 execution checks PASS')
