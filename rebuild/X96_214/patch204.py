#!/usr/bin/env python3
"""X96_204 = X96_203 + manual-SS shots use GCam's manual ISO.
Owner 19:21/19:22: manual shutter works, but any manual ISO below 250 comes out as 250. Log: GCam's plan carries the
chosen ISO (PLAN_FRAME 0.5 s ISO 200, 1 s ISO 50) but X96_147 MANUAL SS used the viewfinder ISO (250).
204: MANUAL SS takes the ISO of GCam's plan frame (X96PISO) when present, else the viewfinder ISO as before."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_204' in src: sys.exit('already patched for 204')
assert hashlib.sha256(src.encode()).hexdigest() == '631a91c0ad0b6f54a159cc89547cfb4ed6b9e70bdb922a16aae5ac44777d8c3e', 'expected the exact X96_203 helper_gen.py'
old = "    a.raw(0x07 | 3 << 8 | 7 << 12)     # preview ISO Integer\n"
assert src.count(old) == 1
src = src.replace(old, "    a.cs(0, S('X96PISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.iof(0, 3, tINTc); a.b21(0x39, 0, 'mpiso204')   # X96_204: GCam manual ISO\n"
                       "    a.raw(0x07 | 3 << 8 | 7 << 12)     # preview ISO Integer (no plan ISO)\n    a.L('mpiso204')\n")
p.write_text(src); print('patched for X96_204; sha256', hashlib.sha256(src.encode()).hexdigest())
