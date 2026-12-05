#!/usr/bin/env python3
"""X96_202 = X96_201 + opt-in lower exposure for ER / SR ZSL (MSL's "highlight exposure" idea, -0.7 EV).
ER/SR can't use the forced Bento (193: white/black, 201: washed out). MSL lowers exposure by ~0.7 EV in bright
scenes so HDR+ keeps highlights and lifts the rest in its tone map. Here: with Download/x96_ersr_ev202.txt, the
regular ZSL frames in ER/SR (not GR, not HDR+E) are captured at GCam's plan ET x0.6 (-0.74 EV), ISO unchanged.
GCam gets the real ET in the frame metadata (153 join). Log X96_202 ER/SR ZSL exposure x0.6."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_202' in src: sys.exit('already patched for 202')
assert hashlib.sha256(src.encode()).hexdigest() == 'a22c4225f8fc01cc1fbf763930bf99f20a1d9f0eefe7ccd3b50a26db46b5a1a8', 'expected the exact X96_201 helper_gen.py'
old = "    a.L('u189done')\n    a.raw(0x62|1<<8,qET); a.inv(0x6e,bset,[14,1,6]);"
assert src.count(old) == 1
src = src.replace(old, "    a.L('u189done')\n"
 "    # X96_202: ER/SR ZSL opt-in exposure x0.6 (MSL highlight exposure idea)\n"
 "    a.cs(1,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[1]); a.mr(1); a.c4(10,2); a.b22(0x32,1,10,'ev202done')\n"
 "    a.cs(1,S('x96_ersr_ev202.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'ev202done')\n"
 "    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(8); a.raw(0x16|10<<8,6); a.raw(0xbd|8<<8|10<<12); a.raw(0x16|10<<8,10); a.raw(0xbe|8<<8|10<<12)\n"
 "    a.inv(0x71,lvo,[8,9]); a.mro(6); a.cs(1,S('X96_202 ER/SR ZSL exposure x0.6 (-0.74 EV, ISO kept)')); a.inv(0x71,lg,[1])\n"
 "    a.L('ev202done')\n    a.raw(0x62|1<<8,qET); a.inv(0x6e,bset,[14,1,6]);")
p.write_text(src); print('patched for X96_202; sha256', hashlib.sha256(src.encode()).hexdigest())
