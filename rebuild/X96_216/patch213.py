#!/usr/bin/env python3
"""X96_213 = X96_212 + shadow magenta drift fix + RAW black-level / defect probe. No exposure changes.
Owner 23:06 (circled 9 shots): pink/mauve cast on the white marble in every night shot. Measured on the owner's JPEGs:
near-neutral pixels keep the lamp's warm hue when bright, but turn magenta/purple (R and B up against G) the darker they
get: a small additive offset (black level) that GCam's gain makes visible; 212's darker frames put the wall right there.
1 final RGB (crg212 -> native c212 flag 4, before chroma NR): per image, the magenta drift of near-neutral pixels below
  luma 96 against the bright near-neutral hue is measured and removed (luma kept). Download/x96_tint213_off.txt -> off.
  Log: X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level), neutral samples, reference samples, applied.
2 RAW probe (native p, read-only, at most once per 1.5 s) on SR / GR / ER frames before the hot-pixel pass: per colour
  phase the mean of the darkest 2 % of 64x64 blocks (x10) and the 0.5th percentile, plus the 3 strongest isolated
  outliers (x, y, value, brightest same-colour neighbour) -> black-level error and the main blue dot's sensor position.
  Download/x96_probe213_off.txt -> off. Log: X96_213 RAW_PROBE."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_213' in src: sys.exit('already patched for 213')
assert hashlib.sha256(src.encode()).hexdigest() == '517ad3a620ecf33e7f3d556a3d82ee48651b189263e3837d349bb616b512707c', 'expected the exact X96_212 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90])
    src = src.replace(old, new)

# 1 tint flag + its log in crg212
rep("    a.L('nohl'); a.b21(0x38,8,'ret')\n",
    "    a.L('nohl'); a.cs(9,S('x96_tint213_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'notint'); a.raw(0xde|8<<8,8|4<<8)   # X96_213\n"
    "    a.L('notint'); a.b21(0x38,8,'ret')\n")
rep("    app(a,0,1,' (flags 1 chroma NR, 2 pink highlight fix)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])\n",
    "    app(a,0,1,' (flags 1 chroma NR, 2 pink highlight fix, 4 shadow tint)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])\n"
    "    a.cs(0,S('X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied:')); a.c16(1,30); a.c4(2,7); a.inv(0x71,g.M(ME,'dlog213','('+STR+'II)V'),[0,1,2])\n")

# 2 probe call sites (code_mg): SR before hot209, GR after the X96_115 line, ER at dm before hotq210
rep("    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7); a.inv(0x71, g.M(ME, 'hot209', '(' + BB + 'I)V'), [6, 7])\n",
    "    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7)\n"
    "    a.c16(9, 8192); a.c16(10, 6144); a.c4(11, 0); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (SR, Bayer)\n"
    "    a.inv(0x71, g.M(ME, 'hot209', '(' + BB + 'I)V'), [6, 7])\n")
rep("    lgs('X96_115 GR: quad RAW to GCam as RAW10, no QSC (X96_110 N.c left out: motion-block test)')\n",
    "    lgs('X96_115 GR: quad RAW to GCam as RAW10, no QSC (X96_110 N.c left out: motion-block test)')\n"
    "    a.c16(9, 8192); a.c16(10, 6144); a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (GR, quad)\n")
rep("    a.L('dm'); a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10]); a.c4(13, 0)",
    "    a.L('dm'); a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (ER, quad)\n"
    "    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10]); a.c4(13, 0)")

rep("    code_balET212=bal212(True); code_balISO212=bal212(False)\n",
    "    code_balET212=bal212(True); code_balISO212=bal212(False)\n" + r'''
    # X96_213: dlog213(String head v6, I from v7, I n v8): lg(head + ' ' + d(from) + ' ' + d(from+1) ...)
    d213n=g.M('LX96Cfa187;','d','(I)I')
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); a.inv(0x6e,sbs,[0,6]); a.raw(0x01|2<<8|7<<12); a.raw(0x90|3<<8,7|8<<8)
    a.L('lp'); a.b22(0x35,2,3,'end'); a.cs(1,S(' ')); a.inv(0x6e,sbs,[0,1]); a.inv(0x71,d213n,[2]); a.mr(4); a.inv(0x6e,sbI,[0,4]); a.raw(0xd8|2<<8,2|1<<8); a.go('lp')
    a.L('end'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_dlog213=(9,3,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_213: probe213(ByteBuffer v16, I rs v17, I w v18, I h v19, I quad v20): native p() on the RAW16 frame, read-only
    p213n=g.M('LX96Cfa187;','p','(JIIII)I')
    a=A(); a.L('t0'); a.cs(0,S('x96_probe213_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.raw(0x08|9<<8,16); a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r')
    a.raw(0x02|12<<8,18); a.raw(0x02|13<<8,19); a.raw(0x02|14<<8,17); a.raw(0x02|15<<8,20)
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,14,2,'r')                                              # rs >= 2 * w
    a.raw(0x92|2<<8,14|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')   # capacity >= rs * h
    a.inv(0x71,BU187,[9]); a.mrw(10)
    a.invr(0x77,p213n,10,6); a.mr(2); a.b21(0x3d,2,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,3,'X96_213 RAW_PROBE id='); a.inv(0x6e,sbo,[0,1]); app(a,0,3,' quad='); a.inv(0x6e,sbI,[0,15])
    app(a,0,3,' | darkest-2%-blocks x10 R Gr Gb B, p0.5 R Gr Gb B, blocks, outliers (x y v neighbour) x3:'); a.inv(0x6e,sbt,[0]); a.mro(0)
    a.c4(1,2); a.c16(2,21); a.inv(0x71,g.M(ME,'dlog213','('+STR+'II)V'),[0,1,2])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_probe213=(21,5,6,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')
rep("('crg212','(JIIIIII)I',0x9,code_crg212), ",
    "('crg212','(JIIIIII)I',0x9,code_crg212), ('dlog213','('+STR+'II)V',0x9,code_dlog213), ('probe213','('+BB+'IIII)V',0x9,code_probe213), ")
rep("('c','(JIIIIIII)I',0x109,None)])", "('c','(JIIIIIII)I',0x109,None),('p','(JIIII)I',0x109,None),('d','(I)I',0x109,None)])")
p.write_text(src); print('patched for X96_213; sha256', hashlib.sha256(src.encode()).hexdigest())
