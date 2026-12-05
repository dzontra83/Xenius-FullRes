#!/usr/bin/env python3
"""X96_194 = X96_193 with the Bento force (bento192) and the 182 physical TCR (tcr192) limited to GR (quick_save == 2).
Owner 11:55: 193 ER shot came out white, SR black; GR (where 192/193 were tested) fine. ER/SR -> 191 behaviour."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_194' in src: sys.exit('already patched for 194')
assert hashlib.sha256(src.encode()).hexdigest() == '6133347ef15ce95d3398433f26b4a8818d4317c1da42e71d6e9611ce2272f6c7', 'expected the exact X96_193 helper_gen.py'
def rep(old, new):
    global src
    assert src.count(old) == 1, old[:80]; src = src.replace(old, new)
GR = "a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(1,2); a.b22(0x33,0,1,%r)   # X96_194: GR only"
# bento192: after the he() check
rep("    a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x39,0,'r')\n    a.t21(0x1f,7,g.T(SP192))",
    "    a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x39,0,'r')\n    " + GR % 'r' + "\n    a.t21(0x1f,7,g.T(SP192))")
# tcr192: regs 1 -> 2 for the compare
rep("a.cs(0,S('x96_tcr_legacy182.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'no')\n    a.c4(0,1); a.raw(0x0f); a.L('no'); a.c4(0,0); a.raw(0x0f); code_tcr192=(1,0,1,a.done())",
    "a.cs(0,S('x96_tcr_legacy182.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'no')\n    " + GR % 'no' +
    "\n    a.c4(0,1); a.raw(0x0f); a.L('no'); a.c4(0,0); a.raw(0x0f); code_tcr192=(2,0,1,a.done())")
p.write_text(src); print('patched for X96_194; sha256', hashlib.sha256(src.encode()).hexdigest())
