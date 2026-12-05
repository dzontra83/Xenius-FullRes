#!/usr/bin/env python3
"""X96_189 = X96_188 + real Bento ultrashort frame in 50 MP ZSL (cf. MSL 2.36 FULL ZSL).

Since 186 every frame of our ZSL burst is at GCam's regular PSL exposure, so GCam's ultrashort PSL slot (Bento
highlight fusion) received a regular frame. GCam plans that frame itself (187 log: PLAN_FRAME 5.23 ms ISO50 first,
then 9.22 ms ISO233). 189 captures ONE extra 50 MP frame at GCam's planned ultrashort exposure and hands it to exactly
that slot; every other slot gets regular frames as before.

- zsl186 (plan accepted, two groups, the FIRST plan frame is the smaller group = ultrashort-first): builds the ultra
  request from X96PET/X96PISO, X96UREQ189 = request, X96USET189 = ConcurrentHashMap of its frame timestamps,
  X96FIRETS189 = newest GCam frame timestamp seen by Lila.d at fire (X96MTS189). Otherwise nothing changes.
- fi: the initial captureBurst is 19 regular + the ultra request last (total 28 unchanged).
- X96C result150: ultra189(request, result) records SENSOR_TIMESTAMP when request == X96UREQ189, BEFORE drain150
  admits the image (images are only admitted after their result), so classification cannot race.
- takeInner150 (under the acquire lock): GCam frame with original timestamp > X96FIRETS189 = post-shutter PSL slot;
  the first such slot takes the ultra frame (searched in the queue), all other slots take the oldest non-ultra frame.
  Ultra not there after 1.5 s -> regular frame (logged). No ultra request -> exactly the old FIFO poll.
- Retry (185) resubmits the same immutable request, so a retried ultra frame is still recognised.
- Rollback: Download/x96_bento189_off.txt. Logs: X96_189 BENTO_ULTRA plan / result / slot / fallback.
Applies once to the exact 188 helper_gen.py.
"""
import hashlib, sys
from pathlib import Path
p = Path(__file__).resolve().parent / 'helper_gen.py'; src = p.read_text()
if 'X96_189' in src: sys.exit('already patched for 189')
assert hashlib.sha256(src.encode()).hexdigest() == 'cd5bbf93bd9ee30d0d61963b6341c5fc598adbceadb7354c40fc9cdc5b48c2ce', 'expected the exact X96_188 helper_gen.py'
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:100], src.count(old)); src = src.replace(old, new)

# 1. 'ISO' hook (Lila.d, every converted GCam frame): newest GCam frame timestamp.
rep("    a.cs(6, S('X96S12ET')); a.inv(0x72, mput, [5, 6, 2]); a.cs(6, S('X96S12ISO')); a.inv(0x72, mput, [5, 6, 3])   # X96_146: unmodified GCam original RAW12 result\n",
    "    a.cs(6, S('X96S12ET')); a.inv(0x72, mput, [5, 6, 2]); a.cs(6, S('X96S12ISO')); a.inv(0x72, mput, [5, 6, 3])   # X96_146: unmodified GCam original RAW12 result\n"
    "    a.raw(0x62 | 7 << 8, cTS148); a.inv(0x72, proa, [14, 7]); a.mro(7); a.b21(0x38, 7, 'ts189'); a.cs(6, S('X96MTS189')); a.inv(0x72, mput, [5, 6, 7]); a.L('ts189')   # X96_189: newest GCam frame ts\n")

# 2. zsl186: ultra request before the regular build (builder ends on the regular values).
rep("    a.L('build186')\n",
    "    a.L('build186')\n"
    "    # X96_189: Bento ultrashort = GCam's first plan frame when it is the smaller group (ultrashort-first plan).\n"
    "    a.cs(1,S('x96_bento189_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'u189done')\n"
    "    a.cs(1,S('X96P2')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'u189done')\n"
    "    a.cs(1,S('X96PET')); a.inv(0x72,mget,[0,1]); a.mro(8); a.cs(1,S('X96PISO')); a.inv(0x72,mget,[0,1]); a.mro(9)\n"
    "    a.b22(0x32,6,8,'u189order')\n"
    "    a.cs(1,S('X96MTS189')); a.inv(0x72,mget,[0,1]); a.mro(13); a.b21(0x38,13,'u189nots'); a.cs(1,S('X96FIRETS189')); a.inv(0x72,mput,[0,1,13])\n"
    "    a.raw(0x62|1<<8,qET); a.inv(0x6e,bset,[14,1,8]); a.raw(0x62|1<<8,qISO); a.inv(0x6e,bset,[14,1,9]); a.inv(0x6e,bbuild,[14]); a.mro(13); a.cs(1,S('X96UREQ189')); a.inv(0x72,mput,[0,1,13])\n"
    "    a.t21(0x22,13,tCHM); a.inv(0x70,g.M(CHM,'<init>','()V'),[13]); a.cs(1,S('X96USET189')); a.inv(0x72,mput,[0,1,13])\n"
    "    a.t21(0x22,12,tSB); a.inv(0x70,sbi,[12]); app(a,12,1,'X96_189 BENTO_ULTRA plan ET='); a.inv(0x6e,sbo,[12,8]); app(a,12,1,' ISO='); a.inv(0x6e,sbo,[12,9]); app(a,12,1,' (one frame, GCam ultrashort PSL slot)'); a.inv(0x6e,sbt,[12]); a.mro(1); a.inv(0x71,lg,[1]); a.go('u189done')\n"
    "    a.L('u189order'); a.cs(1,S('X96_189 BENTO_ULTRA not used: plan is not ultrashort-first')); a.inv(0x71,lg,[1]); a.go('u189done')\n"
    "    a.L('u189nots'); a.cs(1,S('X96_189 BENTO_ULTRA not used: no GCam frame timestamp at fire')); a.inv(0x71,lg,[1])\n"
    "    a.L('u189done')\n")

# 3. fi: 19 regular + ultra last in the initial captureBurst.
rep("    a.L('cl'); a.inv(0x6e, aladd, [2, 13]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8); a.b21(0x3c, 1, 'cl')\n",
    "    a.cs(3, S('X96UREQ189')); a.inv(0x72, mget, [9, 3]); a.mro(3); a.b21(0x38, 3, 'cl'); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8)   # X96_189: one regular fewer\n"
    "    a.L('cl'); a.inv(0x6e, aladd, [2, 13]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8); a.b21(0x3c, 1, 'cl')\n"
    "    a.cs(3, S('X96UREQ189')); a.inv(0x72, mget, [9, 3]); a.mro(3); a.b21(0x38, 3, 'nou189'); a.t21(0x1f, 3, tCRQ); a.inv(0x6e, aladd, [2, 3]); a.L('nou189')   # X96_189: ultra last\n")

# 4. per-shot state cleared with the generation.
rep("'X96BRACKET157','X96RETRY179','X96RETRYSEEN179',", "'X96BRACKET157','X96RETRY179','X96RETRYSEEN179','X96UREQ189','X96USET189','X96FIRETS189','X96UGIVEN189','X96UWAIT189',")

# 5. role-aware take (replaces the FIFO poll body; same name/signature, called under the acquire lock).
old_take = src[src.index("    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96GEN150')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b22(0x33,1,5,'none');"):src.index("    code_take150=locked150(")]
assert old_take.count('code_takeInner150=(7,2,2,a.done())') == 1
new_take = r'''    # X96_189: role-aware pop. v14 = generation, v15 = GCam's original frame (Lprw). No ultra request -> old FIFO poll.
    ITER189=g.M('Ljava/util/Iterator;','hasNext','()Z'); NEXT189=g.M('Ljava/util/Iterator;','next','()'+OBJ); CLQIT189=g.M(CLQ,'iterator','()Ljava/util/Iterator;')
    CK189=g.M(CHM,'containsKey','('+OBJ+')Z'); PNGD189=g.M(PNG,'d','()J'); ER189=g.M('Landroid/os/SystemClock;','elapsedRealtime','()J'); CLQREM189=g.M(CLQ,'remove','('+OBJ+')Z')
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96GEN150')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b22(0x33,1,14,'none'); a.cs(1,S('X96CB148')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'none'); a.cs(1,S('X96Q')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'none'); a.t21(0x1f,1,tCLQ)
    a.cs(2,S('X96USET189')); a.inv(0x72,mget,[0,2]); a.mro(3); a.b21(0x38,3,'fifo'); a.t21(0x1f,3,tCHM)
    a.cs(2,S('X96UGIVEN189')); a.inv(0x72,mget,[0,2]); a.mro(4); a.b21(0x39,4,'regular')
    a.cs(2,S('X96FIRETS189')); a.inv(0x72,mget,[0,2]); a.mro(4); a.iof(2,4,tLNG); a.b21(0x38,2,'regular'); a.t21(0x1f,4,tLNG); a.inv(0x6e,llv,[4]); a.mrw(4)
    a.inv(0x72,g.M(PRW,'d','()J'),[15]); a.mrw(6); a.raw(0x31|8<<8,6|4<<8); a.b21(0x3d,8,'regular')
    # post-shutter PSL slot, ultra not given yet: the ultra frame.
    a.inv(0x6e,CLQIT189,[1]); a.mro(8)
    a.L('uloop'); a.inv(0x72,ITER189,[8]); a.mr(9); a.b21(0x38,9,'umiss'); a.inv(0x72,NEXT189,[8]); a.mro(10); a.t21(0x1f,10,tPNG); a.inv(0x6e,PNGD189,[10]); a.mrw(11); a.inv(0x71,lvo,[11,12]); a.mro(11); a.inv(0x6e,CK189,[3,11]); a.mr(9); a.b21(0x38,9,'uloop')
    a.inv(0x6e,CLQREM189,[1,10]); a.mr(9); a.b21(0x38,9,'uloop'); a.cs(2,S('X96UGIVEN189')); a.inv(0x72,mput,[0,2,11]); a.inv(0x71,map148,[15,10])
    a.t21(0x22,12,tSB); a.inv(0x70,sbi,[12]); app(a,12,2,'X96_189 BENTO_ULTRA slot originalTS='); a.inv(0x6e,sbj,[12,6,7]); app(a,12,2,' rawTS='); a.inv(0x6e,sbo,[12,11]); a.inv(0x6e,sbt,[12]); a.mro(2); a.inv(0x71,lg,[2]); a.raw(0x11|10<<8)
    a.L('umiss'); a.cs(2,S('X96UWAIT189')); a.inv(0x72,mget,[0,2]); a.mro(9); a.inv(0x71,ER189,[]); a.mrw(10); a.b21(0x39,9,'uwaited'); a.inv(0x71,lvo,[10,11]); a.mro(9); a.inv(0x72,mput,[0,2,9]); a.go('none')
    a.L('uwaited'); a.t21(0x1f,9,tLNG); a.inv(0x6e,llv,[9]); a.mrw(12); a.raw(0x9c|10<<8,10|12<<8); a.raw(0x16|12<<8,1500); a.raw(0x31|9<<8,10|12<<8); a.b21(0x3d,9,'none')
    a.cs(2,S('X96UGIVEN189')); a.cs(9,S('fallback')); a.inv(0x72,mput,[0,2,9]); a.cs(2,S('X96_189 BENTO_ULTRA frame not there after 1.5 s; regular frame used for the ultrashort slot')); a.inv(0x71,lg,[2])
    # regular slot: oldest frame that is not the ultra frame.
    a.L('regular'); a.inv(0x6e,CLQIT189,[1]); a.mro(8)
    a.L('rloop'); a.inv(0x72,ITER189,[8]); a.mr(9); a.b21(0x38,9,'none'); a.inv(0x72,NEXT189,[8]); a.mro(10); a.t21(0x1f,10,tPNG); a.inv(0x6e,PNGD189,[10]); a.mrw(11); a.inv(0x71,lvo,[11,12]); a.mro(11); a.inv(0x6e,CK189,[3,11]); a.mr(9); a.b21(0x39,9,'rloop')
    a.inv(0x6e,CLQREM189,[1,10]); a.mr(9); a.b21(0x38,9,'rloop'); a.inv(0x71,map148,[15,10]); a.raw(0x11|10<<8)
    a.L('fifo'); a.inv(0x6e,clqp,[1]); a.mro(2); a.b21(0x38,2,'none'); a.t21(0x1f,2,tPNG); a.inv(0x71,map148,[15,2]); a.raw(0x11|2<<8)
    a.L('t1'); a.L('none'); a.c4(2,0); a.raw(0x11|2<<8)
    a.L('h'); a.raw(0x0d|2<<8); a.cs(2,S('X96_189 take exception; no frame this poll')); a.inv(0x71,lg,[2]); a.c4(2,0); a.raw(0x11|2<<8)
    w=a.done(); code_takeInner150=(16,2,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_189: result recorder (X96C.result150, before drain150): timestamps of the ultra request's frames.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96UREQ189')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b22(0x33,1,5,'r')
    a.cs(1,S('X96USET189')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'r'); a.t21(0x1f,1,tCHM)
    a.raw(0x62|2<<8,cTS148); a.inv(0x6e,g.M('Landroid/hardware/camera2/CaptureResult;','get','(Landroid/hardware/camera2/CaptureResult$Key;)'+OBJ),[6,2]); a.mro(2); a.b21(0x38,2,'r')
    a.inv(0x6e,g.M(CHM,'put','('+OBJ+OBJ+')'+OBJ),[1,2,2])
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,4,'X96_189 BENTO_ULTRA result ts='); a.inv(0x6e,sbo,[3,2]); a.inv(0x6e,sbt,[3]); a.mro(4); a.inv(0x71,lg,[4])
    a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d|1<<8); a.raw(0x0e)
    w=a.done(); code_ultra189=(7,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
'''
src = src.replace(old_take, new_take)

# 6. register ultra189 and call it from X96C.result150 before admission.
rep("('zsl186','('+BLD+CRQ+')'+CRQ,0x9,code_zsl186),", "('zsl186','('+BLD+CRQ+')'+CRQ,0x9,code_zsl186), ('ultra189','(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V',0x9,code_ultra189),")
rep("    a.raw(0x54 | 5 << 8 | 6 << 12, fFull153); a.inv(0x72,mput,[5,1,9])  # before admission/drain\n",
    "    a.raw(0x54 | 5 << 8 | 6 << 12, fFull153); a.inv(0x72,mput,[5,1,9])  # before admission/drain\n"
    "    a.inv(0x71, g.M(ME, 'ultra189', '(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V'), [8, 9])   # X96_189\n")
p.write_text(src); print('patched for X96_189; sha256', hashlib.sha256(src.encode()).hexdigest())
