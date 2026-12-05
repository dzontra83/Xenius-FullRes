#!/usr/bin/env python3
"""X96_209 = X96_208 + per-lens analog ISO ceilings (tele 800, main 1600) in ZSL and HDR+E, all streams (ER/SR/GR),
plus a hot-pixel fix on main ER/SR frames.
Owner 21:14-21:16: max analog ISO is 800 on the tele and 1600 on the main; build for ZSL and HDR+E, all 3 streams.
1. bal209(ET, ISO, mode): if ISO > ceiling (tele X96ID "5": 800, else 1600), ET = ET*ISO/ceiling up to the ET cap
   (ZSL: main 100 ms, tele 66.7 ms = GCam's own tele plan; HDR+E: 200 ms, its existing cap), ISO = ET*ISO/newET
   (stays above the ceiling only when the ET cap is reached: never less light than before). Applied to
   - ZSL 174 viewfinder policy (replaces 207's single 1600 / 100 ms rule),
   - ZSL at GCam's plan (186 path, after 202's x0.6),
   - HDR+E (after its 200 ms cap).
   Download/x96_iso_cap209_off.txt turns it off. Log X96_209 ISO_CAP.
2. hot209: main (X96ID "3") ER and SR 50 MP RAW16 frames get libx96cfa187 hot209 (isolated photosite brighter than
   2x all 8 same-colour neighbours + 32 -> mean of 4 neighbours) before GCam. The fixed blue dot (x~1770, y~3300 in
   every dark main ER/SR JPEG, 174 included) is one hot photosite repeated in every frame; GR already loses it in
   GCam. Download/x96_hotpix209_off.txt turns it off. Log X96_209 HOT_PIXEL fixed=N (only when N > 0)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_209' in src: sys.exit('already patched for 209')
assert hashlib.sha256(src.encode()).hexdigest() == '52682e13afbd27597cafbe69e9fa81ba0bd3222c61255a082429187e0d291bb4', 'expected the exact X96_208 helper_gen.py'
def rep(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)
CODE = r"""
    # X96_209: per-lens analog ISO ceiling (tele 800 / main 1600) -> longer ET, same ET*ISO. (J et v10:v11, I iso v12, I mode v13: 0 ZSL, 1 HDR+E)
    def bal209(want_et):
        a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('5')); a.inv(0x6e,oeq,[2,1]); a.mr(2)
        a.c16(3,1600); a.b21(0x38,2,'c1'); a.c16(3,800); a.L('c1')
        a.b22(0x37,12,3,'keep')
        a.cs(0,S('x96_iso_cap209_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'keep')
        a.b21(0x38,13,'zsl'); a.raw(0x17|4<<8,200000000&65535,200000000>>16); a.go('capset')
        a.L('zsl'); a.b21(0x38,2,'zm'); a.raw(0x17|4<<8,66666667&65535,66666667>>16); a.go('capset')
        a.L('zm'); a.raw(0x17|4<<8,100000000&65535,100000000>>16); a.L('capset')
        a.raw(0x81|6<<8|12<<12); a.raw(0xbd|6<<8|10<<12)                     # v6:v7 = P = iso * et
        a.raw(0x81|0<<8|3<<12); a.raw(0x04|8<<8|6<<12); a.raw(0xbe|8<<8|0<<12)   # v8:v9 = P / ceiling
        a.raw(0x31|0<<8,8|4<<8); a.b21(0x3d,0,'capok'); a.raw(0x04|8<<8|4<<12); a.L('capok')
        a.raw(0x31|0<<8,8|10<<8); a.b21(0x3d,0,'keep')                     # new ET must be longer than the old
        a.raw(0xbe|6<<8|8<<12); a.raw(0x84|1<<8|6<<12)                     # v1 = (int)(P / newET)
        if want_et:
            a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,5,'X96_209 ISO_CAP '); a.b21(0x38,2,'lm'); app(a,0,5,'tele<=800'); a.go('lk'); a.L('lm'); app(a,0,5,'main<=1600'); a.L('lk')
            a.b21(0x38,13,'lz'); app(a,0,5,' HDR+E'); a.go('lz2'); a.L('lz'); app(a,0,5,' ZSL'); a.L('lz2')
            app(a,0,5,' ET='); a.inv(0x6e,sbj,[0,10,11]); app(a,0,5,' ISO='); a.inv(0x6e,sbI,[0,12]); app(a,0,5,' -> ET='); a.inv(0x6e,sbj,[0,8,9]); app(a,0,5,' ISO='); a.inv(0x6e,sbI,[0,1])
            a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.raw(0x10|8<<8)
        else:
            a.raw(0x0f|1<<8)
        a.L('keep'); a.L('t1')
        a.raw(0x10|10<<8) if want_et else a.raw(0x0f|12<<8)
        a.L('h'); a.raw(0x0d)
        a.raw(0x10|10<<8) if want_et else a.raw(0x0f|12<<8)
        w=a.done(); return (14,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_balET209=bal209(True); code_balISO209=bal209(False)
    # X96_209: hot pixels on a main 50 MP RAW16 Bayer buffer (8192 x 6144, row stride v15). (ByteBuffer v14, I rs v15)
    hot209n=g.M('LX96Cfa187;','h','(JIII)I')
    a=A(); a.raw(0x08|9<<8,16); a.raw(0x02|7<<8,17)   # v9 = ByteBuffer, v7 = row stride (params v16/v17)
    a.L('t0'); a.cs(0,S('x96_hotpix209_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('3')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.b21(0x38,2,'r')
    a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r'); a.inv(0x6e,g.M(BB,'isReadOnly','()Z'),[9]); a.mr(2); a.b21(0x39,2,'r')
    a.c16(2,16384); a.b22(0x34,7,2,'r')                                                   # rs >= 2 * 8192
    a.c16(5,6144); a.raw(0x92|2<<8,7|5<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')   # capacity >= rs * h
    a.inv(0x71,BU187,[9]); a.mrw(10); a.c16(12,8192); a.c16(13,6144); a.raw(0x01|14<<8|7<<12)
    a.invr(0x77,hot209n,10,5); a.mr(2); a.b21(0x3d,2,'r')                                # h(addr v10:v11, w, h, rs)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_209 HOT_PIXEL fixed='); a.inv(0x6e,sbI,[0,2]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_hot209=(18,2,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("code_tcr192=(2,0,1,a.done())\n", "code_tcr192=(2,0,1,a.done())\n" + CODE)
rep("('flag154','('+STR+')Z',0x9,code_flag154), ",
    "('flag154','('+STR+')Z',0x9,code_flag154), ('balET209','(JII)J',0x9,code_balET209), ('balISO209','(JII)I',0x9,code_balISO209), ('hot209','('+BB+'I)V',0x9,code_hot209), ")
rep("('q','(JIIII)I',0x109,None)])", "('q','(JIIII)I',0x109,None),('h','(JIII)I',0x109,None)])")
# 1a. ZSL 174 policy: replace 207's call pair
rep("    a.inv(0x71, g.M(ME, 'darkISO207', '(JI)I'), [4, 5, 0]); a.mr(8); a.inv(0x71, g.M(ME, 'darkET207', '(JI)J'), [4, 5, 0]); a.mrw(4); a.raw(0x01 | 0 << 8 | 8 << 12)   # X96_207\n",
    "    a.c4(8, 0); a.inv(0x71, g.M(ME, 'balET209', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO209', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_209 (replaces 207)\n")
# 1b. HDR+E after its 200 ms cap
rep("    a.L('x143ehcap')\n    a.inv(0x71, lvo, [4, 5]); a.mro(2)\n",
    "    a.L('x143ehcap')\n"
    "    a.c4(8, 1); a.inv(0x71, g.M(ME, 'balET209', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO209', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_209\n"
    "    a.inv(0x71, lvo, [4, 5]); a.mro(2)\n")
# 1c. ZSL at GCam's plan (186), after 202
rep("    a.L('ev202done')\n",
    "    a.L('ev202done')\n"
    "    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(8); a.t21(0x1f,7,tINTc); a.inv(0x6e,ivl,[7]); a.mr(10); a.c4(12,0)   # X96_209\n"
    "    a.inv(0x71,g.M(ME,'balISO209','(JII)I'),[8,9,10,12]); a.mr(13); a.inv(0x71,g.M(ME,'balET209','(JII)J'),[8,9,10,12]); a.mrw(8)\n"
    "    a.inv(0x71,lvo,[8,9]); a.mro(6); a.inv(0x71,ivo,[13]); a.mro(7)\n")
# 2a. SR main frame: plane before GCam
rep("    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'plain')   # X96_113: merge 1 -> RAW16 unchanged\n",
    "    a.t21(0x1f, 15, tPRW); a.inv(0x72, prwg, [15]); a.mro(3); a.c4(5, 0); a.inv(0x72, lget, [3, 5]); a.mro(3); a.t21(0x1f, 3, tPLV)   # X96_209 hot pixels (SR)\n"
    "    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7); a.inv(0x71, g.M(ME, 'hot209', '(' + BB + 'I)V'), [6, 7])\n"
    "    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'plain')   # X96_113: merge 1 -> RAW16 unchanged\n")
# 2b. ER main frame: remosaic result (v8, rows 16384 bytes) before packing/hand-over
rep("    a.L('wrap')\n    # X96_111: hand GCam packed RAW10",
    "    a.L('wrap'); a.c16(4, 16384); a.inv(0x71, g.M(ME, 'hot209', '(' + BB + 'I)V'), [8, 4])   # X96_209 hot pixels (ER)\n    # X96_111: hand GCam packed RAW10")
p.write_text(src); print('patched for X96_209; sha256', hashlib.sha256(src.encode()).hexdigest())
