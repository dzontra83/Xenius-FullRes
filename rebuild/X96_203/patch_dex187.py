#!/usr/bin/env python3
"""X96_187 classes.dex hook: Lila.B (BuildPayloadBurstSpec) -> acquire.apply("ISO", meteringFrame) before Lila.d.

python3 patch_dex187.py /path/to/XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk   -> classes_187.dex next to this script.
classes.dex is unchanged from 173 to 186, so it is read from the exact 174 APK.
Inserted before Lila.B pc 22 (invoke Lila.d(prw=v4, pro=v5, ...)), 22 words, same reflection pattern Lila.d itself
uses at its entry (same string/method ids, no new ids): v6/v7 are unused before pc 22.
  const-string v6,'acquire'; Class.forName; getDeclaredConstructor(null).newInstance(null); check-cast BiFunction;
  const-string v7,'ISO'; BiFunction.apply(v6, v7, v4)
"""
import sys, struct, hashlib, zipfile, zlib
from pathlib import Path
d0 = Path(__file__).resolve().parent; sys.path.insert(0, str(d0))
from dex import Dex
from dexpatch import Code, insert, check, relocate
apk = Path(sys.argv[1])
assert hashlib.file_digest(apk.open('rb'), 'sha256').hexdigest() == '6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e', 'Expected exact X96_174 APK'
raw = zipfile.ZipFile(apk).read('classes.dex')
tmp = d0 / 'classes_174.dex'; tmp.write_bytes(raw); d = Dex(str(tmp))
def one(prefix): return next(i for i in d.code if d.mname(i).startswith(prefix))
mB = one('Lila;->B(Linb;Lprw;Lpro;ZZLijd;'); mD = one('Lila;->d(Lprw;Lpro;ZLpck;)')
wD = list(d.insns(mD)[-1])
# Lila.d entry words 0..21 = the reflection call with v0/v1/v12; verify, then remap to v6/v7/v4.
ref = [0x001a, None, 0x1071, None, 0x0000, 0x000c, 0x0112, 0x206e, None, 0x0010, 0x000c, 0x206e, None, 0x0010, 0x000c,
       0x001f, None, 0x011a, None, 0x3072, None, 0x0c10]
for i, r in enumerate(ref):
    assert r is None or wD[i] == r, (i, hex(wD[i]))
assert d.strings[wD[1]] == 'acquire' and d.strings[wD[18]] == 'ISO'
blk = list(wD[:22])
blk[0] = 0x061a; blk[4] = 0x0006; blk[5] = 0x060c; blk[6] = 0x0712; blk[9] = 0x0076; blk[10] = 0x060c
blk[13] = 0x0076; blk[14] = 0x060c; blk[15] = 0x061f; blk[17] = 0x071a; blk[21] = 0x0476
c = Code(raw, d.code[mB])
w = c.w
dis = d.dis(mB).splitlines()
assert any(l.strip().startswith('18: move-object/from16 v4, v27') for l in dis) and any(l.strip().startswith('20: move-object/from16 v5, v28') for l in dis)
assert (w[22] & 0xff) == 0x6e and 'Lila;->d(' in d.mname(w[23]), 'pc 22 must be the Lila.d call'
# v6/v7 must not be read before being written in the original prefix (pc 0..21 writes only v0..v5).
L = insert(c, 22, lambda base, newaddr: blk)
check(c); assert L == 22
out = bytearray(relocate(raw, {mB: c.build()}))
out[12:32] = hashlib.sha1(out[32:]).digest(); struct.pack_into('<I', out, 8, zlib.adler32(out[12:]) & 0xffffffff)
dst = d0 / 'classes_187.dex'; dst.write_bytes(out)
n = Dex(str(dst)); assert set(n.code) == set(d.code)
changed = [k for k in d.code if d.insns(k)[-1] != n.insns(k)[-1]]
assert changed == [mB], [d.mname(k) for k in changed]
print('classes.dex: only', d.mname(mB), 'changed; +22 words at pc 22')
print('\n'.join(n.dis(mB).splitlines()[9:23]))
print('sha256', hashlib.sha256(out).hexdigest())
tmp.unlink()
