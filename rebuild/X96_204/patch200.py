#!/usr/bin/env python3
"""X96_200 = X96_199 + X96_154 shadow curve gated on the mode at CAPTURE time.
17:16 log: a ZSL shot (ISO 600-1200) got no SHADOW_CURVE: the owner switched to HDR+E before the photo finished, and the
curve's he() is read when GCam's final RGB arrives. begin150 now stores X96HE200 = he() at the burst start; rg uses
he200() (stored value, live he() if none). The ExposureTime fix was not needed: X96_163 already writes the physical
reference ET/ISO into the saved JPEG (checked 13:36-14:06 JPEGs); X96_162's exifET is GCam's value before that."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_200' in src: sys.exit('already patched for 200')
assert hashlib.sha256(src.encode()).hexdigest() == '1d5fde2fc1dcb36035962657ae467db22ebabc0d86d6cee033fa4a752d31c043', 'expected the exact X96_199 helper_gen.py'
def rep(old, new):
    global src
    assert src.count(old) == 1, (old[:90], src.count(old)); src = src.replace(old, new)
BOOL = "'Ljava/lang/Boolean;'"
rep("a.cs(1,S('X96_150 BEGIN new generation')); a.inv(0x71,lg,[1]); a.raw(0x000e); code_begin150=(3,0,3,a.done())",
    "a.cs(1,S('X96_150 BEGIN new generation')); a.inv(0x71,lg,[1])"
    "; a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(1); a.inv(0x71,g.M(" + BOOL + ",'valueOf','(Z)Ljava/lang/Boolean;'),[1]); a.mro(1); a.cs(2,S('X96HE200')); a.inv(0x72,mput,[0,2,1])   # X96_200\n"
    "    a.raw(0x000e); code_begin150=(3,0,3,a.done())")
rep("    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(0); a.b21(0x39,0,'liftend154')\n",
    "    a.inv(0x71, g.M(ME, 'he200', '()Z'), []); a.mr(0); a.b21(0x39,0,'liftend154')   # X96_200: mode at capture time\n")
rep("    w=a.done(); code_u191=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n",
    "    w=a.done(); code_u191=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n"
    "    # X96_200: he200(): HDR+E flag stored at the burst start (X96HE200), else live he()\n"
    "    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96HE200')); a.inv(0x72,mget,[0,1]); a.mro(0); a.b21(0x38,0,'live')\n"
    "    a.t21(0x1f,0,g.T(" + BOOL + ")); a.inv(0x6e,g.M(" + BOOL + ",'booleanValue','()Z'),[0]); a.mr(0); a.raw(0x0f)\n"
    "    a.L('live'); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.raw(0x0f); code_he200=(2,0,2,a.done())\n")
rep("('lost199','()V',0x9,code_lost199),", "('lost199','()V',0x9,code_lost199), ('he200','()Z',0x9,code_he200),")
p.write_text(src); print('patched for X96_200; sha256', hashlib.sha256(src.encode()).hexdigest())
