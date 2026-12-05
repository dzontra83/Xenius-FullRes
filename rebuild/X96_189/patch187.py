#!/usr/bin/env python3
"""X96_187 helper = X96_186 helper + GR metering-frame CFA fix (helper part).

Applies once to the exact X96_186 helper_gen.py (SHA-256 checked); the checked-in rebuild/X96_187/helper_gen.py is
already patched. The classes.dex hook (Lila.B -> acquire.apply("ISO", Lprw)) is patch_dex187.py; the native
permutation is native/cfa187.c (libx96cfa187.so).

Finding (owner log 2026-12-04 07:05, makernotes): in GR every shot's metering estimate was ~2.9x brighter than GCam's
own base-frame estimate (239 vs 84 lux; ER same room 93 vs 80). GR declares the camera's GCam StaticMetadata CFA quad
(Ltbt.x, acquire.hashCode = 5) for the 50 MP quad payload, but the 12 MP viewfinder frame GCam meters in
Lila.B -> Gcam_BuildPayloadBurstSpec is standard Bayer, read with the quad CFA. Result: plans ~1.5 EV short, then
'Further global digital gain' 1.4-2.9x (noise). Google's own design keeps the 12 MP CFA standard and adds a separate
kRearRegularMaxRes static metadata with StandardToQuad CFA (Likd.a); our port has one entry per camera.

Fix: immediately before Lila.B converts that metering frame (only there: not AddViewfinderFrame, not AF spec), meter187
rearranges its RAW16 pixels in place from standard to quad order (pure 4x4-block permutation, no value change), so
GCam's quad reading sees the right colours. Gates: GR (quick_save 2), 50 MP mode (on()), rear camera, RAW_SENSOR,
width <= 4096, one plane, pixel stride 2, direct writable buffer large enough, not already done for this frame timestamp (the same ZSL
frame can be metered twice). Rollback Download/x96_grmeter187_off.txt. ER/SR/12 MP/front unchanged.
"""
import hashlib, sys
from pathlib import Path
p = Path(__file__).resolve().parent / 'helper_gen.py'
src = p.read_text()
if 'meter187' in src: sys.exit('helper_gen.py already patched for 187')
assert hashlib.sha256(src.encode()).hexdigest() == 'e913c3ff01670583a0f32c0e28e2c5e8ce955f6ea75d3f3891725c277a22738b', 'expected the exact X96_186 helper_gen.py'

def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:90], src.count(old))
    src = src.replace(old, new)

# 1. apply("ISO", Lprw) from the Lila.B hook -> meter187. Lila.d's own "ISO" call passes an Lpro: unchanged.
rep("    a.cs(1, S('ISO')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'niso')\n",
    "    a.cs(1, S('ISO')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'niso')\n"
    "    a.iof(1, 14, tPRW); a.b21(0x38, 1, 'iso187'); a.inv(0x71, g.M(ME, 'meter187', '(' + OBJ + ')V'), [14]); a.go('iret'); a.L('iso187')   # X96_187: Lila.B metering frame\n")

# 2. meter187 (before the 186 block so all helpers are defined).
anchor = "    # X96_186: ZSL burst at GCam's PSL plan (larger group, x1.0). (builder v14, baseline v15) -> request.\n"
code = r'''    # X96_187: GR metering frame standard -> quad pixel order (native, in place). Param v19 = Object (Lprw).
    PRWa=g.M(PRW,'a','()I'); PRWb=g.M(PRW,'b','()I'); PRWc=g.M(PRW,'c','()I'); PRWd=g.M(PRW,'d','()J')
    HS187='Ljava/util/HashSet;'; tHS187=g.T(HS187); BU187=g.M('Lcom/google/googlex/gcam/BufferUtils;','a','(Ljava/nio/Buffer;)J')
    nano187=g.M('Ljava/lang/System;','nanoTime','()J'); q187=g.M('LX96Cfa187;','q','(JIIII)I')
    a=A(); a.L('t0'); a.raw(0x08|11<<8,19); a.iof(0,11,tPRW); a.b21(0x38,0,'r'); a.t21(0x1f,11,tPRW); a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('quick_save')); a.inv(0x71,MVg,[1]); a.mr(1); a.c4(2,2); a.b22(0x33,1,2,'r')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(1); a.b21(0x38,1,'r')
    a.cs(1,S('X96CAM')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'r'); rear(a,1,2,'r')
    a.cs(1,S('x96_grmeter187_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'on187'); a.cs(1,S('X96_187 GR_METER disabled by marker')); a.inv(0x71,lg,[1]); a.go('r'); a.L('on187')
    a.inv(0x72,PRWa,[11]); a.mr(1); a.c16(2,32); a.b22(0x32,1,2,'fmt187'); a.cs(1,S('X96_187 GR_METER skipped: metering frame not RAW_SENSOR')); a.inv(0x71,lg,[1]); a.go('r'); a.L('fmt187')
    a.inv(0x72,PRWc,[11]); a.mr(3); a.inv(0x72,PRWb,[11]); a.mr(4); a.c16(2,4097); a.b22(0x35,3,2,'r')
    a.inv(0x72,prwg,[11]); a.mro(1); a.inv(0x72,g.M(LST,'size','()I'),[1]); a.mr(2); a.c4(5,1); a.b22(0x33,2,5,'plane187')
    a.c4(2,0); a.inv(0x72,lget,[1,2]); a.mro(1); a.t21(0x1f,1,tPLV)
    a.inv(0x72,g.M(PRV,'getPixelStride','()I'),[1]); a.mr(5); a.c4(2,2); a.b22(0x33,5,2,'plane187')
    a.inv(0x72,g.M(PRV,'getRowStride','()I'),[1]); a.mr(5); a.inv(0x72,g.M(PRV,'getBuffer','()'+BB),[1]); a.mro(6); a.b21(0x38,6,'plane187')
    a.inv(0x6e,g.M(BB,'isReadOnly','()Z'),[6]); a.mr(1); a.b21(0x39,1,'plane187'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[6]); a.mr(1); a.b21(0x38,1,'plane187')
    a.inv(0x6e,g.M(BB,'remaining','()I'),[6]); a.mr(1); a.raw(0x92|2<<8,5|4<<8); a.b22(0x34,1,2,'plane187')
    # Same frame metered twice (two shots inside the ZSL ring lifetime): never permute twice.
    a.inv(0x72,PRWd,[11]); a.mrw(8); a.inv(0x71,lvo,[8,9]); a.mro(7)
    a.cs(1,S('X96CFA187')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x39,2,'set187'); a.t21(0x22,2,tHS187); a.inv(0x70,g.M(HS187,'<init>','()V'),[2]); a.inv(0x72,mput,[0,1,2])
    a.L('set187'); a.t21(0x1f,2,tHS187); a.inv(0x6e,g.M(HS187,'size','()I'),[2]); a.mr(1); a.c16(10,64); a.b22(0x34,1,10,'room187'); a.inv(0x6e,g.M(HS187,'clear','()V'),[2])
    a.L('room187'); a.inv(0x6e,g.M(HS187,'add','('+OBJ+')Z'),[2,7]); a.mr(1); a.b21(0x38,1,'dup187')
    # q(J addr, I w, I h, I rowStride, I inv=0) via invoke-static/range {v14..v19}
    a.inv(0x71,BU187,[6]); a.mrw(8); a.raw(0x05|14<<8,8); a.raw(0x02|16<<8,3); a.raw(0x02|17<<8,4); a.raw(0x02|18<<8,5); a.c16(19,0)
    a.inv(0x71,nano187,[]); a.mrw(12); a.invr(0x77,q187,14,6); a.mr(1); a.inv(0x71,nano187,[]); a.mrw(8); a.raw(0x9c|8<<8,8|12<<8)
    a.t21(0x22,6,tSB); a.inv(0x70,sbi,[6]); app(a,6,2,'X96_187 GR_METER standard->quad ts='); a.inv(0x6e,sbo,[6,7]); app(a,6,2,' '); a.inv(0x6e,sbI,[6,3]); app(a,6,2,'x'); a.inv(0x6e,sbI,[6,4]); app(a,6,2,' rs='); a.inv(0x6e,sbI,[6,5]); app(a,6,2,' rc='); a.inv(0x6e,sbI,[6,1]); app(a,6,2,' ns='); a.inv(0x6e,sbj,[6,8,9]); a.inv(0x6e,sbt,[6]); a.mro(2); a.inv(0x71,lg,[2]); a.go('r')
    a.L('plane187'); a.cs(1,S('X96_187 GR_METER skipped: unexpected plane layout')); a.inv(0x71,lg,[1]); a.go('r')
    a.L('dup187'); a.cs(1,S('X96_187 GR_METER frame already in quad order (metered before)')); a.inv(0x71,lg,[1])
    a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_187 GR_METER exception; metering frame left as is')); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_meter187=(20,1,6,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep(anchor, code + anchor)

# 3. register meter187; native class X96Cfa187 next to X96Lift154.
rep("('zsl186','('+BLD+CRQ+')'+CRQ,0x9,code_zsl186),", "('zsl186','('+BLD+CRQ+')'+CRQ,0x9,code_zsl186), ('meter187','('+OBJ+')V',0x9,code_meter187),")
rep("    g.cls(LIFT154,OBJ,0x1,[('<clinit>','()V',0x10008,c_lift154),('apply','(JIIIIII)I',0x109,None)])\n",
    "    g.cls(LIFT154,OBJ,0x1,[('<clinit>','()V',0x10008,c_lift154),('apply','(JIIIIII)I',0x109,None)])\n"
    "    a=A(); a.cs(0,S('x96cfa187')); a.inv(0x71,g.M('Ljava/lang/System;','loadLibrary','('+STR+')V'),[0]); a.raw(0x000e); c_cfa187=(1,0,1,a.done())\n"
    "    g.cls('LX96Cfa187;',OBJ,0x1,[('<clinit>','()V',0x10008,c_cfa187),('q','(JIIII)I',0x109,None)])   # X96_187 libx96cfa187.so\n")
p.write_text(src)
print('patched helper_gen.py for X96_187; sha256', hashlib.sha256(src.encode()).hexdigest())
