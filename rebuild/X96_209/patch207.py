#!/usr/bin/env python3
"""X96_207 = X96_206 + dark ZSL: put the exposure into shutter time instead of ISO the sensor can't deliver.
Owner 20:51 (main and tele ZSL bad in the dark, "also with 204"). x96.txt: in the dark GCam's ZSL plan is rejected
(X96_186 reason=long_et / invalid_plan) and the 174 viewfinder policy runs: ET capped at 50 ms, ISO = viewfinder ISO
capped at 3200. The main 50 MP sensor delivers at most ISO 1600 (requested 3200 -> SENSOR_SENSITIVITY 1600, the rest
only as postRawSensitivityBoost, which does not reach RAW): the RAW frames got half the exposure the policy asked for,
~1.5 EV below the viewfinder frames GCam metered (60 ms ISO 3674). Same in the 186 build this morning (07:13 log,
50 ms ISO 2321 -> 1600): not a recent regression, the ZSL low-light limit. On the tele, ISO above ~500 is digital gain.
207 (ZSL 174 policy only, after its 50 ms / 3200 caps): if ISO > 1600, ET = ET*ISO/1600 up to 100 ms, ISO = ET*ISO/newET.
Same total exposure as requested, now real light. Download/x96_dark_zsl207_off.txt turns it off. Log X96_207 DARK_ZSL."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_207' in src: sys.exit('already patched for 207')
assert hashlib.sha256(src.encode()).hexdigest() == 'c624ca5366c62be834433c9af004bf529aaf9e0d551b4b5ac9fbd555c86cb2af', 'expected the exact X96_206 helper_gen.py'
def rep(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)
CODE = r"""
    # X96_207: dark ZSL (174 policy): ISO above 1600 -> longer ET (<= 100 ms), same ET*ISO. (J et, I iso), regs v9:v10, v11.
    def dark207(want_et):
        a=A(); a.L('t0'); a.c16(0,1600); a.b22(0x37,11,0,'keep')
        a.cs(0,S('x96_dark_zsl207_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'keep')
        a.raw(0x81|2<<8|11<<12); a.raw(0xbd|2<<8|9<<12)                  # v2:v3 = iso * et
        a.raw(0x16|4<<8,1600); a.raw(0x04|6<<8|2<<12); a.raw(0xbe|6<<8|4<<12)   # v6:v7 = P / 1600
        a.raw(0x17|4<<8,100000000&65535,100000000>>16); a.raw(0x31|0<<8,6|4<<8); a.b21(0x3d,0,'capok'); a.raw(0x04|6<<8|4<<12); a.L('capok')
        a.raw(0x04|4<<8|2<<12); a.raw(0xbe|4<<8|6<<12); a.raw(0x84|8<<8|4<<12)   # v8 = (int)(P / newET)
        if want_et:
            a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_207 DARK_ZSL ET='); a.inv(0x6e,sbj,[0,9,10]); app(a,0,1,' ISO='); a.inv(0x6e,sbI,[0,11])
            app(a,0,1,' -> ET='); a.inv(0x6e,sbj,[0,6,7]); app(a,0,1,' ISO='); a.inv(0x6e,sbI,[0,8]); app(a,0,1,' (sensor max ISO 1600 at 50 MP; same ET*ISO)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
            a.raw(0x10|6<<8)
        else:
            a.raw(0x0f|8<<8)
        a.L('keep'); a.L('t1')
        a.raw(0x10|9<<8) if want_et else a.raw(0x0f|11<<8)
        a.L('h'); a.raw(0x0d)
        a.raw(0x10|9<<8) if want_et else a.raw(0x0f|11<<8)
        w=a.done(); return (12,3,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_darkET207=dark207(True); code_darkISO207=dark207(False)
"""
rep("code_tcr192=(2,0,1,a.done())\n", "code_tcr192=(2,0,1,a.done())\n" + CODE)
rep("('flag154','('+STR+')Z',0x9,code_flag154), ",
    "('flag154','('+STR+')Z',0x9,code_flag154), ('darkET207','(JI)J',0x9,code_darkET207), ('darkISO207','(JI)I',0x9,code_darkISO207), ")
rep("    a.L('x143zcap')\n    a.inv(0x71, lvo, [4, 5]); a.mro(2)\n",
    "    a.L('x143zcap')\n"
    "    a.inv(0x71, g.M(ME, 'darkISO207', '(JI)I'), [4, 5, 0]); a.mr(8); a.inv(0x71, g.M(ME, 'darkET207', '(JI)J'), [4, 5, 0]); a.mrw(4); a.raw(0x01 | 0 << 8 | 8 << 12)   # X96_207\n"
    "    a.inv(0x71, lvo, [4, 5]); a.mro(2)\n")
p.write_text(src); print('patched for X96_207; sha256', hashlib.sha256(src.encode()).hexdigest())
