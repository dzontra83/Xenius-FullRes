#!/usr/bin/env python3
"""X96_211 = X96_210 + stock noise model for dark ZSL.
Owner 21:34/21:37: shadow colour blotches / purple-blue mottling in dark ZSL (and ER/SR); only GR HDR+E is fine.
X96_154 tells GCam the ZSL noise is S x0.38 / O x0.22 of the vivo profile, so GCam under-denoises; at high ISO the deep
shadows keep low-frequency chroma noise. 211: when this burst's requested ISO (X96RISO, after the 209 caps) is >= 800,
the ZSL noise profile is passed to GCam unchanged (stock). Brighter ZSL keeps x0.38/x0.22; HDR+E keeps x0.5.
Download/x96_zslnoise211_off.txt -> 210 behaviour. Log (once per shot) X96_211 ZSL noise model stock."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_211' in src: sys.exit('already patched for 211')
assert hashlib.sha256(src.encode()).hexdigest() == '15f13333852cdc42c82954d658d6e6e04a2049ad664b35e469b71fc57317d0b0', 'expected the exact X96_210 helper_gen.py'
old = "        a.cs(6, S('x96_noise153.txt')); a.inv(0x71, flag154, [6]); a.mr(7); a.b21(0x39, 7, 'nzold154')\n"
assert src.count(old) == 1
new = ("        # X96_211: dark ZSL (requested ISO >= 800) -> stock noise profile\n"
       "        a.cs(6, S('x96_zslnoise211_off.txt')); a.inv(0x71, flag154, [6]); a.mr(7); a.b21(0x39, 7, 'nzs211')\n"
       "        a.cs(6, S('X96RISO')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.iof(6, 7, tINTc); a.b21(0x38, 6, 'nzs211'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(7)\n"
       "        a.c16(6, 800); a.b22(0x34, 7, 6, 'nzs211')\n"
       "        a.cs(6, S('X96NL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nzr'); a.inv(0x72, mput, [5, 6, 6])\n"
       "        a.cs(0, S('X96_211 ZSL noise model stock (dark: requested ISO >= 800)')); a.inv(0x71, lg, [0]); a.go('nzr')\n"
       "        a.L('nzs211')\n") + old
src = src.replace(old, new)
p.write_text(src); print('patched for X96_211; sha256', hashlib.sha256(src.encode()).hexdigest())
