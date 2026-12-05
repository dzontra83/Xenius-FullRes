#!/usr/bin/env python3
"""X96_198 = X96_197 + "blown in every frame" rule (idea from Ray rm3: where every frame is clipped the colour is unknown,
cap at neutral instead of tinting). Same hooks as the dropped 195/196, but the native mask is the INTERSECTION over all
frames (incl. GCam's own Bento short frame), not the union of the long frames. Code generator text below from 195:
X96_195 = X96_194 + pink/magenta highlight fix after forced Bento (GR ZSL only).
Owner 13:36: forced Bento leaves pink artifacts in clipped lamp areas. libx96pink194.so (class X96Pink194):
  bento192 (Lila.M, every shot): a still-pending earlier mask -> X96PKBAD194 (that earlier photo is skipped), clear;
           forced GR ZSL and no x96_blownfix_off198.txt -> X96PK194 (collect a mask for this shot).
  mk195 (GR frame to GCam, before RAW10 pack): with X96PK194, m(addr, 8192, 6144, rowStride, 990) marks 16x16 blocks
           with >= 4 clipped raw values (first 6 frames).
  pk195 (GCam final RGB, start of rg): X96PK194 -> p(...) desaturates pink/magenta pixels toward their luma inside the
           dilated clip mask, clear. Logs X96_195 PINK_MASK / PINK_FIX.
"""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_198' in src: sys.exit('already patched for 198')
assert hashlib.sha256(src.encode()).hexdigest() == 'f450b05ca6d3650da08fe5bb97bfb33dc9561451857dd71c129d4b66420c4d3c', 'expected the exact X96_197 helper_gen.py'
def rep(old, new):
    global src
    assert src.count(old) == 1, (old[:90], src.count(old)); src = src.replace(old, new)
PK = "'LX96Pink194;'"
TRUE = "g.Fd('Ljava/lang/Boolean;','TRUE','Ljava/lang/Boolean;')"

# 1. bento192: pending check at entry (every shot), then set X96PK194 after the force.
rep("    a=A(); a.L('t0'); a.cs(0,S('x96_bento_force_off193.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')   # X96_193: default ON\n",
    "    a=A(); a.L('t0')\n"
    "    a.inv(0x71,getp,[]); a.mro(1); a.cs(2,S('X96PK194')); a.inv(0x72,mget,[1,2]); a.mro(3); a.b21(0x38,3,'pk0')   # X96_195: earlier mask still pending\n"
    "    a.inv(0x72,mrem,[1,2]); a.cs(2,S('X96PKBAD194')); a.raw(0x62|3<<8," + TRUE + "); a.inv(0x72,mput,[1,2,3]); a.inv(0x71,g.M(" + PK + ",'c','()V'),[])\n"
    "    a.cs(2,S('X96_198 BLOWN earlier photo still processing: its fix is skipped')); a.inv(0x71,lg,[2])\n"
    "    a.L('pk0')\n"
    "    a.cs(0,S('x96_bento_force_off193.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')   # X96_193: default ON\n")
rep("    a.cs(0,S('X96_192 BENTO_FORCE ZSL ShotParams bento_enabled=1 bento_force_apply=1')); a.inv(0x71,lg,[0])\n",
    "    a.cs(0,S('X96_192 BENTO_FORCE ZSL ShotParams bento_enabled=1 bento_force_apply=1')); a.inv(0x71,lg,[0])\n"
    "    a.cs(0,S('x96_blownfix_off198.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')   # X96_195\n"
    "    a.inv(0x71,g.M(" + PK + ",'c','()V'),[]); a.inv(0x71,getp,[]); a.mro(1); a.cs(2,S('X96PK194')); a.raw(0x62|3<<8," + TRUE + "); a.inv(0x72,mput,[1,2,3])\n")

# 2. new methods mk195 / pk195 after bento192.
rep("    w=a.done(); code_bento192=(8,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n",
    "    w=a.done(); code_bento192=(8,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n" + r'''    # X96_195: mk195(ByteBuffer v8, rowStride v9): clip mask from the GR frame (before the RAW10 pack).
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96PK194')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'r')
    a.t21(0x1f,8,g.T('Ljava/nio/Buffer;'))   # 195B: verifier needs the exact type
    a.inv(0x71,g.M('Lcom/google/googlex/gcam/BufferUtils;','a','(Ljava/nio/Buffer;)J'),[8]); a.mrw(2)
    a.c16(4,8192); a.c16(5,6144); a.raw(0x01|6<<8|9<<12); a.c16(7,990)
    a.invr(0x77,g.M('LX96Pink194;','m','(JIIII)I'),2,6); a.mr(0)
    a.t21(0x22,1,tSB); a.inv(0x70,sbi,[1]); app(a,1,2,'X96_198 BLOWN_MASK blocks clipped in every frame so far='); a.inv(0x6e,g.M(SB,'append','(I)'+SB),[1,0]); a.inv(0x6e,sbt,[1]); a.mro(1); a.inv(0x71,lg,[1])
    a.L('t1'); a.L('r'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.cs(1,S('X96_198 BLOWN_MASK exception')); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_mk195=(10,2,6,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_195: pk195(InterleavedImageU8 v11): apply on GCam's final RGB, then clear.
    IIU195='Lcom/google/googlex/gcam/InterleavedImageU8;'; IWV195='Lcom/google/googlex/gcam/InterleavedWriteViewU8;'; IV195='Lcom/google/googlex/gcam/InterleavedReadViewU8;'; J195='Lcom/google/googlex/gcam/GcamModuleJNI;'
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(2,S('X96PKBAD194')); a.inv(0x72,mrem,[0,2]); a.mro(2); a.b21(0x39,2,'bad')
    a.cs(1,S('X96PK194')); a.inv(0x72,mrem,[0,1]); a.mro(1); a.b21(0x38,1,'r')
    a.t21(0x1f,11,g.T(IIU195))   # 195B: verifier needs the exact type
    a.inv(0x71,g.M(IIU195,'e','('+IIU195+')J'),[11]); a.mrw(0)
    a.inv(0x71,g.M(J195,'InterleavedImageU8_write_view','(J'+IIU195+')J'),[0,1,11]); a.mrw(0)
    a.c4(2,0)
    a.inv(0x71,g.M(J195,'InterleavedWriteViewU8_read_view','(J'+IWV195+')J'),[0,1,2]); a.mrw(0)
    a.inv(0x71,g.M(J195,'InterleavedReadViewU8_data','(J'+IV195+')J'),[0,1,2]); a.mrw(3)
    for r_,f_ in ((5,'width'),(6,'height'),(7,'x_stride'),(8,'y_stride'),(9,'c_stride'),(10,'channels')):
        a.inv(0x71,g.M(J195,'InterleavedReadViewU8_'+f_,'(J'+IV195+')I'),[0,1,2]); a.mr(r_)
    a.c16(11,256)
    a.invr(0x77,g.M('LX96Pink194;','p','(JIIIIIII)I'),3,9); a.mr(0)
    a.t21(0x22,1,tSB); a.inv(0x70,sbi,[1]); app(a,1,2,'X96_198 BLOWN_FIX pixels='); a.inv(0x6e,g.M(SB,'append','(I)'+SB),[1,0]); a.inv(0x6e,sbt,[1]); a.mro(1); a.inv(0x71,lg,[1])
    a.inv(0x71,g.M('LX96Pink194;','c','()V'),[]); a.go('r')
    a.L('bad'); a.cs(1,S('X96_198 BLOWN_FIX skipped (a newer shot started before this photo finished)')); a.inv(0x71,lg,[1])
    a.L('t1'); a.L('r'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.cs(1,S('X96_198 BLOWN_FIX exception')); a.inv(0x71,lg,[1]); a.inv(0x71,g.M('LX96Pink194;','c','()V'),[]); a.raw(0x0e)
    w=a.done(); code_pk195=(12,1,9,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')

# 3. register methods + native class.
rep("('bento192','('+OBJ+')V',0x9,code_bento192),",
    "('bento192','('+OBJ+')V',0x9,code_bento192), ('mk195','('+OBJ+'I)V',0x9,code_mk195), ('pk195','('+OBJ+')V',0x9,code_pk195),")
rep("    g.cls('LX96Cfa187;',OBJ,0x1,[('<clinit>','()V',0x10008,c_cfa187),('q','(JIIII)I',0x109,None)])   # X96_187 libx96cfa187.so\n",
    "    g.cls('LX96Cfa187;',OBJ,0x1,[('<clinit>','()V',0x10008,c_cfa187),('q','(JIIII)I',0x109,None)])   # X96_187 libx96cfa187.so\n"
    "    a=A(); a.cs(0,S('x96pink194')); a.inv(0x71,g.M('Ljava/lang/System;','loadLibrary','('+STR+')V'),[0]); a.raw(0x000e); c_pink195=(1,0,1,a.done())\n"
    "    g.cls('LX96Pink194;',OBJ,0x1,[('<clinit>','()V',0x10008,c_pink195),('m','(JIIII)I',0x109,None),('p','(JIIIIIII)I',0x109,None),('c','()V',0x109,None)])   # X96_195 libx96pink194.so\n")

# 4. hooks: GR frame (before pack) and final RGB.
rep("    lgs('X96_115 GR: quad RAW to GCam as RAW10, no QSC (X96_110 N.c left out: motion-block test)')\n",
    "    lgs('X96_115 GR: quad RAW to GCam as RAW10, no QSC (X96_110 N.c left out: motion-block test)')\n"
    "    a.inv(0x71, g.M(ME, 'mk195', '(' + OBJ + 'I)V'), [6, 7])   # X96_195\n")
rep("    a = A(); a.L('t0')\n    a.inv(0x71, g.M(IIU, 'e', '(' + IIU + ')J'), [11]); a.mrw(0)",
    "    a = A(); a.L('t0')\n    a.inv(0x71, g.M(ME, 'pk195', '(' + OBJ + ')V'), [11])   # X96_195\n    a.inv(0x71, g.M(IIU, 'e', '(' + IIU + ')J'), [11]); a.mrw(0)")
p.write_text(src); print('patched for X96_198; sha256', hashlib.sha256(src.encode()).hexdigest())
