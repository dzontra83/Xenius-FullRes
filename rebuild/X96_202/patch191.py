#!/usr/bin/env python3
"""X96_191 = X96_190 + (a) Bento ultrashort at regular/16 + (b) opt-in preview pause during the 50 MP ZSL/HDR+E burst.

(a) MSL captures its Bento ultrashort at the normal exposure divided by a factor (GCam V4 default 8, MSL 32) with the
    normal gain kept. Owner asked for 16. 190 used GCam's own ultrashort plan (only ~2-3x darker in the 10:10 tests).
    u191(regET, regISO, planET, planISO): ultra ET = regular ET / 16 (min 0.1 ms), ISO = regular ISO; used only if it is
    darker than GCam's planned ultrashort (ET*ISO), otherwise GCam's plan is kept. Marker x96_bento16_off.txt -> 190.
    GCam sees the real ET/ISO through the 153 metadata join, so its Bento normalises by the true ratio.
(b) MSL pauses the preview while the sensor streams full-res RAW. Probe, OFF by default; marker x96_vfpause191_on.txt:
    vparm191(session) before the initial captureBurst: deadline = now + 1500 ms, stopRepeating();
    pause191(session) on every 50 MP result: before the deadline stopRepeating() again (GCam re-sends its repeating
    request right after the shutter), after it one X96V.ri() re-send. GCam itself also re-sends at the end of the shot.
    Logs: X96_191 VF_PAUSE armed / stopped / resumed.
"""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_191' in src: sys.exit('already patched for 191')
assert hashlib.sha256(src.encode()).hexdigest() == 'ea9a6579cd7a26b25e251ff786c51063789b23fa5567bc7f74dcc4c5b9286bec', 'expected the exact X96_190 helper_gen.py'
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:100], src.count(old)); src = src.replace(old, new)

# 1. new methods, defined right after ultra189.
rep("    w=a.done(); code_ultra189=(7,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n",
    "    w=a.done(); code_ultra189=(7,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])\n" + r'''    # X96_191: u191(regET, regISO, planET, planISO) -> Long ultra ET (ISO = regular) or null = keep GCam's plan.
    #   regs 16, ins 4: v12 regET, v13 regISO, v14 planET, v15 planISO.
    a=A(); a.L('t0'); a.cs(1,S('x96_bento16_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'off')
    a.t21(0x1f,12,tLNG); a.inv(0x6e,llv,[12]); a.mrw(2); a.c4(4,4); a.raw(0xc4|2<<8|4<<12)            # v2:v3 = regET >> 4
    a.raw(0x17|4<<8,100000&65535,100000>>16); a.raw(0x31|1<<8,2|4<<8); a.b21(0x3b,1,'min'); a.raw(0x04|2<<8|4<<12)
    a.L('min'); a.inv(0x71,lvo,[2,3]); a.mro(6)
    a.inv(0x71,prod149,[6,13]); a.mrw(4); a.inv(0x71,prod149,[14,15]); a.mrw(8)
    a.raw(0x16|10<<8,0); a.raw(0x31|1<<8,4|10<<8); a.b21(0x3d,1,'keep'); a.raw(0x31|1<<8,4|8<<8); a.b21(0x3b,1,'keep')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_191 BENTO16 ultra ET='); a.inv(0x6e,sbo,[0,6]); app(a,0,1,' ISO='); a.inv(0x6e,sbo,[0,13])
    app(a,0,1,' (regular ET/16, gain kept; GCam plan ultra ET='); a.inv(0x6e,sbo,[0,14]); app(a,0,1,' ISO='); a.inv(0x6e,sbo,[0,15]); app(a,0,1,')')
    a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x11|6<<8)
    a.L('keep'); a.cs(1,S('X96_191 BENTO16 kept GCam ultrashort plan (already darker than regular/16)')); a.inv(0x71,lg,[1])
    a.L('t1'); a.L('off'); a.c4(1,0); a.raw(0x11|1<<8)
    a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_191 BENTO16 exception; GCam plan kept')); a.inv(0x71,lg,[1]); a.c4(1,0); a.raw(0x11|1<<8)
    w=a.done(); code_u191=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    STOPR191=g.M(SES,'stopRepeating','()V'); RI191=g.M('LX96V;','ri','()V')
    # X96_191: vparm191(session): opt-in preview pause for this burst. regs 8, ins 1: v7 session.
    a=A(); a.L('t0'); a.cs(1,S('x96_vfpause191_on.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.inv(0x71,now,[]); a.mrw(2); a.raw(0x16|4<<8,1500); a.raw(0xbb|2<<8|4<<12); a.inv(0x71,lvo,[2,3]); a.mro(4)
    a.cs(1,S('X96VPU191')); a.inv(0x72,mput,[0,1,4]); a.inv(0x6e,STOPR191,[7])
    a.cs(1,S('X96_191 VF_PAUSE armed: preview stopped for 1.5 s of the 50 MP burst')); a.inv(0x71,lg,[1])
    a.L('t1'); a.L('r'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_191 VF_PAUSE arm failed; preview left running')); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_vparm191=(8,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_191: pause191(session) on every 50 MP result. regs 8, ins 1: v7 session.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96VPU191')); a.inv(0x72,mget,[0,1]); a.mro(6); a.b21(0x38,6,'r')
    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(2); a.inv(0x71,now,[]); a.mrw(4); a.raw(0x31|1<<8,4|2<<8); a.b21(0x3b,1,'resume')
    a.inv(0x6e,STOPR191,[7]); a.cs(1,S('X96VPL191')); a.inv(0x72,mget,[0,1]); a.mro(6); a.b21(0x39,6,'r')
    a.inv(0x72,mput,[0,1,1]); a.cs(1,S('X96_191 VF_PAUSE preview stopped (GCam repeating request held off during the burst)')); a.inv(0x71,lg,[1]); a.go('r')
    a.L('resume'); a.cs(1,S('X96VPU191')); a.inv(0x72,mrem,[0,1]); a.inv(0x71,VX['g'],[]); a.mro(6); a.inv(0x6e,RI191,[6])
    a.cs(1,S('X96_191 VF_RESUME preview re-sent')); a.inv(0x71,lg,[1])
    a.L('t1'); a.L('r'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|1<<8); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96VPU191')); a.inv(0x72,mrem,[0,1]); a.cs(1,S('X96_191 VF_PAUSE exception; pause dropped')); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_pause191=(8,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
''')

# 2. register.
rep("('ultra189','(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V',0x9,code_ultra189),",
    "('ultra189','(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V',0x9,code_ultra189), "
    "('u191','('+OBJ+OBJ+OBJ+OBJ+')'+OBJ,0x9,code_u191), ('vparm191','('+SES+')V',0x9,code_vparm191), ('pause191','('+SES+')V',0x9,code_pause191),")

# 3. zsl186: regular/16 ultrashort (v6/v7 regular, v8/v9 GCam ultrashort plan).
rep("    a.b22(0x32,6,8,'u189order')\n",
    "    a.b22(0x32,6,8,'u189order')\n"
    "    a.inv(0x71,g.M(ME,'u191','('+OBJ+OBJ+OBJ+OBJ+')'+OBJ),[6,7,8,9]); a.mro(10); a.b21(0x38,10,'u191plan'); a.raw(0x07|8<<8|10<<12); a.raw(0x07|9<<8|7<<12); a.L('u191plan')   # X96_191\n")

# 3b. zsl186 now makes a 4-argument call.
rep("    w=a.done(); code_zsl186=(16,2,3,w,", "    w=a.done(); code_zsl186=(16,2,4,w,")

# 4. fire150: opt-in preview pause before the initial captureBurst (v10 session).
rep("    a.inv(0x6e, g.M(SES, 'captureBurst', '(' + LST + CB + HND + ')I'), [10, 2, 0, 5])\n",
    "    a.inv(0x71, g.M(ME, 'vparm191', '(' + SES + ')V'), [10])   # X96_191\n"
    "    a.inv(0x6e, g.M(SES, 'captureBurst', '(' + LST + CB + HND + ')I'), [10, 2, 0, 5])\n")

# 5. X96C.result150: keep the preview held off while the pause window is open (v7 session).
rep("    a.inv(0x71, g.M(ME, 'ultra189', '(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V'), [8, 9])   # X96_189\n",
    "    a.inv(0x71, g.M(ME, 'ultra189', '(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V'), [8, 9])   # X96_189\n"
    "    a.inv(0x71, g.M(ME, 'pause191', '(' + SES + ')V'), [7])   # X96_191\n")

# 6. per-shot log-once flag cleared with the generation (the deadline is overwritten at each fire).
rep("'X96UREQ189','X96USET189','X96FIRETS189','X96UGIVEN189','X96UWAIT189',", "'X96UREQ189','X96USET189','X96FIRETS189','X96UGIVEN189','X96UWAIT189','X96VPL191',")

p.write_text(src); print('patched for X96_191; sha256', hashlib.sha256(src.encode()).hexdigest())
