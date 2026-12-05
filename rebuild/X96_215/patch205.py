#!/usr/bin/env python3
"""X96_205 = X96_204 + gyro for GCam's own per-frame motion vector (helper side; classes.dex side is patch_dex205.py).

204 logcat: 55x libgcam "EstimateCameraMotionBlur: gyro data missing". Lila.L (GCam's GyroSampleVector builder) found no
gyro client (Lila.w absent) and returned an empty vector. 205 keeps one Google SensorManager ring client (Lppj -> Lppd,
same classes 184 used) while a camera is open; Lila.L's absent branch now calls acquire.apply("ISO", emptyVector) and,
if a client comes back, runs GCam's own query (ts-5ms .. ts+ET+readout+5ms, Liif fills the vector). Real gyro samples
only, nothing synthetic. Default ON; Download/x96_gyro_off205.txt turns it off (force stop after adding).
  startGyro205(camId): on camera open and CameraActivity resume. Skips if camera clock is not REALTIME.
  stopGyro205():       on CameraActivity stop (closes the listener).
  gyro205():           returns the client (or null); logs the first 20 frames per start ("X96_205 GYRO").
Plus tele gain cap: 204 logcat had 20x libgcam "Payload frame N had too much gain (160.00) already applied. This is beyond
the maximum (102.00) allowed in Tuning" on a dark tele HDR+E shot (X96_147 policy ISO 3200 at 200 ms; tele gain = ISO/20).
Sensor gain past the analog max is digital: no SNR gain, only earlier clipping. tele205(ISO): on the tele (X96ID "5") the
X96_147 auto HDR+E / ZSL ISO is capped at 2040 (102 x 20); HDR+E's existing ET formula then lengthens ET within its 200 ms
cap. Manual ISO untouched. Download/x96_tele_gain_off205.txt turns the cap off. Log "X96_205 TELE gain cap".
Credit: 184 motion client (this port)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_205' in src: sys.exit('already patched for 205')
assert hashlib.sha256(src.encode()).hexdigest() == '54c256f9fc3362f48f03c03419f39e1375085198259526e4b8a38c167f223ffb', 'expected the exact X96_204 helper_gen.py'
def rep(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)

CODE = r"""
    # X96_205: gyro client for GCam's Lila.L (real samples from Google's SensorManager ring; 184 client, no callback class).
    GV205='Lcom/google/googlex/gcam/GyroSampleVector;'; CL205='Lppd;'; RING205='Lppj;'; SM205='Landroid/hardware/SensorManager;'
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96GYRO205')); a.inv(0x72,mrem,[0,1]); a.mro(2); a.b21(0x38,2,'r'); a.t21(0x1f,2,g.T(CL205)); a.inv(0x72,g.M(CL205,'close','()V'),[2]); a.cs(1,S('X96_205 GYRO client closed')); a.inv(0x71,lg,[1]); a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_stopGyro205=(3,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    a=A(); a.L('t0'); a.cs(0,S('x96_gyro_off205.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'off')
    a.inv(0x71,getp,[]); a.mro(7); a.cs(8,S('X96GYRO205')); a.inv(0x72,mget,[7,8]); a.mro(0); a.b21(0x39,0,'r')
    a.cs(0,S('android.app.ActivityThread')); a.inv(0x71,fn,[0]); a.mro(0); a.c4(1,0); a.raw(0x23|2<<8|1<<12,tCLSA); a.cs(3,S('currentApplication')); a.inv(0x6e,gm,[0,3,2]); a.mro(0); a.raw(0x23|2<<8|1<<12,tOA); a.c4(3,0); a.inv(0x6e,inv,[0,3,2]); a.mro(0); a.t21(0x1f,0,tCTX)
    a.b21(0x38,10,'sm'); a.cs(1,S('camera')); a.inv(0x6e,gss,[0,1]); a.mro(1); a.t21(0x1f,1,tCM); a.inv(0x6e,gcc,[1,10]); a.mro(1); a.raw(0x62|2<<8,g.Fd(CC,'SENSOR_INFO_TIMESTAMP_SOURCE',KEY)); a.inv(0x6e,ccget,[1,2]); a.mro(2); a.iof(3,2,tINTc); a.b21(0x38,3,'sm'); a.t21(0x1f,2,tINTc); a.inv(0x6e,ivl,[2]); a.mr(2); a.c4(3,1); a.b22(0x33,2,3,'clock')
    a.L('sm'); a.cs(1,S('sensor')); a.inv(0x6e,gss,[0,1]); a.mro(1); a.t21(0x1f,1,g.T(SM205)); a.c4(2,4); a.inv(0x6e,g.M(SM205,'getDefaultSensor','(I)Landroid/hardware/Sensor;'),[1,2]); a.mro(2); a.b21(0x38,2,'nogyro')
    a.t21(0x22,3,g.T(RING205)); a.inv(0x70,g.M(RING205,'<init>','('+SM205+')V'),[3,1]); a.cs(4,S('X96_205 gyro')); a.inv(0x6e,g.M(RING205,'a','('+STR+')'+CL205),[3,4]); a.mro(4); a.b21(0x38,4,'nogyro'); a.inv(0x72,mput,[7,8,4])
    a.cs(8,S('X96GYRON205')); a.inv(0x72,mrem,[7,8]); a.cs(0,S('X96_205 GYRO client started (camera clock REALTIME)')); a.inv(0x71,lg,[0]); a.go('r')
    a.L('nogyro'); a.cs(0,S('X96_205 GYRO no gyroscope sensor / client')); a.inv(0x71,lg,[0]); a.go('r')
    a.L('clock'); a.cs(0,S('X96_205 GYRO skipped: camera clock not REALTIME')); a.inv(0x71,lg,[0]); a.go('r')
    a.L('off'); a.inv(0x71,g.M(ME,'stopGyro205','()V'),[]); a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.cs(0,S('X96_205 GYRO start exception')); a.inv(0x71,lg,[0]); a.raw(0x0e); w=a.done(); code_startGyro205=(11,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96GYRO205')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'r')
    a.cs(1,S('X96GYRON205')); a.inv(0x72,mget,[0,1]); a.mro(3); a.iof(4,3,tINTc); a.b21(0x38,4,'zero'); a.t21(0x1f,3,tINTc); a.inv(0x6e,ivl,[3]); a.mr(4); a.go('inc'); a.L('zero'); a.c4(4,0); a.L('inc'); a.raw(0xd8|4<<8,4|1<<8)
    a.inv(0x71,ivo,[4]); a.mro(3); a.inv(0x72,mput,[0,1,3]); a.c16(3,20); a.b22(0x36,4,3,'r')
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,5,'X96_205 GYRO client given to GCam Lila.L, call '); a.inv(0x6e,sbI,[3,4]); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3])
    a.L('r'); a.L('t1'); a.raw(0x11|2<<8); a.L('h'); a.raw(0x0d); a.c4(2,0); a.raw(0x11|2<<8); w=a.done(); code_gyro205=(6,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_205: tele ISO cap at GCam's tuning max gain 102 x tele min ISO 20.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('5')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.b21(0x38,2,'r')
    a.c16(1,2040); a.b22(0x37,4,1,'r'); a.cs(2,S('x96_tele_gain_off205.txt')); a.inv(0x71,flag154,[2]); a.mr(2); a.b21(0x39,2,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,2,'X96_205 TELE gain cap ISO '); a.inv(0x6e,sbI,[0,4]); app(a,0,2,' -> 2040 (GCam max gain 102 x tele min ISO 20)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.raw(0x01|4<<8|1<<12); a.L('r'); a.L('t1'); a.raw(0x0f|4<<8); a.L('h'); a.raw(0x0d); a.raw(0x0f|4<<8); w=a.done(); code_tele205=(5,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
"""
rep("c4(0,1); a.raw(0x0f); a.L('no'); a.c4(0,0); a.raw(0x0f); code_tcr192=(2,0,1,a.done())\n",
    "c4(0,1); a.raw(0x0f); a.L('no'); a.c4(0,0); a.raw(0x0f); code_tcr192=(2,0,1,a.done())\n" + CODE)
rep("('flag154','('+STR+')Z',0x9,code_flag154), ",
    "('flag154','('+STR+')Z',0x9,code_flag154), ('startGyro205','('+STR+')V',0x9,code_startGyro205), ('stopGyro205','()V',0x9,code_stopGyro205), ('gyro205','()'+OBJ,0x9,code_gyro205), ('tele205','(I)I',0x9,code_tele205), ")
# apply("ISO", GyroSampleVector) from Lila.L -> client or null (never the vector itself: Lila.L checks the type).
rep("    a.iof(1, 14, tPRW); a.b21(0x38, 1, 'iso187');",
    "    a.iof(1, 14, g.T('Lcom/google/googlex/gcam/GyroSampleVector;')); a.b21(0x38, 1, 'iso205'); a.inv(0x71, g.M(ME, 'gyro205', '()' + OBJ), []); a.mro(14); a.go('iret'); a.L('iso205')   # X96_205\n"
    "    a.iof(1, 14, tPRW); a.b21(0x38, 1, 'iso187');")
# stop on CameraActivity onStop
rep("    a.cs(1, S('exit')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'x142notexit')\n",
    "    a.cs(1, S('exit')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'x142notexit')\n    a.inv(0x71, g.M(ME, 'stopGyro205', '()V'), [])   # X96_205\n")
# start on resume (any camera) and on every camera open
rep("    a.L('x142skiprearm'); a.raw(0x11 | 14 << 8)\n",
    "    a.L('x142skiprearm'); a.inv(0x71, getp, []); a.mro(1); a.cs(2, S('X96CAM')); a.inv(0x72, mget, [1, 2]); a.mro(2); a.t21(0x1f, 2, g.T(STR)); a.inv(0x71, g.M(ME, 'startGyro205', '(' + STR + ')V'), [2])   # X96_205\n    a.raw(0x11 | 14 << 8)\n")
rep("    a.L('opk')   # X96_124: key40 of the camera being opened ('1' = rear 50 MP)\n",
    "    a.L('opk'); a.inv(0x71, g.M(ME, 'startGyro205', '(' + STR + ')V'), [14])   # X96_124 key40 / X96_205 gyro client\n")
rep("    a.L('x143ehiso')\n", "    a.L('x143ehiso'); a.inv(0x71, g.M(ME, 'tele205', '(I)I'), [0]); a.mr(0)   # X96_205 tele gain cap\n")
rep("    a.L('x143ziso')\n", "    a.L('x143ziso'); a.inv(0x71, g.M(ME, 'tele205', '(I)I'), [0]); a.mr(0)   # X96_205 tele gain cap\n")
p.write_text(src); print('patched for X96_205; sha256', hashlib.sha256(src.encode()).hexdigest())
