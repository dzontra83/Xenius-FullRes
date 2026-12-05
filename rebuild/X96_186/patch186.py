#!/usr/bin/env python3
"""X96_186 = X96_185 + ZSL 50 MP burst at GCam's own planned exposure (review plan step 2).

Applies once to the X96_185 helper_gen.py (SHA-256 checked). The checked-in rebuild/X96_186/helper_gen.py is already
patched; do not apply twice.

Why: in 174/185 the 50 MP ZSL burst is shot at the vivo viewfinder exposure (X96_143/144/147 policy: VF ET <= 50 ms,
VF ISO). GCam expects ZSL frames at its short TET (native warning viewfinder_short_tet=0.000), so ZSL frames are
~2 EV over what GCam plans (181 probe: reference 20 ms ISO239 peak 1023 saturated, GCam's own regular PSL 9.56 ms
ISO107 peak 966). HDR+ Enhanced already uses GCam's plan (149/151/174), which is why ZSL looks as bright as or
brighter than Enhanced and blows highlights.

What: bracket149's non-Enhanced exit now calls zsl186(builder, baseline). With a fresh, valid GCam PSL plan the whole
ZSL burst (initial + paced, one immutable request) uses the plan group with the LARGER exposure product (GCam's
regular PSL frame, not its extra short frame) at x1.0, AE_OFF, all other keys from the baseline. Real ET/ISO still come
from SENSOR results (153/163), nothing is invented. Otherwise the 174 viewfinder policy request is kept, with a logged
reason:
  disabled (Download/x96_zslplan186_off.txt), manual, third_group, missing_time, stale (>1.5 s), future_time,
  missing_size, invalid_plan, invalid_second, long_et (> 50 ms, the 174 ZSL cap), invalid_vf,
  above_vf (plan > viewfinder TET: 092 rule, AE still converging), dark (viewfinder TET > 10 ms*ISO100 and plan
  < 1/16 of it: 076 night case, plans 0.011-0.022 of VF). 174's accepted GR Enhanced plans were 0.075-0.098 of VF.
With >= 2 planned frames it waits up to ~30 ms for GCam to record the second group.
Enhanced, manual, 12 MP: unchanged. All cameras/modes (GR/SR/ER) that run the 50 MP ZSL burst.
"""
import hashlib, sys
from pathlib import Path
p = Path(__file__).resolve().parent / 'helper_gen.py'
src = p.read_text()
if 'zsl186' in src: sys.exit('helper_gen.py already patched for 186')
assert hashlib.sha256(src.encode()).hexdigest() == '6fb498595b255a4f0edb8ee9de5edb0b704b8c00fd08e51db2d4ea5db31271f9', 'expected the exact X96_185 helper_gen.py'

def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:90], src.count(old))
    src = src.replace(old, new)

anchor = "    # X96_174: a valid, fresh dark GR plan must not become a brighter VF fallback.\n"
code = r'''    # X96_186: ZSL burst at GCam's PSL plan (larger group, x1.0). (builder v14, baseline v15) -> request.
    zsl186m=g.M(ME,'zsl186','('+BLD+CRQ+')'+CRQ)
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('x96_zslplan186_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'k_disabled')
    a.cs(1,S('X96MANUALNS')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x39,1,'k_manual')
    a.cs(1,S('X96P2BAD')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x39,1,'k_third_group')
    a.cs(1,S('X96PT')); a.inv(0x72,mget,[0,1]); a.mro(1); a.iof(2,1,tLNG); a.b21(0x38,2,'k_missing_time'); a.t21(0x1f,1,tLNG); a.inv(0x6e,llv,[1]); a.mrw(2)
    a.inv(0x71,now,[]); a.mrw(4); a.raw(0xbc|4<<8|2<<12); a.raw(0x16|2<<8,1500); a.raw(0x31|1<<8,4|2<<8); a.b21(0x3c,1,'k_stale')
    a.raw(0x16|2<<8,0); a.raw(0x31|1<<8,4|2<<8); a.b21(0x3a,1,'k_future_time')
    a.cs(1,S('X96PSZ')); a.inv(0x72,mget,[0,1]); a.mro(1); a.iof(2,1,tLNG); a.b21(0x38,2,'k_missing_size'); a.t21(0x1f,1,tLNG); a.inv(0x6e,llv,[1]); a.mrw(2); a.raw(0x16|4<<8,1); a.raw(0x31|1<<8,2|4<<8); a.b21(0x3a,1,'k_missing_size')
    # GCam records a ZSL PSL vector frame by frame (Lldp.d): with >= 2 frames give the second group up to ~30 ms to appear.
    a.raw(0x16|4<<8,2); a.raw(0x31|1<<8,2|4<<8); a.b21(0x3a,1,'pset186'); a.c16(12,10)
    a.L('wait186'); a.cs(1,S('X96P2')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x39,1,'pset186'); a.cs(1,S('X96P2BAD')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x39,1,'k_third_group')
    a.raw(0xd8|12<<8,12|0xff<<8); a.b21(0x3a,12,'pset186'); a.raw(0x16|4<<8,3); a.inv(0x71,sleep,[4,5]); a.go('wait186')
    a.L('pset186')
    a.cs(1,S('X96PET')); a.inv(0x72,mget,[0,1]); a.mro(6); a.cs(1,S('X96PISO')); a.inv(0x72,mget,[0,1]); a.mro(7)
    a.inv(0x71,prod149,[6,7]); a.mrw(2); a.raw(0x16|4<<8,0); a.raw(0x31|1<<8,2|4<<8); a.b21(0x3d,1,'k_invalid_plan')
    # Second distinct group (plan149): take the one with the larger ET*ISO = GCam's regular PSL frame.
    a.cs(1,S('X96P2')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'one186'); a.t21(0x1f,1,tPair148)
    a.raw(0x54|8<<8|1<<12,g.Fd(P148,'first',OBJ)); a.raw(0x54|9<<8|1<<12,g.Fd(P148,'second',OBJ))
    a.inv(0x71,prod149,[8,9]); a.mrw(4); a.raw(0x16|10<<8,0); a.raw(0x31|1<<8,4|10<<8); a.b21(0x3d,1,'k_invalid_second')
    a.raw(0x31|1<<8,4|2<<8); a.b21(0x3d,1,'one186'); a.raw(0x07|6<<8|8<<12); a.raw(0x07|7<<8|9<<12); a.raw(0x04|2<<8|4<<12)
    a.L('one186')
    # v6/v7 = chosen plan ET/ISO, v2:v3 = its ET*ISO. Same 50 ms ET cap as the 174 ZSL policy.
    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(4); a.raw(0x17|10<<8,50000000&65535,50000000>>16); a.raw(0x31|1<<8,4|10<<8); a.b21(0x3c,1,'k_long_et')
    a.cs(1,S('X96VET')); a.inv(0x72,mget,[0,1]); a.mro(8); a.cs(1,S('X96VISO')); a.inv(0x72,mget,[0,1]); a.mro(9); a.inv(0x71,vf158,[8,9]); a.mrw(4)
    a.raw(0x16|10<<8,0); a.raw(0x31|1<<8,4|10<<8); a.b21(0x3d,1,'k_invalid_vf')
    a.raw(0x31|1<<8,2|4<<8); a.b21(0x3c,1,'k_above_vf')
    a.raw(0x17|10<<8,1000000000&65535,1000000000>>16); a.raw(0x31|1<<8,4|10<<8); a.b21(0x3d,1,'build186')
    a.raw(0x16|10<<8,16); a.raw(0xbd|10<<8|2<<12); a.raw(0x31|1<<8,10|4<<8); a.b21(0x3a,1,'k_dark')
    a.L('build186')
    a.raw(0x62|1<<8,qET); a.inv(0x6e,bset,[14,1,6]); a.raw(0x62|1<<8,qISO); a.inv(0x6e,bset,[14,1,7]); a.inv(0x6e,bbuild,[14]); a.mro(11)
    a.cs(1,S('X96ZET')); a.inv(0x72,mput,[0,1,6]); a.cs(1,S('X96ZISO')); a.inv(0x72,mput,[0,1,7]); a.cs(1,S('X96RISO')); a.inv(0x72,mput,[0,1,7]); a.cs(1,S('X96SHORT149')); a.inv(0x72,mrem,[0,1])
    a.t21(0x22,12,tSB); a.inv(0x70,sbi,[12]); app(a,12,1,'X96_186 ZSL_PLAN ET='); a.inv(0x6e,sbo,[12,6]); app(a,12,1,' ISO='); a.inv(0x6e,sbo,[12,7]); app(a,12,1,' planTET='); a.inv(0x6e,sbj,[12,2,3]); app(a,12,1,' vfTET='); a.inv(0x6e,sbj,[12,4,5]); app(a,12,1,' (GCam PSL plan x1.0, larger group)'); a.inv(0x6e,sbt,[12]); a.mro(1); a.inv(0x71,lg,[1])
    a.L('t1'); a.raw(0x11|11<<8)
    for reason in ('disabled','manual','third_group','missing_time','stale','future_time','missing_size','invalid_plan','invalid_second','long_et','invalid_vf','above_vf','dark'):
        a.L('k_'+reason); a.cs(1,S('X96_186 ZSL_PLAN not used reason='+reason+'; 174 viewfinder policy kept')); a.inv(0x71,lg,[1]); a.raw(0x11|15<<8)
    a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_186 ZSL_PLAN exception; 174 viewfinder policy kept')); a.inv(0x71,lg,[1]); a.raw(0x11|15<<8)
    w=a.done(); code_zsl186=(16,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
rep(anchor, code + anchor)
# bracket149: non-Enhanced exit -> zsl186
rep("a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x38,0,'reject157_not_enhanced')",
    "a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x38,0,'zsl186')")
rep("    for reason in ['not_enhanced', 'manual', 'third_group',", "    a.L('zsl186'); a.inv(0x71,zsl186m,[13,14]); a.mro(11); a.raw(0x11|11<<8)\n    for reason in ['manual', 'third_group',")
rep("('bracket149', '('+BLD+CRQ+')'+CRQ, 0x9, code_bracket149),", "('bracket149', '('+BLD+CRQ+')'+CRQ, 0x9, code_bracket149), ('zsl186','('+BLD+CRQ+')'+CRQ,0x9,code_zsl186),")
p.write_text(src)
print('patched helper_gen.py for X96_186; sha256', hashlib.sha256(src.encode()).hexdigest())
