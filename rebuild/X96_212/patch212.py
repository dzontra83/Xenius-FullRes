#!/usr/bin/env python3
"""X96_212 = X96_211 + Ray-style night pipeline (idea credit: Ray; code original).
Owner 22:00: Ray's 50 MP night shots run ISO 800 on main (1/10 s) and tele (1/15 s); "let's do it like Ray".
1 bal212 (all three exposure sites: ZSL 174 policy, HDR+E, zsl186): main ('3') and tele ('5') hard analog ISO 800.
  ET = ET * ISO / 800, capped at ZSL main 100 ms / ZSL tele 66.7 ms / HDR+E 200 ms, never shorter than requested;
  ISO is 800 even when the ET cap leaves the frame darker (Ray renders night dark). UW keeps bal209.
  Download/x96_ray212_off.txt -> 211 behaviour (bal209, no night RGB pass, shadow curve as before).
2 freeze212: the viewfinder ISO at the shutter (X96VISO -> X96SVISO212), so the final-RGB pass knows how dark it was.
3 crg212 (final RGB, after libtbin N.y): native X96Cfa187.c (libx96cfa187.so) = low-resolution, luma-guided chroma NR
  (Ray: strong chroma NR, no luma NR) with strength s = (viewfinder ISO - 800) * 256 / 2400 (0..256), plus the pale
  magenta clipped-highlight fix (white tiles 239/232/239 -> neutral). Markers: x96_cnr212_off.txt, x96_hlpink212_off.txt.
4 X96_154 shadow curve skipped at night (s >= 128, viewfinder ISO >= 2000): Ray-style dark rendering; x96_lift212_on.txt keeps it.
5 opt-in Download/x96_main_aflock212_on.txt: main burst focus pinned at the viewfinder focus (AF OFF + LENS_FOCUS_DISTANCE =
  X96FD), like 208 on tele; the 211 log showed CONTROL_AF_STATE 1 (passive scan) inside main bursts. Opt-in only: the same
  lock in X96_076 gave soft main frames (f/1.85), so the default stays 157 continuous AF."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_212' in src: sys.exit('already patched for 212')
assert hashlib.sha256(src.encode()).hexdigest() == 'ffc04c0032bcbb6d9e6d7c76bc93e26c8741e64733e08dc861fe8b4365582847', 'expected the exact X96_211 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90])
    src = src.replace(old, new)

# 1 call sites -> bal212 (falls back to bal209 inside)
rep("    a.c4(8, 1); a.inv(0x71, g.M(ME, 'balET209', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO209', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_209\n",
    "    a.c4(8, 1); a.inv(0x71, g.M(ME, 'balET212', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO212', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_212 (209 inside)\n")
rep("    a.c4(8, 0); a.inv(0x71, g.M(ME, 'balET209', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO209', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_209 (replaces 207)\n",
    "    a.c4(8, 0); a.inv(0x71, g.M(ME, 'balET212', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO212', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_212 (209 inside)\n")
rep("    a.inv(0x71,g.M(ME,'balISO209','(JII)I'),[8,9,10,12]); a.mr(13); a.inv(0x71,g.M(ME,'balET209','(JII)J'),[8,9,10,12]); a.mrw(8)\n",
    "    a.inv(0x71,g.M(ME,'balISO212','(JII)I'),[8,9,10,12]); a.mr(13); a.inv(0x71,g.M(ME,'balET212','(JII)J'),[8,9,10,12]); a.mrw(8)   # X96_212\n")

# 2 freeze the viewfinder ISO at every capture-exposure decision (x143save: ZSL 174 / HDR+E / manual; zsl186; bracket149)
rep("    a.L('x143save')\n", "    a.L('x143save'); a.inv(0x71, g.M(ME, 'freeze212', '()V'), [])   # X96_212\n")
rep("    a.cs(1,S('X96ZET')); a.inv(0x72,mput,[0,1,6]); a.cs(1,S('X96ZISO'));",
    "    a.inv(0x71,g.M(ME,'freeze212','()V'),[]); a.cs(1,S('X96ZET')); a.inv(0x72,mput,[0,1,6]); a.cs(1,S('X96ZISO'));", 3)

# 3 + 4 final RGB hook: night chroma NR / pink highlights, then the shadow curve only when not night
rep("    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1])\n    # X96_154: independent mild shadow-only curve, applied after existing RGB hook.\n",
    "    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1])\n"
    "    a.invr(0x77, g.M(ME, 'crg212', '(JIIIIII)I'), 3, 8); a.mr(11)   # X96_212: night chroma NR + pink highlight fix, v11 = night level\n"
    "    # X96_154: independent mild shadow-only curve, applied after existing RGB hook.\n")
rep("    a.invr(0x77,g.M(LIFT154,'apply','(JIIIIII)I'),3,8); a.mr(0)\n",
    "    a.cs(0,S('x96_lift212_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'lift212')   # X96_212\n"
    "    a.c16(0,128); a.b22(0x35,11,0,'nolift212')\n"
    "    a.L('lift212'); a.invr(0x77,g.M(LIFT154,'apply','(JIIIIII)I'),3,8); a.mr(0)\n")
rep("    a.L('liftend154'); a.L('t1'); a.raw(0x0e)\n",
    "    a.go('liftend154')\n"
    "    a.L('nolift212'); a.cs(0,S('X96_212 SHADOW_CURVE skipped (night, Ray-style dark rendering)')); a.inv(0x71,lg,[0])\n"
    "    a.L('liftend154'); a.L('t1'); a.raw(0x0e)\n")

# 5 main focus pinned
rep("    a.cs(0,S('X96ID')); a.inv(0x72,mget,[9,0]); a.mro(0); a.cs(1,S('3')); a.inv(0x6e,oeq,[1,0]); a.mr(0); a.b21(0x39,0,'afmain160')\n",
    "    a.cs(0,S('X96ID')); a.inv(0x72,mget,[9,0]); a.mro(0); a.cs(1,S('3')); a.inv(0x6e,oeq,[1,0]); a.mr(0); a.b21(0x39,0,'main212')   # X96_212\n")
rep("    a.L('afmain160'); a.cs(2,S('X96_157 STILL_AF picture->video (auto main ER/SR/GR, idle trigger)'))\n",
    "    # X96_212: opt-in main burst focus pinned at the viewfinder focus (AF OFF + LENS_FOCUS_DISTANCE = X96FD Float >= 0)\n"
    "    a.L('main212'); a.cs(0,S('x96_main_aflock212_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'afmain160')   # opt-in (X96_076: soft main frames)\n"
    "    a.cs(0,S('X96FD')); a.inv(0x72,mget,[9,0]); a.mro(2); a.iof(0,2,tFLT); a.b21(0x38,0,'afmain160'); a.t21(0x1f,2,tFLT)\n"
    "    a.inv(0x6e,fltv,[2]); a.mr(0); a.c4(1,0); a.raw(0x2d|1<<8,0|1<<8); a.b21(0x3a,1,'afmain160')   # < 0 / NaN -> continuous AF\n"
    "    a.raw(0x62|0<<8,qAFM); a.c4(1,0); a.inv(0x71,ivo,[1]); a.mro(1); a.inv(0x6e,bset,[12,0,1])\n"
    "    a.raw(0x62|0<<8,qLFD); a.inv(0x6e,bset,[12,0,2])\n"
    "    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_212 MAIN_AF_LOCK AF OFF, focus distance '); a.inv(0x6e,sbo,[0,2]); app(a,0,1,' (viewfinder focus at shutter)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.go('afdone156')\n"
    "    a.L('afmain160'); a.cs(2,S('X96_157 STILL_AF picture->video (auto main ER/SR/GR, idle trigger)'))\n")

# helper code
rep("    code_balET209=bal209(True); code_balISO209=bal209(False)\n",
    "    code_balET209=bal209(True); code_balISO209=bal209(False)\n" + r'''
    # X96_212: Ray-style hard analog ISO 800 on main ('3') and tele ('5'). (J et v10:v11, I iso v12, I mode v13: 0 ZSL, 1 HDR+E)
    # ET = et * iso / 800, capped (HDR+E 200 ms, ZSL tele 66.7 ms, ZSL main 100 ms), never shorter than et; ISO 800.
    # UW, or Download/x96_ray212_off.txt -> bal209.
    def bal212(want_et):
        old = g.M(ME, 'balET209', '(JII)J') if want_et else g.M(ME, 'balISO209', '(JII)I')
        a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1)
        a.cs(2,S('5')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.cs(3,S('3')); a.inv(0x6e,oeq,[3,1]); a.mr(3); a.raw(0xb6|3<<8|2<<12); a.b21(0x38,3,'old')
        a.cs(0,S('x96_ray212_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'old')
        a.c16(3,800); a.b22(0x37,12,3,'keep')
        a.b21(0x38,13,'zsl'); a.raw(0x17|4<<8,200000000&65535,200000000>>16); a.go('capset')
        a.L('zsl'); a.b21(0x38,2,'zm'); a.raw(0x17|4<<8,66666667&65535,66666667>>16); a.go('capset')
        a.L('zm'); a.raw(0x17|4<<8,100000000&65535,100000000>>16); a.L('capset')
        a.raw(0x81|6<<8|12<<12); a.raw(0xbd|6<<8|10<<12)                          # v6:v7 = P = iso * et
        a.raw(0x81|0<<8|3<<12); a.raw(0x04|8<<8|6<<12); a.raw(0xbe|8<<8|0<<12)    # v8:v9 = P / 800
        a.raw(0x31|0<<8,8|4<<8); a.b21(0x3d,0,'capok'); a.raw(0x04|8<<8|4<<12); a.L('capok')     # <= ET cap
        a.raw(0x31|0<<8,8|10<<8); a.b21(0x3b,0,'etok'); a.raw(0x04|8<<8|10<<12); a.L('etok')     # >= requested ET
        if want_et:
            a.raw(0x17|4<<8,80000&65535,80000>>16); a.raw(0x04|0<<8|8<<12); a.raw(0xbd|0<<8|4<<12); a.raw(0xbe|0<<8|6<<12); a.raw(0x84|4<<8|0<<12)   # v4 = exposure kept %
            a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,5,'X96_212 RAY_ISO '); a.b21(0x38,2,'lm'); app(a,0,5,'tele'); a.go('lk'); a.L('lm'); app(a,0,5,'main'); a.L('lk')
            a.b21(0x38,13,'lz'); app(a,0,5,' HDR+E'); a.go('lz2'); a.L('lz'); app(a,0,5,' ZSL'); a.L('lz2')
            app(a,0,5,' ET='); a.inv(0x6e,sbj,[0,10,11]); app(a,0,5,' ISO='); a.inv(0x6e,sbI,[0,12]); app(a,0,5,' -> ET='); a.inv(0x6e,sbj,[0,8,9]); app(a,0,5,' ISO=800 exposure kept=')
            a.inv(0x6e,sbI,[0,4]); app(a,0,5,'%'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.raw(0x10|8<<8)
        else:
            a.raw(0x0f|3<<8)
        a.L('keep'); a.L('t1')
        a.raw(0x10|10<<8) if want_et else a.raw(0x0f|12<<8)
        a.L('old'); a.inv(0x71,old,[10,11,12,13])
        if want_et: a.mrw(0); a.raw(0x10|0<<8)
        else: a.mr(0); a.raw(0x0f|0<<8)
        a.L('h'); a.raw(0x0d)
        a.raw(0x10|10<<8) if want_et else a.raw(0x0f|12<<8)
        w=a.done(); return (14,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_balET212=bal212(True); code_balISO212=bal212(False)
    # X96_212: freeze212(): viewfinder ISO at the shutter, X96VISO -> X96SVISO212 (read by crg212 when the shot is processed)
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96VISO')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'r')
    a.cs(1,S('X96SVISO212')); a.inv(0x72,mput,[0,1,2]); a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_freeze212=(3,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_212: crg212(J data, I w, I h, I xs, I ys, I cs, I ch) on GCam's final RGB (params v14:v15, v16..v21) -> night level s.
    # s = (viewfinder ISO at the shutter - 800) * 256 / 2400 in 0..256 (0 with x96_ray212_off.txt); native c(): flags 1 chroma NR
    # (strength s), 2 pale magenta clipped highlights. Rear cameras, X96 on, >= 3 channels.
    c212n=g.M('LX96Cfa187;','c','(JIIIIIII)I'); nano212=g.M('Ljava/lang/System;','nanoTime','()J')
    a=A(); a.L('t0')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(9); a.b21(0x38,9,'z')
    a.inv(0x71,getp,[]); a.mro(10); a.cs(11,S('X96ID')); a.inv(0x72,mget,[10,11]); a.mro(11)
    rear(a,11,9,'z')
    a.raw(0x02|9<<8,21); a.c4(12,3); a.b22(0x34,9,12,'z')                                   # channels >= 3
    a.c4(13,0); a.c4(12,0)
    a.cs(9,S('x96_ray212_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'lvl')
    a.cs(11,S('X96SVISO212')); a.inv(0x72,mget,[10,11]); a.mro(12); a.iof(9,12,tINTc); a.b21(0x39,9,'iso')
    a.cs(11,S('X96VISO')); a.inv(0x72,mget,[10,11]); a.mro(12); a.iof(9,12,tINTc); a.b21(0x39,9,'iso'); a.c4(12,0); a.go('lvl')
    a.L('iso'); a.t21(0x1f,12,tINTc); a.inv(0x6e,ivl,[12]); a.mr(12)
    a.raw(0xd0|13<<8|12<<12,(-800)&0xffff); a.raw(0xd2|13<<8|13<<12,256); a.raw(0xd3|13<<8|13<<12,2400)   # s = (iso - 800) * 256 / 2400
    a.b21(0x3b,13,'s0'); a.c4(13,0); a.L('s0'); a.c16(9,256); a.b22(0x37,13,9,'lvl'); a.raw(0x01|13<<8|9<<12)
    a.L('lvl'); a.c4(8,0); a.b21(0x38,13,'nocnr')
    a.cs(9,S('x96_cnr212_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'nocnr'); a.c4(8,1)
    a.L('nocnr'); a.cs(9,S('x96_hlpink212_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'nohl'); a.raw(0xde|8<<8,8|2<<8)
    a.L('nohl'); a.b21(0x38,8,'ret')
    a.raw(0x05|0<<8,14); a.raw(0x02|2<<8,16); a.raw(0x02|3<<8,17); a.raw(0x02|4<<8,18); a.raw(0x02|5<<8,19); a.raw(0x02|6<<8,20); a.raw(0x01|7<<8|13<<12)
    a.inv(0x71,nano212,[]); a.mrw(10)
    a.invr(0x77,c212n,0,9); a.mr(9)
    a.inv(0x71,nano212,[]); a.mrw(0); a.raw(0xbc|0<<8|10<<12); a.raw(0x17|10<<8,1000000&65535,1000000>>16); a.raw(0xbe|0<<8|10<<12); a.raw(0x84|2<<8|0<<12)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_212 NIGHT_RGB s='); a.inv(0x6e,sbI,[0,13]); app(a,0,1,' flags='); a.inv(0x6e,sbI,[0,8])
    app(a,0,1,' viewfinderISO='); a.inv(0x6e,sbI,[0,12]); app(a,0,1,' changed='); a.inv(0x6e,sbI,[0,9]); app(a,0,1,' ms='); a.inv(0x6e,sbI,[0,2])
    app(a,0,1,' (flags 1 chroma NR, 2 pink highlight fix)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('ret'); a.L('t1'); a.raw(0x0f|13<<8)
    a.L('z'); a.c4(13,0); a.raw(0x0f|13<<8)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_212 NIGHT_RGB failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.c4(13,0); a.raw(0x0f|13<<8)
    w=a.done(); code_crg212=(22,8,9,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')
rep("('balISO209','(JII)I',0x9,code_balISO209), ",
    "('balISO209','(JII)I',0x9,code_balISO209), ('balET212','(JII)J',0x9,code_balET212), ('balISO212','(JII)I',0x9,code_balISO212), ('freeze212','()V',0x9,code_freeze212), ('crg212','(JIIIIII)I',0x9,code_crg212), ")
rep("('g','(JIII)I',0x109,None)])", "('g','(JIII)I',0x109,None),('c','(JIIIIIII)I',0x109,None)])")
p.write_text(src); print('patched for X96_212; sha256', hashlib.sha256(src.encode()).hexdigest())
