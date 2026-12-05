#!/usr/bin/env python3
"""X96_199 = X96_197 + ZSL burst without wasted paced captures (shorter viewfinder stall after the shutter).
Owner 17:11 video: the viewfinder stalls ~2-2.6 s after each ZSL shot. 197/198 logs: GCam takes 17 frames (JOIN=17)
but every ZSL shot captures 20 initial + 8 paced = 28 50 MP frames; without losses GCam has all its frames at
1.5-2.4 s while the sensor keeps capturing until 2.8-4.3 s.
199: in ZSL a paced capture is only sent to replace a lost frame (count of X96_179 BUFFER_LOST this shot):
paced <= lost. HDR+E unchanged. Retry 185 unchanged. Rollback: Download/x96_pace199_off.txt."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_199' in src: sys.exit('already patched for 199')
assert hashlib.sha256(src.encode()).hexdigest() == 'f450b05ca6d3650da08fe5bb97bfb33dc9561451857dd71c129d4b66420c4d3c', 'expected the exact X96_197 helper_gen.py'
def rep(old, new):
    global src
    assert src.count(old) == 1, (old[:90], src.count(old)); src = src.replace(old, new)

# 1. accept150: gate the paced capture (after the X96N > 0 check).
rep("    a.inv(0x6e, ivl, [8]); a.mr(9); a.b21(0x3d, 9, 'nonx')                # if-lez (0x3d)\n",
    "    a.inv(0x6e, ivl, [8]); a.mr(9); a.b21(0x3d, 9, 'nonx')                # if-lez (0x3d)\n"
    "    # X96_199: ZSL paces only to replace lost frames (paced <= lost this shot)\n"
    "    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(2); a.b21(0x39, 2, 'pace199')\n"
    "    a.cs(5, S('x96_pace199_off.txt')); a.inv(0x71, flag154, [5]); a.mr(2); a.b21(0x39, 2, 'pace199')\n"
    "    a.cs(5, S('X96LOST199')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.c4(2, 0); a.b21(0x38, 10, 'l199'); a.t21(0x1f, 10, tINT2); a.inv(0x6e, ivl, [10]); a.mr(2); a.L('l199')\n"
    "    a.cs(5, S('X96PACED199')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.c4(3, 0); a.b21(0x38, 10, 'p199'); a.t21(0x1f, 10, tINT2); a.inv(0x6e, ivl, [10]); a.mr(3); a.L('p199')\n"
    "    a.b22(0x34, 3, 2, 'pok199')\n"
    "    app(a, 1, 5, ' paced capture skipped (X96_199: no lost frame to replace)'); a.go('nonx')\n"
    "    a.L('pok199'); a.raw(0xd8 | 3 << 8, 3 | 1 << 8); a.inv(0x71, ivo, [3]); a.mro(10); a.cs(5, S('X96PACED199')); a.inv(0x72, mput, [4, 5, 10])\n"
    "    app(a, 1, 5, ' (X96_199 replaces a lost frame)')\n"
    "    a.L('pace199'); a.cs(5, S('X96N'))   # v5 is the X96N key for the decrement below\n")

# 2. lost counter in the BUFFER_LOST callback.
rep("app(a,0,1,'X96_179 BUFFER_LOST frame='); a.inv(0x6e,sbj,[0,8,9]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.inv(0x71,g.M(ME,'retry179'",
    "app(a,0,1,'X96_179 BUFFER_LOST frame='); a.inv(0x6e,sbj,[0,8,9]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.inv(0x71,g.M(ME,'lost199','()V'),[]); a.inv(0x71,g.M(ME,'retry179'")
rep("    w=a.done(); code_u191=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n",
    "    w=a.done(); code_u191=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n"
    "    # X96_199: lost199(): X96LOST199++ (per generation, cleared by clear150)\n"
    "    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96LOST199')); a.inv(0x72,mget,[0,1]); a.mro(2); a.c4(3,0); a.b21(0x38,2,'z')\n"
    "    a.t21(0x1f,2,tINT2); a.inv(0x6e,ivl,[2]); a.mr(3); a.L('z'); a.raw(0xd8|3<<8,3|1<<8); a.inv(0x71,ivo,[3]); a.mro(2); a.inv(0x72,mput,[0,1,2])\n"
    "    a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d|0<<8); a.raw(0x0e)\n"
    "    w=a.done(); code_lost199=(4,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n")
rep("('u191','('+OBJ+OBJ+OBJ+OBJ+')'+OBJ,0x9,code_u191),", "('u191','('+OBJ+OBJ+OBJ+OBJ+')'+OBJ,0x9,code_u191), ('lost199','()V',0x9,code_lost199),")
# 3. per-generation clear.
rep("'X96RETRY179','X96RETRYSEEN179',", "'X96RETRY179','X96RETRYSEEN179','X96LOST199','X96PACED199',")
p.write_text(src); print('patched for X96_199; sha256', hashlib.sha256(src.encode()).hexdigest())
