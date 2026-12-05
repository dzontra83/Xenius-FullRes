#!/usr/bin/env python3
"""X96_185 = X96_174 + the X96_179 same-request retry (ported from rebuild/X96_184/helper_gen.py).

Applies once to the X96_174 helper_gen.py (SHA-256 checked) and writes the 185 helper_gen.py in place.
The checked-in rebuild/X96_185/helper_gen.py is already patched; do not apply twice.

What is ported (179, owner-proven: "real retry recovery", no duplicates):
  - X96C (our RAW50 CaptureCallback) gets onCaptureFailed / onCaptureBufferLost / onCaptureSequenceCompleted /
    onCaptureSequenceAborted. Failed (reason ERROR only, never FLUSHED) or buffer-lost frames resubmit the SAME
    immutable CaptureRequest on the same session, callback and handler.
  - Under acquire.class lock (locked150). At most 3 retries per generation; one retry per frame number
    (HashSet, so failed + buffer-lost for the same frame cannot double-submit). Keys cleared by clear150 per shot.
What differs from 179/184:
  - 184 retried only in 177 buffer-replay mode (X96PACE179 present, X96MISS178 absent). 174 has neither replay nor
    the 178 latch, so the gate is: callback == current X96CB148 generation callback AND session == X96S.
    This covers every 50 MP burst/paced capture (ZSL PSL and HDR+ Enhanced); 12 MP never uses X96C.
  - Rollback marker Download/x96_retry185_off.txt (flag cached per process: force-stop and reopen).
Nothing else from 175-184 is included (no native plan priority, replay, black lock, gyro, noise bypass, reverse).
"""
import hashlib, sys
from pathlib import Path
p = Path(__file__).resolve().parent / 'helper_gen.py'
src = p.read_text()
h = hashlib.sha256(src.encode()).hexdigest()
if 'retryInner179' in src:
    sys.exit('helper_gen.py already patched for 185')
assert h == '4f951c45f26fe0718d094910035a9d86a7a1567ce0edd4afdb169cf3ad5dafc8', 'expected the exact X96_174 helper_gen.py'

def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:80], src.count(old))
    src = src.replace(old, new)

# 1. Per-shot state: cleared with the generation (clear150), like 184.
rep("'X96BRACKET157','X96WATER150'", "'X96BRACKET157','X96RETRY179','X96RETRYSEEN179','X96WATER150'")

# 2. retryInner179 / retry179 (after flag154 is generated).
anchor = "code_flag154=(5,1,3,a.done())\n"
retry = anchor + r'''    # X96_185: X96_179 retry ported to 174. Called under acquire.class lock (retry179 wrapper).
    # Only the current generation's RAW50 callback and session; ERROR failures and lost buffers; max 3 per shot,
    # one per frame number. Rollback: Download/x96_retry185_off.txt.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96CB148')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b22(0x33,2,9,'r'); a.cs(1,S('X96S')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b22(0x33,2,10,'r'); a.cs(1,S('X96H')); a.inv(0x72,mget,[0,1]); a.mro(3); a.b21(0x38,3,'r'); a.t21(0x1f,3,tHND)
    a.cs(1,S('x96_retry185_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'on185'); a.cs(1,S('X96_185 RETRY disabled by marker')); a.inv(0x71,lg,[1]); a.go('r'); a.L('on185')
    a.cs(1,S('X96RETRY179')); a.inv(0x72,mget,[0,1]); a.mro(2); a.c4(4,0); a.b21(0x38,2,'count'); a.t21(0x1f,2,tINTc); a.inv(0x6e,ivl,[2]); a.mr(4); a.L('count'); a.c4(5,3); a.b22(0x35,4,5,'limit'); a.cs(5,S('X96RETRYSEEN179')); a.inv(0x72,mget,[0,5]); a.mro(6); a.b21(0x39,6,'seen179'); a.t21(0x22,6,g.T('Ljava/util/HashSet;')); a.inv(0x70,g.M('Ljava/util/HashSet;','<init>','()V'),[6]); a.inv(0x72,mput,[0,5,6]); a.L('seen179'); a.t21(0x1f,6,g.T('Ljava/util/HashSet;')); a.inv(0x71,lvo,[12,13]); a.mro(5); a.inv(0x6e,g.M('Ljava/util/HashSet;','add','('+OBJ+')Z'),[6,5]); a.mr(5); a.b21(0x38,5,'dup'); a.raw(0xd8|4<<8,4|1<<8); a.inv(0x71,ivo,[4]); a.mro(2); a.inv(0x72,mput,[0,1,2]); a.inv(0x6e,sescap,[10,11,9,3]); a.cs(1,S('X96_185 RETRY same immutable request (179 port)')); a.inv(0x71,lg,[1]); a.go('r')
    a.L('limit'); a.cs(1,S('X96_185 RETRY limit 3 reached; not resubmitted')); a.inv(0x71,lg,[1]); a.go('r')
    a.L('dup'); a.cs(1,S('X96_185 RETRY frame already resubmitted; duplicate ignored')); a.inv(0x71,lg,[1])
    a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_185 RETRY submission exception')); a.inv(0x71,lg,[1]); a.raw(0x0e); w=a.done(); code_retryInner179=(14,5,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_retry179=locked150('retryInner179','('+CCC+SES+CRQ+'J)V',5)
'''
rep(anchor, retry)

# 3. Register both static methods.
rep("('flag154','('+STR+')Z',0x9,code_flag154),",
    "('flag154','('+STR+')Z',0x9,code_flag154), ('retryInner179','('+CCC+SES+CRQ+'J)V',0x9,code_retryInner179), ('retry179','('+CCC+SES+CRQ+'J)V',0x9,code_retry179),")

# 4. Callback overrides, verbatim from 184.
old_cls = """    g.cls(CCC, CCB, 0x1, [('<init>', '()V', 0x10001, c_ci), ('af151','('+CRQ+TCR+')V',0x9,c_af151)],
          [('onCaptureCompleted', cp, 0x1, c_wrap150), ('result150', cp, 0x1, c_cc)], [], [('meta', CHM), ('mapping', CHM), ('full153', CHM)])
"""
new_cls = r"""    # X96_185 (from 179): OnCaptureFailed, buffer lost and sequence events from this helper's own callback.
    CF179='Landroid/hardware/camera2/CaptureFailure;'
    a=A(); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_179 CAPTURE_FAILED frame='); a.inv(0x6e,g.M(CF179,'getFrameNumber','()J'),[7]); a.mrw(1); a.inv(0x6e,sbj,[0,1,2]); app(a,0,1,' reason='); a.inv(0x6e,g.M(CF179,'getReason','()I'),[7]); a.mr(1); a.inv(0x6e,sbI,[0,1]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.inv(0x6e,g.M(CF179,'getReason','()I'),[7]); a.mr(1); a.b21(0x39,1,'r'); a.inv(0x6e,g.M(CF179,'getFrameNumber','()J'),[7]); a.mrw(1); a.inv(0x71,g.M(ME,'retry179','('+CCC+SES+CRQ+'J)V'),[4,5,6,1,2]); a.L('r'); a.raw(0x0e); c_fail179=(8,4,5,a.done())
    a=A(); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_179 BUFFER_LOST frame='); a.inv(0x6e,sbj,[0,8,9]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.inv(0x71,g.M(ME,'retry179','('+CCC+SES+CRQ+'J)V'),[4,5,6,8,9]); a.raw(0x0e); c_lost179=(10,6,5,a.done())
    a=A(); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_179 SEQUENCE_COMPLETED id='); a.inv(0x6e,sbI,[0,5]); app(a,0,1,' lastFrame='); a.inv(0x6e,sbj,[0,6,7]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e); c_seq179=(8,5,3,a.done())
    a=A(); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_179 SEQUENCE_ABORTED id='); a.inv(0x6e,sbI,[0,5]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e); c_abort179=(6,3,2,a.done())
    g.cls(CCC, CCB, 0x1, [('<init>', '()V', 0x10001, c_ci), ('af151','('+CRQ+TCR+')V',0x9,c_af151)],
          [('onCaptureCompleted', cp, 0x1, c_wrap150), ('result150', cp, 0x1, c_cc), ('onCaptureFailed','('+SES+CRQ+CF179+')V',0x1,c_fail179), ('onCaptureBufferLost','('+SES+CRQ+SURF+'J)V',0x1,c_lost179), ('onCaptureSequenceCompleted','('+SES+'IJ)V',0x1,c_seq179), ('onCaptureSequenceAborted','('+SES+'I)V',0x1,c_abort179)], [], [('meta', CHM), ('mapping', CHM), ('full153', CHM)])
"""
rep(old_cls, new_cls)
p.write_text(src)
print('patched helper_gen.py for X96_185; sha256', hashlib.sha256(src.encode()).hexdigest())
