#!/usr/bin/env python3
"""X96_210 = X96_209 + UW GR ZSL fixed (199 regression) + hot photosites removed in the quad frame before ER remosaic.
Owner 21:29: "UW doesn't work with GR on ZSL". x96.txt: UW (camera 4) uses the legacy 155 pacing (12 initial + 16 paced)
but the X96_199 gate skipped every paced capture ("no lost frame to replace"), so GCam's remaining payload frames
never came: 3x X96_150 NO_MATCH (3 s each), the shot did not finish. 199 assumed a 20-frame initial burst.
1. init210(I): X96INIT210 = initial burst size at X96_155/158 PACE; the 199 gate only skips paces when initial >= 20.
2. hotq210: 209's Bayer test after Ed's remosaic fixed 1 pixel per frame but the blue dot stayed (21:26 ER main HDR+E):
   the remosaic already spreads the hot photosite into its neighbours. Now main ER also runs libx96cfa187 g() on the
   quad input before the remosaic: a photosite > 2x its 3 cell-mates + 32 and > 2x the same position in the 4
   same-colour cells at +-4 + 32 -> mean of the cell-mates. Download/x96_hotpix209_off.txt turns both off."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_210' in src: sys.exit('already patched for 210')
assert hashlib.sha256(src.encode()).hexdigest() == '9e378657f8c5d3a7e606412ffee261154c66f65c8be48351430f6b3afc468d74', 'expected the exact X96_209 helper_gen.py'
def rep(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)
CODE = r"""
    # X96_210: initial burst size for the 199 pace gate.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96INIT210')); a.inv(0x71,ivo,[3]); a.mro(2); a.inv(0x72,mput,[0,1,2]); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_init210=(4,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_210: hot photosites on the main quad frame before ER remosaic. (ByteBuffer v16, I rs v17, I w v18, I h v19)
    hotq210n=g.M('LX96Cfa187;','g','(JIII)I')
    a=A(); a.raw(0x08|9<<8,16); a.raw(0x02|7<<8,17); a.raw(0x02|12<<8,18); a.raw(0x02|13<<8,19)
    a.L('t0'); a.cs(0,S('x96_hotpix209_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('3')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.b21(0x38,2,'r')
    a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r'); a.inv(0x6e,g.M(BB,'isReadOnly','()Z'),[9]); a.mr(2); a.b21(0x39,2,'r')
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,7,2,'r')                                         # rs >= 2 * w
    a.raw(0x92|2<<8,7|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')   # capacity >= rs * h
    a.inv(0x71,BU187,[9]); a.mrw(10); a.raw(0x01|14<<8|7<<12)
    a.invr(0x77,hotq210n,10,5); a.mr(2); a.b21(0x3d,2,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_210 HOT_QUAD fixed='); a.inv(0x6e,sbI,[0,2]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_hotq210=(20,4,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("code_tcr192=(2,0,1,a.done())\n", "code_tcr192=(2,0,1,a.done())\n" + CODE)
rep("('flag154','('+STR+')Z',0x9,code_flag154), ",
    "('flag154','('+STR+')Z',0x9,code_flag154), ('init210','(I)V',0x9,code_init210), ('hotq210','('+BB+'III)V',0x9,code_hotq210), ")
rep("('h','(JIII)I',0x109,None)])", "('h','(JIII)I',0x109,None),('g','(JIII)I',0x109,None)])")
rep("    a.L('set155'); a.inv(0x71,lg,[3])\n", "    a.L('set155'); a.inv(0x71,lg,[3]); a.inv(0x71,g.M(ME,'init210','(I)V'),[4])   # X96_210\n")
rep("    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(2); a.b21(0x39, 2, 'pace199')\n",
    "    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(2); a.b21(0x39, 2, 'pace199')\n"
    "    a.cs(5, S('X96INIT210')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.b21(0x38, 10, 'g210'); a.t21(0x1f, 10, tINT2); a.inv(0x6e, ivl, [10]); a.mr(2); a.c16(3, 20); a.b22(0x34, 2, 3, 'pace199'); a.L('g210')   # X96_210: legacy/16 initial bursts need their paces\n")
rep("    a.L('dm'); a.c4(13, 0)\n", "    a.L('dm'); a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10]); a.c4(13, 0)   # X96_210 hot photosites (quad, before ER)\n")
p.write_text(src); print('patched for X96_210; sha256', hashlib.sha256(src.encode()).hexdigest())
