#!/usr/bin/env python3
"""X96_190 = X96_189 with the Bento slot timing fixed (owner test 2026-12-04 09:56, x96.txt).

189 device result: the ultra request was built at the plan (8 ms ISO122) and its result arrived, but
  1. the "shutter" timestamp came from Lila.d (X96MTS189), which is older than GCam's newest ZSL frame, so the very
     first ZSL frame (a reference frame) was taken for the Bento slot; takeInner waited 1.5 s for the ultra frame,
     then gave a regular frame (`frame not there after 1.5 s`), and the shot was 1.3 s slower;
  2. the ultra request was last in the burst and arrived 2.4 s after the shutter (behind lost buffers).
Makernote: "Actual exposure time ratio (max/min) of merged frames: 1.000000", "Bento applied: false".

190:
  - ultra request FIRST in the initial captureBurst (arrives ~0.5 s after the shutter);
  - X96FIRETS189 = SENSOR_TIMESTAMP of the ultra frame itself (set in ultra189). Every GCam ZSL ring frame is older
    than it; GCam's own post-shutter Bento capture is queued behind our burst and is newer. No ultra result yet ->
    all slots regular (as 188);
  - X96MTS189 (Lila.d) store and the zsl186 snapshot removed.
Marker x96_bento189_off.txt unchanged (190 = 188 behaviour with it).
"""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_190' in src: sys.exit('already patched for 190')
assert hashlib.sha256(src.encode()).hexdigest() == 'b97079abfefbadc5ada8b0366ae249cf4a8288034e04b5519c2e982e9dd1d299', 'expected the exact X96_189 helper_gen.py'
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:100], src.count(old)); src = src.replace(old, new)

# 1. drop the Lila.d frame-ts store.
rep("    a.raw(0x62 | 7 << 8, cTS148); a.inv(0x72, proa, [14, 7]); a.mro(7); a.b21(0x38, 7, 'ts189'); a.cs(6, S('X96MTS189')); a.inv(0x72, mput, [5, 6, 7]); a.L('ts189')   # X96_189: newest GCam frame ts\n", "")

# 2. zsl186: no fire snapshot (set later from the ultra frame's own timestamp).
rep("    a.cs(1,S('X96MTS189')); a.inv(0x72,mget,[0,1]); a.mro(13); a.b21(0x38,13,'u189nots'); a.cs(1,S('X96FIRETS189')); a.inv(0x72,mput,[0,1,13])\n", "")
rep("    a.L('u189nots'); a.cs(1,S('X96_189 BENTO_ULTRA not used: no GCam frame timestamp at fire')); a.inv(0x71,lg,[1])\n", "")

# 3. fire150: ultra first, then N-1 regular. (In 189 the UREQ line sat before label 'cl', which the ZSL path
#    jumps to when there is no 149 short frame, so ZSL got 20 regular + ultra last = 21.) Now after 'cl'.
rep("    a.cs(3, S('X96UREQ189')); a.inv(0x72, mget, [9, 3]); a.mro(3); a.b21(0x38, 3, 'cl'); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8)   # X96_189: one regular fewer\n", "")
rep("    a.cs(3, S('X96UREQ189')); a.inv(0x72, mget, [9, 3]); a.mro(3); a.b21(0x38, 3, 'nou189'); a.t21(0x1f, 3, tCRQ); a.inv(0x6e, aladd, [2, 3]); a.L('nou189')   # X96_189: ultra last\n", "")
rep("    a.L('cl'); a.inv(0x6e, aladd, [2, 13]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8); a.b21(0x3c, 1, 'cl')\n",
    "    a.L('cl'); a.cs(3, S('X96UREQ189')); a.inv(0x72, mget, [9, 3]); a.mro(3); a.b21(0x38, 3, 'cl190'); a.t21(0x1f, 3, tCRQ); a.inv(0x6e, aladd, [2, 3]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8)   # X96_190: ultra first, one regular fewer\n"
    "    a.L('cl190'); a.inv(0x6e, aladd, [2, 13]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8); a.b21(0x3c, 1, 'cl190')\n")

# 4. ultra189: the first ultra result sets X96FIRETS189.
rep("    a.inv(0x6e,g.M(CHM,'put','('+OBJ+OBJ+')'+OBJ),[1,2,2])\n",
    "    a.inv(0x6e,g.M(CHM,'put','('+OBJ+OBJ+')'+OBJ),[1,2,2])\n"
    "    a.cs(3,S('X96FIRETS189')); a.inv(0x72,mget,[0,3]); a.mro(4); a.b21(0x39,4,'hasfire'); a.inv(0x72,mput,[0,3,2]); a.L('hasfire')   # X96_190: Bento boundary = ultra frame ts\n")

p.write_text(src); print('patched for X96_190; sha256', hashlib.sha256(src.encode()).hexdigest())
