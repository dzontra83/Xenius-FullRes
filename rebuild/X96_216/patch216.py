#!/usr/bin/env python3
"""X96_216 = X96_215 + edge fill for the main camera (ER, SR, main GR). From the owner's 215 test (08:22, 15 JPEGs):
tele GR is clean (EDGE_FILL 32 on every GR shot), but every ER and SR JPEG still has a black strip about 31 px at the
bottom and about 16 px down the left side (portrait). Earlier JPEGs back to 4 Dec show the same, so it is old, not
something 215 broke. Main GR (camera 3) still has the left strip.
Cause: the main quad sensor gives 8160 x 6128 real photosites (owner's main ER dumps), GCam gets an 8192 x 6144 frame,
so 32 columns at the right and 16 rows at the bottom of the landscape frame are zero.
1 native e() now also fills 4..64 all-zero bottom rows from the row 4k above (same quad / Bayer colour);
  returns columns + 512 x rows (+ 65536 = log).
2 edge215 also runs on the ER output (after Ed's remosaic, before the hot-pixel pass, the buffer GCam gets) and on SR
  frames. Log: X96_216 EDGE_FILL <c> columns, <r> rows filled. Download/x96_edge215_off.txt still turns it off."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_216' in src: sys.exit('already patched for 216')
assert hashlib.sha256(src.encode()).hexdigest() == 'ed7b0f72870a6733429bf8dbbe672d2a5166b81176cf6fa9e00769c2af5b8fde', 'expected the exact X96_215 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90])
    src = src.replace(old, new)

# SR frames (vivo remosaic, Bayer): edge fill before the probe / hot-pixel pass
rep("    a.c16(9, 8192); a.c16(10, 6144); a.c4(11, 0); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (SR, Bayer)\n",
    "    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_216 (SR)\n"
    "    a.c4(11, 0); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (SR, Bayer)\n")
# ER: the remosaiced buffer GCam gets (plane after the in-place copy, or the pool buffer), stride 16384
rep("    a.L('wrap'); a.c16(4, 16384); a.inv(0x71, g.M(ME, 'hot209', '(' + BB + 'I)V'), [8, 4])   # X96_209 hot pixels (ER)\n",
    "    a.L('wrap'); a.c16(4, 16384); a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [8, 4, 9, 10])   # X96_216 (ER output)\n"
    "    a.inv(0x71, g.M(ME, 'hot209', '(' + BB + 'I)V'), [8, 4])   # X96_209 hot pixels (ER)\n")
# log: columns and rows
rep("    a.raw(0xb1|2<<8|3<<12)                                                                         # sub-int/2addr v2, v3: columns\n"
    "    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,3,'X96_215 EDGE_FILL '); a.inv(0x6e,sbI,[0,2]); app(a,0,3,' zero right-edge columns filled (RAW narrower than its buffer)')\n",
    "    a.raw(0xb1|2<<8|3<<12)                                                                         # sub-int/2addr v2, v3: columns + 512 x rows\n"
    "    a.raw(0xd3|4<<8|2<<12,512); a.raw(0xd2|5<<8|4<<12,512); a.raw(0xb1|2<<8|5<<12)                # X96_216: v4 rows, v2 columns\n"
    "    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,3,'X96_216 EDGE_FILL '); a.inv(0x6e,sbI,[0,2]); app(a,0,3,' columns, ')\n"
    "    a.inv(0x6e,sbI,[0,4]); app(a,0,3,' rows filled (RAW smaller than its buffer)')\n")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())
