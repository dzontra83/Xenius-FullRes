#!/usr/bin/env python3
"""X96_192 classes.dex = classes_187.dex (Lila.B hook) + X96_184 Limw.onRescore fix.
Missing sharpness-cache entry keeps GCam's native score for that frame (was -10 = "unknown sharpness score").
python3 patch_dex192.py  -> classes_192.dex next to this script."""
import struct, hashlib, zlib
from pathlib import Path
from dex import Dex
d0 = Path(__file__).resolve().parent; src = d0/'classes_187.dex'
b = bytearray(src.read_bytes()); d = Dex(str(src))
i = next(k for k in d.code if d.mname(k) == 'Limw;->onRescore(I[J[F)[F'); w = d.insns(i)[-1]
assert w[62] & 255 == 0x4b and w[85] & 255 == 0x28, 'onRescore layout differs from 184'
words = [0x44|2<<8, 10|7<<8, 0x4b|2<<8, 1|7<<8, 0x29, 90-66] + [0]*18
struct.pack_into('<%dH' % len(words), b, d.code[i]+16+62*2, *words)
b[12:32] = hashlib.sha1(b[32:]).digest(); struct.pack_into('<I', b, 8, zlib.adler32(b[12:]) & 0xffffffff)
dst = d0/'classes_192.dex'; dst.write_bytes(b); n = Dex(str(dst))
changed = [k for k in d.code if d.insns(k)[-1] != n.insns(k)[-1]]; assert changed == [i]
print('changed only', d.mname(i))
for l in n.dis(i).splitlines():
    s = l.strip().split(':')[0]
    if s.isdigit() and 55 <= int(s) <= 92: print(l)
print('sha256', hashlib.sha256(b).hexdigest())
