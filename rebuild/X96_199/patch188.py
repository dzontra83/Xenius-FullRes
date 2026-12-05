#!/usr/bin/env python3
"""X96_188 = X96_187 + ZSL plan upper bound 1x -> 2x viewfinder TET (same cap as the 157 HDR+E long group).
187 device log 07:42: with GR metering fixed, GCam's ZSL plan was 1.39x the viewfinder TET (9.22 ms ISO233 vs
10 ms ISO155) and zsl186 fell back (reason=above_vf); makernote: base-frame AE then wanted 39.27 vs captured 31 ->
'Further global digital gain 1.267x', while the HDR+E shot at GCam's plan had 0.988x. The 1x rule (X96_092) dates
from a 47x plan while tele AE converged; 2x still rejects that case. Applies once to the exact 187 helper_gen.py.
"""
import hashlib, sys
from pathlib import Path
p = Path(__file__).resolve().parent / 'helper_gen.py'; src = p.read_text()
if 'X96_188' in src: sys.exit('already patched for 188')
assert hashlib.sha256(src.encode()).hexdigest() == 'a9e382366d7f4efe65ddc33e4af1fb2d540d710f1039b3e0e53a28b7fab1b13e', 'expected the exact X96_187 helper_gen.py'
old = "    a.raw(0x31|1<<8,2|4<<8); a.b21(0x3c,1,'k_above_vf')\n"
assert src.count(old) == 1
src = src.replace(old, "    a.raw(0x16|10<<8,2); a.raw(0xbd|10<<8|4<<12); a.raw(0x31|1<<8,2|10<<8); a.b21(0x3c,1,'k_above_vf')   # X96_188: plan <= 2x VF TET\n")
p.write_text(src); print('patched for X96_188; sha256', hashlib.sha256(src.encode()).hexdigest())
