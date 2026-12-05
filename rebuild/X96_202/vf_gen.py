"""X96_136 — dark-scene viewfinder AF / AE hold (class X96V in classes5, one instance in System properties 'X96V').

Owner video (night, bright light in frame): the viewfinder brightness pumps every 1-2 s and focus blurs / sharpens in
step -> every exposure jump changes the AF contrast and continuous-picture AF rescans.

Hooks (classes2, see build_x96_136.py) all go through acquire.apply, which dispatches on the first argument:
  Lplm.n   before Lpic.p() (every GCam request is built here): apply(Lpic builder, Long tag) -> pv
           preview builder (intent PREVIEW / ZSL, no AF / precapture trigger): its AF mode, AE lock, AF / AE regions
           are remembered (originals) and the current overrides go on it (ov). AF_TRIGGER START = tap -> hold off.
  Lpmw.h   setRepeatingRequest entry: apply(Lpmw, Lprj) + apply(Lpll, Handler) -> hw / hc: if the request is the
           preview builder just built (same tag), it becomes the repeating request we can re-send (ri).
  Lpmv.onCaptureCompleted entry: apply(CaptureRequest, TotalCaptureResult) -> vf: per viewfinder frame AF state,
           focus distance, AE state, exposure, ISO -> state machine (sm) + diagnosis log.
State (rear cameras only, reset at every camera open):
  m 0 normal; viewfinder exposure >= 30 ms and ISO >= 1600 (not within 2 s of a tap / open) -> m 1 dark:
       continuous-PICTURE AF -> continuous-VIDEO AF (no scan bursts), AF / AE regions = centre 30 % of the crop
       (only where GCam's regions are empty / weight 0).
  m 1 + AF focused (PASSIVE_FOCUSED / FOCUSED_LOCKED) and AE not searching for 8 frames -> m 2 hold:
       AF_MODE AUTO without trigger (lens stays where it is; no diopter round trip, cf. X96_076 focus-lock softness)
       + AE_LOCK for AELMS ms; the AF hold lasts HOLDMS ms, then back to m 1 (re-engages when focused again).
  Exit dark (not while AE is locked): exposure < 16 ms or ISO < 640. Tap focus: back to m 0 (GCam's own tap AF).
  Only GCam's continuous AF modes (PICTURE / VIDEO) are overridden: tap AUTO, manual focus stay GCam's.
  Every state change re-sends the repeating request (ri); a frame whose request lacks the override (GCam re-sent
  its own concurrently) re-sends it again (max once per second).
Build env: HOLD (1; 0 = diagnosis only: state machine + log, requests untouched), AELMS (4000), HOLDMS (10000).
Log: 'X96_136 vf af=.. ae=.. fd=.. et=..us iso=.. afm=.. it=.. m=..' on AF / AE state, ISO, exposure (> 1/8) or focus
(> 0.03 dpt) changes, max 10 / s, only for exposure >= 10 ms or m != 0; state changes always."""
import os, struct
from dexgen_base import A

HOLD = int(os.environ.get('HOLD', '1'))
AELMS = int(os.environ.get('AELMS', '4000'))
HOLDMS = int(os.environ.get('HOLDMS', '10000'))
STN = 8
assert 0 < AELMS < 32768 and 0 < HOLDMS < 32768


def fbits(x): return struct.unpack('<I', struct.pack('<f', x))[0]


def add(g, ME, lg):
    """Adds class LX96V to DexGen g. Returns (gV, refs) for the dispatcher in acquire.apply."""
    S = g.S
    OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; SB = 'Ljava/lang/StringBuilder;'; INT = 'Ljava/lang/Integer;'
    LNG = 'Ljava/lang/Long;'; FLT = 'Ljava/lang/Float;'; BOOL = 'Ljava/lang/Boolean;'; MAP = 'Ljava/util/Map;'
    V = 'LX96V;'; tV = g.T(V)
    BLD = 'Landroid/hardware/camera2/CaptureRequest$Builder;'; CRQ = 'Landroid/hardware/camera2/CaptureRequest;'
    CRS = 'Landroid/hardware/camera2/CaptureResult;'; QK = 'Landroid/hardware/camera2/CaptureRequest$Key;'
    RK = 'Landroid/hardware/camera2/CaptureResult$Key;'; RECT = 'Landroid/graphics/Rect;'
    MR = 'Landroid/hardware/camera2/params/MeteringRectangle;'; HND = 'Landroid/os/Handler;'
    PIC = 'Lpic;'; PRJ = 'Lprj;'; PMW = 'Lpmw;'; PLL = 'Lpll;'
    tBLD, tCRQ, tCRS, tINT, tLNG, tFLT, tRECT, tMR, tMRA, tOA, tPIC, tPRJ, tPMW, tPLL, tHND, tSB = (g.T(x) for x in (
        BLD, CRQ, CRS, INT, LNG, FLT, RECT, MR, '[' + MR, '[' + OBJ, PIC, PRJ, PMW, PLL, HND, SB))
    getp = g.M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;')
    now = g.M('Ljava/lang/System;', 'currentTimeMillis', '()J')
    mget = g.M(MAP, 'get', '(' + OBJ + ')' + OBJ); mput = g.M(MAP, 'put', '(' + OBJ + OBJ + ')' + OBJ)
    oinit = g.M(OBJ, '<init>', '()V'); oeq = g.M(OBJ, 'equals', '(' + OBJ + ')Z')
    ivo = g.M(INT, 'valueOf', '(I)' + INT); ivl = g.M(INT, 'intValue', '()I')
    llv = g.M(LNG, 'longValue', '()J'); fvl = g.M(FLT, 'floatValue', '()F')
    bget = g.M(BLD, 'get', '(' + QK + ')' + OBJ); bset = g.M(BLD, 'set', '(' + QK + OBJ + ')V')
    qget = g.M(CRQ, 'get', '(' + QK + ')' + OBJ); rget = g.M(CRS, 'get', '(' + RK + ')' + OBJ)
    sbi = g.M(SB, '<init>', '()V'); sbs = g.M(SB, 'append', '(' + STR + ')' + SB); sbo = g.M(SB, 'append', '(' + OBJ + ')' + SB)
    sbI = g.M(SB, 'append', '(I)' + SB); sbJ = g.M(SB, 'append', '(J)' + SB); sbF = g.M(SB, 'append', '(F)' + SB)
    sbt = g.M(SB, 'toString', '()' + STR)
    rci = g.M(RECT, '<init>', '(IIII)V'); rcw = g.M(RECT, 'width', '()I'); rch = g.M(RECT, 'height', '()I')
    fRL = g.Fd(RECT, 'left', 'I'); fRT = g.Fd(RECT, 'top', 'I')
    mri = g.M(MR, '<init>', '(' + RECT + 'I)V'); mrw = g.M(MR, 'getMeteringWeight', '()I')
    fTRUE = g.Fd(BOOL, 'TRUE', BOOL); fFALSE = g.Fd(BOOL, 'FALSE', BOOL)
    fPa = g.Fd(PIC, 'a', OBJ); picp = g.M(PIC, 'p', '()' + PRJ); prjb = g.M(PRJ, 'b', '()' + OBJ)
    pmwh = g.M(PMW, 'h', '(' + PRJ + PLL + HND + ')I')
    def qk(n): return g.Fd(CRQ, n, QK)
    def rk(n): return g.Fd(CRS, n, RK)
    qINT, qAFT, qAPT, qAFM, qAEL, qAFR, qAER, qCROP = (qk(n) for n in (
        'CONTROL_CAPTURE_INTENT', 'CONTROL_AF_TRIGGER', 'CONTROL_AE_PRECAPTURE_TRIGGER', 'CONTROL_AF_MODE',
        'CONTROL_AE_LOCK', 'CONTROL_AF_REGIONS', 'CONTROL_AE_REGIONS', 'SCALER_CROP_REGION'))
    rAFS, rAES, rFD, rET, rISO = (rk(n) for n in ('CONTROL_AF_STATE', 'CONTROL_AE_STATE', 'LENS_FOCUS_DISTANCE',
                                                  'SENSOR_EXPOSURE_TIME', 'SENSOR_SENSITIVITY'))
    FI = [('m', 'I'), ('exp152', 'I'), ('dbg154','I'), ('st', 'I'), ('ae', 'I'), ('ci', 'I'), ('ca', 'I'), ('cf', 'I'), ('ce', 'I'), ('cs', 'I'),
          ('cx', 'J'), ('cd', 'F'), ('la', 'I'), ('le', 'I'), ('li', 'I'), ('lx', 'J'), ('lf', 'F'), ('tt', 'J'),
          ('th', 'J'), ('ta', 'J'), ('tr', 'J'), ('tl', 'J'), ('tq', 'J'), ('nq', 'I'),
          ('pl', OBJ), ('pt', OBJ), ('po', OBJ), ('rl', OBJ), ('rt', OBJ), ('ro', OBJ), ('rw', OBJ), ('rc', OBJ),
          ('rh', OBJ), ('qw', OBJ), ('qp', OBJ)]
    F = {n: g.Fd(V, n, t) for n, t in FI}
    def ig(a, r, o, n): a.raw(0x52 | r << 8 | o << 12, F[n])        # iget (int / float)
    def igw(a, r, o, n): a.raw(0x53 | r << 8 | o << 12, F[n])
    def igo(a, r, o, n): a.raw(0x54 | r << 8 | o << 12, F[n])
    def ip(a, r, o, n): a.raw(0x59 | r << 8 | o << 12, F[n])
    def ipw(a, r, o, n): a.raw(0x5a | r << 8 | o << 12, F[n])
    def ipo(a, r, o, n): a.raw(0x5b | r << 8 | o << 12, F[n])
    def sget(a, r, f): a.raw(0x62 | r << 8, f)
    def app(a, sb, t, s): a.cs(t, S(s)); a.inv(0x6e, sbs, [sb, t])
    def tries(a): return [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])]
    gV = g.M(V, 'g', '()' + V); rr = g.M(V, 'rr', '()Z'); ee = g.M(V, 'ee', '(' + OBJ + ')Z')
    mov = g.M(V, 'ov', '(' + OBJ + OBJ + ')V'); mrs = g.M(V, 'rs', '(' + OBJ + OBJ + ')V'); mri_ = g.M(V, 'ri', '()V')
    msm = g.M(V, 'sm', '()V')

    # X96_152: read-only diagnostics and main-camera AF A/B experiment.
    FILE='Ljava/io/File;'; CTX='Landroid/content/Context;'; CLS='Ljava/lang/Class;'; MTH='Ljava/lang/reflect/Method;'
    trace152=g.M(V,'trace152','('+CRQ+CRS+')V'); req152=g.M(V,'req152','('+BLD+OBJ+')V')
    opt152=g.M(V,'opt152','()I'); rot152=g.M(V,'rot152','()'+STR)
    # Default VIDEO experiment on camera 3. A marker file opts back into 151 normal AF.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96CAM')); a.inv(0x72,mget,[0,1]); a.mro(0)
    a.cs(1,S('3')); a.inv(0x6e,oeq,[1,0]); a.mr(1); a.b21(0x39,1,'check152')
    # Preview AF A/B opt-in for physical ID5, leaving dark AE/AF state machine intact.
    a.cs(1,S('5')); a.inv(0x6e,oeq,[1,0]); a.mr(1); a.b21(0x38,1,'no')
    a.cs(0,S('Download')); a.inv(0x71,g.M('Landroid/os/Environment;','getExternalStoragePublicDirectory','('+STR+')'+FILE),[0]); a.mro(0)
    a.t21(0x22,1,g.T(FILE)); a.cs(2,S('x96_tele_preview_video.txt')); a.inv(0x70,g.M(FILE,'<init>','('+FILE+STR+')V'),[1,0,2]); a.inv(0x6e,g.M(FILE,'exists','()Z'),[1]); a.mr(0); a.b21(0x38,0,'no')
    a.L('check152')
    a.cs(0,S('Download')); a.inv(0x71,g.M('Landroid/os/Environment;','getExternalStoragePublicDirectory','('+STR+')'+FILE),[0]); a.mro(0)
    a.t21(0x22,1,g.T(FILE)); a.cs(2,S('x96_af_picture.txt')); a.inv(0x70,g.M(FILE,'<init>','('+FILE+STR+')V'),[1,0,2]); a.inv(0x6e,g.M(FILE,'exists','()Z'),[1]); a.mr(0); a.b21(0x39,0,'no')
    a.cs(0,S('X96_160 AF experiment=VIDEO eligible main or opt-in physical ID5 preview')); a.inv(0x71,lg,[0]); a.c4(0,1); a.raw(0x0f)
    a.L('no'); a.cs(0,S('X96_152 AF experiment=PICTURE/original (marker or other camera)')); a.inv(0x71,lg,[0]); a.c4(0,0); a.raw(0x0f)
    a.L('t1'); a.L('h'); a.raw(0x0d); a.c4(0,0); a.raw(0x0f); c_opt152=(3,0,3,a.done(),tries(a))
    # Android display rotation/config orientation, not physical sensor attitude.
    a=A(); a.L('t0'); a.cs(0,S('android.app.ActivityThread')); a.inv(0x71,g.M(CLS,'forName','('+STR+')'+CLS),[0]); a.mro(0)
    a.c4(1,0); a.raw(0x23|2<<8|1<<12,g.T('['+CLS)); a.cs(3,S('currentApplication')); a.inv(0x6e,g.M(CLS,'getMethod','('+STR+'['+CLS+')'+MTH),[0,3,2]); a.mro(0)
    a.raw(0x23|2<<8|1<<12,tOA); a.c4(3,0); a.inv(0x6e,g.M(MTH,'invoke','('+OBJ+'['+OBJ+')'+OBJ),[0,3,2]); a.mro(0); a.t21(0x1f,0,g.T(CTX))
    a.inv(0x6e,g.M(CTX,'getResources','()Landroid/content/res/Resources;'),[0]); a.mro(1); a.inv(0x6e,g.M('Landroid/content/res/Resources;','getConfiguration','()Landroid/content/res/Configuration;'),[1]); a.mro(1)
    a.raw(0x52|2<<8|1<<12,g.Fd('Landroid/content/res/Configuration;','orientation','I'))
    a.cs(1,S('window')); a.inv(0x6e,g.M(CTX,'getSystemService','('+STR+')'+OBJ),[0,1]); a.mro(1); a.t21(0x1f,1,g.T('Landroid/view/WindowManager;'))
    a.inv(0x72,g.M('Landroid/view/WindowManager;','getDefaultDisplay','()Landroid/view/Display;'),[1]); a.mro(1); a.inv(0x6e,g.M('Landroid/view/Display;','getRotation','()I'),[1]); a.mr(3)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,' orientation='); a.inv(0x6e,sbI,[0,2]); app(a,0,1,' rotation='); a.inv(0x6e,sbI,[0,3]); a.inv(0x6e,sbt,[0]); a.mro(0); a.raw(0x11)
    a.L('t1'); a.L('h'); a.raw(0x0d); a.cs(0,S(' orientation/rotation=unavailable')); a.raw(0x11); c_rot152=(4,0,3,a.done(),tries(a))
    # Every builder, including non-preview trigger requests, before any override.
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_152 AF_REQ tag='); a.inv(0x6e,sbo,[0,5]);
    for key in ('CONTROL_CAPTURE_INTENT','CONTROL_AF_MODE','CONTROL_AF_TRIGGER','CONTROL_AE_PRECAPTURE_TRIGGER','CONTROL_AF_REGIONS','CONTROL_AE_REGIONS','SCALER_CROP_REGION','LENS_FOCUS_DISTANCE','LENS_OPTICAL_STABILIZATION_MODE'):
        app(a,0,1,' '+key+'='); sget(a,1,qk(key)); a.inv(0x6e,bget,[4,1]); a.mro(2)
        if key.endswith('_REGIONS'):
            a.t21(0x1f,2,tOA); a.inv(0x71,g.M('Ljava/util/Arrays;','deepToString','(['+OBJ+')'+STR),[2]); a.mro(2)
        a.inv(0x6e,sbo,[0,2])
    a.inv(0x71,rot152,[]); a.mro(1); a.inv(0x6e,sbs,[0,1]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d); a.raw(0x000e); c_req152=(6,2,3,a.done(),tries(a))
    # Every preview result, with no throttle (independent of original 151 state machine).
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_152 AF_FRAME tag='); a.inv(0x6e,g.M(CRQ,'getTag','()'+OBJ),[4]); a.mro(2); a.inv(0x6e,sbo,[0,2])
    for key in ('CONTROL_AF_MODE','CONTROL_AF_TRIGGER','LENS_FOCUS_DISTANCE'):
        app(a,0,1,' req_'+key+'='); sget(a,1,qk(key)); a.inv(0x6e,qget,[4,1]); a.mro(2); a.inv(0x6e,sbo,[0,2])
    for key in ('SENSOR_TIMESTAMP','CONTROL_AF_STATE','CONTROL_AF_MODE','LENS_STATE','LENS_FOCUS_DISTANCE','CONTROL_AE_STATE','SENSOR_EXPOSURE_TIME','SENSOR_SENSITIVITY','LENS_OPTICAL_STABILIZATION_MODE'):
        app(a,0,1,' '+key+'='); sget(a,1,rk(key)); a.inv(0x6e,rget,[5,1]); a.mro(2); a.inv(0x6e,sbo,[0,2])
    a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d); a.raw(0x000e); c_trace152=(6,2,3,a.done(),tries(a))

    # ---- <init>() ----
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x000e); c_init = (1, 1, 1, a.done())

    # ---- static g(): the X96V instance in System properties 'X96V' (created on first use) ----
    a = A()
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96V')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x38, 2, 'mk')
    a.t21(0x1f, 2, tV); a.raw(0x11 | 2 << 8)
    a.L('mk'); a.t21(0x22, 2, tV); a.inv(0x70, g.M(V, '<init>', '()V'), [2]); a.inv(0x72, mput, [0, 1, 2]); a.raw(0x11 | 2 << 8)
    c_g = (3, 0, 3, a.done())

    # ---- static rr(): camera being used (X96CAM, set at every open) is a rear one: 3 / 4 / 5 / 9 ----
    a = A()
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CAM')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'no')
    for cid in ('3', '4', '5', '9'):
        a.cs(1, S(cid)); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.b21(0x39, 1, 'yes')
    a.L('no'); a.c4(0, 0); a.raw(0x0f)
    a.L('yes'); a.c4(0, 1); a.raw(0x0f)
    c_rr = (3, 0, 2, a.done())

    # ---- static ee(Object regions): GCam's regions may be replaced (non-null MeteringRectangle[], empty or weight 0) ----
    a = A()
    a.b21(0x38, 3, 'no'); a.iof(0, 3, tMRA); a.b21(0x38, 0, 'no'); a.t21(0x1f, 3, tMRA)
    a.raw(0x21 | 0 << 8 | 3 << 12); a.b21(0x38, 0, 'yes')
    a.c4(1, 0); a.raw(0x46 | 2 << 8, 3 | 1 << 8); a.b21(0x38, 2, 'yes')
    a.inv(0x6e, mrw, [2]); a.mr(0); a.b21(0x38, 0, 'yes')
    a.L('no'); a.c4(0, 0); a.raw(0x0f)
    a.L('yes'); a.c4(0, 1); a.raw(0x0f)
    c_ee = (4, 1, 1, a.done())

    # ---- rz(): reset (called at every camera open); dark entry blocked for 2 s while AE settles ----
    a = A()
    a.c4(0, 0)
    for n in ('m', 'st', 'ae', 'nq'): ip(a, 0, 5, n)
    for n in ('pl', 'pt', 'po', 'rl', 'rt', 'ro', 'rw', 'rc', 'rh', 'qw', 'qp'): ipo(a, 0, 5, n)
    a.inv(0x71, now, []); a.mrw(1); ipw(a, 1, 5, 'tt')
    a.inv(0x71,opt152,[]); a.mr(0); ip(a,0,5,'exp152')
    a.cs(0,S('x96_af_full_log.txt')); a.inv(0x71,g.M(ME,'flag154','('+STR+')Z'),[0]); a.mr(0); ip(a,0,5,'dbg154')
    a.raw(0x000e)
    c_rz = (6, 1, 2, a.done())

    # ---- pv(Object lpic, Object tag): v13 this, v14 lpic, v15 tag. GCam request builder before build() ----
    a = A(); a.L('t0')
    a.inv(0x71, rr, []); a.mr(0); a.b21(0x38, 0, 'ret')
    a.t21(0x1f, 14, tPIC); a.raw(0x54 | 6 << 8 | 14 << 12, fPa); a.iof(1, 6, tBLD); a.b21(0x38, 1, 'ret'); a.t21(0x1f, 6, tBLD)
    a.inv(0x71,req152,[6,15])
    sget(a, 1, qINT); a.inv(0x6e, bget, [6, 1]); a.mro(7); a.iof(1, 7, tINT); a.b21(0x38, 1, 'ret')
    a.t21(0x1f, 7, tINT); a.inv(0x6e, ivl, [7]); a.mr(7)
    a.c4(1, 1); a.b22(0x32, 7, 1, 'iok'); a.c4(1, 5); a.b22(0x33, 7, 1, 'ret')
    a.L('iok')
    sget(a, 1, qAFT); a.inv(0x6e, bget, [6, 1]); a.mro(8); a.iof(1, 8, tINT); a.b21(0x38, 1, 'ntr')
    a.t21(0x1f, 8, tINT); a.inv(0x6e, ivl, [8]); a.mr(8); a.b21(0x38, 8, 'ntr'); a.c4(1, 1); a.b22(0x33, 8, 1, 'ret')
    # AF_TRIGGER START = tap focus: GCam's own AF from here, dark entry blocked 2 s
    a.inv(0x71, now, []); a.mrw(2); ipw(a, 2, 13, 'tt')
    ig(a, 4, 13, 'm'); a.b21(0x38, 4, 'ret'); a.c4(4, 0); ip(a, 4, 13, 'm'); ip(a, 4, 13, 'st'); ip(a, 4, 13, 'ae')
    a.cs(0, S('X96_136 tap focus: dark AF / hold released (GCam tap AF)')); a.inv(0x71, lg, [0]); a.go('ret')
    a.L('ntr')
    sget(a, 1, qAPT); a.inv(0x6e, bget, [6, 1]); a.mro(8); a.iof(1, 8, tINT); a.b21(0x38, 1, 'npt')
    a.t21(0x1f, 8, tINT); a.inv(0x6e, ivl, [8]); a.mr(8); a.b21(0x39, 8, 'ret')
    a.L('npt')
    a.c4(1, 4); a.raw(0x23 | 9 << 8 | 1 << 12, tOA)
    for i, k in enumerate((qAFM, qAEL, qAFR, qAER)):
        sget(a, 1, k); a.inv(0x6e, bget, [6, 1]); a.mro(8); a.c4(2, i); a.raw(0x4d | 8 << 8, 9 | 2 << 8)
    ipo(a, 14, 13, 'pl'); ipo(a, 15, 13, 'pt'); ipo(a, 9, 13, 'po')
    if HOLD: a.inv(0x6e, mov, [13, 6, 9])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    c_pv = (16, 3, 3, a.done(), tries(a))

    # ---- hw(Object lpmw, Object lprj): setRepeatingRequest part 1 ----
    a = A(); ipo(a, 1, 0, 'qw'); ipo(a, 2, 0, 'qp'); a.raw(0x000e); c_hw = (3, 3, 0, a.done())

    # ---- hc(Object lpll, Object handler): v9 this, v10 lpll, v11 handler. Part 2: the request is the preview
    #      builder just built (same tag) -> it is the repeating request we may re-send ----
    a = A(); a.L('t0')
    igo(a, 0, 9, 'qp'); a.b21(0x38, 0, 'ret'); a.iof(1, 0, tPRJ); a.b21(0x38, 1, 'ret'); a.t21(0x1f, 0, tPRJ)
    a.inv(0x72, prjb, [0]); a.mro(1)
    igo(a, 2, 9, 'pt'); a.b21(0x38, 2, 'ret'); a.inv(0x6e, oeq, [2, 1]); a.mr(3); a.b21(0x38, 3, 'ret')
    igo(a, 4, 9, 'pl'); igo(a, 5, 9, 'rl')
    ipo(a, 4, 9, 'rl'); ipo(a, 1, 9, 'rt'); igo(a, 6, 9, 'po'); ipo(a, 6, 9, 'ro'); igo(a, 7, 9, 'qw'); ipo(a, 7, 9, 'rw')
    ipo(a, 10, 9, 'rc'); ipo(a, 11, 9, 'rh')
    a.b22(0x32, 4, 5, 'ret')                          # same builder re-sent (our ri): nothing new
    ig(a, 3, 9, 'nq'); a.raw(0xd8 | 3 << 8, 3 | 1 << 8); ip(a, 3, 9, 'nq')
    a.inv(0x71, now, []); a.mrw(4); igw(a, 7, 9, 'tq'); a.raw(0x9c | 7 << 8, 4 | 7 << 8)   # v7:v8 = now - tq
    a.raw(0x16 | 2 << 8, 1000); a.raw(0x31 | 0 << 8, 7 | 2 << 8); a.b21(0x3a, 0, 'ret')
    ipw(a, 4, 9, 'tq'); ig(a, 3, 9, 'nq')
    a.t21(0x22, 2, tSB); a.inv(0x70, sbi, [2]); app(a, 2, 0, 'X96_136 viewfinder repeating request #'); a.inv(0x6e, sbI, [2, 3])
    app(a, 2, 0, ' tag='); a.inv(0x6e, sbo, [2, 1])
    a.t21(0x1f, 6, tOA); app(a, 2, 0, ' GCam afMode / aeLock / afReg / aeReg=')
    a.inv(0x71, g.M('Ljava/util/Arrays;', 'deepToString', '([' + OBJ + ')' + STR), [6]); a.mro(7)
    a.inv(0x6e, sbs, [2, 7]); ig(a, 3, 9, 'm'); app(a, 2, 0, ' m='); a.inv(0x6e, sbI, [2, 3])
    a.inv(0x6e, sbt, [2]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    c_hc = (12, 3, 3, a.done(), tries(a))

    # ---- ov(Object builder, Object orig): v13 this, v14 builder, v15 Object[4] originals. Current overrides ----
    a = A(); a.L('t0')
    ig(a, 0, 13, 'm'); a.b21(0x39, 0, 'dark152')
    # Normal-light experiment: only continuous PICTURE, empty AF region, idle trigger.
    # No new trigger; preserve AUTO/MACRO/OFF and weighted tap regions; dark path unchanged.
    ig(a,0,13,'exp152'); a.b21(0x38,0,'ret'); a.t21(0x1f,14,tBLD); a.t21(0x1f,15,tOA)
    a.c4(1,0); a.raw(0x46|2<<8,15|1<<8); a.iof(4,2,tINT); a.b21(0x38,4,'ret'); a.t21(0x1f,2,tINT); a.inv(0x6e,ivl,[2]); a.mr(2); a.c4(4,4); a.b22(0x33,2,4,'ret')
    sget(a,1,qAFT); a.inv(0x6e,bget,[14,1]); a.mro(2); a.b21(0x38,2,'idle152'); a.iof(4,2,tINT); a.b21(0x38,4,'ret'); a.t21(0x1f,2,tINT); a.inv(0x6e,ivl,[2]); a.mr(2); a.b21(0x39,2,'ret')
    a.L('idle152'); a.c4(1,2); a.raw(0x46|2<<8,15|1<<8); a.inv(0x71,ee,[2]); a.mr(4); a.b21(0x38,4,'ret')
    a.c4(6,3); a.inv(0x71,ivo,[6]); a.mro(6); sget(a,1,qAFM); a.inv(0x6e,bset,[14,1,6]); a.cs(0,S('X96_152 AF_OVERRIDE picture->video (idle, empty region)')); a.inv(0x71,lg,[0]); a.go('ret')
    a.L('dark152'); a.t21(0x1f, 14, tBLD); a.t21(0x1f, 15, tOA)
    a.c4(3, 0); a.c4(1, 0); a.raw(0x46 | 2 << 8, 15 | 1 << 8); a.iof(4, 2, tINT); a.b21(0x38, 4, 'nours')
    a.t21(0x1f, 2, tINT); a.inv(0x6e, ivl, [2]); a.mr(2)
    a.c4(4, 3); a.b22(0x32, 2, 4, 'ours'); a.c4(4, 4); a.b22(0x33, 2, 4, 'nours')
    a.L('ours'); a.c4(3, 1)
    a.L('nours')
    a.c4(5, 0)                                                    # v5 = centre MeteringRectangle[] or null
    sget(a, 1, qCROP); a.inv(0x6e, bget, [14, 1]); a.mro(6); a.iof(4, 6, tRECT); a.b21(0x38, 4, 'nr'); a.t21(0x1f, 6, tRECT)
    a.raw(0x52 | 7 << 8 | 6 << 12, fRL); a.raw(0x52 | 8 << 8 | 6 << 12, fRT)
    a.inv(0x6e, rcw, [6]); a.mr(9); a.inv(0x6e, rch, [6]); a.mr(10)
    a.raw(0xda | 11 << 8, 9 | 3 << 8); a.raw(0xdb | 11 << 8, 11 | 10 << 8)       # v11 = w * 3 / 10
    a.raw(0xda | 12 << 8, 10 | 3 << 8); a.raw(0xdb | 12 << 8, 12 | 10 << 8)      # v12 = h * 3 / 10
    a.raw(0xb1 | 9 << 8 | 11 << 12); a.raw(0xdb | 9 << 8, 9 | 2 << 8); a.raw(0xb0 | 7 << 8 | 9 << 12)    # left
    a.raw(0xb1 | 10 << 8 | 12 << 12); a.raw(0xdb | 10 << 8, 10 | 2 << 8); a.raw(0xb0 | 8 << 8 | 10 << 12)  # top
    a.raw(0x90 | 9 << 8, 7 | 11 << 8); a.raw(0x90 | 10 << 8, 8 | 12 << 8)       # right, bottom
    a.t21(0x22, 6, tRECT); a.inv(0x70, rci, [6, 7, 8, 9, 10])
    a.t21(0x22, 7, tMR); a.c16(8, 1000); a.inv(0x70, mri, [7, 6, 8])
    a.c4(8, 1); a.raw(0x23 | 5 << 8 | 8 << 12, tMRA); a.c4(8, 0); a.raw(0x4d | 7 << 8, 5 | 8 << 8)
    a.L('nr')
    a.b21(0x38, 3, 'naf')
    ig(a, 0, 13, 'm'); a.c4(4, 2); a.c4(6, 3); a.b22(0x33, 0, 4, 'saf'); a.c4(6, 1)   # m 2 -> AUTO (hold), else VIDEO
    a.L('saf'); a.inv(0x71, ivo, [6]); a.mro(6); sget(a, 1, qAFM); a.inv(0x6e, bset, [14, 1, 6])
    a.b21(0x38, 5, 'naf'); a.c4(1, 2); a.raw(0x46 | 2 << 8, 15 | 1 << 8); a.inv(0x71, ee, [2]); a.mr(4); a.b21(0x38, 4, 'naf')
    sget(a, 1, qAFR); a.inv(0x6e, bset, [14, 1, 5])
    a.L('naf')
    a.b21(0x38, 5, 'nae'); a.c4(1, 3); a.raw(0x46 | 2 << 8, 15 | 1 << 8); a.inv(0x71, ee, [2]); a.mr(4); a.b21(0x38, 4, 'nae')
    sget(a, 1, qAER); a.inv(0x6e, bset, [14, 1, 5])
    a.L('nae')
    ig(a, 0, 13, 'm'); a.c4(4, 2); a.b22(0x33, 0, 4, 'ret'); ig(a, 0, 13, 'ae'); a.b21(0x38, 0, 'ret')
    a.c4(1, 1); a.raw(0x46 | 2 << 8, 15 | 1 << 8); sget(a, 6, fTRUE); a.inv(0x6e, oeq, [6, 2]); a.mr(4); a.b21(0x39, 4, 'ret')
    sget(a, 1, qAEL); a.inv(0x6e, bset, [14, 1, 6])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    c_ov = (16, 3, 5, a.done(), tries(a))

    # ---- rs(Object builder, Object orig): v5 this, v6 builder, v7 originals. GCam's values back ----
    a = A(); a.L('t0')
    a.t21(0x1f, 6, tBLD); a.t21(0x1f, 7, tOA)
    for i, k in enumerate((qAFM, qAEL, qAFR, qAER)):
        a.c4(0, i); a.raw(0x46 | 1 << 8, 7 | 0 << 8); a.b21(0x38, 1, 'sk%d' % i)
        sget(a, 2, k); a.inv(0x6e, bset, [6, 2, 1])
        a.L('sk%d' % i)
    a.c4(0, 1); a.raw(0x46 | 1 << 8, 7 | 0 << 8); a.b21(0x39, 1, 'ret')
    sget(a, 1, fFALSE); sget(a, 2, qAEL); a.inv(0x6e, bset, [6, 2, 1])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    c_rs = (8, 3, 3, a.done(), tries(a))

    # ---- ri(): re-send the repeating viewfinder request with the current overrides: v9 this ----
    a = A(); a.L('t0')
    igo(a, 0, 9, 'rl'); a.b21(0x38, 0, 'ret'); igo(a, 1, 9, 'rw'); a.b21(0x38, 1, 'ret'); igo(a, 2, 9, 'rc'); a.b21(0x38, 2, 'ret')
    igo(a, 3, 9, 'rh'); igo(a, 4, 9, 'ro'); a.b21(0x38, 4, 'ret')
    a.t21(0x1f, 0, tPIC); a.raw(0x54 | 5 << 8 | 0 << 12, fPa)
    a.inv(0x6e, mrs, [9, 5, 4]); a.inv(0x6e, mov, [9, 5, 4])
    a.inv(0x6e, picp, [0]); a.mro(6)
    a.t21(0x1f, 1, tPMW); a.t21(0x1f, 2, tPLL); a.t21(0x1f, 3, tHND)
    a.inv(0x6e, pmwh, [1, 6, 2, 3])
    a.inv(0x71, now, []); a.mrw(6); ipw(a, 6, 9, 'tr')
    a.t21(0x22, 2, tSB); a.inv(0x70, sbi, [2]); app(a, 2, 0, 'X96_136 viewfinder request re-sent, m='); ig(a, 3, 9, 'm'); a.inv(0x6e, sbI, [2, 3])
    app(a, 2, 0, ' aeLock='); ig(a, 3, 9, 'ae'); a.inv(0x6e, sbI, [2, 3])
    a.inv(0x6e, sbt, [2]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.t21(0x22, 2, tSB); a.inv(0x70, sbi, [2]); app(a, 2, 1, 'X96_136 re-send failed: ')
    a.inv(0x6e, sbo, [2, 0]); a.inv(0x6e, sbt, [2]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x000e)
    c_ri = (10, 1, 5, a.done(), tries(a))

    # ---- vf(Object request, Object result): v5 this, v6 CaptureRequest, v7 TotalCaptureResult (every frame) ----
    a = A(); a.L('t0')
    a.inv(0x71, rr, []); a.mr(0); a.b21(0x38, 0, 'ret')
    a.t21(0x1f, 6, tCRQ); a.t21(0x1f, 7, tCRS)
    sget(a, 0, qINT); a.inv(0x6e, qget, [6, 0]); a.mro(1); a.iof(2, 1, tINT); a.b21(0x38, 2, 'ret')
    a.t21(0x1f, 1, tINT); a.inv(0x6e, ivl, [1]); a.mr(1)
    a.c4(2, 1); a.b22(0x32, 1, 2, 'iok'); a.c4(2, 5); a.b22(0x33, 1, 2, 'ret')
    a.L('iok'); ip(a, 1, 5, 'ci'); ig(a,0,5,'dbg154'); a.b21(0x38,0,'traceoff154'); a.inv(0x71,trace152,[6,7]); a.L('traceoff154')
    def geti(obj, mget_, key, fld, lab, req=False):
        sget(a, 0, key); a.inv(0x6e, mget_, [obj, 0]); a.mro(1); a.c4(2, -1); a.iof(3, 1, tINT)
        a.b21(0x38, 3, 'ret' if req else lab); a.t21(0x1f, 1, tINT); a.inv(0x6e, ivl, [1]); a.mr(2)
        a.L(lab); ip(a, 2, 5, fld)
    geti(6, qget, qAFM, 'ca', 'g0')
    geti(7, rget, rAFS, 'cf', 'g1')
    geti(7, rget, rAES, 'ce', 'g2')
    geti(7, rget, rISO, 'cs', 'g3', req=True)
    sget(a, 0, rET); a.inv(0x6e, rget, [7, 0]); a.mro(1); a.iof(3, 1, tLNG); a.b21(0x38, 3, 'ret')
    a.t21(0x1f, 1, tLNG); a.inv(0x6e, llv, [1]); a.mrw(2); ipw(a, 2, 5, 'cx')
    sget(a, 0, rFD); a.inv(0x6e, rget, [7, 0]); a.mro(1); a.raw(0x15 | 2 << 8, 0xbf80); a.iof(3, 1, tFLT); a.b21(0x38, 3, 'g4')
    a.t21(0x1f, 1, tFLT); a.inv(0x6e, fvl, [1]); a.mr(2)
    a.L('g4'); ip(a, 2, 5, 'cd')
    a.inv(0x6e, msm, [5])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    c_vf = (8, 3, 4, a.done(), tries(a))

    # ---- sm(): state machine + log. regs 24, this v23 -> v15. v1 af, v2 ae, v3 fd (F), v4:v5 et (ns), v6 iso,
    #      v7 req AF mode, v8:v9 now, v10 m, v11 changed, v12 message; v13 / v14 / v0 temps; v16..v21 wide temps ----
    a = A()
    a.raw(0x08 | 15 << 8, 23)                    # move-object/from16 v15, v23 (this)
    a.L('t0')
    ig(a, 1, 15, 'cf'); ig(a, 2, 15, 'ce'); ig(a, 3, 15, 'cd'); igw(a, 4, 15, 'cx'); ig(a, 6, 15, 'cs'); ig(a, 7, 15, 'ca')
    a.inv(0x71, now, []); a.mrw(8); ig(a, 10, 15, 'm'); a.c4(11, 0); a.c4(12, 0)
    def elapsed(fld):                             # v16:v17 = now - fld
        igw(a, 13, 15, fld); a.raw(0x9c | 16 << 8, 8 | 13 << 8)
    def cw(r, v):                                 # const-wide into v r (16 or 32 bit literal)
        if -32768 <= v < 32768: a.raw(0x16 | r << 8, v & 0xffff)
        else: a.raw(0x17 | r << 8, v & 0xffff, (v >> 16) & 0xffff)
    def cmpw(x, y): a.raw(0x31 | 13 << 8, x | y << 8)     # v13 = cmp-long vx, vy
    # dark gate
    a.b21(0x39, 10, 'indk')
    elapsed('tt'); cw(18, 2000); cmpw(16, 18); a.b21(0x3d, 13, 'gx')
    cw(18, 30000000); cmpw(4, 18); a.b21(0x3a, 13, 'gx')
    a.c16(13, 1600); a.b22(0x34, 6, 13, 'gx')
    a.c4(10, 1); a.c4(14, 0); ip(a, 14, 15, 'st'); a.c4(11, 1); a.cs(12, S('dark on: continuous-video AF, centre AF / AE regions')); a.go('gx')
    a.L('indk')
    ig(a, 14, 15, 'ae'); a.b21(0x39, 14, 'gx')
    cw(18, 16000000); cmpw(4, 18); a.b21(0x3a, 13, 'dko')
    a.c16(13, 640); a.b22(0x35, 6, 13, 'gx')
    a.L('dko'); a.c4(10, 0); a.c4(14, 0); ip(a, 14, 15, 'st'); a.c4(11, 1); a.cs(12, S('dark off: GCam AF / AE')); a.go('sm2')
    a.L('gx')
    a.c4(13, 1); a.b22(0x33, 10, 13, 'm2')
    ig(a, 14, 15, 'st')
    a.c4(13, 2); a.b22(0x32, 1, 13, 'afok'); a.c4(13, 4); a.b22(0x33, 1, 13, 'nst')
    a.L('afok'); a.c4(13, 1); a.b22(0x32, 2, 13, 'nst'); a.c4(13, 5); a.b22(0x32, 2, 13, 'nst')
    a.raw(0xd8 | 14 << 8, 14 | 1 << 8); a.go('stc')
    a.L('nst'); a.c4(14, 0)
    a.L('stc'); ip(a, 14, 15, 'st')
    a.c16(13, STN); a.b22(0x34, 14, 13, 'sm2')
    a.c4(10, 2); a.c4(11, 1); a.cs(12, S('hold: AF AUTO (lens stays, no rescan) + AE lock'))
    ipw(a, 8, 15, 'th'); ipw(a, 8, 15, 'ta'); a.c4(14, 1); ip(a, 14, 15, 'ae'); a.go('sm2')
    a.L('m2')
    a.c4(13, 2); a.b22(0x33, 10, 13, 'sm2')
    ig(a, 14, 15, 'ae'); a.b21(0x38, 14, 'nael')
    elapsed('ta'); cw(18, AELMS); cmpw(16, 18); a.b21(0x3d, 13, 'nael')
    a.c4(14, 0); ip(a, 14, 15, 'ae'); a.c4(11, 1); a.cs(12, S('AE lock released (AF still held)'))
    a.L('nael')
    elapsed('th'); cw(18, HOLDMS); cmpw(16, 18); a.b21(0x3d, 13, 'sm2')
    a.c4(10, 1); a.c4(14, 0); ip(a, 14, 15, 'st'); ip(a, 14, 15, 'ae'); a.c4(11, 1); a.cs(12, S('hold expired -> continuous-video AF'))
    a.L('sm2')
    ip(a, 10, 15, 'm')
    # self-heal: m != 0, GCam's AF mode continuous, but this frame's request lacks our AF mode -> re-send (1 / s)
    if HOLD:
        a.b21(0x39, 11, 'lgc'); a.b21(0x38, 10, 'lgc')
        elapsed('tr'); cw(18, 1000); cmpw(16, 18); a.b21(0x3d, 13, 'lgc')
        igo(a, 13, 15, 'ro'); a.b21(0x38, 13, 'lgc'); a.t21(0x1f, 13, tOA); a.c4(14, 0); a.raw(0x46 | 13 << 8, 13 | 14 << 8)
        a.iof(14, 13, tINT); a.b21(0x38, 14, 'lgc'); a.t21(0x1f, 13, tINT); a.inv(0x6e, ivl, [13]); a.mr(13)
        a.c4(14, 3); a.b22(0x32, 13, 14, 'hou'); a.c4(14, 4); a.b22(0x33, 13, 14, 'lgc')
        a.L('hou'); a.c4(14, 3); a.c4(13, 2); a.b22(0x33, 10, 13, 'hcx'); a.c4(14, 1)
        a.L('hcx'); a.b22(0x32, 7, 14, 'lgc')
        a.c4(11, 1); a.cs(12, S('override missing in the viewfinder request -> re-sent'))
    a.L('lgc')
    # log decision
    a.b21(0x39, 11, 'dolog')
    # X96_151: remove bright-scene log suppression only; keep 100 ms/change filter and AF logic.
    a.L('lchk')
    elapsed('tl'); cw(18, 100); cmpw(16, 18); a.b21(0x3a, 13, 'end')
    ig(a, 13, 15, 'la'); a.b22(0x33, 1, 13, 'dolog')
    ig(a, 13, 15, 'le'); a.b22(0x33, 2, 13, 'dolog')
    ig(a, 13, 15, 'li'); a.b22(0x33, 6, 13, 'dolog')
    igw(a, 13, 15, 'lx'); a.raw(0x05 | 18 << 8, 13)                      # v18:v19 = last logged et
    a.raw(0x9c | 16 << 8, 4 | 18 << 8)                                   # v16 = et - last
    cw(20, 0); cmpw(16, 20); a.b21(0x3b, 13, 'epos'); a.raw(0x9c | 16 << 8, 20 | 16 << 8)   # |.|
    a.L('epos'); cw(20, 8); a.raw(0x9d | 16 << 8, 16 | 20 << 8); cmpw(16, 18); a.b21(0x3c, 13, 'dolog')
    ig(a, 13, 15, 'lf'); a.raw(0xa7 | 13 << 8, 3 | 13 << 8); a.c4(14, 0)  # v13 = fd - last fd
    a.raw(0x2d | 0 << 8, 13 | 14 << 8); a.b21(0x3b, 0, 'fpos'); a.raw(0x7f | 13 << 8 | 13 << 12)
    a.L('fpos'); a.c32(14, fbits(0.03)); a.raw(0x2d | 0 << 8, 13 | 14 << 8); a.b21(0x3c, 0, 'dolog')
    a.go('end')
    a.L('dolog')
    ip(a, 1, 15, 'la'); ip(a, 2, 15, 'le'); ip(a, 6, 15, 'li'); ipw(a, 4, 15, 'lx'); ip(a, 3, 15, 'lf'); ipw(a, 8, 15, 'tl')
    a.t21(0x22, 0, tSB); a.inv(0x70, sbi, [0])
    app(a, 0, 13, 'X96_151 AF_VF af='); a.inv(0x6e, sbI, [0, 1]); app(a, 0, 13, ' ae='); a.inv(0x6e, sbI, [0, 2])
    app(a, 0, 13, ' fd='); a.inv(0x6e, sbF, [0, 3])
    cw(18, 1000); a.raw(0x9e | 16 << 8, 4 | 18 << 8); a.raw(0x05 | 13 << 8, 16)   # v13:v14 = et / 1000 (us)
    app(a, 0, 2, ' et='); a.inv(0x6e, sbJ, [0, 13, 14]); app(a, 0, 13, 'us iso='); a.inv(0x6e, sbI, [0, 6])
    app(a, 0, 13, ' afm='); a.inv(0x6e, sbI, [0, 7]); app(a, 0, 13, ' it='); ig(a, 14, 15, 'ci'); a.inv(0x6e, sbI, [0, 14])
    app(a, 0, 13, ' m='); a.inv(0x6e, sbI, [0, 10])
    a.b21(0x38, 12, 'nmsg'); app(a, 0, 13, ' | '); a.inv(0x6e, sbs, [0, 12])
    a.L('nmsg'); a.inv(0x6e, sbt, [0]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('end')
    if HOLD:
        a.b21(0x38, 11, 'ret'); ipw(a, 8, 15, 'tr'); a.inv(0x6e, mri_, [15])    # tr here: a failing re-send is not retried every frame
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    c_sm = (24, 1, 3, a.done(), tries(a))

    g.cls(V, OBJ, 0x1,
          [('<init>', '()V', 0x10001, c_init), ('g', '()' + V, 0x9, c_g), ('rr', '()Z', 0x9, c_rr), ('ee', '(' + OBJ + ')Z', 0x9, c_ee), ('opt152','()I',0x9,c_opt152), ('rot152','()'+STR,0x9,c_rot152), ('req152','('+BLD+OBJ+')V',0x9,c_req152), ('trace152','('+CRQ+CRS+')V',0x9,c_trace152)],
          [('rz', '()V', 0x1, c_rz), ('pv', '(' + OBJ + OBJ + ')V', 0x1, c_pv), ('hw', '(' + OBJ + OBJ + ')V', 0x1, c_hw),
           ('hc', '(' + OBJ + OBJ + ')V', 0x1, c_hc), ('ov', '(' + OBJ + OBJ + ')V', 0x1, c_ov), ('rs', '(' + OBJ + OBJ + ')V', 0x1, c_rs),
           ('ri', '()V', 0x1, c_ri), ('vf', '(' + OBJ + OBJ + ')V', 0x1, c_vf), ('sm', '()V', 0x1, c_sm)],
          [], FI)
    return dict(g=gV, rz=g.M(V, 'rz', '()V'), pv=g.M(V, 'pv', '(' + OBJ + OBJ + ')V'), hw=g.M(V, 'hw', '(' + OBJ + OBJ + ')V'),
                hc=g.M(V, 'hc', '(' + OBJ + OBJ + ')V'), vf=g.M(V, 'vf', '(' + OBJ + OBJ + ')V'),
                tCRQ=tCRQ, tPIC=tPIC, tPMW=tPMW, tPLL=tPLL)
