#!/usr/bin/env python3
"""X96_205 classes.dex = classes_192.dex + Lila.L gyro supply.

Lila.L builds the per-frame GyroSampleVector. GCam's own gyro client (Lila.w -> Lrss of Lppd) is absent on this port,
so Lila.L returned an empty vector and libgcam logged "EstimateCameraMotionBlur: gyro data missing".
Absent-client branch (pc 298 if-eqz v6 -> 339) is redirected to an inserted block Y:
  add-long/2addr v1, v12                       (same end = ts + ET + readout as the present path, pc 300)
  acquire.apply("ISO", v0 = the empty GyroSampleVector) -> v5   (same reflection words as Lila.d's entry, regs v8/v9)
  instance-of v6, v5, Lppd ; if-eqz v6 -> return v0   (no client / marker off / older helper: unchanged behaviour)
  check-cast v5, Lppd ; goto pc 308            (GCam's own query: ts-5ms .. end+5ms, new Liif(v0, 2) fills the vector)
The present path (pc 336) falls through into a goto that skips Y. No new string/type/method ids.
python3 patch_dex205.py  -> classes_205.dex next to this script."""
import sys, struct, hashlib, zlib
from pathlib import Path
d0 = Path(__file__).resolve().parent; sys.path.insert(0, str(d0))
from dex import Dex
from dexpatch import Code, insert, check, relocate
src = d0 / 'classes_192.dex'; raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e', 'expected classes_192.dex'
d = Dex(str(src))
def one(prefix): return next(i for i in d.code if d.mname(i).startswith(prefix))
mL = one('Lila;->L(Lpro;Lrss;)'); mD = one('Lila;->d(Lprw;Lpro;ZLpck;)')
wD = list(d.insns(mD)[-1])
ref = [0x001a, None, 0x1071, None, 0x0000, 0x000c, 0x0112, 0x206e, None, 0x0010, 0x000c, 0x206e, None, 0x0010, 0x000c,
       0x001f, None, 0x011a, None, 0x3072, None, 0x0c10]
for i, r in enumerate(ref): assert r is None or wD[i] == r, (i, hex(wD[i]))
assert d.strings[wD[1]] == 'acquire' and d.strings[wD[18]] == 'ISO'
refl = list(wD[:22])   # remap v0 -> v8, v1 -> v9, arg v12 -> v0
refl[0] = 0x081a; refl[4] = 0x0008; refl[5] = 0x080c; refl[6] = 0x0912; refl[9] = 0x0098; refl[10] = 0x080c
refl[13] = 0x0098; refl[14] = 0x080c; refl[15] = 0x081f; refl[17] = 0x091a; refl[21] = 0x0098
c = Code(raw, d.code[mL]); w = c.w
dis = d.dis(mL)
for s in ('280: add-long/2addr v1, v3', '298: if-eqz v6, -> 339', '300: add-long/2addr v1, v12', '306: check-cast v5, Lppd;',
          '308: iget-object v12, v11, Lila;->e:Lpdf;', '339: return-object v0'):
    assert s in dis, s
assert w[300] == 0xc1bb and (w[298] & 0xff) == 0x38 and c.tries == [[1, 279, 0]]
tPPD = w[307]
def blk(base, na):
    y0 = base + 2
    b = [0x0029, 0]                       # goto/16 -> old 339 (present path skips Y)
    b[1] = (na(339) - base) & 0xffff
    b += [0xc1bb] + refl + [0x050c]       # add-long/2addr v1,v12 ; reflection ; move-result-object v5
    b += [0x5620, tPPD]                   # instance-of v6, v5, Lppd (null or anything else -> unchanged)
    p = base + len(b); b += [0x0638, (na(339) - p) & 0xffff]   # if-eqz v6 -> return v0
    b += [0x051f, tPPD]                   # check-cast v5, Lppd
    p = base + len(b); b += [0x0029, (308 - p) & 0xffff]       # goto/16 -> pc 308
    return b
L = insert(c, 339, blk)
assert L == 34, L
# redirect the absent-client branch (pc 298, before p: unchanged pc) to Y = block start + 2
c.w[299] = (339 + 2 - 298) & 0xffff
check(c)
out = bytearray(relocate(raw, {mL: c.build()}))
out[12:32] = hashlib.sha1(out[32:]).digest(); struct.pack_into('<I', out, 8, zlib.adler32(out[12:]) & 0xffffffff)
dst = d0 / 'classes_205.dex'; dst.write_bytes(out)
n = Dex(str(dst)); assert set(n.code) == set(d.code)
changed = [k for k in d.code if d.insns(k)[-1] != n.insns(k)[-1]]
assert changed == [mL], [d.mname(k) for k in changed]
print('classes.dex: only', d.mname(mL), 'changed; +34 words at pc 339')
for l in n.dis(mL).splitlines():
    s = l.strip().split(':')[0]
    if s.isdigit() and (294 <= int(s) <= 310 or 334 <= int(s) <= 374): print(l)
print('sha256', hashlib.sha256(out).hexdigest())
