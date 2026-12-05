#!/usr/bin/env python3
"""X96_215 = X96_214 + dark-ZSL fixes + tele GR edge fill + hot-pixel clipped guard. Owner 08:01 "build away".
Measured on the owner's 214 raw dumps and JPEGs (07:57): in ZSL the darkest areas (dark green kitchen island in the RAW)
came out near-black with red/blue blotches (JPEG mean 6/4/9): ZSL ran 0.74 EV under on purpose (X96_202) and the
212 chroma NR ran at s=43 only (viewfinder ISO 1212).
1 chroma NR flag 8 (native c212): deep shadows (luma <= 24, fading out by 64) get full chroma NR whatever the scene ISO,
  near-black (luma < 12) loses its colour. On the owner's ZSL JPEG the blotches are gone, colours kept.
  Download/x96_shadowcnr215_off.txt -> off.
2 X96_202 ER/SR ZSL x0.6 exposure (-0.74 EV) now opt-in: Download/x96_ersr_ev_on215.txt (x96_ersr_ev_off203.txt is gone).
3 tele GR: the RAW is 8160 columns in an 8192 buffer; the 32 zero columns made a black strip in every tele GR JPEG.
  Native e() fills zero right-edge columns from 4k columns to the left (same colour). Log X96_215 EDGE_FILL.
4 hot209 / hotq210 skip clipped photosites (>= 1000): the 214 HDR+E log fixed 40-80 'hot pixels' per frame, mostly
  clipped reflections in the chrome lamps (probe outliers at 1023)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_215' in src: sys.exit('already patched for 215')
assert hashlib.sha256(src.encode()).hexdigest() == '500088a85973561893ae3b28e523cd03f2e849d4f7203825e87fcdd53236d286', 'expected the exact X96_214 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90])
    src = src.replace(old, new)

rep("    a.L('notint'); a.b21(0x38,8,'ret')\n",
    "    a.L('notint'); a.cs(9,S('x96_shadowcnr215_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'noshadow'); a.raw(0xde|8<<8,8|8<<8)   # X96_215\n"
    "    a.L('noshadow'); a.b21(0x38,8,'ret')\n")
rep("    app(a,0,1,' (flags 1 chroma NR, 2 pink highlight fix, 4 shadow tint)')",
    "    app(a,0,1,' (flags 1 chroma NR, 2 pink highlight fix, 4 shadow tint, 8 deep-shadow chroma NR)')")
rep("    a.cs(1,S('x96_ersr_ev_off203.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'ev202done')   # X96_203: default ON\n",
    "    a.cs(1,S('x96_ersr_ev_on215.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'ev202done')   # X96_215: opt-in\n")
rep("    a.c16(9, 8192); a.c16(10, 6144); a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (GR, quad)\n",
    "    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_215\n"
    "    a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (GR, quad)\n")
rep("    code_balET212=bal212(True); code_balISO212=bal212(False)\n",
    "    code_balET212=bal212(True); code_balISO212=bal212(False)\n" + r'''
    # X96_215: edge215(ByteBuffer v16, I rs v17, I w v18, I h v19): native e() fills zero right-edge columns
    e215n=g.M('LX96Cfa187;','e','(JIII)I')
    a=A(); a.L('t0'); a.cs(0,S('x96_edge215_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.raw(0x08|9<<8,16); a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r')
    a.raw(0x02|12<<8,18); a.raw(0x02|13<<8,19); a.raw(0x02|14<<8,17)
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,14,2,'r')
    a.raw(0x92|2<<8,14|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')
    a.inv(0x71,BU187,[9]); a.mrw(10)
    a.invr(0x77,e215n,10,5); a.mr(2); a.raw(0x15|3<<8,1); a.b22(0x34,2,3,'r')                    # < 65536: no log
    a.raw(0xb1|2<<8|3<<12)                                                                         # sub-int/2addr v2, v3: columns
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,3,'X96_215 EDGE_FILL '); a.inv(0x6e,sbI,[0,2]); app(a,0,3,' zero right-edge columns filled (RAW narrower than its buffer)')
    a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_edge215=(20,4,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')
rep("('dump214','('+OBJ+'III)V',0x9,code_dump214), ",
    "('dump214','('+OBJ+'III)V',0x9,code_dump214), ('edge215','('+BB+'III)V',0x9,code_edge215), ")
rep("('d','(I)I',0x109,None)])", "('d','(I)I',0x109,None),('e','(JIII)I',0x109,None)])")
p.write_text(src); print('patched for X96_215; sha256', hashlib.sha256(src.encode()).hexdigest())
