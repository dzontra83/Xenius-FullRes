#!/usr/bin/env python3
"""X96_214 = X96_213 + RAW dump (opt-in) + 211 exposure restored (212 hard ISO 800 cap now opt-in).
Owner 23:28 ("do 1 and 4" of the 213 hand-off plan, docs/X96_213_HANDOFF.md):
1 RAW dump: Download/x96_rawdump214_on.txt -> the first processed 50 MP frame of a shot (at most one per 8 s) is written,
  untouched (before the hot-pixel pass), to Download/X96RAW_<sensorTS>_id<cam>_<w>x<h>_rs<rowstride>_q<quad>_m<mode>.raw16
  (16-bit little endian, 10-bit samples, black 64; q1 = quad Bayer (ER/GR), q0 = Bayer (SR); m 0 ER, 1 SR, 2 GR).
  Logs: X96_214 RAW_DUMP saved ... and X96_214 RAW_DUMP meta (requested ET/ISO, viewfinder ET/ISO, HDR+E). The JOIN /
  FM_MATCH / EXIF_INPUT lines with the same sensor timestamp carry WB gains and GCam's gain.
2 213 log: the 212 hard ISO 800 cap left tele night frames at ~1/19 of the needed exposure (GCam gain capped at 16x).
  Back to 211 exposure (bal209: tele 800 / main 1600 ceilings with ET up to the caps, ISO above when the ET cap is hit)
  and the X96_154 shadow curve at night again. Download/x96_ray212_on.txt brings the 212 cap + night curve skip back.
  Chroma NR, pink fix and shadow tint stay (x96_ray212_off.txt still disables the chroma NR)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_214' in src: sys.exit('already patched for 214')
assert hashlib.sha256(src.encode()).hexdigest() == '6c00e009c9bff0ce4c269a266f11f06093ead86f44fb9d08c63a8c8e5ab34a62', 'expected the exact X96_213 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:90])
    src = src.replace(old, new)

# 2 exposure: 212 cap only with x96_ray212_on.txt; shadow curve skip only with it too
rep("        a.cs(0,S('x96_ray212_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'old')\n",
    "        a.cs(0,S('x96_ray212_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'old')   # X96_214: opt-in\n")
rep("    a.cs(0,S('x96_lift212_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'lift212')   # X96_212\n",
    "    a.cs(0,S('x96_ray212_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'lift212')   # X96_214: night skip only with the 212 cap\n")

# 1 dump calls next to the 213 probes (before the hot-pixel passes); v15 = the frame (prw)
rep("    a.c16(9, 8192); a.c16(10, 6144); a.c4(11, 0); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (SR, Bayer)\n",
    "    a.c16(9, 8192); a.c16(10, 6144); a.c4(11, 0); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (SR, Bayer)\n"
    "    a.inv(0x71, g.M(ME, 'dump214', '(' + OBJ + 'III)V'), [15, 9, 10, 11])   # X96_214\n")
rep("    a.c16(9, 8192); a.c16(10, 6144); a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (GR, quad)\n",
    "    a.c16(9, 8192); a.c16(10, 6144); a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (GR, quad)\n"
    "    a.inv(0x71, g.M(ME, 'dump214', '(' + OBJ + 'III)V'), [15, 9, 10, 11])   # X96_214\n")
rep("    a.L('dm'); a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (ER, quad)\n",
    "    a.L('dm'); a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (ER, quad)\n"
    "    a.inv(0x71, g.M(ME, 'dump214', '(' + OBJ + 'III)V'), [15, 9, 10, 11])   # X96_214\n")

rep("    code_balET212=bal212(True); code_balISO212=bal212(False)\n",
    "    code_balET212=bal212(True); code_balISO212=bal212(False)\n" + r'''
    # X96_214: dump214(Object frame v12, I w v13, I h v14, I quad v15): opt-in RAW16 frame -> Download, once per 8 s
    FOS214='Ljava/io/FileOutputStream;'; FCH214='Ljava/nio/channels/FileChannel;'; BUF214='Ljava/nio/Buffer;'
    a=A(); a.L('t0'); a.cs(0,S('x96_rawdump214_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')
    a.raw(0x02|9<<8,13); a.raw(0x02|10<<8,14); a.c16(0,16384); a.b22(0x34,0,9,'r'); a.b22(0x34,0,10,'r')     # w, h <= 16384 (UW dm packs flags)
    a.inv(0x71,getp,[]); a.mro(8)
    a.inv(0x71,now,[]); a.mrw(0); a.cs(2,S('X96DUMP214')); a.inv(0x72,mget,[8,2]); a.mro(3); a.iof(4,3,tLNG); a.b21(0x38,4,'go')
    a.t21(0x1f,3,tLNG); a.inv(0x6e,llv,[3]); a.mrw(4); a.raw(0x9c|6<<8,0|4<<8); a.raw(0x16|4<<8,8000); a.raw(0x31|3<<8,6|4<<8); a.b21(0x3a,3,'r')
    a.L('go'); a.inv(0x71,lvo,[0,1]); a.mro(3); a.inv(0x72,mput,[8,2,3])
    a.t21(0x1f,12,tPRW); a.inv(0x72,prwg,[12]); a.mro(3); a.c4(5,0); a.inv(0x72,lget,[3,5]); a.mro(3); a.t21(0x1f,3,tPLV)
    a.inv(0x72,prvb,[3]); a.mro(9); a.inv(0x72,prvr,[3]); a.mr(10); a.b21(0x38,9,'r')
    a.inv(0x72,g.M(PRW,'d','()J'),[12]); a.mrw(4)
    a.raw(0x92|11<<8,10|14<<8); a.inv(0x6e,g.M(BUF214,'capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,11,'r')   # capacity >= rs * h
    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(7)
    a.cs(1,S('X96ID')); a.inv(0x72,mget,[8,1]); a.mro(1)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,2,'X96RAW_'); a.inv(0x6e,sbj,[0,4,5]); app(a,0,2,'_id'); a.inv(0x6e,sbo,[0,1])
    app(a,0,2,'_'); a.inv(0x6e,sbI,[0,13]); app(a,0,2,'x'); a.inv(0x6e,sbI,[0,14]); app(a,0,2,'_rs'); a.inv(0x6e,sbI,[0,10])
    app(a,0,2,'_q'); a.inv(0x6e,sbI,[0,15]); app(a,0,2,'_m'); a.inv(0x6e,sbI,[0,7]); app(a,0,2,'.raw16'); a.inv(0x6e,sbt,[0]); a.mro(6)
    a.cs(1,S('Download')); a.inv(0x71,pubdir,[1]); a.mro(1); a.t21(0x22,2,tFILE); a.inv(0x70,finit,[2,1,6])
    a.inv(0x71,now,[]); a.mrw(4)
    a.inv(0x6e,g.M(BB,'duplicate','()'+BB),[9]); a.mro(3); a.c4(7,0)
    a.inv(0x6e,g.M(BUF214,'position','(I)'+BUF214),[3,7]); a.inv(0x6e,g.M(BUF214,'limit','(I)'+BUF214),[3,11])
    a.t21(0x22,1,g.T(FOS214)); a.inv(0x70,g.M(FOS214,'<init>','('+FILE+')V'),[1,2]); a.inv(0x6e,g.M(FOS214,'getChannel','()'+FCH214),[1]); a.mro(7)
    a.L('lp'); a.inv(0x6e,g.M(FCH214,'write','('+BB+')I'),[7,3]); a.inv(0x6e,g.M(BUF214,'hasRemaining','()Z'),[3]); a.mr(0); a.b21(0x39,0,'lp')
    a.inv(0x6e,g.M(FOS214,'close','()V'),[1])
    a.inv(0x71,now,[]); a.mrw(0); a.raw(0xbc|0<<8|4<<12); a.raw(0x84|0<<8|0<<12)
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,2,'X96_214 RAW_DUMP saved Download/'); a.inv(0x6e,sbs,[3,6]); app(a,3,2,' bytes='); a.inv(0x6e,sbI,[3,11])
    app(a,3,2,' ms='); a.inv(0x6e,sbI,[3,0]); app(a,3,2,' (16-bit LE, 10-bit samples, black 64; q1 quad Bayer, q0 Bayer; m 0 ER 1 SR 2 GR)'); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3])
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,2,'X96_214 RAW_DUMP meta')
    for key in ('X96ZET','X96ZISO','X96VET','X96VISO','X96SVISO212'):
        app(a,3,2,' '+key+'='); a.cs(2,S(key)); a.inv(0x72,mget,[8,2]); a.mro(1); a.inv(0x6e,sbo,[3,1])
    app(a,3,2,' hdrE='); a.inv(0x71,g.M(ME,'he200','()Z'),[]); a.mr(1); a.inv(0x6e,sbI,[3,1]); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_214 RAW_DUMP failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_dump214=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')
rep("('probe213','('+BB+'IIII)V',0x9,code_probe213), ",
    "('probe213','('+BB+'IIII)V',0x9,code_probe213), ('dump214','('+OBJ+'III)V',0x9,code_dump214), ")
p.write_text(src); print('patched for X96_214; sha256', hashlib.sha256(src.encode()).hexdigest())
