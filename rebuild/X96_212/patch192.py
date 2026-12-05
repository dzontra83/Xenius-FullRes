#!/usr/bin/env python3
"""X96_192 = X96_191 + (a) opt-in GCam Bento forced on for ZSL + (b) 182 physical TotalCaptureResult port.

(a) MSL makes GCam always plan/apply its Bento ultrashort via ShotParams bento_enabled / bento_force_apply.
    LMC sets both from OptionsButton.BentoState in Lila.M; X96_088 already hands the finished ShotParams to the helper
    (apply(v6, v6) -> zs). bento192(ShotParams): marker x96_bento_force192_on.txt and ZSL (he()==false) ->
    ShotParams_bento_enabled_set(true) + ShotParams_bento_force_apply_set(true). Log: X96_192 BENTO_FORCE.
(b) X96_182 NATIVE_TCR: Lpro.j() of the 153 joined frame returns a Lpic around the physical (actual 50 MP) TCR, and
    SENSOR_DYNAMIC_BLACK_LEVEL / WHITE_LEVEL / NOISE_PROFILE come from the actual result. 184 gated this on the 177
    replay; here tcr192() = ZSL (he()==false) and no marker x96_tcr_legacy182.txt.
"""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_192' in src: sys.exit('already patched for 192')
assert hashlib.sha256(src.encode()).hexdigest() == 'aaba489565c368b9441a36f955a8321007b3c3e870b9c164aa6c6ecfa5cdfa6b', 'expected the exact X96_191 helper_gen.py'
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:100], src.count(old)); src = src.replace(old, new)

# 1. new methods after u191.
rep("    w=a.done(); code_u191=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n",
    "    w=a.done(); code_u191=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n" + r'''    # X96_192: bento192(ShotParams v7): opt-in GCam Bento enabled + force_apply for ZSL shots.
    SP192='Lcom/google/googlex/gcam/ShotParams;'; JN192='Lcom/google/googlex/gcam/GcamModuleJNI;'
    a=A(); a.L('t0'); a.cs(0,S('x96_bento_force192_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')
    a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x39,0,'r')
    a.t21(0x1f,7,g.T(SP192)); a.raw(0x53|2<<8|7<<12,g.Fd(SP192,'a','J')); a.c4(4,1)
    a.inv(0x71,g.M(JN192,'ShotParams_bento_enabled_set','(J'+SP192+'Z)V'),[2,3,7,4])
    a.inv(0x71,g.M(JN192,'ShotParams_bento_force_apply_set','(J'+SP192+'Z)V'),[2,3,7,4])
    a.cs(0,S('X96_192 BENTO_FORCE ZSL ShotParams bento_enabled=1 bento_force_apply=1')); a.inv(0x71,lg,[0])
    a.L('t1'); a.L('r'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.cs(0,S('X96_192 BENTO_FORCE exception; GCam setting kept')); a.inv(0x71,lg,[0]); a.raw(0x0e)
    w=a.done(); code_bento192=(8,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_192: tcr192() = ZSL and no x96_tcr_legacy182.txt (182 physical TCR / dynamic levels / noise profile).
    a=A(); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x39,0,'no'); a.cs(0,S('x96_tcr_legacy182.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'no')
    a.c4(0,1); a.raw(0x0f); a.L('no'); a.c4(0,0); a.raw(0x0f); code_tcr192=(1,0,1,a.done())
''')

# 2. register.
rep("('u191','('+OBJ+OBJ+OBJ+OBJ+')'+OBJ,0x9,code_u191),",
    "('u191','('+OBJ+OBJ+OBJ+OBJ+')'+OBJ,0x9,code_u191), ('bento192','('+OBJ+')V',0x9,code_bento192), ('tcr192','()Z',0x9,code_tcr192),")

# 3. Lila.M ShotParams hook (X96_088): bento192 before zs.
rep("    a.inv(0x71,g.M(ME,'portrait164','('+OBJ+')V'),[14]); a.inv(0x71, g.M(ME, 'zs', '(' + OBJ + ')V'), [13]); a.raw(0x11 | 14 << 8)\n",
    "    a.inv(0x71,g.M(ME,'portrait164','('+OBJ+')V'),[14]); a.inv(0x71,g.M(ME,'bento192','('+OBJ+')V'),[13]); a.inv(0x71, g.M(ME, 'zs', '(' + OBJ + ')V'), [13]); a.raw(0x11 | 14 << 8)   # X96_192\n")

# 4. virt153 'a': dynamic black / white level and noise profile from the actual result (182).
rep("""        a.raw(0x62|0<<8,g.Fd(C153,key,CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x39,1,'actual')
    # Do not associate old OIS vectors""",
"""        a.raw(0x62|0<<8,g.Fd(C153,key,CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x39,1,'actual')
    a.inv(0x71,g.M(ME,'tcr192','()Z'),[]); a.mr(0); a.b21(0x38,0,'motionkeys182')   # X96_192 (182 port)
    for key in ('SENSOR_DYNAMIC_BLACK_LEVEL','SENSOR_DYNAMIC_WHITE_LEVEL','SENSOR_NOISE_PROFILE'):
        a.raw(0x62|0<<8,g.Fd(C153,key,CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x39,1,'actual')
    a.L('motionkeys182')
    # Do not associate old OIS vectors""")

# 5. virt153 'j': physical TCR (182 NATIVE_TCR); plain delegate for the others.
rep("    for nm,ret in (('b',STR),('d','I'),('e','J'),('f','Lprj;'),('g',LST),('h',MAP),('j',PIC)):\n",
    "    for nm,ret in (('b',STR),('d','I'),('e','J'),('f','Lprj;'),('g',LST),('h',MAP)):\n")
rep("    # The accepted physical-map case is single-camera;",
r"""    # X96_192 (182 port): j() -> Lpic around the physical TCR of the matched 50 MP frame.
    a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'tcr192','()Z'),[]); a.mr(0); a.b21(0x38,0,'old'); a.raw(0x54|1<<8|5<<12,fResult153); a.b21(0x38,1,'old'); a.t21(0x22,2,tPIC); a.inv(0x70,g.M(PIC,'<init>','('+OBJ+')V'),[2,1]); a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,4,'X96_192 NATIVE_TCR physicalTS='); a.raw(0x62|4<<8,cTS148); a.inv(0x6e,get153,[1,4]); a.mro(4); a.inv(0x6e,sbo,[3,4]); app(a,3,4,' originalTS='); a.raw(0x54|1<<8|5<<12,fOrig153); a.raw(0x62|4<<8,cTS148); a.inv(0x72,proa,[1,4]); a.mro(4); a.inv(0x6e,sbo,[3,4]); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3]); a.raw(0x11|2<<8); a.L('t1'); a.L('old'); a.raw(0x54|0<<8|5<<12,fOrig153); a.inv(0x72,g.M(PRO,'j','()'+PIC),[0]); a.mro(0); a.raw(0x11); a.L('h'); a.raw(0x0d); a.go('old'); w=a.done(); virt153.append(('j','()'+PIC,1,(6,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])))
    # The accepted physical-map case is single-camera;""")

p.write_text(src); print('patched for X96_192; sha256', hashlib.sha256(src.encode()).hexdigest())
