"""tyck.py — small Dalvik register type-flow checker (approximation of the ART verifier's register typing).

Catches what hand-assembled code typically gets wrong: reading an undefined register, int / float / long / reference
mix-ups, a wide value read from the wrong half, a 2nd half of a pair clobbered, wrong argument kinds for invokes /
field accesses / returns, move-result not after an invoke, branch targets off an instruction boundary.
It does NOT check class hierarchy assignability (references are one kind) or access rights.

  python3 tyck.py file.dex [Lcls;->name ...]     (default: every method with code; prints problems, exit 1 if any)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dex import Dex, FMT, NAME, LEN, s16, s32

U, Z, K, I, F, JL, JH, R, X = 'U', 'Z', 'K', 'I', 'F', 'JL', 'JH', 'R', 'X'   # K: non-zero 32-bit const (int or float)


def kind(t):
    if t in 'ZBSCI': return I
    if t == 'F': return F
    if t in 'JD': return 'W'
    if t == 'V': return 'V'
    return R


def parse_proto(p):
    a = p.index('('); b = p.index(')'); ps = []; s = p[a + 1:b]; i = 0
    while i < len(s):
        j = i
        while s[j] == '[': j += 1
        if s[j] == 'L': j = s.index(';', j)
        ps.append(s[i:j + 1]); i = j + 1
    return ps, p[b + 1:]


def merge(a, b):
    if a == b: return a
    if U in (a, b): return U
    s = {a, b}
    if s <= {Z, K, I}: return I
    if s <= {Z, K, F}: return F
    if s <= {Z, R}: return R
    if s <= {Z, K}: return K
    return X


class Checker:
    def __init__(self, d):
        self.d = d

    def method_info(self, mi):
        n = self.d.mname(mi)                     # 'Lcls;->name(proto)ret'
        cls, rest = n.split('->'); name = rest[:rest.index('(')]; proto = rest[rest.index('('):]
        return cls, name, proto

    def check(self, mi, static=None):
        d = self.d; errs = []
        cls, name, proto = self.method_info(mi)
        off = d.code[mi]
        import struct
        regs, ins, outs, ntries, _, ninsn = struct.unpack_from('<HHHHII', d.b, off)
        w = list(struct.unpack_from('<%dH' % ninsn, d.b, off + 16))
        tries = []
        if ntries:
            p = off + 16 + 2 * ninsn + (2 if ninsn % 2 else 0)
            hoff = p + 8 * ntries
            from dex import uleb
            for k in range(ntries):
                st, cnt, ho = struct.unpack_from('<IHH', d.b, p + 8 * k)
                q = hoff + ho; sz = uleb(d.b, q); n_, q = sz
                n_ = n_ if n_ < 0x40 else n_ - 0x80        # sleb small
                hs = []
                for _ in range(abs(n_)):
                    t, q = uleb(d.b, q); a, q = uleb(d.b, q); hs.append(a)
                if n_ <= 0:
                    a, q = uleb(d.b, q); hs.append(a)
                tries.append((st, st + cnt, hs))
        # instruction boundaries
        bd = []; pc = 0
        while pc < len(w):
            x = w[pc]; o = x & 0xff
            if o == 0 and x in (0x100, 0x200, 0x300):
                if x == 0x100: pc += 4 + w[pc + 1] * 2
                elif x == 0x200: pc += 2 + w[pc + 1] * 4
                else: ew = w[pc + 1]; cnt = w[pc + 2] | (w[pc + 3] << 16); pc += 4 + (ew * cnt + 1) // 2
                continue
            bd.append(pc); pc += LEN[FMT[o]]
        bds = set(bd)
        if static is None: static = name == '<clinit>' or self.is_static(mi)
        ps, ret = parse_proto(proto)
        st0 = [U] * regs; r = regs - ins
        if not static: st0[r] = 'N' if name == '<init>' else R; r += 1
        for p in ps:
            k = kind(p)
            if k == 'W': st0[r] = JL; st0[r + 1] = JH; r += 2
            else: st0[r] = k; r += 1
        state = {0: st0}; work = [0]; seen_mr = {}
        def E(pc, msg): errs.append('%s %s @%d %s: %s' % (cls, name + proto, pc, NAME.get(w[pc] & 0xff, '?'), msg))
        def flow(pc, s):
            if pc not in bds: E(pc, 'branch / fallthrough to non-boundary %d' % pc); return
            if pc in state:
                old = state[pc]; new = [merge(a, b) for a, b in zip(old, s)]
                if new != old: state[pc] = new; work.append(pc)
            else: state[pc] = list(s); work.append(pc)
        while work:
            pc = work.pop(); s = list(state[pc]); x = w[pc]; o = x & 0xff; f = FMT[o]; ln = LEN[f]
            A4 = (x >> 8) & 0xf; B4 = (x >> 12) & 0xf; AA = (x >> 8) & 0xff
            def need(rg, ks, what=''):
                if rg >= regs: E(pc, 'v%d >= regs %d' % (rg, regs)); return
                t = s[rg]
                if t not in ks: E(pc, 'v%d is %s, need %s %s' % (rg, t, '/'.join(ks), what))
            def needw(rg, what=''):
                if rg + 1 >= regs: E(pc, 'v%d wide past regs' % rg); return
                if s[rg] != JL or s[rg + 1] != JH: E(pc, 'v%d:v%d is %s/%s, need wide %s' % (rg, rg + 1, s[rg], s[rg + 1], what))
            def setr(rg, t):
                if rg >= regs: E(pc, 'v%d >= regs' % rg); return
                # writing one register breaks a wide pair that overlapped it
                if s[rg] == JH and rg > 0: s[rg - 1] = X
                if s[rg] == JL and rg + 1 < regs: s[rg + 1] = X
                s[rg] = t
            def setw(rg, ):
                setr(rg, JL); setr(rg + 1, JH)
            # exception edges (state before the instruction)
            for a_, b_, hs in tries:
                if a_ <= pc < b_:
                    for h in hs:
                        flow(h, s)
            nxt = [pc + ln]; ok_ft = True
            if o == 0x00: pass
            elif o in (0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09):
                if f == '12x': dst, src = A4, B4
                elif f == '22x': dst, src = AA, w[pc + 1]
                else: dst, src = w[pc + 1], w[pc + 2]
                if o in (0x04, 0x05, 0x06):
                    needw(src); setw(dst)
                elif o in (0x07, 0x08, 0x09):
                    need(src, (R, Z, 'N')); setr(dst, s[src] if src < regs else X)
                else:
                    need(src, (I, F, Z, K)); setr(dst, s[src] if src < regs else X)
            elif o in (0x0a, 0x0b, 0x0c):
                lr = seen_mr.get(pc)
                if lr is None: E(pc, 'move-result not after an invoke returning a value')
                else:
                    if o == 0x0b: setw(AA)
                    elif o == 0x0c: setr(AA, R)
                    else: setr(AA, lr)
            elif o == 0x0d:
                setr(AA, R)
            elif o == 0x0e:
                if ret != 'V': E(pc, 'return-void in non-void');
                nxt = []
            elif o in (0x0f, 0x10, 0x11):
                k = kind(ret)
                if o == 0x10: needw(AA)
                elif o == 0x11: need(AA, (R, Z))
                else: need(AA, (k, Z, K))
                nxt = []
            elif o == 0x12: setr(A4, Z if ((x >> 12) & 0xf) == 0 else K)
            elif o in (0x13, 0x14, 0x15):
                v = w[pc + 1] | ((w[pc + 2] << 16) if o == 0x14 else 0)
                setr(AA, Z if v == 0 else K)
            elif o in (0x16, 0x17, 0x18, 0x19): setw(AA)
            elif o in (0x1a, 0x1b, 0x1c): setr(AA, R)
            elif o in (0x1d, 0x1e): need(AA, (R,))
            elif o == 0x1f: need(AA, (R, Z))
            elif o == 0x20: need(B4, (R, Z)); setr(A4, I)
            elif o == 0x21: need(B4, (R,)); setr(A4, I)
            elif o == 0x22: setr(AA, 'N')
            elif o == 0x23: need(B4, (I, Z, K)); setr(A4, R)
            elif o == 0x27: need(AA, (R,)); nxt = []
            elif o in (0x28, 0x29, 0x2a):
                t = pc + (s16(x >> 8 & 0xff | (0xff00 if x & 0x8000 else 0)) if o == 0x28 else s16(w[pc + 1]) if o == 0x29 else s32(w[pc + 1] | w[pc + 2] << 16))
                if o == 0x28: t = pc + ((x >> 8) - 256 if (x >> 8) & 0x80 else (x >> 8))
                nxt = [t]
            elif o in (0x2d, 0x2e):
                need(w[pc + 1] & 0xff, (F, Z, K)); need(w[pc + 1] >> 8, (F, Z, K)); setr(AA, I)
            elif o in (0x2f, 0x30, 0x31):
                needw(w[pc + 1] & 0xff); needw(w[pc + 1] >> 8); setr(AA, I)
            elif 0x32 <= o <= 0x37:
                ta, tb = s[A4], s[B4]
                if o in (0x32, 0x33) and (ta in (R,) or tb in (R,)):
                    need(A4, (R, Z)); need(B4, (R, Z))
                else:
                    need(A4, (I, Z, K)); need(B4, (I, Z, K))
                nxt = [pc + ln, pc + s16(w[pc + 1])]
            elif 0x38 <= o <= 0x3d:
                need(AA, (I, Z, K, R) if o in (0x38, 0x39) else (I, Z, K))
                nxt = [pc + ln, pc + s16(w[pc + 1])]
            elif 0x44 <= o <= 0x50:
                v, arr, idx = AA, w[pc + 1] & 0xff, w[pc + 1] >> 8
                need(arr, (R,), 'array'); need(idx, (I, Z, K), 'index')
                get = o <= 0x4a; base = o - (0x44 if get else 0x4b)
                if get:
                    if base == 1: setw(v)
                    elif base == 2: setr(v, R)
                    else: setr(v, K)            # int[] or float[] element: element type not tracked
                else:
                    if base == 1: needw(v)
                    elif base == 2: need(v, (R, Z))
                    else: need(v, (I, F, Z, K))
            elif 0x52 <= o <= 0x5f:
                fi = w[pc + 1]; fc, ft, fnm = d.fields[fi]; k = kind(ft); get = o <= 0x58
                need(B4, (R,) if not (name == '<init>') else (R, 'N'), 'object')
                if get:
                    if k == 'W': setw(A4)
                    else: setr(A4, k)
                else:
                    if k == 'W': needw(A4)
                    elif k == R: need(A4, (R, Z))
                    else: need(A4, (k, Z, K))
            elif 0x60 <= o <= 0x6d:
                fi = w[pc + 1]; fc, ft, fnm = d.fields[fi]; k = kind(ft)
                if o <= 0x66:
                    if k == 'W': setw(AA)
                    else: setr(AA, k)
                else:
                    if k == 'W': needw(AA)
                    elif k == R: need(AA, (R, Z))
                    else: need(AA, (k, Z, K))
            elif 0x6e <= o <= 0x78 and o != 0x73:
                m = w[pc + 1]; mn = d.mname(m); mcls, mrest = mn.split('->'); mnm = mrest[:mrest.index('(')]
                mps, mret = parse_proto(mrest[mrest.index('('):])
                if o <= 0x72:
                    cnt = x >> 12; rl = [w[pc + 2] & 0xf, (w[pc + 2] >> 4) & 0xf, (w[pc + 2] >> 8) & 0xf, (w[pc + 2] >> 12) & 0xf, A4][:cnt]
                    kd = o - 0x6e
                else:
                    cnt = AA; rl = list(range(w[pc + 2], w[pc + 2] + cnt)); kd = o - 0x74
                exp = ([] if kd == 3 else ['this']) + mps
                i = 0
                for p in exp:
                    if i >= len(rl): E(pc, 'too few args for %s' % mn); break
                    if p == 'this':
                        if kd == 2 and mnm == '<init>':
                            need(rl[i], ('N', R))
                            src = rl[i]; was = s[src]
                            if was == 'N':
                                for q in range(regs):
                                    if s[q] == 'N': s[q] = R      # (approx.: all uninit copies become init)
                        else: need(rl[i], (R, Z), 'receiver of ' + mn)     # null constant: verifies, NPE at run time
                        i += 1; continue
                    k = kind(p)
                    if k == 'W':
                        if i + 1 >= len(rl) or rl[i + 1] != rl[i] + 1: E(pc, 'wide arg not a pair for %s' % mn)
                        else: needw(rl[i], 'arg of ' + mn)
                        i += 2
                    else:
                        need(rl[i], (R, Z) if k == R else (k, Z, K), 'arg %d of %s' % (i, mn)); i += 1
                if i != len(rl): E(pc, 'arg count %d != %d for %s' % (len(rl), i, mn))
                k = kind(mret)
                if k != 'V' and pc + ln < len(w):
                    seen_mr[pc + ln] = k if k in (I, F) else ('W' if k == 'W' else R)
            elif 0x7b <= o <= 0x8f:
                nm = NAME[o]; srck, dstk = None, None
                tbl = {'neg-int': (I, I), 'not-int': (I, I), 'neg-long': ('W', 'W'), 'not-long': ('W', 'W'), 'neg-float': (F, F),
                       'neg-double': ('W', 'W'), 'int-to-long': (I, 'W'), 'int-to-float': (I, F), 'int-to-double': (I, 'W'),
                       'long-to-int': ('W', I), 'long-to-float': ('W', F), 'long-to-double': ('W', 'W'), 'float-to-int': (F, I),
                       'float-to-long': (F, 'W'), 'float-to-double': (F, 'W'), 'double-to-int': ('W', I), 'double-to-long': ('W', 'W'),
                       'double-to-float': ('W', F), 'int-to-byte': (I, I), 'int-to-char': (I, I), 'int-to-short': (I, I)}
                sk, dk = tbl[nm]
                if sk == 'W': needw(B4)
                else: need(B4, (sk, Z, K))
                if dk == 'W': setw(A4)
                else: setr(A4, dk)
            elif 0x90 <= o <= 0xcf:
                nm = NAME[o].replace('/2addr', ''); typ = nm.split('-')[1]
                if o >= 0xb0: dst, a1, a2 = A4, A4, B4
                else: dst, a1, a2 = AA, w[pc + 1] & 0xff, w[pc + 1] >> 8
                if typ in ('long', 'double'):
                    needw(a1)
                    if nm.split('-')[0] in ('shl', 'shr', 'ushr'): need(a2, (I, Z, K))
                    else: needw(a2)
                    setw(dst)
                else:
                    k = I if typ == 'int' else F
                    need(a1, (k, Z, K)); need(a2, (k, Z, K)); setr(dst, k)
            elif 0xd0 <= o <= 0xe2:
                if o <= 0xd7: need(B4, (I, Z, K)); setr(A4, I)
                else: need(w[pc + 1] & 0xff, (I, Z, K)); setr(AA, I)
            else:
                E(pc, 'opcode not handled by tyck: %s' % NAME.get(o)); nxt = []
            for t in nxt:
                if t >= len(w): E(pc, 'falls off the end'); continue
                flow(t, s)
        return errs

    def is_static(self, mi):
        return self.d.static.get(mi, False) if hasattr(self.d, 'static') else False


def static_map(d):
    """method idx -> is static, from class_data (access flag 0x8)."""
    import struct
    from dex import uleb
    out = {}
    b = d.b
    n, off = struct.unpack_from('<II', b, 96)
    for k in range(n):
        cdo = struct.unpack_from('<I', b, off + 32 * k + 24)[0]
        if not cdo: continue
        p = cdo; sf, p = uleb(b, p); inf, p = uleb(b, p); dm, p = uleb(b, p); vm, p = uleb(b, p)
        for _ in range(sf + inf): _, p = uleb(b, p); _, p = uleb(b, p)
        for cnt in (dm, vm):
            mi = 0
            for _ in range(cnt):
                dlt, p = uleb(b, p); acc, p = uleb(b, p); _, p = uleb(b, p); mi += dlt; out[mi] = bool(acc & 0x8)
    return out


if __name__ == '__main__':
    d = Dex(sys.argv[1])
    if not hasattr(d, 'b'): d.b = open(sys.argv[1], 'rb').read()
    d.static = static_map(d)
    ck = Checker(d); sel = sys.argv[2:]; bad = 0; n = 0
    for mi in sorted(d.code):
        nm = d.mname(mi)
        if sel and not any(nm.startswith(x) for x in sel): continue
        n += 1
        for e in sorted(set(ck.check(mi))):
            print(e); bad += 1
    print('checked %d methods, %d problems' % (n, bad))
    sys.exit(1 if bad else 0)
