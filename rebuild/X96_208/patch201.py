#!/usr/bin/env python3
"""X96_201 = X96_200 + opt-in forced Bento for ER / SR ZSL (marker Download/x96_bento_ersr201_on.txt).
17:31-17:33: ER/SR lamps clip (no forced Bento there since 194). 193's ER-white / SR-black failure was with our
regular/16 frame; since 197 the short frame is GCam's own ultrashort, so ER/SR may work now - test before default.
Physical TCR stays GR-only. HDR+E unchanged (its short frame comes from GCam's HDR+E bracket)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_201' in src: sys.exit('already patched for 201')
assert hashlib.sha256(src.encode()).hexdigest() == 'cb23b1f192a624ac633ca7a912e91b69159951dc27c4c85cdc6ae8ed88f4e0ae', 'expected the exact X96_200 helper_gen.py'
old = "a.c4(1,2); a.b22(0x33,0,1,'r')   # X96_194: GR only"
assert src.count(old) == 1
src = src.replace(old, "a.c4(1,2); a.b22(0x32,0,1,'gr201')   # X96_194: GR; X96_201: ER/SR opt-in\n"
    "    a.cs(0,S('x96_bento_ersr201_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r'); a.L('gr201')")
p.write_text(src); print('patched for X96_201; sha256', hashlib.sha256(src.encode()).hexdigest())
