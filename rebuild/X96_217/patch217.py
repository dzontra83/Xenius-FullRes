#!/usr/bin/env python3
"""X96_217 = X96_216 + GR1 (Sabre merge 1 on quad RAW with corrected quad geometry) + stuck-pair hot pixels + mode list.
Owner 08:44: '216 SR GR ER: still hot pixel on SR, GR; build 217 with both 1 and 2; rename GR to GR3, make new GR1;
instead of the toggle a drop-down menu'.
1 Blue dot (216 JPEGs ER / SR at sensor (3307, 4370/4371)): a stuck PAIR in one cell column; hotq210 only fixed singles.
  Native hotq210 now also fixes pairs at known defects (4 seeded from the main dump, more learned after 3 shots); it
  also runs on GR frames now (main camera). SR: new native k() repairs the known defects on vivo's Bayer frame.
2 GR1 (quick_save 3): quad RAW16 to GCam with the quad CFA (as GR) but merge 1 = Sabre (LMC's merge setting, as ER /
  SR; equals() stays false, so no merge-3 override and LMC's Sabre MTK fix stays as set). GCam's Sabre quad path
  misplaces the quad photosites in its guide / merge shaders; native s() hooks GCam's glShaderSource / glCompileShader
  and inserts quad-aware versions (native/x217gl.c, x217_*.glsl). Markers: x96_sabrequad217_off.txt (no hook),
  x96_sabreforcequad217_on.txt (force #define QUAD_BAYER if GCam did not set it). Log X96_217 SABRE_QUAD after GR1 shots.
3 GR -> GR3 (label / file suffix _9.6-GR3), GR1 = _9.6-GR1. GR-only paths (pace, meter, TCR, dark plan, 202 skip) run
  for GR1 too; Bento force stays GR3-only (it selects GCam's processing backend); merge-3-only paths (equals: merge 3 + MTK fix off, m3: RAW10) only for GR3.
4 Panel button: a list (ER / SR / GR3 / GR1) instead of cycling; choice saved with commit, camera restarted
  (classes4 OptionsButton.onClick tag 10 -> acquire.equals(Activity) -> mode217 dialog)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_217' in src: sys.exit('already patched for 217')
assert hashlib.sha256(src.encode()).hexdigest() == '8cf7c0e20396bd106db3e0d965511491a7cfe2ee53113e540c09e71f306fe6e3', 'expected the exact X96_216 helper_gen.py'

def rep(old, new, n=1):
    global src
    assert src.count(old) == n, (src.count(old), old[:100])
    src = src.replace(old, new)

QS = "a.cs(%d,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[%d]); a.mr(%d)"
# ---- mode comparisons: GR-type paths for GR1 too (== 2 -> >= 2, != 2 -> < 2)
rep("    a.c4(1, 2); a.b22(0x32, 0, 1, 'ck'); a.go('good')\n", "    a.c4(1, 2); a.b22(0x35, 0, 1, 'ck'); a.go('good')   # X96_217: GR3 and GR1\n")
rep("a.mr(4); a.c4(3,2); a.b22(0x32,4,3,'mode157')", "a.mr(4); a.c4(3,2); a.b22(0x35,4,3,'mode157')")
rep("    a.cs(1,S('quick_save')); a.inv(0x71,MVg,[1]); a.mr(1); a.c4(2,2); a.b22(0x33,1,2,'r')\n    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(1); a.b21(0x38,1,'r')\n",
    "    a.cs(1,S('quick_save')); a.inv(0x71,MVg,[1]); a.mr(1); a.c4(2,2); a.b22(0x34,1,2,'r')   # X96_217: GR3 and GR1\n    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(1); a.b21(0x38,1,'r')\n")
rep("a.mr(1); a.c4(10,2); a.b22(0x32,1,10,'ev202done')", "a.mr(1); a.c4(10,2); a.b22(0x35,1,10,'ev202done')")
rep("        a.cs(1,S('quick_save')); a.inv(0x71,MVg,[1]); a.mr(1); a.c4(10,2); a.b22(0x33,1,10,reject)\n",
    "        a.cs(1,S('quick_save')); a.inv(0x71,MVg,[1]); a.mr(1); a.c4(10,2); a.b22(0x34,1,10,reject)\n")
# Bento force (X96_193/194) stays GR3-only: it picks GCam's processing backend, GR1 keeps LMC's (Sabre), as ER / SR
rep("a.mr(0); a.c4(1,2); a.b22(0x33,0,1,'no')   # X96_194: GR only", "a.mr(0); a.c4(1,2); a.b22(0x34,0,1,'no')   # X96_194: GR only (X96_217: GR3, GR1)")
# hashCode (quad CFA 5) for GR3 and GR1
rep("    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x32, 0, 1, 'q')\n",
    "    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x35, 0, 1, 'q')   # X96_217: GR3, GR1\n")
# m3 (RAW10, merge 3 frame handling): GR3 only; GR1 = RAW16 like merge 1
rep("    a = A(); a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x35, 0, 1, 'y')\n    a.cs(0, S('pref_merge_key'))",
    "    a = A(); a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x32, 0, 1, 'y'); a.c4(1, 3); a.b22(0x32, 0, 1, 'n')   # X96_217: GR3 RAW10, GR1 RAW16\n    a.cs(0, S('pref_merge_key'))")
# equals (merge 3 + Sabre MTK fix off): GR3 only; equals(Activity) = X96_217 mode list
rep("    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x35, 0, 1, 'y')\n    a.L('n'); a.c4(0, 0); a.raw(0x0f)\n    a.L('y'); a.cs(0, S('X96_116 GR",
    "    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x32, 0, 1, 'y')   # X96_217: GR3 only\n    a.L('n'); a.c4(0, 0); a.raw(0x0f)\n    a.L('y'); a.cs(0, S('X96_116 GR")
rep("    a = A(); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'n')\n    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CAM'))",
    "    ACT217 = 'Landroid/app/Activity;'\n"
    "    a = A(); a.iof(0, 3, g.T(ACT217)); a.b21(0x38, 0, 'eq217'); a.t21(0x1f, 3, g.T(ACT217)); a.inv(0x71, g.M(ME, 'mode217', '(' + ACT217 + ')V'), [3]); a.c4(0, 0); a.raw(0x0f)   # X96_217: panel list\n"
    "    a.L('eq217'); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'n')\n    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CAM'))")
# toString labels / file suffix
rep("    a.cs(0, S('GR')); a.raw(0x11)\n    a.L('s'); a.cs(0, S('SR')); a.raw(0x11)\n",
    "    a.c4(1, 3); a.b22(0x32, 0, 1, 'g1'); a.cs(0, S('GR3')); a.raw(0x11)\n    a.L('g1'); a.cs(0, S('GR1')); a.raw(0x11)   # X96_217\n    a.L('s'); a.cs(0, S('SR')); a.raw(0x11)\n")
rep("    a.L('gr'); a.cs(3, S(\"'_9.6-GR'\"))\n",
    "    a.L('gr'); a.cs(3, S(\"'_9.6-GR3'\")); a.c4(4, 3); a.b22(0x33, 2, 4, 'ap'); a.cs(3, S(\"'_9.6-GR1'\"))   # X96_217\n")
rep("    a = A(); a.raw(0x62 | 0 << 8, fPSU); a.b21(0x38, 0, 'r')\n",
    "    a = A(); a.inv(0x71, g.M(ME, 'sq217', '()V'), [])   # X96_217: Sabre quad hook state at open / fire\n    a.raw(0x62 | 0 << 8, fPSU); a.b21(0x38, 0, 'r')\n")
# ---- frame paths: SR defect repair, GR hot photosites + GR1 RAW16
rep("    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_216 (SR)\n",
    "    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_216 (SR)\n"
    "    a.inv(0x71, g.M(ME, 'srdef217', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217: known stuck pairs (SR)\n")
rep("    lgs('X96_115 GR: quad RAW to GCam as RAW10, no QSC (X96_110 N.c left out: motion-block test)')\n"
    "    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_215\n",
    "    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'gr1lg')   # X96_217: GR3 RAW10 / GR1 RAW16\n"
    "    lgs('X96_115 GR3: quad RAW to GCam as RAW10, merge 3, no QSC'); a.go('grgo')\n"
    "    a.L('gr1lg'); lgs('X96_217 GR1: quad RAW16 to GCam, merge 1 (Sabre) with the quad CFA')\n"
    "    a.L('grgo'); a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_215\n"
    "    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217: hot photosites / stuck pairs on GR too\n")
rep("    a.inv(0x71, g.M(ME, 'dump214', '(' + OBJ + 'III)V'), [15, 9, 10, 11])   # X96_214\n"
    "    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, n_k, [6, 7, 9, 10]); a.mr(11); a.b21(0x39, 11, 'plain')\n",
    "    a.inv(0x71, g.M(ME, 'dump214', '(' + OBJ + 'III)V'), [15, 9, 10, 11])   # X96_214\n"
    "    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'plain')   # X96_217: GR1 = RAW16 as delivered\n"
    "    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, n_k, [6, 7, 9, 10]); a.mr(11); a.b21(0x39, 11, 'plain')\n")
# after the final-RGB pass: Sabre quad counters (GR1)
rep("    a.invr(0x77, g.M(ME, 'crg212', '(JIIIIII)I'), 3, 8); a.mr(11)",
    "    a.invr(0x77, g.M(ME, 'crg212', '(JIIIIII)I'), 3, 8); a.mr(11); a.inv(0x71, g.M(ME, 'sqlog217', '()V'), [])")
# ---- new helpers
rep("    code_balET212=bal212(True); code_balISO212=bal212(False)\n",
    "    code_balET212=bal212(True); code_balISO212=bal212(False)\n" + r'''
    # X96_217: srdef217(ByteBuffer v16, I rs v17, I w v18, I h v19): native k() = known stuck pairs on SR (main camera)
    k217n=g.M('LX96Cfa187;','k','(JIII)I')
    a=A(); a.raw(0x08|9<<8,16); a.raw(0x02|7<<8,17); a.raw(0x02|12<<8,18); a.raw(0x02|13<<8,19)
    a.L('t0'); a.cs(0,S('x96_hotpix209_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('3')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.b21(0x38,2,'r')
    a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r'); a.inv(0x6e,g.M(BB,'isReadOnly','()Z'),[9]); a.mr(2); a.b21(0x39,2,'r')
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,7,2,'r')
    a.raw(0x92|2<<8,7|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')
    a.inv(0x71,BU187,[9]); a.mrw(10); a.raw(0x01|14<<8|7<<12)      # k(J addr v10:v11, I w v12, I h v13, I rs v14)
    a.invr(0x77,k217n,10,5); a.mr(2); a.b21(0x3d,2,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_217 SR_DEFECT fixed='); a.inv(0x6e,sbI,[0,2]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_srdef217=(20,4,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_217: sq217() - Sabre quad hook on (default) / off (x96_sabrequad217_off.txt), force QUAD_BAYER opt-in
    #   (x96_sabreforcequad217_on.txt); installs once; logs the install result once.
    s217n=g.M('LX96Cfa187;','s','(I)I'); u217n=g.M('LX96Cfa187;','u','(I)I')
    a=A(); a.L('t0'); a.c4(1,1)
    a.cs(0,S('x96_sabrequad217_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'on'); a.c4(1,0)
    a.L('on'); a.cs(0,S('x96_sabreforcequad217_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'nf'); a.raw(0xde|1<<8,1|2<<8)
    a.L('nf'); a.c4(2,0); a.inv(0x71,u217n,[2]); a.mr(2)   # previous install rc
    a.inv(0x71,s217n,[1]); a.mr(3); a.b22(0x32,2,3,'r')   # rc unchanged -> already logged
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,4,'X96_217 SABRE_QUAD hook rc='); a.inv(0x6e,sbI,[0,3]); app(a,0,4,' mode='); a.inv(0x6e,sbI,[0,1])
    app(a,0,4,' (rc 1 installed on GCam glShaderSource / glCompileShader; mode 1 on, 2 force QUAD_BAYER, 0 off)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_sq217=(5,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_217: sqlog217() - after a GR1 shot's final RGB: the hook counters (+ compile log if a rewrite failed)
    a=A(); a.L('t0'); a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(1,3); a.b22(0x33,0,1,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_217 SABRE_QUAD')
    for lab,idx in ((' hook=',0),(' on=',7),(' force=',12),(' shaderSources=',1),(' sabreMerge=',8),(' sabreGuide=',9),(' quadBayer=',2),(' mergeQuadFixed=',3),(' guideQuadFixed=',4),(' compiledOK=',10),(' compileFailedPutBack=',5),(' forcedQuad=',6),(' tableFull=',11)):
        app(a,0,1,lab); a.c16(2,idx); a.inv(0x71,u217n,[2]); a.mr(2); a.inv(0x6e,sbI,[0,2])
    a.c4(2,5); a.inv(0x71,u217n,[2]); a.mr(2); a.b21(0x38,2,'out')
    app(a,0,1,' | log: '); a.c16(3,100)
    a.L('cl'); a.inv(0x71,u217n,[3]); a.mr(2); a.b21(0x38,2,'out'); a.raw(0x8e|2<<8|2<<12); a.inv(0x6e,g.M(SB,'append','(C)'+SB),[0,2])
    a.raw(0xd8|3<<8,3|1<<8); a.c16(2,340); a.b22(0x34,3,2,'cl')
    a.L('out'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_sqlog217=(4,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_217: mode217(Activity) - the panel's 50 MP mode list (ER / SR / GR3 / GR1), LMC's dialog theme
    ADB='Landroid/app/AlertDialog$Builder;'; CSQ='Ljava/lang/CharSequence;'; DOCL='Landroid/content/DialogInterface$OnClickListener;'
    a=A(); a.L('t0'); a.b21(0x38,8,'r')
    a.t21(0x22,0,g.T(ADB)); a.c32(1,2132083138); a.inv(0x70,g.M(ADB,'<init>','(Landroid/content/Context;I)V'),[0,8,1])
    a.cs(1,S('50 MP mode')); a.inv(0x6e,g.M(ADB,'setTitle','('+CSQ+')'+ADB),[0,1])
    a.c4(2,4); a.raw(0x23|3<<8|2<<12,g.T('['+CSQ))
    for i,txt in enumerate(('ER (Ed remosaic, merge 1)','SR (vivo remosaic, merge 1)','GR3 (quad RAW, merge 3)','GR1 (quad RAW, Sabre merge 1)')):
        a.c4(4,i); a.cs(5,S(txt)); a.raw(0x4d|5<<8,3|4<<8)
    a.cs(4,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[4]); a.mr(4)
    a.b21(0x3a,4,'z'); a.c4(5,3); a.b22(0x37,4,5,'ok'); a.L('z'); a.c4(4,0); a.L('ok')
    a.t21(0x22,6,tME); a.inv(0x70,g.M(ME,'<init>','()V'),[6])
    a.inv(0x6e,g.M(ADB,'setSingleChoiceItems','(['+CSQ+'I'+DOCL+')'+ADB),[0,3,4,6])
    a.cs(1,S('Cancel')); a.c4(2,0); a.inv(0x6e,g.M(ADB,'setNegativeButton','('+CSQ+DOCL+')'+ADB),[0,1,2])
    a.inv(0x6e,g.M(ADB,'show','()Landroid/app/AlertDialog;'),[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_mode217=(9,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_217: onClick(DialogInterface v4, I which v5) - list choice -> quick_save (commit), fast restart, dismiss
    a=A(); a.L('t0'); a.b21(0x3a,5,'r'); a.c4(0,3); a.b22(0x36,5,0,'r')
    a.cs(0,S('quick_save')); a.inv(0x71,g.M(STR,'valueOf','(I)'+STR),[5]); a.mro(1)
    a.inv(0x71,g.M('Lmod/Fix/Pref;','setKeyStringSync','('+STR+STR+')V'),[0,1])
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_217 50 MP mode -> '); a.inv(0x6e,sbI,[0,5]); app(a,0,1,' (0 ER, 1 SR, 2 GR3, 3 GR1), camera restart'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.c4(0,1); a.raw(0x67|0<<8,g.Fd('Lmod/add;','camera_fast_restart','I')); a.inv(0x71,g.M('Lmod/add;','onRestart','()I'),[])
    a.b21(0x38,4,'r'); a.inv(0x72,g.M('Landroid/content/DialogInterface;','dismiss','()V'),[4])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_click217=(6,3,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')
rep("('edge215','('+BB+'III)V',0x9,code_edge215),",
    "('edge215','('+BB+'III)V',0x9,code_edge215), ('srdef217','('+BB+'III)V',0x9,code_srdef217), ('sq217','()V',0x9,code_sq217), ('sqlog217','()V',0x9,code_sqlog217), ('mode217','(Landroid/app/Activity;)V',0x9,code_mode217),")
rep("           ('onSharedPreferenceChanged', '(Landroid/content/SharedPreferences;' + STR + ')V', 0x1, code_spc)],\n          ['Ljava/lang/Runnable;', 'Ljava/util/function/BiFunction;', OIAL, 'Landroid/content/SharedPreferences$OnSharedPreferenceChangeListener;'])",
    "           ('onSharedPreferenceChanged', '(Landroid/content/SharedPreferences;' + STR + ')V', 0x1, code_spc),\n           ('onClick', '(Landroid/content/DialogInterface;I)V', 0x1, code_click217)],\n          ['Ljava/lang/Runnable;', 'Ljava/util/function/BiFunction;', OIAL, 'Landroid/content/SharedPreferences$OnSharedPreferenceChangeListener;', 'Landroid/content/DialogInterface$OnClickListener;'])")
rep("('e','(JIII)I',0x109,None)", "('e','(JIII)I',0x109,None),('k','(JIII)I',0x109,None),('s','(I)I',0x109,None),('u','(I)I',0x109,None)")
p.write_text(src); print('patched', p, hashlib.sha256(src.encode()).hexdigest())
