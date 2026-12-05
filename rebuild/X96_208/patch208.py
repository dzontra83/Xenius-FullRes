#!/usr/bin/env python3
"""X96_208 = X96_207 + tele 50 MP burst focus locked at the viewfinder focus.
Owner 20:57: tele AF "horrible". x96.txt 20:45-20:46: the tele burst ran continuous-video AF (X96_160) and the lens
moved during the burst (LENS_FOCUS_DISTANCE 0.248 -> 0.42 -> 0.54 -> 0.25, LENS_STATE=1): GCam merged frames focused at
different distances. GCam's own ZSL frames are viewfinder frames at the viewfinder focus.
208, physical ID5 only (auto, not manual SS): CONTROL_AF_MODE=OFF + LENS_FOCUS_DISTANCE = the viewfinder's reported focus
distance at the shutter (X96FD, same physical tele camera). Every frame at the focus the user saw. Main unchanged (076:
a lock on the f/1.85 main came out soft). Download/x96_tele_aflock208_off.txt -> 160 behaviour. Log X96_208 TELE_AF_LOCK."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_208' in src: sys.exit('already patched for 208')
assert hashlib.sha256(src.encode()).hexdigest() == '4a84aaf057980306a319b4195984eb51bf968f12e7180a3a6137f2e5b79c4a79', 'expected the exact X96_207 helper_gen.py'
old = "    a.cs(0,S('x96_tele_af159.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'afdone156')\n"
assert src.count(old) == 1
new = old + (
"    # X96_208: tele burst focus lock at the viewfinder focus (AF OFF + LENS_FOCUS_DISTANCE = X96FD Float >= 0).\n"
"    a.cs(0,S('x96_tele_aflock208_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'nolock208')\n"
"    a.cs(0,S('X96FD')); a.inv(0x72,mget,[9,0]); a.mro(2); a.iof(0,2,tFLT); a.b21(0x38,0,'nolock208'); a.t21(0x1f,2,tFLT)\n"
"    a.inv(0x6e,fltv,[2]); a.mr(0); a.c4(1,0); a.raw(0x2d|1<<8,0|1<<8); a.b21(0x3a,1,'nolock208')   # cmpl-float v1, v0, 0 ; < 0 / NaN -> no lock\n"
"    a.raw(0x62|0<<8,qAFM); a.c4(1,0); a.inv(0x71,ivo,[1]); a.mro(1); a.inv(0x6e,bset,[12,0,1])\n"
"    a.raw(0x62|0<<8,qLFD); a.inv(0x6e,bset,[12,0,2])\n"
"    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_208 TELE_AF_LOCK AF OFF, focus distance '); a.inv(0x6e,sbo,[0,2]); app(a,0,1,' (viewfinder focus at shutter)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.go('afdone156')\n"
"    a.L('nolock208')\n")
src = src.replace(old, new)
p.write_text(src); print('patched for X96_208; sha256', hashlib.sha256(src.encode()).hexdigest())
