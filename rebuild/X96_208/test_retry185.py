#!/usr/bin/env python3
"""Host check of the generated retryInner179 bytecode (not Android execution).

Walks every control-flow path of Lacquire;->retryInner179 in classes5_185.dex with a tiny symbolic interpreter and
asserts that CameraCaptureSession.capture is reached only when ALL of these hold on that path:
  X96CB148 == this callback, X96S == this session, X96H != null, rollback marker absent,
  retry count < 3, HashSet.add(frameNumber) == true; and that the count is incremented before capture.
Also checks the callback overrides: onCaptureFailed retries only for reason == 0 (ERROR), never FLUSHED.
Usage: python3 test_retry185.py [classes5_185.dex]
"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent; sys.path.insert(0, str(here))
from dex import Dex
d = Dex(sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_185.dex'))
def method(name):
    for mi in d.code:
        if d.mname(mi).split('->')[1].startswith(name + '('): return d.dis(mi)
    raise SystemExit('missing ' + name)

def parse(text):
    ins = {}
    for l in text.splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: ins[int(m.group(1))] = (m.group(2), m.group(3))
    return ins

ins = parse(method('retryInner179')); pcs = sorted(ins)
nxt = {p: pcs[i + 1] if i + 1 < len(pcs) else None for i, p in enumerate(pcs)}
regs = lambda s: re.findall(r'v(\d+)', s.split('}')[0]) if '{' in s else re.findall(r'v(\d+)', s)
# params: v9 callback, v10 session, v11 request, v12/v13 frame number
captures = 0; paths = 0
def run(pc, R, cons, last, incremented):
    global captures, paths
    while pc is not None:
        op, arg = ins[pc]
        if op == 'return-void': paths += 1; return
        if op == 'const-string':
            r = regs(arg)[0]; R[r] = ('str', re.search(r"'(.*)'", arg).group(1))
        elif op.startswith('const/'):
            r, v = re.match(r'v(\d+), (-?\d+)', arg).groups(); R[r] = ('int', int(v))
        elif op.startswith('move-result'):
            R[regs(arg)[0]] = last
        elif op.startswith('invoke'):
            rs = regs(arg); last = None
            if 'Map;->get' in arg: last = ('get', R.get(rs[1], ('?',))[1])
            elif 'flag154' in arg: last = ('flag', R[rs[0]][1])
            elif 'intValue' in arg: last = ('count',)
            elif 'HashSet;->add' in arg: last = ('added',)
            elif 'Integer;->valueOf' in arg: last = ('newcount',)
            elif 'Map;->put' in arg:
                if R.get(rs[1]) == ('str', 'X96RETRY179') and R.get(rs[2]) == ('newcount',): incremented = True
            elif 'CameraCaptureSession;->capture' in arg:
                assert rs == ['10', '11', '9', '3'], rs
                need = {'CB==this', 'S==session', 'H!=null', 'marker absent', 'count<3', 'frame new'}
                assert need <= cons, ('capture reachable without', need - cons)
                assert incremented, 'capture before count increment'
                captures += 1
        elif op == 'add-int/lit8':
            pass
        elif op.startswith('if-'):
            rs = re.findall(r'v(\d+)', arg); tgt = int(re.search(r'-> (\d+)', arg).group(1))
            a = R.get(rs[0]); b = R.get(rs[1]) if len(rs) > 1 else None
            def label(taken):
                if op == 'if-ne' and a == ('get', 'X96CB148') and rs[1] == '9': return None if taken else 'CB==this'
                if op == 'if-ne' and a == ('get', 'X96S') and rs[1] == '10': return None if taken else 'S==session'
                if op == 'if-eqz' and a == ('get', 'X96H'): return None if taken else 'H!=null'
                if op == 'if-eqz' and a and a[0] == 'flag': return 'marker absent' if taken else None
                if op == 'if-ge' and b == ('int', 3): return None if taken else 'count<3'
                if op == 'if-eqz' and a == ('added',): return None if taken else 'frame new'
                return ''
            for taken in (True, False):
                lab = label(taken)
                run(tgt if taken else nxt[pc], dict(R), cons | ({lab} if lab else set()), last, incremented)
            return
        elif op.startswith('goto'):
            pc = int(re.search(r'-> (\d+)', arg).group(1)); continue
        pc = nxt[pc]
run(0, {}, set(), None, False)
assert captures >= 1, captures
print('retryInner179: %d paths, %d reach capture, each with all 6 gates + count increment PASS' % (paths, captures))

f = parse(method('onCaptureFailed'))
seq = [(op, a) for _, (op, a) in sorted(f.items())]
i_reason = max(i for i, (op, a) in enumerate(seq) if 'getReason' in a)
assert seq[i_reason + 2][0] == 'if-nez' and 'retry179' in ''.join(a for _, a in seq[i_reason + 3:]), seq[i_reason:]
print('onCaptureFailed: retry only when getReason()==0 (ERROR) PASS')
b = parse(method('onCaptureBufferLost')); assert any('retry179' in a for _, a in b.values())
print('onCaptureBufferLost: retry via locked retry179 PASS')
w = parse(method('retry179')); ops = [op for _, (op, _) in sorted(w.items())]
assert ops[:2] == ['const-class', 'monitor-enter'] and 'monitor-exit' in ops
print('retry179: acquire.class lock wrapper PASS')
