"""X96_002 helper (classes5.dex), class `acquire` (name already present as a string in classes2 + classes4):
  Runnable.run()  once per process (from LMC/c2a.getC2apiPref): key40 state + RAW sizes of ids 0,1,3,4,5
                  (normal / maximum-resolution maps, pixel array) -> log
  BiFunction.apply(CameraDevice dev, List<OutputConfiguration> outs) (from Lpmz.d / Lpmz.g, session creation):
                  back camera (id "0") only: key40 = 1 (read back), RAW16 8192x6144 ImageReader (25 images,
                  usage 1<<24 as in 8.3) kept in System properties 'X96R', its OutputConfiguration appended; returns
                  the new list. Any failure: original list.
  OnImageAvailableListener.onImageAvailable(reader): log width x height + timestamp, close.
Log: logcat X96 + Download/x96.txt."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dexgen_base import DexGen, A
import vf_gen

def build():
    g = DexGen()
    OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; SB = 'Ljava/lang/StringBuilder;'; CLS = 'Ljava/lang/Class;'
    MTH = 'Ljava/lang/reflect/Method;'; INT = 'Ljava/lang/Integer;'; MAP = 'Ljava/util/Map;'; LST = 'Ljava/util/List;'
    AL = 'Ljava/util/ArrayList;'; COL = 'Ljava/util/Collection;'
    FILE = 'Ljava/io/File;'; FW = 'Ljava/io/FileWriter;'; CTX = 'Landroid/content/Context;'
    CM = 'Landroid/hardware/camera2/CameraManager;'; CC = 'Landroid/hardware/camera2/CameraCharacteristics;'
    KEY = 'Landroid/hardware/camera2/CameraCharacteristics$Key;'; SCM = 'Landroid/hardware/camera2/params/StreamConfigurationMap;'
    DEV = 'Landroid/hardware/camera2/CameraDevice;'; IR = 'Landroid/media/ImageReader;'; IMG = 'Landroid/media/Image;'
    OC = 'Landroid/hardware/camera2/params/OutputConfiguration;'; SURF = 'Landroid/view/Surface;'
    OIAL = 'Landroid/media/ImageReader$OnImageAvailableListener;'; HND = 'Landroid/os/Handler;'; LOOP = 'Landroid/os/Looper;'
    ME = 'Lacquire;'
    DFS = int(__import__('os').environ.get('DFS', '2'))   # X96_117: default 2 (purple + green full)      # X96_093: defringe strength (0 = off)
    S = g.S
    sbi = g.M(SB, '<init>', '()V'); sbs = g.M(SB, 'append', '(' + STR + ')' + SB); sbo = g.M(SB, 'append', '(' + OBJ + ')' + SB)
    sbt = g.M(SB, 'toString', '()' + STR); sbj = g.M(SB, 'append', '(J)' + SB); sbI = g.M(SB, 'append', '(I)' + SB)
    fn = g.M(CLS, 'forName', '(' + STR + ')' + CLS); gm = g.M(CLS, 'getMethod', '(' + STR + '[' + CLS + ')' + MTH)
    inv = g.M(MTH, 'invoke', '(' + OBJ + '[' + OBJ + ')' + OBJ)
    ivo = g.M(INT, 'valueOf', '(I)' + INT)
    getp = g.M('Ljava/lang/System;', 'getProperties', '()Ljava/util/Properties;')
    now = g.M('Ljava/lang/System;', 'currentTimeMillis', '()J')
    mget = g.M(MAP, 'get', '(' + OBJ + ')' + OBJ); mput = g.M(MAP, 'put', '(' + OBJ + OBJ + ')' + OBJ)
    sleep = g.M('Ljava/lang/Thread;', 'sleep', '(J)V')
    tTYPE = g.Fd(INT, 'TYPE', CLS)
    pubdir = g.M('Landroid/os/Environment;', 'getExternalStoragePublicDirectory', '(' + STR + ')' + FILE)
    finit = g.M(FILE, '<init>', '(' + FILE + STR + ')V'); fwinit = g.M(FW, '<init>', '(' + FILE + 'Z)V')
    wr = g.M('Ljava/io/Writer;', 'write', '(' + STR + ')V'); wcl = g.M('Ljava/io/Writer;', 'close', '()V')
    logi = g.M('Landroid/util/Log;', 'i', '(' + STR + STR + ')I')
    gss = g.M(CTX, 'getSystemService', '(' + STR + ')' + OBJ)
    gcc = g.M(CM, 'getCameraCharacteristics', '(' + STR + ')' + CC); ccget = g.M(CC, 'get', '(' + KEY + ')' + OBJ)
    gos = g.M(SCM, 'getOutputSizes', '(I)[Landroid/util/Size;')
    ats = g.M('Ljava/util/Arrays;', 'toString', '([' + OBJ + ')' + STR)
    fMAP = g.Fd(CC, 'SCALER_STREAM_CONFIGURATION_MAP', KEY); fMAX = g.Fd(CC, 'SCALER_STREAM_CONFIGURATION_MAP_MAXIMUM_RESOLUTION', KEY)
    fPIX = g.Fd(CC, 'SENSOR_INFO_PIXEL_ARRAY_SIZE', KEY); fPIXM = g.Fd(CC, 'SENSOR_INFO_PIXEL_ARRAY_SIZE_MAXIMUM_RESOLUTION', KEY)
    oinit = g.M(OBJ, '<init>', '()V'); oeq = g.M(OBJ, 'equals', '(' + OBJ + ')Z')
    devid = g.M(DEV, 'getId', '()' + STR)
    irn = g.M(IR, 'newInstance', '(IIIIJ)' + IR); irs = g.M(IR, 'getSurface', '()' + SURF)
    irl = g.M(IR, 'setOnImageAvailableListener', '(' + OIAL + HND + ')V'); iracq = g.M(IR, 'acquireNextImage', '()' + IMG)
    imw = g.M(IMG, 'getWidth', '()I'); imh = g.M(IMG, 'getHeight', '()I'); imts = g.M(IMG, 'getTimestamp', '()J'); imc = g.M(IMG, 'close', '()V')
    ocinit = g.M(OC, '<init>', '(' + SURF + ')V')
    alinit = g.M(AL, '<init>', '(' + COL + ')V'); aladd = g.M(AL, 'add', '(' + OBJ + ')Z'); lsz = g.M(LST, 'size', '()I')
    mainl = g.M(LOOP, 'getMainLooper', '()' + LOOP); hinit = g.M(HND, '<init>', '(' + LOOP + ')V')
    lg = g.M(ME, 'lg', '(' + STR + ')V'); fi = g.M(ME, 'fi', '(' + OBJ + OBJ + ')V'); sz = g.M(ME, 'sz', '(' + SB + STR + ')V'); gate = g.M(ME, 'gate', '()' + OBJ)
    meinit = g.M(ME, '<init>', '()V')
    FLTc = 'Ljava/lang/Float;'; tFLT = g.T(FLTc); fltv = g.M(FLTc, 'floatValue', '()F')
    cFD = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'LENS_FOCUS_DISTANCE', 'Landroid/hardware/camera2/CaptureResult$Key;')
    msq = g.M('Ljava/lang/Math;', 'sqrt', '(D)D')
    tFARR = g.T('[F')
    CCB = 'Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;'; CCC = 'LX96C;'; tCC = g.T(CCC)
    ccinit = g.M(CCC, '<init>', '()V')
    tIARR = g.T('[I')
    PRc = 'Landroid/util/Pair;'; tPRc = g.T(PRc); tPRA = g.T('[' + PRc); DBL = 'Ljava/lang/Double;'; tDBL = g.T(DBL)
    fPF = g.Fd(PRc, 'first', 'Ljava/lang/Object;'); fPS = g.Fd(PRc, 'second', 'Ljava/lang/Object;')
    dblv = g.M(DBL, 'doubleValue', '()D'); dblo = g.M(DBL, 'valueOf', '(D)' + DBL)
    pairi = g.M(PRc, '<init>', '(Ljava/lang/Object;Ljava/lang/Object;)V')
    # X96_017: libtbin pre-merge (TemporalBinning$N natives, same JNI names as 8.3), worker Runnable, frame wrapper
    BB = 'Ljava/nio/ByteBuffer;'; NCL = 'LTemporalBinning$N;'; WCL = 'LTemporalBinning$W;'; FCL = 'LX96F;'; PCL = 'LX96P;'; RCL = 'LX96R;'; QCL = 'LX96Q;'
    tBB = g.T(BB); tW = g.T(WCL); tF = g.T(FCL); tP = g.T(PCL); tR = g.T(RCL); tQ = g.T(QCL); THR = 'Ljava/lang/Thread;'; tTHR = g.T(THR); tTHRA = g.T('[' + THR)
    n_n = g.M(NCL, 'n', '(II)V'); n_p = g.M(NCL, 'p', '(' + BB + 'I)I'); n_q = g.M(NCL, 'q', '(' + BB + 'III' + BB + ')I')
    n_a = g.M(NCL, 'a', '()' + BB); n_r = g.M(NCL, 'r', '(' + BB + ')I'); n_w = g.M(NCL, 'w', '()V'); n_f = g.M(NCL, 'f', '()I')
    n_s = g.M(NCL, 's', '()' + STR); n_k = g.M(NCL, 'k', '(' + BB + 'III)I')
    winit = g.M(WCL, '<init>', '()V'); finit2 = g.M(FCL, '<init>', '(Lpng;' + BB + ')V'); pinit = g.M(PCL, '<init>', '(' + BB + ')V'); qinit = g.M(QCL, '<init>', '(' + BB + ')V'); rinit2 = g.M(RCL, '<init>', '(Lpng;' + BB + ')V')
    thi = g.M(THR, '<init>', '(Ljava/lang/Runnable;)V'); ths = g.M(THR, 'start', '()V'); thj = g.M(THR, 'join', '()V')
    PRV = 'Lprv;'; tPLV = g.T(PRV); prwg = g.M('Lprw;', 'g', '()Ljava/util/List;'); lget = g.M(LST, 'get', '(I)' + OBJ)
    prvb = g.M(PRV, 'getBuffer', '()' + BB); prvr = g.M(PRV, 'getRowStride', '()I')
    PLN = 'Landroid/media/Image$Plane;'; imgp = g.M(IMG, 'getPlanes', '()[' + PLN); plb = g.M(PLN, 'getBuffer', '()' + BB)
    plr = g.M(PLN, 'getRowStride', '()I'); mrem = g.M(MAP, 'remove', '(' + OBJ + ')' + OBJ)
    mgm = g.M(ME, 'mg', '(' + OBJ + ')' + OBJ)
    fFk_h = g.Fd(FCL, 'k', 'I'); pngcl = g.M('Lpng;', 'close', '()V')
    PRO = 'Lpro;'; tPRO = g.T(PRO); CRK = 'Landroid/hardware/camera2/CaptureResult$Key;'
    proa = g.M(PRO, 'a', '(' + CRK + ')Ljava/lang/Object;')
    cET = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_EXPOSURE_TIME', CRK)
    cISO = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_SENSITIVITY', CRK)
    cAEM = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'CONTROL_AE_MODE', CRK)  # X96_143: manual shutter detection
    cCROP = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'SCALER_CROP_REGION', CRK)
    cAER = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'CONTROL_AE_REGIONS', CRK)
    cAES = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'CONTROL_AE_STATE', CRK)
    QK = 'Landroid/hardware/camera2/CaptureRequest$Key;'
    qAE = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'CONTROL_AE_MODE', QK)
    qET = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'SENSOR_EXPOSURE_TIME', QK)
    qFD = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'SENSOR_FRAME_DURATION', QK)  # X96_144 manual long SS
    qISO = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'SENSOR_SENSITIVITY', QK)
    qAFM = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'CONTROL_AF_MODE', QK); qLFD = g.Fd('Landroid/hardware/camera2/CaptureRequest;', 'LENS_FOCUS_DISTANCE', QK)
    SMc = 'Lcom/google/googlex/gcam/StaticMetadata;'; PRc = 'Lcom/google/googlex/gcam/PixelRect;'
    PRVc = 'Lcom/google/googlex/gcam/PixelRectVector;'; PNU = 'Lpnu;'
    tSM = g.T(SMc); tPR = g.T(PRc); tPRV = g.T(PRVc); tPNU = g.T(PNU)
    pnuj = g.M(PNU, 'j', '()Lpnx;')
    smq = g.M(SMc, 'q', '(I)V'); smp = g.M(SMc, 'p', '(I)V'); sml = g.M(SMc, 'l', '(I)V'); smk = g.M(SMc, 'k', '(I)V')
    smi = g.M(SMc, 'i', '(' + PRc + ')V'); pri = g.M(PRc, '<init>', '()V')
    pr_i = g.M(PRc, 'i', '(I)V'); pr_j = g.M(PRc, 'j', '(I)V'); pr_k = g.M(PRc, 'k', '(I)V'); pr_l = g.M(PRc, 'l', '(I)V')
    prvi = g.M(PRVc, '<init>', '()V'); fSMa = g.Fd(SMc, 'a', 'J'); fPRVa = g.Fd(PRVc, 'a', 'J')
    obrs = g.M('Lcom/google/googlex/gcam/GcamModuleJNI;', 'StaticMetadata_optically_black_regions_set', '(J' + SMc + 'J' + PRVc + ')V')
    SIZE = 'Landroid/util/Size;'; RECT = 'Landroid/graphics/Rect;'; tSIZE = g.T(SIZE); tRECT = g.T(RECT)
    szw = g.M(SIZE, 'getWidth', '()I'); szh = g.M(SIZE, 'getHeight', '()I'); szi = g.M(SIZE, '<init>', '(II)V')
    rcw = g.M(RECT, 'width', '()I'); rch = g.M(RECT, 'height', '()I'); rci = g.M(RECT, '<init>', '(IIII)V')
    ots = g.M(OBJ, 'toString', '()' + STR); scont = g.M(STR, 'contains', '(Ljava/lang/CharSequence;)Z')
    curt = g.M('Ljava/lang/Thread;', 'currentThread', '()Ljava/lang/Thread;')
    gst = g.M('Ljava/lang/Thread;', 'getStackTrace', '()[Ljava/lang/StackTraceElement;')
    CF = 'Landroid/hardware/camera2/CaptureFailure;'; tCF = g.T(CF)
    cfr = g.M(CF, 'getReason', '()I'); cfw = g.M(CF, 'wasImageCaptured', '()Z'); cff = g.M(CF, 'getFrameNumber', '()J')
    sbz = g.M(SB, 'append', '(Z)' + SB); ivl = g.M(INT, 'intValue', '()I')
    SES = 'Landroid/hardware/camera2/CameraCaptureSession;'; BLD = 'Landroid/hardware/camera2/CaptureRequest$Builder;'
    CRQ = 'Landroid/hardware/camera2/CaptureRequest;'; FLD = 'Ljava/lang/reflect/Field;'; CB = 'Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;'
    tSES = g.T(SES); tBLD = g.T(BLD); tIR = g.T(IR); tINT2 = g.T(INT); tCRQ = g.T(CRQ)
    sesdev = g.M(SES, 'getDevice', '()' + DEV); sescap = g.M(SES, 'capture', '(' + CRQ + CB + HND + ')I')
    bset = g.M(BLD, 'set', '(Landroid/hardware/camera2/CaptureRequest$Key;' + OBJ + ')V'); bget = g.M(BLD, 'get', '(Landroid/hardware/camera2/CaptureRequest$Key;)' + OBJ)
    badd = g.M(BLD, 'addTarget', '(' + SURF + ')V'); bbuild = g.M(BLD, 'build', '()' + CRQ)
    dcr = g.M(DEV, 'createCaptureRequest', '(I)' + BLD)
    gcl = g.M(OBJ, 'getClass', '()' + CLS); gdf = g.M(CLS, 'getDeclaredFields', '()[' + FLD)
    fsa = g.M(FLD, 'setAccessible', '(Z)V'); fget = g.M(FLD, 'get', '(' + OBJ + ')' + OBJ)
    fINTENT = g.Fd(CRQ, 'CONTROL_CAPTURE_INTENT', 'Landroid/hardware/camera2/CaptureRequest$Key;')
    CLQ = 'Ljava/util/concurrent/ConcurrentLinkedQueue;'; PNG = 'Lpng;'; PRW = 'Lprw;'; HT = 'Landroid/os/HandlerThread;'
    LNG = 'Ljava/lang/Long;'
    tCLQ = g.T(CLQ); tPNG = g.T(PNG); tPRW = g.T(PRW); tHT = g.T(HT); tLNG = g.T(LNG)
    clqi = g.M(CLQ, '<init>', '()V'); clqo = g.M(CLQ, 'offer', '(' + OBJ + ')Z'); clqp = g.M(CLQ, 'poll', '()' + OBJ)
    clqs = g.M(CLQ, 'size', '()I')
    pngi = g.M(PNG, '<init>', '(' + IMG + ')V'); prwc = g.M(PRW, 'close', '()V'); pngc = g.M(PNG, 'close', '()V')
    hti = g.M(HT, '<init>', '(' + STR + ')V'); hts = g.M(HT, 'start', '()V'); htl = g.M(HT, 'getLooper', '()' + LOOP)
    lvo = g.M(LNG, 'valueOf', '(J)' + LNG); llv = g.M(LNG, 'longValue', '()J')
    PIC = 'Lpic;'; RKEY = 'Landroid/hardware/camera2/CaptureRequest$Key;'
    tPIC = g.T(PIC); tKEY = g.T(RKEY); tINTc = g.T(INT)
    kinit = g.M(RKEY, '<init>', '(' + STR + CLS + ')V'); picq = g.M(PIC, 'q', '(' + RKEY + OBJ + ')V')
    VKEYS = [('vivo.control.ai_highresolution', 1), ('vivo.control.ultra_highresolution', 0), ('vivo.control.is_ProRaw_on', 2),
             ('vivo.control.echo.mode', 2), ('vivo.control.scenery.subfunction', 5), ('vivo.control.session.uiSwitch_state', 2)]
    tSB, tFILE, tFW, tCLSA, tOA, tCTX, tCM, tSCM, tDEV, tCOL, tAL, tOC, tHND, tME, tLST = (g.T(x) for x in (
        SB, FILE, FW, '[' + CLS, '[' + OBJ, CTX, CM, SCM, DEV, COL, AL, OC, HND, ME, LST))

    CHM = 'Ljava/util/concurrent/ConcurrentHashMap;'; tCHM = g.T(CHM)
    fCM = g.Fd(CCC, 'meta', CHM); fMM = g.Fd(CCC, 'mapping', CHM)
    tPair148 = g.T('Landroid/util/Pair;'); P148 = 'Landroid/util/Pair;'
    # X96_153: full CaptureResult belongs to the same callback/generation as ET/ISO.
    T153='Landroid/hardware/camera2/TotalCaptureResult;'; C153='Landroid/hardware/camera2/CaptureResult;'; M153='LX96Meta153;'
    tT153=g.T(T153); tM153=g.T(M153); fFull153=g.Fd(CCC,'full153',CHM)
    get153=g.M(C153,'get','('+CRK+')'+OBJ)
    wrap153=g.M(ME,'wrap153','('+PRO+PRW+')'+PRO)

    cTS148 = g.Fd('Landroid/hardware/camera2/CaptureResult;', 'SENSOR_TIMESTAMP', CRK)
    map148 = g.M(ME, 'map148', '(' + PRW + PNG + ')V')
    lookup148 = g.M(ME, 'lookup148', '(' + PRO + ')' + P148)
    def app(a, sb, t, s): a.cs(t, S(s)); a.inv(0x6e, sbs, [sb, t])
    RC = [0]
    flag154 = g.M(ME, 'flag154', '('+STR+')Z')
    LIFT154 = 'LX96Lift154;'
    VX = vf_gen.add(g, ME, lg)   # X96_136: dark-scene viewfinder AF / AE hold (class X96V)
    def rear(a, idr, tmp, fail):
        RC[0] += 1; ok = 'rok%d' % RC[0]
        for cid in ('3', '4', '5', '9'):   # X96_081: 9 = repeated tele (teleconverter button)
            a.cs(tmp, S(cid)); a.inv(0x6e, oeq, [tmp, idr]); a.mr(tmp); a.b21(0x39, tmp, ok)
        a.go(fail); a.L(ok)

    # ---- lg(String s): v5 = s ----
    a = A()
    # X96_173: default quiet log, opt-in full diagnostics (cached per process).
    # Preserve every capture/result/error line other than these known preview traces.
    a.L('t0')
    for prefix in ('X96 zsl exposure ', 'X96 raw | ', 'X96_151 AF_VF ', 'X96_152 AF_REQ ', 'X96_152 AF_FRAME ', 'X96_076 libpatch lens='):
        a.cs(0,S(prefix)); a.inv(0x6e,g.M(STR,'startsWith','('+STR+')Z'),[5,0]); a.mr(0); a.b21(0x39,0,'verbose173')
    a.go('emit173')
    a.L('verbose173'); a.cs(0,S('x96_verbose_log.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'t1')
    a.L('emit173'); a.cs(0,S('X96')); a.inv(0x71,logi,[0,5])
    a.cs(0,S('X96 zsl exposure ')); a.inv(0x6e,g.M(STR,'startsWith','('+STR+')Z'),[5,0]); a.mr(0); a.b21(0x38,0,'full161')
    a.cs(0,S('x96_lean_log.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'t1')
    a.L('full161')
    a.cs(0, S('Download')); a.inv(0x71, pubdir, [0]); a.mro(0)
    a.t21(0x22, 1, tFILE); a.cs(2, S('x96.txt')); a.inv(0x70, finit, [1, 0, 2])
    a.t21(0x22, 0, tFW); a.c4(2, 1); a.inv(0x70, fwinit, [0, 1, 2])
    a.t21(0x22, 1, tSB); a.inv(0x70, sbi, [1])
    a.inv(0x71, now, []); a.mrw(2); a.inv(0x6e, sbj, [1, 2, 3])
    a.cs(2, S(' ')); a.inv(0x6e, sbs, [1, 2]); a.inv(0x6e, sbs, [1, 5])
    a.cs(2, S('\n')); a.inv(0x6e, sbs, [1, 2])
    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x6e, wr, [0, 1]); a.inv(0x6e, wcl, [0])
    a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_lg = (6, 1, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- X96_076 on(): true when the Resolution toggle (pref_capture_resolution) is on 50 MP; never throws ----
    a = A()
    a.L('t0')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.t21(0x1f, 0, tCTX)
    a.inv(0x71, g.M('Landroid/preference/PreferenceManager;', 'getDefaultSharedPreferences', '(' + CTX + ')Landroid/content/SharedPreferences;'), [0]); a.mro(0)
    a.cs(1, S('pref_capture_resolution')); a.cs(2, S('0'))
    a.inv(0x72, g.M('Landroid/content/SharedPreferences;', 'getString', '(' + STR + STR + ')' + STR), [0, 1, 2]); a.mro(0)
    a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.raw(0x0f | 1 << 8)
    a.L('t1')
    a.L('h'); a.c4(1, 0); a.raw(0x0f | 1 << 8)
    w = a.done(); code_pf = (4, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # X96_139: compare physical RAW50 timestamp to the GCam ZSL frame it replaces.
    # This guard is invoked for both queue and spare replacements and returns true
    # for HDR+e, ER or SR. Delayed GCam ZSL buffers can be much older than the RAW50
    # burst: reject ONLY when physical RAW50 is >500 ms older than the original.
    zf = g.M(ME, 'zf', '(' + PNG + PRW + ')Z')

    # ---- X96_076 he(): HDR+ mode = Enhanced (pref_camera_hdr_plus_key "on"; "auto" = HDR+ On / ZSL); never throws ----
    a = A()
    a.L('t0')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.t21(0x1f, 0, tCTX)
    a.inv(0x71, g.M('Landroid/preference/PreferenceManager;', 'getDefaultSharedPreferences', '(' + CTX + ')Landroid/content/SharedPreferences;'), [0]); a.mro(0)
    a.cs(1, S('pref_camera_hdr_plus_key')); a.cs(2, S('auto'))
    a.inv(0x72, g.M('Landroid/content/SharedPreferences;', 'getString', '(' + STR + STR + ')' + STR), [0, 1, 2]); a.mro(0)
    a.cs(1, S('on')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.raw(0x0f | 1 << 8)
    a.L('t1')
    a.L('h'); a.c4(1, 0); a.raw(0x0f | 1 << 8)
    w = a.done(); code_he = (4, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- X96_076 on(): effective mode. Once the static metadata was decided (X96RES "1"/"0", set at camera
    #      characteristics time, cached by GCam for the whole process) it follows that, not the live toggle ----
    pf = g.M(ME, 'pf', '()Z')
    a = A()
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96RES')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'np')
    a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.raw(0x0f | 1 << 8)
    a.L('np'); a.inv(0x71, pf, []); a.mr(1); a.raw(0x0f | 1 << 8)
    code_on = (2, 0, 3, a.done())

    # ---- X96_139 zf(PNG physical, PRW original): GR ZSL freshness only ----
    # v10=physical PNG, v11=original GCam PRW; 64-bit timestamps in v2/3, v4/5.
    # If origTS - physicalTS > 500,000,000 ns the physical frame is from an earlier
    # scene/shot. Never reject frames captured later than the buffered GCam original.
    # Other modes return true without inspecting timestamps.
    a = A()
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(0); a.b21(0x39, 0, 'good')
    a.cs(0, S('quick_save')); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I'), [0]); a.mr(0)
    a.c4(1, 2); a.b22(0x35, 0, 1, 'ck'); a.go('good')   # X96_217: GR3 and GR1
    a.L('ck')
    a.inv(0x6e, g.M(PNG, 'd', '()J'), [10]); a.mrw(2)
    a.inv(0x72, g.M(PRW, 'd', '()J'), [11]); a.mrw(4)   # X96_139F: prw is an interface
    a.raw(0x9c | 6 << 8, 4 | 2 << 8)     # sub-long v6,v4,v2 => age ns
    a.raw(0x18 | 8 << 8, 0x6500, 0x1dcd, 0, 0)  # const-wide v8,500_000_000
    a.raw(0x31, 6 | 8 << 8)              # cmp-long v0,v6,v8
    a.b21(0x3c, 0, 'bad')               # if-gtz v0 (age >500ms) -> reject
    a.L('good'); a.c4(0, 1); a.raw(0x0f)  # return true
    a.L('bad')
    a.t21(0x22, 8, tSB); a.inv(0x70, sbi, [8])
    app(a, 8, 9, 'X96_139 GR ZSL DROP stale RAW50 origTS='); a.inv(0x6e, sbj, [8, 4, 5])
    app(a, 8, 9, ' physicalTS='); a.inv(0x6e, sbj, [8, 2, 3])
    app(a, 8, 9, ' staleNs='); a.inv(0x6e, sbj, [8, 6, 7])
    a.inv(0x6e, sbt, [8]); a.mro(9); a.inv(0x71, lg, [9])
    a.c4(0, 0); a.raw(0x0f)
    code_zf = (12, 2, 3, a.done())

    # ---- X96_076 rst(): relaunch the camera app (launch intent, NEW_TASK|CLEAR_TASK) and kill this process, so GCam
    #      re-reads the camera characteristics with the new Resolution; never throws ----
    PMc = 'Landroid/content/pm/PackageManager;'; INTc = 'Landroid/content/Intent;'
    a = A()
    a.L('t0')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.t21(0x1f, 0, tCTX)
    # X96_076: the toggle was saved with apply() (async disk write): flush it with a synchronous commit (waits for the
    #   queued write) before this process is killed, else the restarted app reads the old Resolution again
    a.inv(0x71, g.M('Landroid/preference/PreferenceManager;', 'getDefaultSharedPreferences', '(' + CTX + ')' + 'Landroid/content/SharedPreferences;'), [0]); a.mro(1)
    a.inv(0x72, g.M('Landroid/content/SharedPreferences;', 'edit', '()' + 'Landroid/content/SharedPreferences$Editor;'), [1]); a.mro(1)
    a.inv(0x72, g.M('Landroid/content/SharedPreferences$Editor;', 'commit', '()Z'), [1])
    a.c16(2, 300); a.raw(0x81 | 2 << 8 | 2 << 12); a.inv(0x71, sleep, [2, 3])
    a.inv(0x6e, g.M(CTX, 'getPackageManager', '()' + PMc), [0]); a.mro(1)
    a.inv(0x6e, g.M(CTX, 'getPackageName', '()' + STR), [0]); a.mro(2)
    a.inv(0x6e, g.M(PMc, 'getLaunchIntentForPackage', '(' + STR + ')' + INTc), [1, 2]); a.mro(1); a.b21(0x38, 1, 'x')
    a.raw(0x14 | 2 << 8, 0x8000, 0x1000)                                   # const v2, 0x10008000
    a.inv(0x6e, g.M(INTc, 'addFlags', '(I)' + INTc), [1, 2])
    a.inv(0x6e, g.M(CTX, 'startActivity', '(' + INTc + ')V'), [0, 1])
    a.inv(0x71, g.M('Landroid/os/Process;', 'myPid', '()I'), []); a.mr(2)
    a.inv(0x71, g.M('Landroid/os/Process;', 'killProcess', '(I)V'), [2])
    a.L('t1')
    a.L('x'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_rst = (4, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- sz(StringBuilder sb, String id): v12 = sb, v13 = id; never throws ----
    a = A()
    app(a, 12, 9, ' | id='); a.inv(0x6e, sbs, [12, 13])
    a.L('t0')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.t21(0x1f, 0, tCTX)
    a.cs(1, S('camera')); a.inv(0x6e, gss, [0, 1]); a.mro(0); a.t21(0x1f, 0, tCM)
    a.inv(0x6e, gcc, [0, 13]); a.mro(5)
    a.raw(0x62 | 6 << 8, fMAP); a.inv(0x6e, ccget, [5, 6]); a.mro(6); a.b21(0x38, 6, 'nomap'); a.t21(0x1f, 6, tSCM)
    a.c16(7, 32); a.inv(0x6e, gos, [6, 7]); a.mro(8); a.inv(0x71, ats, [8]); a.mro(8)
    app(a, 12, 9, ' raw='); a.inv(0x6e, sbs, [12, 8])
    a.L('nomap')
    a.raw(0x62 | 6 << 8, fMAX); a.inv(0x6e, ccget, [5, 6]); a.mro(6); a.b21(0x38, 6, 'nomax'); a.t21(0x1f, 6, tSCM)
    a.c16(7, 32); a.inv(0x6e, gos, [6, 7]); a.mro(8); a.inv(0x71, ats, [8]); a.mro(8)
    app(a, 12, 9, ' rawmax='); a.inv(0x6e, sbs, [12, 8])
    a.L('nomax')
    a.raw(0x62 | 6 << 8, fPIX); a.inv(0x6e, ccget, [5, 6]); a.mro(6); app(a, 12, 9, ' pix='); a.inv(0x6e, sbo, [12, 6])
    a.raw(0x62 | 6 << 8, fPIXM); a.inv(0x6e, ccget, [5, 6]); a.mro(6); app(a, 12, 9, ' pixmax='); a.inv(0x6e, sbo, [12, 6])
    a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d | 6 << 8); app(a, 12, 9, ' EX '); a.inv(0x6e, sbo, [12, 6]); a.raw(0x000e)
    w = a.done(); code_sz = (14, 2, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    def mk_gate(kv):
        # ---- gate(): key40 = 1 (VivoCameraManager setValue/getInfo), read back; returns getInfo(40) or the exception ----
        a = A()
        a.L('t0')
        a.cs(1, S('android.hardware.vivocamera.VivoCameraManager')); a.inv(0x71, fn, [1]); a.mro(3)
        a.c4(4, 0); a.raw(0x23 | 5 << 8 | 4 << 12, tCLSA); a.cs(1, S('getInstance')); a.inv(0x6e, gm, [3, 1, 5]); a.mro(6)
        a.raw(0x23 | 5 << 8 | 4 << 12, tOA); a.c4(7, 0); a.inv(0x6e, inv, [6, 7, 5]); a.mro(6)
        a.c4(10, 0); a.c4(12, 1); a.raw(0x62 | 9 << 8, tTYPE)
        a.c4(4, 1); a.raw(0x23 | 5 << 8 | 4 << 12, tCLSA); a.raw(0x4d | 9 << 8, 5 | 10 << 8)
        a.cs(1, S('getInfo')); a.inv(0x6e, gm, [3, 1, 5]); a.mro(8)
        a.c4(4, 2); a.raw(0x23 | 5 << 8 | 4 << 12, tCLSA); a.raw(0x4d | 9 << 8, 5 | 10 << 8); a.raw(0x4d | 9 << 8, 5 | 12 << 8)
        a.cs(1, S('setValue')); a.inv(0x6e, gm, [3, 1, 5]); a.mro(11)
        a.c4(4, 2); a.raw(0x23 | 5 << 8 | 4 << 12, tOA); a.c16(7, 40); a.inv(0x71, ivo, [7]); a.mro(7)
        a.raw(0x4d | 7 << 8, 5 | 10 << 8); a.c4(2, kv); a.inv(0x71, ivo, [2]); a.mro(7); a.raw(0x4d | 7 << 8, 5 | 12 << 8)   # X96_078: value in v2 (v12 is also array index 1)
        a.inv(0x6e, inv, [11, 6, 5])
        a.c16(2, 200); a.raw(0x81 | 2 << 8 | 2 << 12); a.inv(0x71, sleep, [2, 3])
        a.c4(4, 1); a.raw(0x23 | 5 << 8 | 4 << 12, tOA); a.c16(7, 40); a.inv(0x71, ivo, [7]); a.mro(7)
        a.raw(0x4d | 7 << 8, 5 | 10 << 8); a.inv(0x6e, inv, [8, 6, 5]); a.mro(0)
        a.L('t1'); a.raw(0x0011)
        a.L('h'); a.raw(0x0d | 0 << 8); a.raw(0x0011)
        w = a.done(); return (13, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
    code_gate = mk_gate(1); code_gate0 = mk_gate(0)   # X96_077: key40 0 in 12 MP mode

    # ---- run(): v15 = this. Called at camera open (Lpee.b / Lrbh.z / Lffw.handleMessage entry) and per request
    #      (getC2apiPref): once per process key40 = 1 BEFORE the first openCamera (8.3: the HAL takes the full-size
    #      mode at open), once per process the size probe ----
    a = A()
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('x96g')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x39, 2, 'pr')
    a.inv(0x72, mput, [0, 1, 1])
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(2); a.b21(0x38, 2, 'g12')
    a.inv(0x71, gate, []); a.mro(2); a.go('g50')
    a.L('g12'); a.inv(0x71, g.M(ME, 'gate0', '()' + OBJ), []); a.mro(2)   # X96_077: 12 MP -> key40 0 (stock sensor mode)
    a.L('g50')
    a.t21(0x22, 14, tSB); a.inv(0x70, sbi, [14]); app(a, 14, 1, 'X96_078 gate at first open/request key40=')
    a.inv(0x6e, sbo, [14, 2]); a.inv(0x6e, sbt, [14]); a.mro(2); a.inv(0x71, lg, [2])
    a.inv(0x71, g.M(ME, 'tg', '()V'), [])   # X96_109: file name suffix _9.6-ER / SR / GR at camera open
    a.L('pr')
    a.cs(1, S('x96p')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x39, 2, 'ret')
    a.inv(0x72, mput, [0, 1, 1])
    a.t21(0x22, 14, tSB); a.inv(0x70, sbi, [14]); app(a, 14, 1, 'X96_076 probe')
    for cid in ('3', '4', '5', '9'):
        a.cs(1, S(cid)); a.inv(0x71, sz, [14, 1])
    a.inv(0x6e, sbt, [14]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('ret')
    a.inv(0x71, g.M(ME, 'reg', '()V'), []); a.inv(0x71, g.M(ME, 'chk', '()V'), [])
    a.L('rv'); a.raw(0x000e)
    code_run = (16, 1, 4, a.done())


    # ---- X96_076 chk(): live toggle != static metadata GCam cached -> restart once (from run() and the pref listener) ----
    a = A()
    # X96_076: the Resolution toggle no longer matches the static metadata GCam cached at start -> restart the app once
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96RES')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x38, 2, 'cr')
    a.cs(1, S('X96RST')); a.inv(0x72, mget, [0, 1]); a.mro(3); a.b21(0x39, 3, 'cr')
    a.inv(0x71, g.M(ME, 'pf', '()Z'), []); a.mr(3); a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 2]); a.mr(4); a.b22(0x32, 3, 4, 'cr')
    a.cs(1, S('X96RST')); a.inv(0x72, mput, [0, 1, 1])
    a.cs(1, S('X96_076 Resolution toggled (static metadata was ')); a.t21(0x22, 5, tSB); a.inv(0x70, sbi, [5]); a.inv(0x6e, sbs, [5, 1])
    a.inv(0x6e, sbo, [5, 2]); a.cs(1, S(') -> restarting the camera app')); a.inv(0x6e, sbs, [5, 1])
    a.inv(0x6e, sbt, [5]); a.mro(1); a.inv(0x71, lg, [1])
    a.inv(0x71, g.M(ME, 'rst', '()V'), [])
    a.L('cr'); a.raw(0x000e)
    code_chk = (6, 0, 3, a.done())

    # ---- X96_076 reg(): once per process, listen for SharedPreferences changes (the Resolution toggle) on a strongly
    #      held helper instance (props X96L; prefs keep listeners weakly); never throws ----
    SPc = 'Landroid/content/SharedPreferences;'; SPL = 'Landroid/content/SharedPreferences$OnSharedPreferenceChangeListener;'
    a = A()
    a.L('t0')
    a.inv(0x71, getp, []); a.mro(5); a.cs(1, S('X96L')); a.inv(0x72, mget, [5, 1]); a.mro(2); a.b21(0x39, 2, 'x')
    a.cs(0, S('android.app.ActivityThread')); a.inv(0x71, fn, [0]); a.mro(0)
    a.c4(1, 0); a.raw(0x23 | 2 << 8 | 1 << 12, tCLSA); a.cs(3, S('currentApplication')); a.inv(0x6e, gm, [0, 3, 2]); a.mro(0)
    a.raw(0x23 | 2 << 8 | 1 << 12, tOA); a.c4(3, 0); a.inv(0x6e, inv, [0, 3, 2]); a.mro(0); a.b21(0x38, 0, 'x'); a.t21(0x1f, 0, tCTX)
    a.inv(0x71, g.M('Landroid/preference/PreferenceManager;', 'getDefaultSharedPreferences', '(' + CTX + ')' + SPc), [0]); a.mro(0)
    a.t21(0x22, 4, tME); a.inv(0x70, meinit, [4])
    a.inv(0x72, g.M(SPc, 'registerOnSharedPreferenceChangeListener', '(' + SPL + ')V'), [0, 4])
    a.cs(1, S('X96L')); a.inv(0x72, mput, [5, 1, 4])
    a.cs(1, S('X96_076 Resolution toggle listener registered')); a.inv(0x71, lg, [1])
    a.L('t1')
    a.L('x'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_reg = (6, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- onSharedPreferenceChanged(prefs, key): v1 this, v2 prefs, v3 key -> chk() ----
    a = A(); a.inv(0x71, g.M(ME, 'chk', '()V'), []); a.raw(0x000e); code_spc = (4, 3, 0, a.done())

    # ---- apply(Object dev, Object list): v12 this, v13 dev, v14 list; returns list or new list ----
    a = A()
    # Exact payload metadata join: return original metadata on any miss.
    a.iof(1,13,tPRO); a.b21(0x38,1,'x153normal'); a.iof(1,14,tPRW); a.b21(0x38,1,'x153normal')
    a.t21(0x1f,13,tPRO); a.t21(0x1f,14,tPRW); a.inv(0x71,wrap153,[13,14]); a.mro(1); a.raw(0x11|1<<8)
    a.L('x153normal')
    # X96_144: GCam Pro shutter slider sends its committed shutter ns to
    # Llph.l(J), hooked in classes2.dex. A Long first argument is that value;
    # <=100 ms is GCam's built-in auto/short-exposure boundary.
    a.iof(1, 13, tLNG); a.b21(0x38, 1, 'x144notlong')
    a.inv(0x71, getp, []); a.mro(1)
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2)
    a.raw(0x18 | 4 << 8, 100000000 & 0xffff, (100000000 >> 16) & 0xffff, 0, 0)
    a.raw(0x31 | 6 << 8, 2 | 4 << 8)   # cmp-long selected, 100ms
    a.b21(0x3c, 6, 'x144set')         # if selected >100ms
    a.cs(4, S('X96MANUALNS')); a.inv(0x72, mrem, [1, 4]); a.go('x144sslog')
    a.L('x144set')
    a.cs(4, S('X96MANUALNS')); a.inv(0x72, mput, [1, 4, 13])
    a.L('x144sslog')
    a.t21(0x22, 0, tSB); a.inv(0x70, sbi, [0]); app(a, 0, 4, 'X96_144 UI shutter selected ns=')
    a.inv(0x6e, sbo, [0, 13]); a.inv(0x6e, sbt, [0]); a.mro(0); a.inv(0x71, lg, [0])
    a.raw(0x11 | 14 << 8)
    a.L('x144notlong')
    # X96_142: Main CameraActivity.onStop sets key40=0. No image processing is changed.
    # Keep X96K40 untouched: its last Integer value tells onStart which sensor mode
    # to restore, so background -> foreground without reopening the camera is safe.
    a.cs(1, S('exit')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'x142notexit')
    a.inv(0x71, g.M(ME, 'stopGyro205', '()V'), [])   # X96_205
    a.inv(0x71, g.M(ME, 'gate0', '()' + OBJ), []); a.mro(2)
    a.t21(0x22, 0, tSB); a.inv(0x70, sbi, [0]); app(a, 0, 1, 'X96_142 CameraActivity stopped, key40 reset readback=')
    a.inv(0x6e, sbo, [0, 2]); a.inv(0x6e, sbt, [0]); a.mro(0); a.inv(0x71, lg, [0])
    a.raw(0x11 | 14 << 8)
    a.L('x142notexit')
    # When the *same* activity resumes, re-arm only if its previous opened
    # camera was rear 50MP (X96K40 is Integer 1, not String "1").
    a.cs(1, S('resume')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'x142notresume')
    a.inv(0x71, getp, []); a.mro(1)
    a.cs(2, S('X96K40')); a.inv(0x72, mget, [1, 2]); a.mro(2); a.b21(0x38, 2, 'x142skiprearm')
    a.c4(3, 1); a.inv(0x71, ivo, [3]); a.mro(3)
    a.inv(0x6e, oeq, [3, 2]); a.mr(3); a.b21(0x38, 3, 'x142skiprearm')
    a.inv(0x71, g.M(ME, 'gate', '()' + OBJ), []); a.mro(2)
    a.t21(0x22, 0, tSB); a.inv(0x70, sbi, [0]); app(a, 0, 1, 'X96_142 CameraActivity started, restored rear 50MP key40=')
    a.inv(0x6e, sbo, [0, 2]); a.inv(0x6e, sbt, [0]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('x142skiprearm'); a.inv(0x71, getp, []); a.mro(1); a.cs(2, S('X96CAM')); a.inv(0x72, mget, [1, 2]); a.mro(2); a.t21(0x1f, 2, g.T(STR)); a.inv(0x71, g.M(ME, 'startGyro205', '(' + STR + ')V'), [2])   # X96_205
    a.raw(0x11 | 14 << 8)
    a.L('x142notresume')
    a.t21(0x22, 11, tSB); a.inv(0x70, sbi, [11]); app(a, 11, 0, 'X96 session dev=')
    a.L('t0')
    # X96_162: JPEG metadata trace uses the actual shot object, never global last-shot data.
    a.iof(1,13,g.T('Linl;')); a.b21(0x38,1,'noexif162'); a.iof(1,14,g.T('Lcom/google/android/libraries/camera/exif/ExifInterface;')); a.b21(0x38,1,'noexif162')
    a.t21(0x1f,13,g.T('Linl;')); a.t21(0x1f,14,g.T('Lcom/google/android/libraries/camera/exif/ExifInterface;')); a.inv(0x71,g.M(ME,'exif162','(Linl;Lcom/google/android/libraries/camera/exif/ExifInterface;)V'),[13,14]); a.raw(0x11|14<<8)
    a.L('noexif162')
    # X96_136: viewfinder hooks first, inside the catch-all (onCaptureCompleted runs for every frame): CaptureRequest -> vf (per-frame
    #   result), Lpic -> pv (request builder before build()), Lpmw / Lpll -> hw / hc (setRepeatingRequest). arg1 returned.
    for t_, m_, lab in ((VX['tCRQ'], VX['vf'], 'x136a'), (VX['tPIC'], VX['pv'], 'x136b'), (VX['tPMW'], VX['hw'], 'x136c'), (VX['tPLL'], VX['hc'], 'x136d')):
        a.iof(1, 13, t_); a.b21(0x38, 1, lab); a.inv(0x71, VX['g'], []); a.mro(0); a.inv(0x6e, m_, [0, 13, 14]); a.raw(0x11 | 14 << 8)
        a.L(lab)
    # X96_093: defringe. Lkfz.c / Lkhc.a (GCam's final YuvImage, before the post-process step and the JPEG) call
    #   apply(yuv, yuv) -> df(YuvImage) -> native N.x on the luma / chroma planes.
    YIM = 'Lcom/google/googlex/gcam/YuvImage;'; IIU = 'Lcom/google/googlex/gcam/InterleavedImageU8;'
    if DFS:
        a.iof(1, 13, g.T(YIM)); a.b21(0x38, 1, 'ndf'); a.t21(0x1f, 13, g.T(YIM))
        a.inv(0x71, g.M(ME, 'df', '(' + YIM + ')V'), [13]); a.raw(0x11 | 14 << 8)
        a.L('ndf')
    # X96_121: diagnosis - which final-image callback 9.6 uses (no X96_120 df entry either): hooks call apply("image", img)
    a.cs(1, S('image')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nimg')
    a.iof(1, 14, g.T(IIU)); a.b21(0x38, 1, 'imgq'); a.t21(0x1f, 14, g.T(IIU))
    a.inv(0x71, g.M(ME, 'rg', '(' + IIU + ')V'), [14]); a.raw(0x11 | 14 << 8)   # X96_122: defringe + stretch on the final RGB
    a.L('imgq'); a.raw(0x11 | 14 << 8)
    a.L('nimg')
    # X96_090: "open" (before CameraManager.openCamera in Lpee.b / Lrbh.z; v14 = camera id): key40 follows the camera.
    #   The vivo full-size mode (key40 1) is process-wide; left on, the front sensor opened in it gave pink pictures.
    #   Rear id in 50 MP mode -> key40 1, anything else (front, 12 MP) -> key40 0, before the HAL opens the camera.
    a.cs(1, S('open')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nopn')
    a.iof(1, 14, g.T(STR)); a.b21(0x38, 1, 'opr'); a.t21(0x1f, 14, g.T(STR))
    rear(a, 14, 1, 'op0')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'op0')
    a.inv(0x71, g.M(ME, 'gate', '()' + OBJ), []); a.mro(2); a.go('opl')
    a.L('op0'); a.inv(0x71, g.M(ME, 'gate0', '()' + OBJ), []); a.mro(2)
    a.L('opl'); a.b21(0x38, 2, 'opk'); a.inv(0x71, getp, []); a.mro(3); a.cs(1, S('X96K40')); a.inv(0x72, mput, [3, 1, 2])
    a.L('opk'); a.inv(0x71, g.M(ME, 'startGyro205', '(' + STR + ')V'), [14])   # X96_124 key40 / X96_205 gyro client
    a.inv(0x71, getp, []); a.mro(3); a.cs(1, S('X96CB148')); a.inv(0x72, mrem, [3, 1]); a.cs(1, S('X96CAM')); a.inv(0x72, mput, [3, 1, 14])   # X96_126: camera being opened
    a.inv(0x71, VX['g'], []); a.mro(1); a.inv(0x6e, VX['rz'], [1])   # X96_136: viewfinder hold state reset per camera open
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 1, 'X96_090 open camera '); a.inv(0x6e, sbo, [10, 14])
    app(a, 10, 1, ' -> key40='); a.inv(0x6e, sbo, [10, 2]); a.inv(0x6e, sbt, [10]); a.mro(1); a.inv(0x71, lg, [1])
    a.L('opr'); a.raw(0x11 | 14 << 8)
    a.L('nopn')
    # X96_076: shot EV (AeShotParams.g(F), patched in classes3 to pass (this, Float ev) here): rear cameras get -1.0 EV
    #   on top of GCam's / the slider's value (8.3 night-key level; owner test 2026-11-28: EV -1 = reality). Viewfinder
    #   and shot both follow it. Front camera (X96ID "1") and no session: unchanged. Always returns a Float.
    AESP = 'Lcom/google/googlex/gcam/AeShotParams;'
    a.iof(1, 13, g.T('Lcom/google/googlex/gcam/ShotParams;')); a.b21(0x38, 1, 'nzs')        # X96_088: shot output size
    a.inv(0x71,g.M(ME,'portrait164','('+OBJ+')V'),[14]); a.inv(0x71,g.M(ME,'bento192','('+OBJ+')V'),[13]); a.inv(0x71, g.M(ME, 'zs', '(' + OBJ + ')V'), [13]); a.raw(0x11 | 14 << 8)   # X96_192
    a.L('nzs')
    a.iof(1, 13, g.T(AESP)); a.b21(0x38, 1, 'nae')
    a.iof(8, 14, tFLT); a.b21(0x38, 8, 'aer')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(8); a.b21(0x38, 8, 'aer'); a.go('aer')   # X96_076: no EV offset in HDR+e   # X96_076: EV offset only in 50 MP mode
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ID')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'aer')
    a.cs(6, S('1')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x39, 8, 'aer')
    a.cs(6, S('6')); a.inv(0x6e, oeq, [6, 7]); a.mr(8); a.b21(0x39, 8, 'aer')
    a.t21(0x1f, 14, tFLT); a.inv(0x6e, fltv, [14]); a.mr(8)
    a.raw(0x15 | 9 << 8, 0xbf80); a.raw(0xc6 | 8 << 8 | 9 << 12)                  # + (-1.0f)
    a.inv(0x71, g.M(FLTc, 'valueOf', '(F)' + FLTc), [8]); a.mro(14)
    a.cs(6, S('X96EVL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'aer'); a.inv(0x72, mput, [5, 6, 6])
    a.cs(0, S('X96_076 shot EV -1.0 on the rear cameras (8.3 night-key level), viewfinder and shot')); a.inv(0x71, lg, [0])
    a.L('aer'); a.raw(0x11 | 14 << 8)
    a.L('nae')
    # X96_076: GCam's payload burst plan. Lldp.b entry (dev = FrameRequestVector, frames to capture): X96PSZ = count,
    #   X96PT = now, old plan cleared. Lldp.d after SENSOR_SENSITIVITY (dev = Integer ISO, arg = FrameRequest): first
    #   frame of the burst -> X96PISO = ISO, X96PET = Ltbt.f(FrameRequest.a()) ns (exactly what GCam puts on its request).
    a.iof(1, 13, g.T('Lcom/google/googlex/gcam/FrameRequestVector;')); a.b21(0x38, 1, 'nfrv')
    a.t21(0x1f, 13, g.T('Lcom/google/googlex/gcam/FrameRequestVector;')); a.inv(0x6e, g.M('Lcom/google/googlex/gcam/FrameRequestVector;', 'a', '()J'), [13]); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(2)
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96PSZ')); a.inv(0x72, mput, [5, 6, 2])
    a.inv(0x71, now, []); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(2); a.cs(6, S('X96PT')); a.inv(0x72, mput, [5, 6, 2])
    a.cs(6, S('X96PET')); a.inv(0x72, mrem, [5, 6]); a.cs(6, S('X96PISO')); a.inv(0x72, mrem, [5, 6]); a.cs(6, S('X96P2')); a.inv(0x72, mrem, [5, 6]); a.cs(6, S('X96P2BAD')); a.inv(0x72, mrem, [5, 6])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96_147 PLAN_VECTOR frames=')
    a.cs(6, S('X96PSZ')); a.inv(0x72, mget, [5, 6]); a.mro(2); a.inv(0x6e, sbo, [10, 2]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.raw(0x11 | 14 << 8)
    a.L('nfrv')
    a.iof(1, 13, tINTc); a.b21(0x38, 1, 'npl'); a.iof(1, 14, g.T('Lcom/google/googlex/gcam/FrameRequest;')); a.b21(0x38, 1, 'npl')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96PET')); a.inv(0x72, mget, [5, 6]); a.mro(7)
    a.t21(0x1f, 14, g.T('Lcom/google/googlex/gcam/FrameRequest;')); a.inv(0x6e, g.M('Lcom/google/googlex/gcam/FrameRequest;', 'a', '()F'), [14]); a.mr(2)
    a.inv(0x71, g.M('Ltbt;', 'f', '(F)J'), [2]); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(2)
    a.b21(0x39, 7, 'x147planlog'); a.inv(0x72, mput, [5, 6, 2])
    a.cs(6, S('X96PISO')); a.inv(0x72, mput, [5, 6, 13])
    a.L('x147planlog')
    a.inv(0x71, g.M(ME, 'plan149', '('+OBJ+OBJ+')V'), [2, 13])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96_147 PLAN_FRAME ETns=')
    a.inv(0x6e, sbo, [10, 2]); app(a, 10, 0, ' ISO='); a.inv(0x6e, sbo, [10, 13])
    app(a, 10, 0, ' planTime='); a.cs(6, S('X96PT')); a.inv(0x72, mget, [5, 6]); a.mro(8); a.inv(0x6e, sbo, [10, 8])
    app(a, 10, 0, ' requestIdentity='); a.inv(0x71, g.M('Ljava/lang/System;', 'identityHashCode', '(' + OBJ + ')I'), [14]); a.mr(8); a.inv(0x6e, sbI, [10, 8])
    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('plr'); a.raw(0x11 | 14 << 8)
    a.L('npl')
    # X96_076: FrameMetadata gains (Ltbt.w, dev = the frame's Lpro, arg = float[]{analog, digital}). 50 MP ZSL shot at
    #   GCam's PSL plan (X96ZM): our frame's TET (X96ZET x delivered ISO X96DISO, else X96ZISO) / this ZSL frame's own
    #   TET (exposure x ISO from its result) -> analog x r (if < 1: analog 1, digital x rest). |r - 1| < 3 %: unchanged.
    a.iof(1, 13, tPRO); a.b21(0x38, 1, 'nzp'); a.iof(1, 14, tFARR); a.b21(0x38, 1, 'nzp')
    a.iof(1,13,tM153); a.b21(0x38,1,'legacygain154')  # actual ET/ISO already used: never apply old gain ratio again
    # Read-only trace of native gain inputs used for EXIF investigation.
    a.t21(0x1f,13,tPRO); a.t21(0x1f,14,tFARR)
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,0,'X96_157 EXIF_INPUT rawTS=')
    a.raw(0x62|7<<8,cTS148); a.inv(0x72,proa,[13,7]); a.mro(8); a.inv(0x6e,sbo,[3,8])
    app(a,3,0,' sensorISO='); a.raw(0x62|7<<8,cISO); a.inv(0x72,proa,[13,7]); a.mro(8); a.inv(0x6e,sbo,[3,8])
    app(a,3,0,' sensorET='); a.raw(0x62|7<<8,cET); a.inv(0x72,proa,[13,7]); a.mro(8); a.inv(0x6e,sbo,[3,8])
    app(a,3,0,' postRawBoost='); a.raw(0x62|7<<8,g.Fd(C153,'CONTROL_POST_RAW_SENSITIVITY_BOOST',CRK)); a.inv(0x72,proa,[13,7]); a.mro(8); a.inv(0x6e,sbo,[3,8])
    app(a,3,0,' computedGains='); a.inv(0x71,g.M('Ljava/util/Arrays;','toString','([F)'+STR),[14]); a.mro(8); a.inv(0x6e,sbs,[3,8]); a.inv(0x6e,sbt,[3]); a.mro(0); a.inv(0x71,lg,[0]); a.go('zpr')
    a.L('legacygain154')
    a.t21(0x1f, 13, tPRO); a.inv(0x71, lookup148, [13]); a.mro(10); a.b21(0x38, 10, 'zpr')
    # X96_148: confirmed single-use association original timestamp -> replacement -> actual result.
    a.L('zfr')
    a.t21(0x1f, 13, tPRO)
    a.raw(0x62 | 2 << 8, cET); a.inv(0x72, proa, [13, 2]); a.mro(2); a.b21(0x38, 2, 'zpr')
    a.raw(0x62 | 4 << 8, cISO); a.inv(0x72, proa, [13, 4]); a.mro(4); a.b21(0x38, 4, 'zpr')
    a.t21(0x1f, 2, tLNG); a.inv(0x6e, llv, [2]); a.mrw(2); a.raw(0x86 | 2 << 8 | 2 << 12)              # v2:v3 = frame ET (double)
    a.t21(0x1f, 4, tINTc); a.inv(0x6e, ivl, [4]); a.mr(4); a.raw(0x83 | 6 << 8 | 4 << 12); a.raw(0xcd | 2 << 8 | 6 << 12)   # x ISO
    a.raw(0x54 | 4 << 8 | 10 << 12, g.Fd(P148, 'first', OBJ)); a.t21(0x1f, 4, tLNG)
    a.inv(0x6e, llv, [4]); a.mrw(4); a.raw(0x86 | 4 << 8 | 4 << 12)
    a.raw(0x54 | 6 << 8 | 10 << 12, g.Fd(P148, 'second', OBJ)); a.t21(0x1f, 6, tINTc)
    a.inv(0x6e, ivl, [6]); a.mr(6); a.raw(0x83 | 8 << 8 | 6 << 12); a.raw(0xcd | 4 << 8 | 8 << 12)
    # reject non-positive products (including missing/invalid ET or ISO)
    a.c4(0, 0); a.raw(0x83 | 8 << 8 | 0 << 12); a.raw(0x2f | 0 << 8, 2 | 8 << 8); a.b21(0x3d, 0, 'zpr')
    a.raw(0x2f | 0 << 8, 4 | 8 << 8); a.b21(0x3d, 0, 'zpr')
    a.raw(0xce | 4 << 8 | 2 << 12); a.raw(0x8c | 6 << 8 | 4 << 12)                                      # v6 = r (float)
    a.L('zrc')
    # X96_138: full FrameMetadata provenance (read-only), including ratios near unity.
    a.t21(0x22, 3, tSB); a.inv(0x70, sbi, [3])
    app(a, 3, 0, 'X96_148 FM_MATCH ratio='); a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [3, 6])
    app(a, 3, 0, ' origET='); a.raw(0x62 | 7 << 8, cET); a.inv(0x72, proa, [13, 7]); a.mro(8); a.inv(0x6e, sbo, [3, 8])
    app(a, 3, 0, ' origISO='); a.raw(0x62 | 7 << 8, cISO); a.inv(0x72, proa, [13, 7]); a.mro(8); a.inv(0x6e, sbo, [3, 8])
    app(a, 3, 0, ' rawET='); a.raw(0x54 | 8 << 8 | 10 << 12, g.Fd(P148, 'first', OBJ)); a.inv(0x6e, sbo, [3, 8])
    app(a, 3, 0, ' rawISO='); a.raw(0x54 | 8 << 8 | 10 << 12, g.Fd(P148, 'second', OBJ)); a.inv(0x6e, sbo, [3, 8])
    app(a, 3, 0, ' enhanced='); a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(7); a.inv(0x6e, g.M(SB, 'append', '(Z)' + SB), [3, 7])
    a.inv(0x6e, sbt, [3]); a.mro(0); a.inv(0x71, lg, [0])
    a.raw(0x14 | 7 << 8, 0x51EC, 0x3F78); a.raw(0x2d | 8 << 8, 6 | 7 << 8); a.b21(0x3a, 8, 'zap')     # r < 0.97
    a.raw(0x14 | 7 << 8, 0xD70A, 0x3F83); a.raw(0x2d | 8 << 8, 6 | 7 << 8); a.b21(0x3d, 8, 'gain161done')     # r <= 1.03: keep
    a.L('zap'); a.t21(0x1f, 14, tFARR); a.raw(0x21 | 7 << 8 | 14 << 12); a.c4(8, 2); a.b22(0x34, 7, 8, 'gain161done'); a.inv(0x71, g.M('Ljava/util/Arrays;', 'copyOf', '([FI)[F'), [14, 7]); a.mro(14); a.c4(7, 0); a.raw(0x44 | 8 << 8, 14 | 7 << 8); a.raw(0xc8 | 8 << 8 | 6 << 12)
    a.raw(0x15 | 9 << 8, 0x3f80); a.raw(0x2d | 1 << 8, 8 | 9 << 8); a.b21(0x3a, 1, 'zlo')
    a.raw(0x4b | 8 << 8, 14 | 7 << 8); a.go('zlg')
    a.L('zlo'); a.raw(0x4b | 9 << 8, 14 | 7 << 8); a.c4(7, 1); a.raw(0x44 | 9 << 8, 14 | 7 << 8); a.raw(0xc8 | 9 << 8 | 8 << 12)
    a.raw(0x4b | 9 << 8, 14 | 7 << 8)
    a.L('zlg')
    a.t21(0x22, 3, tSB); a.inv(0x70, sbi, [3]); app(a, 3, 0, 'X96_103 frame metadata: gain x '); a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [3, 6])
    app(a, 3, 0, ' (X96_148 timestamp-matched actual RAW50 ET*ISO / original frame ET*ISO)')
    a.inv(0x6e, sbt, [3]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('gain161done'); a.inv(0x71,g.M(ME,'gain161','('+PRO+'[F'+P148+')V'),[13,14,10])
    a.L('zpr'); a.raw(0x11 | 14 << 8)
    a.L('nzp')
    # X96_006: info path - arg0 not a CameraDevice: log "X96 <arg0> | <arg1>" (CaptureFailure: reason / captured /
    # frame, first 30 only), return arg1
    a.iof(1, 13, tDEV); a.b21(0x39, 1, 'dev')
    # X96_010: HDR+ burst frame (Lhwy.t 'createHdrPlusFrame'): fire the 50 MP burst if none in the last 6 s, then wait
    #   up to 3 s for a queued 50 MP frame; got one -> close the original, return ours. Else the original.
    # X96_076: "max_hdr_plus_burst_frame_count" (Liim.a, GCam's HDR+ max payload frames, Integer): logged; in 50 MP
    #   HDR+e -> LMC's HDR+e frames setting (Lmod/add.setHDRFcount, per lens; 80 when unset), capped at 15
    a.cs(1, S('max_hdr_plus_burst_frame_count')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nmf')
    a.inv(0x71, g.M(ME,'boundary150','()V'), [])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96_076 GCam HDR+ max payload frames = '); a.inv(0x6e, sbo, [10, 14])
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'mfl')
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'mfl')
    a.inv(0x71, getp, []); a.mro(2); a.cs(1, S('X96S')); a.inv(0x72, mget, [2, 1]); a.mro(1); a.b21(0x38, 1, 'mfl')   # X96_089: front -> GCam's own
    a.inv(0x71, g.M('Lmod/add;', 'setHDRFcount', '()I'), []); a.mr(2); a.b21(0x3d, 2, 'mfl')   # <= 0: keep
    a.c16(3, 25); a.b22(0x37, 2, 3, 'mfk'); a.c16(2, 25)
    a.L('mfk')
    # X96_145: Long manual SS must not request 25 frames at 2 seconds each.
    a.inv(0x71, getp, []); a.mro(1); a.cs(3, S('X96MANUALNS')); a.inv(0x72, mget, [1, 3]); a.mro(3)
    a.iof(4, 3, tLNG); a.b21(0x38, 4, 'x145mfdefault')
    a.t21(0x1f, 3, tLNG); a.inv(0x6e, llv, [3]); a.mrw(4)
    a.raw(0x18 | 6 << 8, 250000000 & 65535, (250000000 >> 16) & 65535, 0, 0)
    a.raw(0x31 | 4 << 8, 4 | 6 << 8); a.b21(0x3c, 4, 'x145mf6')
    a.go('x145mfdefault')
    a.L('x145mf6'); a.c16(2, 6)
    a.L('x145mfdefault')
    a.inv(0x71, ivo, [2]); a.mro(14); app(a, 10, 0, ' -> 50 MP HDR+e: '); a.inv(0x6e, sbo, [10, 14])
    app(a, 10, 0, ' (LMC HDR+e frames, max 25)')
    a.L('mfl'); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x11 | 14 << 8)
    a.L('nmf')
    a.cs(1, S('createHdrPlusFrame')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nhp')
    a.b21(0x38, 14, 'hret')
    # Front camera (X96_126 / X96_127): its RAW is 4096x3072, but GCam processes the front with a 4080x3064 sensor
    #   description whose colour pattern starts one column in. Front frames go to GCam as an X96K view of the same
    #   frame: 4080x3064 starting at x 1, y 0 (same buffer and row stride, no copy). Rear cameras are not touched.
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96CAM')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'nfc')
    a.cs(1, S('1')); a.inv(0x6e, oeq, [1, 7]); a.mr(1); a.b21(0x38, 1, 'nfc')
    a.iof(1, 14, tPRW); a.b21(0x38, 1, 'nfc'); a.t21(0x1f, 14, tPRW)
    a.inv(0x72, g.M(PRW, 'c', '()I'), [14]); a.mr(1); a.c16(2, 4096); a.b22(0x33, 1, 2, 'nfc')
    a.inv(0x72, g.M(PRW, 'b', '()I'), [14]); a.mr(1); a.c16(2, 3072); a.b22(0x33, 1, 2, 'nfc')
    a.t21(0x22, 10, g.T('LX96K;')); a.inv(0x70, g.M('LX96K;', '<init>', '(' + PRW + ')V'), [10, 14])
    a.cs(0, S('X96_135 front HDR+ frame 4096x3072 -> GCam 4080x3064 from x=1 y=0')); a.inv(0x71, lg, [0])
    a.raw(0x11 | 10 << 8)
    a.L('nfc')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'hret')   # X96_076: 12 MP selected -> GCam's own frame
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96S')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'hret')
    a.t21(0x1f, 14, tPRW)
    a.inv(0x71, g.M(ME,'next150','('+PRW+')'+PNG), [14]); a.mro(9); a.b21(0x38,9,'hno')
    a.L('hfresh'); a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 hdr+ frame '); a.inv(0x6e, sbo, [10, 14])
    app(a, 10, 0, ' -> '); a.inv(0x6e, sbo, [10, 9]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96_147 FRAME_MAP originalTS=')
    a.inv(0x72, g.M(PRW, 'd', '()J'), [14]); a.mrw(2); a.inv(0x6e, sbj, [10, 2, 3])
    app(a, 10, 0, ' rawTS='); a.inv(0x6e, g.M(PNG, 'd', '()J'), [9]); a.mrw(2); a.inv(0x6e, sbj, [10, 2, 3])
    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.t21(0x1f, 14, tPRW); a.inv(0x72, prwc, [14]); a.inv(0x71, mgm, [9]); a.mro(9); a.raw(0x11 | 9 << 8)
    a.L('hno'); a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 hdr+ frame: no 50 MP frame in 3 s, kept ')
    a.inv(0x6e, sbo, [10, 14]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x11 | 14 << 8)
    a.L('hret'); a.raw(0x11 | 14 << 8)
    a.L('nhp')
    # X96_015: StaticMetadata for main only. arg1 Lpnu (Ltbt.x entry): X96SM = camera id ("3" = main), logged.
    #   arg1 StaticMetadata (after the sizes are set) and X96SM == "3": pixel array, active area, frame_raw_max
    #   8192x6144, black regions cleared.
    a.cs(1, S('sensor')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nsn')
    a.iof(1, 14, tPNU); a.b21(0x38, 1, 'nsp')
    a.t21(0x1f, 14, tPNU); a.inv(0x72, pnuj, [14]); a.mro(2); a.inv(0x6e, ots, [2]); a.mro(2)
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96SM')); a.inv(0x72, mput, [5, 6, 2])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 static metadata for camera '); a.inv(0x6e, sbs, [10, 2])
    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0]); a.go('snr')
    a.L('nsp'); a.iof(1, 14, tSM); a.b21(0x38, 1, 'snr')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96RES')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'smres')
    a.inv(0x71, g.M(ME, 'pf', '()Z'), []); a.mr(1); a.cs(7, S('0')); a.b21(0x38, 1, 'smr0'); a.cs(7, S('1'))
    a.L('smr0'); a.inv(0x72, mput, [5, 6, 7])
    a.L('smres')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'sm12')   # X96_076: 12 MP -> stock static metadata
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96SM')); a.inv(0x72, mget, [5, 6]); a.mro(7)
    a.b21(0x38, 7, 'snr'); rear(a, 7, 1, 'snr')
    a.t21(0x1f, 14, tSM); a.c16(2, 8192); a.c16(3, 6144); a.c4(4, 0)
    a.inv(0x6e, smq, [14, 2]); a.inv(0x6e, smp, [14, 3]); a.inv(0x6e, sml, [14, 2]); a.inv(0x6e, smk, [14, 3])
    a.t21(0x22, 9, tPR); a.inv(0x70, pri, [9]); a.inv(0x6e, pr_i, [9, 4]); a.inv(0x6e, pr_j, [9, 2])
    a.inv(0x6e, pr_k, [9, 4]); a.inv(0x6e, pr_l, [9, 3]); a.inv(0x6e, smi, [14, 9])
    a.t21(0x22, 9, tPRV); a.inv(0x70, prvi, [9])
    a.raw(0x53 | 2 << 8 | 14 << 12, fSMa); a.raw(0x53 | 5 << 8 | 9 << 12, fPRVa)     # iget-wide v2 = sm.a, v5 = vec.a
    a.raw(0x07 | 4 << 8 | 14 << 12); a.raw(0x07 | 7 << 8 | 9 << 12)                # v4 = sm, v7 = vec
    a.raw(0x0677, obrs, 2)                       # invoke-static/range {v2..v7}: (J sm.a, SM, J vec.a, vec)
    a.cs(0, S('X96 static metadata main -> 8192x6144 (pixel array, active area, raw max), black regions cleared'))
    a.inv(0x71, lg, [0])
    a.go('snr')
    a.L('sm12'); a.cs(0, S('X96_076 static metadata left stock (Resolution = 12 MP)')); a.inv(0x71, lg, [0])
    a.L('snr'); a.raw(0x11 | 14 << 8)
    a.L('nsn')
    # X96_016: "ISO" (Lila.d, ZSL frame result Lpro): store SENSOR_EXPOSURE_TIME (Long) / SENSOR_SENSITIVITY (Integer)
    a.cs(1, S('ISO')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'niso')
    a.iof(1, 14, g.T('Lcom/google/googlex/gcam/GyroSampleVector;')); a.b21(0x38, 1, 'iso205'); a.inv(0x71, g.M(ME, 'gyro205', '()' + OBJ), []); a.mro(14); a.go('iret'); a.L('iso205')   # X96_205
    a.iof(1, 14, tPRW); a.b21(0x38, 1, 'iso187'); a.inv(0x71, g.M(ME, 'meter187', '(' + OBJ + ')V'), [14]); a.go('iret'); a.L('iso187')   # X96_187: Lila.B metering frame
    a.iof(1, 14, tPRO); a.b21(0x38, 1, 'iret'); a.t21(0x1f, 14, tPRO)
    a.raw(0x62 | 2 << 8, cET); a.inv(0x72, proa, [14, 2]); a.mro(2); a.b21(0x38, 2, 'iret')
    a.raw(0x62 | 3 << 8, cISO); a.inv(0x72, proa, [14, 3]); a.mro(3); a.b21(0x38, 3, 'iret')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ET')); a.inv(0x72, mput, [5, 6, 2]); a.cs(6, S('X96ISO')); a.inv(0x72, mput, [5, 6, 3])
    a.cs(6, S('X96VET')); a.inv(0x72, mput, [5, 6, 2]); a.cs(6, S('X96VISO')); a.inv(0x72, mput, [5, 6, 3])   # X96_143: preserve unmodified live scene meter
    a.cs(6, S('X96S12ET')); a.inv(0x72, mput, [5, 6, 2]); a.cs(6, S('X96S12ISO')); a.inv(0x72, mput, [5, 6, 3])   # X96_146: unmodified GCam original RAW12 result
    # X96_143: Store the actual preview CaptureResult AE mode at the same instant as
    # its exposure and ISO. CONTROL_AE_MODE_OFF (0) is the reliable manual shutter
    # indicator; don't mistake a stored automatic plan for a manually chosen SS.
    a.raw(0x62 | 7 << 8, cAEM); a.inv(0x72, proa, [14, 7]); a.mro(7)
    a.cs(6, S('X96MAE')); a.b21(0x38, 7, 'x143nomode')
    a.inv(0x72, mput, [5, 6, 7]); a.go('x143modeok')
    a.L('x143nomode'); a.inv(0x72, mrem, [5, 6])
    a.L('x143modeok')
    a.raw(0x62 | 7 << 8, cFD); a.inv(0x72, proa, [14, 7]); a.mro(7); a.b21(0x38, 7, 'fd0'); a.cs(6, S('X96FD')); a.inv(0x72, mput, [5, 6, 7])
    a.L('fd0')
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 zsl exposure ns='); a.inv(0x6e, sbo, [10, 2])
    app(a, 10, 0, ' iso='); a.inv(0x6e, sbo, [10, 3])
    # X96_086E: zoom diagnosis (on 084 code, 085 top-up left out: 085 fails to verify at apply 0x263)
    a.raw(0x62 | 7 << 8, cCROP); a.inv(0x72, proa, [14, 7]); a.mro(7); app(a, 10, 0, ' crop='); a.inv(0x6e, sbo, [10, 7])
    # X96_088: remember the crop width (digital zoom, 4080 scale) for zs: X96CW
    a.b21(0x38, 7, 'cr0'); a.t21(0x1f, 7, tRECT)
    a.inv(0x6e, g.M(RECT, 'width', '()I'), [7]); a.mr(8); a.inv(0x71, ivo, [8]); a.mro(8); a.cs(6, S('X96CW')); a.inv(0x72, mput, [5, 6, 8])
    a.L('cr0')
    a.raw(0x62 | 7 << 8, cAER); a.inv(0x72, proa, [14, 7]); a.mro(7); app(a, 10, 0, ' aeReg=')
    a.t21(0x1f, 7, tOA); a.inv(0x71, ats, [7]); a.mro(7); a.inv(0x6e, sbs, [10, 7])
    a.raw(0x62 | 7 << 8, cAES); a.inv(0x72, proa, [14, 7]); a.mro(7); app(a, 10, 0, ' aeState='); a.inv(0x6e, sbo, [10, 7])
    a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('iret'); a.raw(0x11 | 14 << 8)
    a.L('niso')
    # X96_019: "noise" (Ltbt.w, Pair[] noise profile): while a merged 50 MP result exists (X96MB) S x 0.08, O x 0.04
    a.cs(1, S('noise')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nnz')
    a.inv(0x71, getp, []); a.mro(5); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(7); a.b21(0x38, 7, 'nzr')   # X96_076: 50 MP mode only
    a.cs(6, S('X96S')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'nzr')   # X96_089: no rear session (front) -> stock
    # X96_137: diagnostic A/B, metadata reconciliation is applied in BOTH APKs.
    # The more conservative ZSL branch uses 0.40/0.25 rather than jumping all the way
    # between 0.30/0.10 (hard rejection blocks) and 0.50/0.50 (ghosting).
    def nzloop(sfx, sw, ow, msg):
        a.iof(1, 14, tPRA); a.b21(0x38, 1, 'nzr'); a.t21(0x1f, 14, tPRA)
        a.raw(0x21 | 2 << 8 | 14 << 12); a.raw(0x23 | 3 << 8 | 2 << 12, tPRA); a.c4(4, 0)
        a.L('nzl' + sfx); a.b22(0x35, 4, 2, 'nzd' + sfx)
        a.raw(0x46 | 6 << 8, 14 | 4 << 8); a.b21(0x38, 6, 'nzn' + sfx)
        a.raw(0x54 | 7 << 8 | 6 << 12, fPF); a.t21(0x1f, 7, tDBL); a.inv(0x6e, dblv, [7]); a.mrw(8)
        a.raw(0x18 | 0 << 8, *sw); a.raw(0xcd | 8 << 8 | 0 << 12); a.inv(0x71, dblo, [8, 9]); a.mro(7)
        a.raw(0x54 | 10 << 8 | 6 << 12, fPS); a.t21(0x1f, 10, tDBL); a.inv(0x6e, dblv, [10]); a.mrw(8)
        a.raw(0x18 | 0 << 8, *ow); a.raw(0xcd | 8 << 8 | 0 << 12); a.inv(0x71, dblo, [8, 9]); a.mro(10)
        a.t21(0x22, 6, tPRc); a.inv(0x70, pairi, [6, 7, 10]); a.raw(0x4d | 6 << 8, 3 | 4 << 8)
        a.L('nzn' + sfx); a.raw(0xd8 | 4 << 8, 4 | 1 << 8); a.go('nzl' + sfx)
        a.L('nzd' + sfx); a.cs(6, S('X96NL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nzq' + sfx); a.inv(0x72, mput, [5, 6, 6])
        a.cs(0, S(msg)); a.inv(0x71, lg, [0])
        a.L('nzq' + sfx); a.raw(0x11 | 3 << 8)
    if int(os.environ.get('ZSLNOISE', '1')):
        # HDR+e: original 0.50/0.50; all 50MP ZSL (GR/SR/ER): intermediate 0.40/0.25.
        a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(7); a.b21(0x39, 7, 'nzh')
        # X96_211: dark ZSL (requested ISO >= 800) -> stock noise profile
        a.cs(6, S('x96_zslnoise211_off.txt')); a.inv(0x71, flag154, [6]); a.mr(7); a.b21(0x39, 7, 'nzs211')
        a.cs(6, S('X96RISO')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.iof(6, 7, tINTc); a.b21(0x38, 6, 'nzs211'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(7)
        a.c16(6, 800); a.b22(0x34, 7, 6, 'nzs211')
        a.cs(6, S('X96NL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nzr'); a.inv(0x72, mput, [5, 6, 6])
        a.cs(0, S('X96_211 ZSL noise model stock (dark: requested ISO >= 800)')); a.inv(0x71, lg, [0]); a.go('nzr')
        a.L('nzs211')
        a.cs(6, S('x96_noise153.txt')); a.inv(0x71, flag154, [6]); a.mr(7); a.b21(0x39, 7, 'nzold154')
        nzloop('154', (47186, 34078, 20971, 16344), (23593, 49807, 10485, 16332), 'X96_154 ZSL noise S x0.38 O x0.22 (experimental)')
        a.go('nzr'); a.L('nzold154')
        nzloop('', (0x999A, 0x9999, 0x9999, 0x3FD9), (0, 0, 0, 0x3FD0),
               'X96_137 ZSL noise model S x0.40 O x0.25 (legacy control)')
        a.go('nzr')
        a.L('nzh')
        nzloop('h', (0, 0, 0, 0x3FE0), (0, 0, 0, 0x3FE0),
               'X96_131 HDR+e noise model S x0.5 O x0.5 (unchanged)')
    else:
        # Full X96_136 noise routing as the A/B control (the only difference from 137's noise variant).
        # X96_131: merge 3 (GR, ZSL or HDR+e) and dark ZSL (X96ZH) -> S x0.5 O x0.5: stock (vivo profile ~3x the real noise)
        #   let merge 3 accept mismatched tiles (ghosts), x0.30 / x0.10 made it reject tile by tile (blocks, X96_112 / 114).
        #   HDR+e in every mode x0.5 as well (owner); only merge 1 ZSL keeps x0.30 / x0.10 (X96_091).
        a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(7); a.b21(0x39, 7, 'nzh')
        a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(7); a.b21(0x39, 7, 'nzh')   # X96_131: HDR+e (any merge) x0.5 too (owner)
        a.cs(6, S('X96ZH')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'nzh')
        nzloop('', (13107, 13107, 13107, 16339), (39322, 39321, 39321, 16313),
               'X96_091 noise model S x0.30 O x0.10 (P387 calibration) for the 50 MP ZSL burst (stricter Sabre ghost rejection)')
        a.L('nzh')
        nzloop('h', (0, 0, 0, 0x3FE0), (0, 0, 0, 0x3FE0), 'X96_131 noise model S x0.5 O x0.5 (merge 3 / GR, HDR+e or dark ZSL)')
    a.L('nzr'); a.raw(0x11 | 14 << 8)
    a.L('nnz')
    # X96_025: "scaler" (Ltbt.w float[]{analog, digital} gain): merged 50 MP and the sensor delivered ISO (X96DISO) below
    #   the requested one (X96ISO): gain x delivered/requested (digital first, then analog), logged once per shot
    # X96_030: Ltbt.z LiveHdrMetadata (GCam's per-frame live HDR data; vivo sends none): rear camera -> return Float cap
    #   (8.3 P290 HDRCAP 1.5: limits GCam's long/short HDR ratio = less local shadow lift, more natural tone), else null
    a.cs(1, S('LiveHdrMetadata_max_hdr_ratio_override_set')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nhc')
    a.c4(14, 0)
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x38, 1, 'hcr'); a.go('hcr')   # X96_076: GCam's own HDR ratio in HDR+e   # X96_076: cap only in 50 MP mode
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96ID')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'hcr')
    rear(a, 7, 8, 'hcr')   # X96_089: not on the front
    a.raw(0x15 | 8 << 8, 0x4040); a.inv(0x71, g.M(FLTc, 'valueOf', '(F)' + FLTc), [8]); a.mro(14)       # 2.5f (X96_076)
    a.cs(6, S('X96HC')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'hcr'); a.inv(0x72, mput, [5, 6, 6])
    a.cs(0, S('X96_076 HDR ratio cap 3.0 on rear cameras in 50 MP mode (X96_076)')); a.inv(0x71, lg, [0])
    a.L('hcr'); a.raw(0x11 | 14 << 8)
    a.L('nhc')
    a.cs(1, S('scaler')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nsc')
    a.iof(1, 14, tFARR); a.b21(0x38, 1, 'scr')
    # X96_076: no gain inflation (tone x2.4 / ISO-cap lift pushed GCam past its 102x gain limit and clamped its short TET:
    #   blown highlights). Kept behind X96GAIN (never set) for A/B; brightness comes from the shot EV now.
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96GAIN')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'scr')
    a.cs(6, S('X96T')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'scr')
    # X96_040: tone. GCam 9.6 re-normalises the merged image's brightness (output scale X96_039 had no effect), so tell it
    #   the frames already carry x1.8 more digital gain: it then lifts the image that much less (darker midtones / sky).
    a.t21(0x1f, 14, tFARR); a.c4(6, 1); a.raw(0x44 | 9 << 8, 14 | 6 << 8)
    a.raw(0x14 | 8 << 8, 39322, 16409); a.raw(0xa8 | 9 << 8, 9 | 8 << 8); a.raw(0x4b | 9 << 8, 14 | 6 << 8)
    a.cs(6, S('X96TG')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'tgl'); a.inv(0x72, mput, [5, 6, 6])
    a.cs(0, S('X96_040 tone: digital gain told to GCam x2.4 (darker rendering)')); a.inv(0x71, lg, [0])
    a.L('tgl')
    a.cs(6, S('X96DISO')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x38, 7, 'scr'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(2)
    a.cs(6, S('X96RISO')); a.inv(0x72, mget, [5, 6]); a.mro(8); a.iof(1, 8, tINTc); a.b21(0x38, 1, 'scr'); a.t21(0x1f, 8, tINTc)
    a.inv(0x6e, ivl, [8]); a.mr(3)
    a.b22(0x35, 2, 3, 'scr')                                                   # delivered >= requested: unchanged
    a.raw(0x82 | 9 << 8 | 2 << 12); a.raw(0x82 | 10 << 8 | 3 << 12); a.raw(0xa9 | 4 << 8, 9 | 10 << 8); a.raw(0x89 | 8 << 8 | 4 << 12); a.inv(0x71, msq, [8, 9]); a.mrw(8); a.raw(0x8c | 4 << 8 | 8 << 12)   # v4 = sqrt(r)
    a.t21(0x1f, 14, tFARR); a.c4(6, 1); a.raw(0x44 | 7 << 8, 14 | 6 << 8); a.raw(0xa8 | 7 << 8, 7 | 4 << 8)   # d = digital x r
    a.raw(0x15 | 8 << 8, 0x3f80); a.raw(0x2d | 9 << 8, 7 | 8 << 8); a.b21(0x3b, 9, 'scd')
    a.c4(6, 0); a.raw(0x44 | 9 << 8, 14 | 6 << 8); a.raw(0xa8 | 9 << 8, 9 | 7 << 8); a.raw(0x4b | 9 << 8, 14 | 6 << 8)
    a.c4(6, 1); a.raw(0x4b | 8 << 8, 14 | 6 << 8); a.go('scl')
    a.L('scd'); a.raw(0x4b | 7 << 8, 14 | 6 << 8)
    a.L('scl'); a.cs(6, S('X96GL')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'scr'); a.inv(0x72, mput, [5, 6, 6])
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 gain told to GCam: half of the ISO-cap gap lifted (8.3 night tone), delivered ISO '); a.inv(0x6e, sbI, [10, 2])
    app(a, 10, 0, ' of requested '); a.inv(0x6e, sbI, [10, 3]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('scr'); a.raw(0x11 | 14 << 8)
    a.L('nsc')
    a.cs(1, S('frame')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nfr')
    a.iof(1,14,tPRW); a.b21(0x38,1,'rx3'); a.t21(0x1f,14,tPRW)
    a.inv(0x71, g.M(ME,'next150','('+PRW+')'+PNG), [14]); a.mro(9); a.b21(0x38,9,'nofr')
    a.L('got'); a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 0, 'X96 payload frame '); a.inv(0x6e, sbo, [10, 14])
    app(a, 10, 0, ' -> '); a.inv(0x6e, sbo, [10, 9]); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.t21(0x1f, 14, tPRW); a.t21(0x1f, 9, tPNG); a.inv(0x72, prwc, [14]); a.raw(0x11 | 9 << 8)
    a.L('nofr'); a.cs(0, S('X96 payload frame: no 50 MP frame within 4 s, original kept')); a.inv(0x71, lg, [0])
    a.L('rx3'); a.raw(0x11 | 14 << 8)
    a.L('nfr')
    a.iof(1, 14, tSES); a.b21(0x38, 1, 'nses')
    a.cs(1, S('onConfigured')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'nses')
    a.inv(0x71, g.M(ME,'reset150','()V'), [])
    a.t21(0x1f, 14, tSES); a.inv(0x6e, sesdev, [14]); a.mro(1); a.inv(0x6e, devid, [1]); a.mro(1)
    rear(a, 1, 2, 'nrear')
    # X96_081: camera 9 is the same 22.48 mm tele sensor as 5 (teleconverter / 200 mm button) -> stored as '5' so the
    #   tele paths (forceSensorMode, 8160x6144 ER size, tele QSC) apply to it too
    a.cs(2, S('9')); a.inv(0x6e, oeq, [2, 1]); a.mr(2); a.b21(0x38, 2, 'n9'); a.cs(1, S('5')); a.L('n9')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96S')); a.inv(0x72, mput, [5, 6, 14]); a.cs(6, S('X96ID')); a.inv(0x72, mput, [5, 6, 1])
    a.go('nses')
    # X96_089: front (or any non-rear) session: drop the rear session (X96S) and store the real id, so no 50 MP burst is
    #   fired on the closed rear device, no 3 s wait per HDR+ frame and no 50 MP noise model / HDR cap on the front
    a.L('nrear'); a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('X96S')); a.inv(0x72, mrem, [5, 6]); a.cs(6, S('X96ID')); a.inv(0x72, mput, [5, 6, 1])
    a.L('nses')
    a.t21(0x22, 10, tSB); a.inv(0x70, sbi, [10]); app(a, 10, 2, 'X96 '); a.inv(0x6e, sbo, [10, 13]); app(a, 10, 2, ' | ')
    a.iof(1, 14, tCF); a.b21(0x38, 1, 'nocf')
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('x96f')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.c4(8, 0)
    a.b21(0x38, 7, 'cnt0'); a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(8)
    a.L('cnt0'); a.c16(9, 30); a.b22(0x35, 8, 9, 'rx2')
    a.raw(0xd8 | 8 << 8, 8 | 1 << 8); a.inv(0x71, ivo, [8]); a.mro(7); a.inv(0x72, mput, [5, 6, 7])
    a.t21(0x1f, 14, tCF); app(a, 10, 2, 'reason='); a.inv(0x6e, cfr, [14]); a.mr(2); a.inv(0x6e, sbI, [10, 2])
    app(a, 10, 2, ' captured='); a.inv(0x6e, cfw, [14]); a.mr(2); a.inv(0x6e, sbz, [10, 2])
    app(a, 10, 2, ' frame='); a.inv(0x6e, cff, [14]); a.mrw(2); a.inv(0x6e, sbj, [10, 2, 3]); a.go('out')
    a.L('nocf'); a.inv(0x6e, sbo, [10, 14])
    # X96_011: "raw" frames not from viewfinder metering (no refCount=2 double wrap): append the caller stack
    a.cs(1, S('raw')); a.inv(0x6e, oeq, [1, 13]); a.mr(1); a.b21(0x38, 1, 'out')
    a.inv(0x6e, ots, [14]); a.mro(2); a.cs(3, S('refCount=2')); a.inv(0x6e, scont, [2, 3]); a.mr(2); a.b21(0x39, 2, 'out')
    a.inv(0x71, curt, []); a.mro(4); a.inv(0x6e, gst, [4]); a.mro(4); a.raw(0x21 | 5 << 8 | 4 << 12); a.c4(6, 2); a.c16(7, 14)
    a.L('sl'); a.b22(0x35, 6, 5, 'out'); a.b22(0x35, 6, 7, 'out'); a.raw(0x46 | 8 << 8, 4 | 6 << 8)
    app(a, 10, 9, ' < '); a.inv(0x6e, sbo, [10, 8]); a.raw(0xd8 | 6 << 8, 6 | 1 << 8); a.go('sl')
    a.L('out'); a.inv(0x6e, sbt, [10]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('rx2'); a.raw(0x11 | 14 << 8)
    a.L('dev')
    a.t21(0x1f, 13, tDEV); a.inv(0x6e, devid, [13]); a.mro(0); a.inv(0x6e, sbs, [11, 0])
    # X96_005: request path (Lpmz.i -> new Lpic wrapper): main camera "3" gets the vivo high-res photo keys the 8.3
    # code put on every request (Laue.a): ai_highresolution 1, ultra_highresolution 0, is_ProRaw_on 2, echo.mode 2,
    # scenery.subfunction 5, session.uiSwitch_state 2
    a.iof(1, 14, tPIC); a.b21(0x38, 1, 'lst')
    rear(a, 0, 1, 'rx')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x39, 1, 'r50')   # X96_077: 12 MP -> stock request, no vivo keys
    # X96_084: 12 MP: camera 9 (teleconverter) still gets extLensInfo {1, 200, 2} (-> session parameters), nothing else
    a.cs(1, S('9')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.b21(0x38, 1, 'rx'); a.t21(0x1f, 14, tPIC)
    a.t21(0x22, 2, tKEY); a.cs(3, S('vivo.control.extLensInfo')); a.t21(0x1c, 4, tIARR); a.inv(0x70, kinit, [2, 3, 4])
    a.c4(4, 3); a.raw(0x23 | 3 << 8 | 4 << 12, tIARR)
    for i, v in enumerate((1, 200, 2)): a.c16(5, v); a.c4(4, i); a.raw(0x4b | 5 << 8, 3 | 4 << 8)
    a.inv(0x6e, picq, [14, 2, 3]); a.go('rx')
    a.L('r50')
    a.t21(0x1f, 14, tPIC)
    for k, v in VKEYS:
        a.t21(0x22, 2, tKEY); a.cs(3, S(k)); a.t21(0x1c, 4, tINTc); a.inv(0x70, kinit, [2, 3, 4])
        a.c4(3, v); a.inv(0x71, ivo, [3]); a.mro(3); a.inv(0x6e, picq, [14, 2, 3])
    # X96_083: camera 9 = teleconverter: vivo.control.extLensInfo int[]{1, 200, 2} on every GCam request (so also the
    #   session parameters) -> the HAL runs camera 9 in teleconverter (external lens) mode, as vivo's camera does
    a.cs(1, S('9')); a.inv(0x6e, oeq, [1, 0]); a.mr(1); a.b21(0x38, 1, 'ne9')
    a.t21(0x22, 2, tKEY); a.cs(3, S('vivo.control.extLensInfo')); a.t21(0x1c, 4, tIARR); a.inv(0x70, kinit, [2, 3, 4])
    a.c4(4, 3); a.raw(0x23 | 3 << 8 | 4 << 12, tIARR)
    for i, v in enumerate((1, 200, 2)): a.c16(5, v); a.c4(4, i); a.raw(0x4b | 5 << 8, 3 | 4 << 8)
    a.inv(0x6e, picq, [14, 2, 3])
    a.L('ne9')
    a.inv(0x71, fi, [13, 14])
    a.inv(0x71, getp, []); a.mro(5); a.cs(6, S('x96k')); a.inv(0x72, mget, [5, 6]); a.mro(7); a.b21(0x39, 7, 'rx')
    a.inv(0x72, mput, [5, 6, 6]); app(a, 11, 2, ' first request with vivo high-res keys')
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('rx'); a.raw(0x11 | 14 << 8)
    a.L('lst')
    a.t21(0x1f, 14, tLST); a.inv(0x72, lsz, [14]); a.mr(1); app(a, 11, 2, ' outs='); a.inv(0x6e, sbI, [11, 1])
    rear(a, 0, 1, 'skip')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(1); a.b21(0x39, 1, 's50'); app(a, 11, 2, ' 12 MP mode: no RAW16 50 MP stream'); a.go('skip')   # X96_077
    a.L('s50')
    a.inv(0x71,g.M(ME,'reset150','()V'),[])
    a.inv(0x71, gate, []); a.mro(1); app(a, 11, 2, ' key40='); a.inv(0x6e, sbo, [11, 1])
    a.c16(1, 8192); a.c16(2, 6144); a.c16(3, 32); a.c16(4, 32); a.raw(0x18 | 5 << 8, 0, 0x100, 0, 0)    # const-wide v5, 1<<24
    a.raw(0x0677, irn, 1)                        # invoke-static/range {v1..v6} ImageReader.newInstance(IIIIJ)
    a.mro(7)
    a.t21(0x22, 8, tME); a.inv(0x70, meinit, [8])
    a.inv(0x71, getp, []); a.mro(9); a.cs(10, S('X96H')); a.inv(0x72, mget, [9, 10]); a.mro(10); a.b21(0x39, 10, 'hok')
    a.t21(0x22, 10, tHT); a.cs(1, S('x96r')); a.inv(0x70, hti, [10, 1]); a.inv(0x6e, hts, [10])
    a.inv(0x6e, htl, [10]); a.mro(1); a.t21(0x22, 10, tHND); a.inv(0x70, hinit, [10, 1])
    a.cs(1, S('X96H')); a.inv(0x72, mput, [9, 1, 10])
    a.L('hok'); a.t21(0x1f, 10, tHND)
    a.c16(1, 8192)
    a.inv(0x6e, irl, [7, 8, 10])
    a.inv(0x71, getp, []); a.mro(9); a.cs(10, S('X96R')); a.inv(0x72, mput, [9, 10, 7])
    a.inv(0x6e, irs, [7]); a.mro(8)
    a.t21(0x22, 9, tOC); a.inv(0x70, ocinit, [9, 8])
    a.t21(0x22, 10, tAL); a.inv(0x70, alinit, [10, 14]); a.inv(0x6e, aladd, [10, 9])
    app(a, 11, 2, ' +RAW16 8192x6144')
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0])
    a.raw(0x11 | 10 << 8)
    a.L('skip')
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0])
    a.L('t1'); a.raw(0x11 | 14 << 8)
    a.L('h'); a.raw(0x0d | 0 << 8); app(a, 11, 2, ' EX '); a.inv(0x6e, sbo, [11, 0])
    a.inv(0x6e, sbt, [11]); a.mro(0); a.inv(0x71, lg, [0]); a.raw(0x11 | 14 << 8)
    w = a.done(); code_apply = (15, 3, 6, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- onImageAvailable(ImageReader r): v8 this, v9 r ----
    a = A()
    a.L('t0')
    a.raw(0x07 | 0<<8 | 13<<12); a.b21(0x38, 0, 'ret')
    a.t21(0x22, 1, tSB); a.inv(0x70, sbi, [1]); app(a, 1, 2, 'X96 RAW50 frame ')
    a.inv(0x6e, imw, [0]); a.mr(2); a.inv(0x6e, sbI, [1, 2]); app(a, 1, 2, 'x')
    a.inv(0x6e, imh, [0]); a.mr(2); a.inv(0x6e, sbI, [1, 2]); app(a, 1, 2, ' ts=')
    a.inv(0x6e, imts, [0]); a.mrw(2); a.inv(0x6e, sbj, [1, 2, 3])
    a.inv(0x71, getp, []); a.mro(4); a.inv(0x71, lvo, [2, 3]); a.mro(7); a.cs(6, S('X96LTS')); a.inv(0x72, mput, [4, 6, 7])
    a.L('nskp')
    a.inv(0x71, getp, []); a.mro(4); a.cs(5, S('X96Q')); a.inv(0x72, mget, [4, 5]); a.mro(6); a.b21(0x39, 6, 'qok')
    a.t21(0x22, 6, tCLQ); a.inv(0x70, clqi, [6]); a.inv(0x72, mput, [4, 5, 6])
    a.L('qok'); a.t21(0x1f, 6, tCLQ)
    a.t21(0x22, 7, tPNG); a.inv(0x70, pngi, [7, 0]); a.inv(0x6e, clqo, [6, 7])
    a.cs(5, S('X96RC')); a.inv(0x72, mget, [4, 5]); a.mro(8); a.b21(0x38, 8, 'rg0')
    a.t21(0x1f, 8, tINTc); a.inv(0x6e, ivl, [8]); a.mr(8); a.c16(9, 15)
    a.cs(5, S('X96ID')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.b21(0x38, 10, 'rgl'); a.cs(5, S('4')); a.inv(0x6e, oeq, [5, 10]); a.mr(11)
    a.b21(0x38, 11, 'rgl'); a.c16(9, 8)
    a.L('rgl'); a.b22(0x35, 8, 9, 'nreg')   # 8 frames registered: enough
    a.L('rg0')
    a.inv(0x6e, imgp, [0]); a.mro(8); a.c4(9, 0); a.raw(0x46 | 8 << 8, 8 | 9 << 8)
    a.inv(0x6e, plb, [8]); a.mro(9); a.inv(0x6e, plr, [8]); a.mr(10); a.inv(0x71, n_p, [9, 10]); a.mr(10)
    app(a, 1, 5, ' reg='); a.inv(0x6e, sbI, [1, 10]); a.b21(0x3d, 10, 'nreg')
    a.inv(0x71, ivo, [10]); a.mro(11); a.cs(5, S('X96RC')); a.inv(0x72, mput, [4, 5, 11])
    a.L('nreg')
    a.inv(0x6e, clqs, [6]); a.mr(2); app(a, 1, 3, ' queued='); a.inv(0x6e, sbI, [1, 2])
    a.c16(3, 28); a.b22(0x34, 2, 3, 'qsm')                       # X96_076: queue holds a full 24-capture burst (was 16: 3 frames dropped at 15)
    # X96_076: queue full -> drop the NEW frame, not the oldest: the oldest are the ones GCam takes next; dropping them
    #   left 0.5-1 s holes in the burst (log a7c36430) -> ghost antenna / blocky sky in ZSL.
    a.inv(0x6e, g.M(CLQ, 'remove', '(' + OBJ + ')Z'), [6, 7]); a.inv(0x6e, pngc, [7]); app(a, 1, 5, ' (queue full, new frame dropped)')
    a.L('qsm')
    a.cs(5, S('X96N')); a.inv(0x72, mget, [4, 5]); a.mro(8); a.b21(0x38, 8, 'nonx'); a.t21(0x1f, 8, tINT2)
    a.inv(0x6e, ivl, [8]); a.mr(9); a.b21(0x3d, 9, 'nonx')                # if-lez (0x3d)
    # X96_199: ZSL paces only to replace lost frames (paced <= lost this shot)
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(2); a.b21(0x39, 2, 'pace199')
    a.cs(5, S('X96INIT210')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.b21(0x38, 10, 'g210'); a.t21(0x1f, 10, tINT2); a.inv(0x6e, ivl, [10]); a.mr(2); a.c16(3, 20); a.b22(0x34, 2, 3, 'pace199'); a.L('g210')   # X96_210: legacy/16 initial bursts need their paces
    a.cs(5, S('x96_pace199_off.txt')); a.inv(0x71, flag154, [5]); a.mr(2); a.b21(0x39, 2, 'pace199')
    a.cs(5, S('X96LOST199')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.c4(2, 0); a.b21(0x38, 10, 'l199'); a.t21(0x1f, 10, tINT2); a.inv(0x6e, ivl, [10]); a.mr(2); a.L('l199')
    a.cs(5, S('X96PACED199')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.c4(3, 0); a.b21(0x38, 10, 'p199'); a.t21(0x1f, 10, tINT2); a.inv(0x6e, ivl, [10]); a.mr(3); a.L('p199')
    a.b22(0x34, 3, 2, 'pok199')
    app(a, 1, 5, ' paced capture skipped (X96_199: no lost frame to replace)'); a.go('nonx')
    a.L('pok199'); a.raw(0xd8 | 3 << 8, 3 | 1 << 8); a.inv(0x71, ivo, [3]); a.mro(10); a.cs(5, S('X96PACED199')); a.inv(0x72, mput, [4, 5, 10])
    app(a, 1, 5, ' (X96_199 replaces a lost frame)')
    a.L('pace199'); a.cs(5, S('X96N'))   # v5 is the X96N key for the decrement below
    a.raw(0xd8 | 9 << 8, 9 | 0xff << 8); a.inv(0x71, ivo, [9]); a.mro(8); a.inv(0x72, mput, [4, 5, 8])
    a.cs(5, S('X96S')); a.inv(0x72, mget, [4, 5]); a.mro(10); a.cs(5, S('X96REQ')); a.inv(0x72, mget, [4, 5]); a.mro(11)
    a.b21(0x38, 10, 'nonx'); a.b21(0x38, 11, 'nonx'); a.t21(0x1f, 10, tSES); a.t21(0x1f, 11, tCRQ)
    a.cs(5, S('X96CB148')); a.inv(0x72, mget, [4, 5]); a.mro(5); a.t21(0x1f, 5, tCC); a.cs(12, S('X96H')); a.inv(0x72, mget, [4, 12]); a.mro(12); a.t21(0x1f, 12, tHND); a.inv(0x6e, sescap, [10, 11, 5, 12]); app(a, 1, 5, ' next paced capture, left='); a.inv(0x6e, sbI, [1, 9])
    a.L('nonx')
    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_accept150 = (14, 1, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- fi(Object dev, Object pic): v14 dev, v15 pic. Main-camera request built (Lpmz.i): find its Builder in the Lpic
    #      wrapper, log a non-preview capture intent; STILL_CAPTURE (2) -> own request on the stored main session with
    #      only the RAW16 8192x6144 reader as target + vivo keys (RawR H35: also is_pro_mode 1, current_ui_module 74) ----
    a = A()
    a.L('t0')
    a.b21(0x38, 15, 'fnul')
    a.inv(0x6e, gcl, [15]); a.mro(0); a.inv(0x6e, gdf, [0]); a.mro(1); a.raw(0x21 | 2 << 8 | 1 << 12); a.c4(3, 0); a.c4(4, 0)
    a.L('lp'); a.b22(0x35, 3, 2, 'dn')
    a.raw(0x46 | 5 << 8, 1 | 3 << 8); a.c4(6, 1); a.inv(0x6e, fsa, [5, 6]); a.inv(0x6e, fget, [5, 15]); a.mro(6)
    a.iof(7, 6, tBLD); a.b21(0x38, 7, 'nx'); a.raw(0x07 | 4 << 8 | 6 << 12)
    a.L('nx'); a.raw(0xd8 | 3 << 8, 3 | 1 << 8); a.go('lp')
    a.L('dn'); a.b21(0x38, 4, 'ret'); a.t21(0x1f, 4, tBLD)
    a.raw(0x62 | 5 << 8, fINTENT); a.inv(0x6e, bget, [4, 5]); a.mro(6); a.b21(0x38, 6, 'ret'); a.t21(0x1f, 6, tINT2)
    a.inv(0x6e, ivl, [6]); a.mr(7); a.c4(8, 1); a.b22(0x32, 7, 8, 'ret')
    a.t21(0x22, 12, tSB); a.inv(0x70, sbi, [12]); app(a, 12, 9, 'X96 main request intent='); a.inv(0x6e, sbI, [12, 7])
    a.inv(0x6e, sbt, [12]); a.mro(9); a.inv(0x71, lg, [9])
    a.c4(8, 2); a.b22(0x33, 7, 8, 'ret')
    a.raw(0x62 | 5 << 8, qAE); a.inv(0x6e, bget, [4, 5]); a.mro(0)
    a.raw(0x62 | 5 << 8, qET); a.inv(0x6e, bget, [4, 5]); a.mro(2)
    a.raw(0x62 | 5 << 8, qISO); a.inv(0x6e, bget, [4, 5]); a.mro(3)
    a.t21(0x22, 12, tSB); a.inv(0x70, sbi, [12]); app(a, 12, 9, 'X96 gcam still request ae='); a.inv(0x6e, sbo, [12, 0])
    app(a, 12, 9, ' exp='); a.inv(0x6e, sbo, [12, 2]); app(a, 12, 9, ' iso='); a.inv(0x6e, sbo, [12, 3])
    a.b21(0x38, 0, 'pl9'); a.iof(1, 0, tINTc); a.b21(0x38, 1, 'pl9'); a.t21(0x1f, 0, tINTc); a.inv(0x6e, ivl, [0]); a.mr(1)
    a.b21(0x39, 1, 'pl9'); a.b21(0x38, 2, 'pl9'); a.b21(0x38, 3, 'pl9')
    a.inv(0x71, getp, []); a.mro(9); a.cs(5, S('X96ET')); a.inv(0x72, mput, [9, 5, 2]); a.cs(5, S('X96ISO')); a.inv(0x72, mput, [9, 5, 3])
    app(a, 12, 9, ' -> burst uses this plan')
    a.L('pl9'); a.inv(0x6e, sbt, [12]); a.mro(9); a.inv(0x71, lg, [9])
    a.c16(6, 1500); a.go('fire')
    a.L('fnul'); a.c16(6, 20000)
    a.L('fire')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(13); a.b21(0x38, 13, 'ret')   # X96_076: no 50 MP burst in 12 MP mode
    a.inv(0x71, getp, []); a.mro(9); a.cs(0, S('X96S')); a.inv(0x72, mget, [9, 0]); a.mro(10)
    a.cs(0, S('X96R')); a.inv(0x72, mget, [9, 0]); a.mro(11)
    a.b21(0x38, 10, 'nos'); a.b21(0x38, 11, 'nos')
    a.cs(0,S('X96GEN150')); a.inv(0x72,mget,[9,0]); a.mro(13); a.b21(0x38,13,'ret')
    a.cs(0,S('X96T')); a.inv(0x72,mget,[9,0]); a.mro(13); a.b21(0x39,13,'ret')
    a.inv(0x71, now, []); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(13); a.cs(0, S('X96T')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96Q')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'qe')
    a.t21(0x1f, 13, tCLQ)
    a.L('ql'); a.inv(0x6e, clqp, [13]); a.mro(2); a.b21(0x38, 2, 'qe'); a.t21(0x1f, 2, tPNG); a.inv(0x6e, pngc, [2]); a.go('ql')
    a.L('qe')
    a.cs(0, S('X96MB2')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'rl1'); a.t21(0x1f, 13, tBB); a.inv(0x71, n_r, [13])
    a.L('rl1'); a.cs(0, S('X96MB')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96MB2')); a.b21(0x38, 13, 'rl2')
    a.inv(0x72, mput, [9, 0, 13]); a.go('rl3')
    a.L('rl2'); a.inv(0x72, mrem, [9, 0])
    a.L('rl3')
    a.cs(0, S('X96SP')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'sp0'); a.t21(0x1f, 13, tPNG); a.inv(0x6e, pngcl, [13])
    a.L('sp0')
    for k in ('X96MB', 'X96MF', 'X96RC', 'X96NL', 'X96SP', 'X96SC', 'X96CL', 'X96DISO', 'X96RET', 'X96GL', 'X96TG', 'X96PFL', 'X96_140_GR_ET_GAIN', 'X96CB148', 'X96SHORT149'): a.cs(0, S(k)); a.inv(0x72, mrem, [9, 0])
    None  # X96_076: no pre-merge (pm not armed): every frame is remosaiced on its own
    a.t21(0x1f, 10, tSES); a.t21(0x1f, 11, tIR); a.inv(0x6e, sesdev, [10]); a.mro(14)
    a.c4(8, 2); a.inv(0x6e, dcr, [14, 8]); a.mro(12)
    for k, v in VKEYS + [('vivo.control.is_pro_mode', 1), ('com.vivo.current_ui_module', 74)]:
        a.t21(0x22, 2, tKEY); a.cs(3, S(k)); a.t21(0x1c, 4, tINTc); a.inv(0x70, kinit, [2, 3, 4])
        a.c16(3, v); a.inv(0x71, ivo, [3]); a.mro(3); a.inv(0x6e, bset, [12, 2, 3])
    a.inv(0x6e, devid, [14]); a.mro(2); a.cs(3, S('9')); a.inv(0x6e, oeq, [3, 2]); a.mr(3); a.b21(0x38, 3, 'fe9')   # X96_083: burst too
    a.t21(0x22, 2, tKEY); a.cs(3, S('vivo.control.extLensInfo')); a.t21(0x1c, 4, tIARR); a.inv(0x70, kinit, [2, 3, 4])
    a.c4(4, 3); a.raw(0x23 | 3 << 8 | 4 << 12, tIARR)
    for i, v in enumerate((1, 200, 2)): a.c16(5, v); a.c4(4, i); a.raw(0x4b | 5 << 8, 3 | 4 << 8)
    a.inv(0x6e, bset, [12, 2, 3])
    a.L('fe9')
    # X96_076: HDR+e = GCam planned a payload burst (>= 3 frames, < 1.5 s ago) -> our 50 MP burst uses GCam's planned
    #   exposure / ISO (incl. the shot EV). ZSL (2 PSL frames or none) keeps the viewfinder (ZSL frame) exposure.
    # X96_076: GCam can start a ZSL shot from its buffer (createHdrPlusFrame -> fire) a few ms BEFORE it builds the PSL
    #   requests (Lldp.b = the plan): wait up to 300 ms for a fresh plan (< 1.5 s old) before deciding the exposure.
    a.c4(6, 0)
    a.L('pw'); a.cs(0, S('X96PT')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'pws')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2); a.inv(0x71, now, []); a.mrw(4)
    a.raw(0x9c | 4 << 8, 4 | 2 << 8); a.raw(0x16 | 2 << 8, 1500); a.raw(0x31 | 0 << 8, 4 | 2 << 8); a.b21(0x3b, 0, 'pws')
    # X96_076: fresh X96PT is set at Lldp.b ENTRY, the exposure (X96PET) only in the following Lldp.d -> wait for X96PET too
    a.cs(0, S('X96PET')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x39, 13, 'pwd')
    a.L('pws'); a.raw(0xd8 | 6 << 8, 6 | 1 << 8); a.c16(0, 30); a.b22(0x35, 6, 0, 'pwd')
    a.c16(2, 10); a.raw(0x81 | 2 << 8 | 2 << 12); a.inv(0x71, sleep, [2, 3]); a.go('pw')
    a.L('pwd')
    for k in ('X96ZM', 'X96ZET', 'X96ZISO', 'X96ZL', 'X96ZH'): a.cs(0, S(k)); a.inv(0x72, mrem, [9, 0])
    a.cs(0, S('X96PT')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'npl')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2); a.inv(0x71, now, []); a.mrw(4)
    a.raw(0x9c | 4 << 8, 4 | 2 << 8); a.raw(0x16 | 2 << 8, 1500); a.raw(0x31 | 0 << 8, 4 | 2 << 8); a.b21(0x3c, 0, 'npl')
    a.cs(0, S('X96PSZ')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'npl')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(2); a.raw(0x16 | 4 << 8, 3)
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(6); a.b21(0x39, 6, 'pl3'); a.raw(0x16 | 4 << 8, 1)   # X96_076: ZSL: PSL plan (>= 1)
    a.L('pl3'); a.raw(0x31 | 0 << 8, 2 | 4 << 8); a.b21(0x3a, 0, 'npl')
    a.cs(0, S('X96PET')); a.inv(0x72, mget, [9, 0]); a.mro(2); a.b21(0x38, 2, 'npl')
    a.cs(0, S('X96PISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.b21(0x38, 3, 'npl')
    # X96_076: ZSL sanity check. In dark scenes GCam's PSL plan is far below what it wants for the merge (log 56b691e2:
    #   plan x0.011-0.022 of the viewfinder TET, while the merge wanted ~ the viewfinder TET -> 6 stops under, noise).
    #   Plan TET / viewfinder (ZSL frame) TET < 0.2 -> ignore the plan, keep the viewfinder exposure.
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(6); a.b21(0x39, 6, 'pok')
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'pok')
    a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(4); a.raw(0x86 | 4 << 8 | 4 << 12)
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.b21(0x38, 13, 'pok')
    a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(0); a.raw(0x83 | 6 << 8 | 0 << 12); a.raw(0xcd | 4 << 8 | 6 << 12)   # v4 = vf TET
    a.raw(0x07 | 13 << 8 | 2 << 12); a.t21(0x1f, 13, tLNG); a.inv(0x6e, llv, [13]); a.mrw(0); a.raw(0x86 | 0 << 8 | 0 << 12)
    a.raw(0x07 | 13 << 8 | 3 << 12); a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(6); a.raw(0x83 | 7 << 8 | 6 << 12)
    a.raw(0xcd | 0 << 8 | 7 << 12); a.raw(0xce | 0 << 8 | 4 << 12); a.raw(0x8c | 6 << 8 | 0 << 12)          # v6 = plan / vf
    a.raw(0x14 | 7 << 8, 0xCCCD, 0x3E4C); a.raw(0x2d | 8 << 8, 6 | 7 << 8); a.b21(0x3a, 8, 'plo')       # < 0.2: dark scene
    # X96_092: plan above the viewfinder exposure -> viewfinder exposure kept (8.3 rule: burst = viewfinder exposure,
    #   only cut down to GCam's target, never raised). Log 15:09:22: tele session just opened, AE still converging
    #   (30 ms ISO 1950 -> 10 ms ISO 206), plan 63 ms ISO 1526 = 47x the converged viewfinder -> 'overexposed 860 %'.
    a.raw(0x14 | 7 << 8, 0x0000, 0x3F80); a.raw(0x2d | 8 << 8, 6 | 7 << 8); a.b21(0x3d, 8, 'pok')       # <= 1.0: use the plan
    # X96_099: viewfinder exposure kept (dark < 0.2 / > 1.0) -> still tell the frame metadata step our frame's TET
    #   (X96ZM / X96ZET / X96ZISO, delivered ISO X96DISO first): log 132af481 tele 80 ms ISO 12800 ZSL frames, our 50 MP
    #   frames delivered ISO 3200 -> GCam's noise model 4x too high = merge too permissive = ghosts (HDR+e consistent)
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96ZET')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96ZISO')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96ZM')); a.inv(0x72, mput, [9, 0, 0])
    a.cs(0, S('X96ZH')); a.inv(0x72, mput, [9, 0, 0])   # X96_102: viewfinder exposure kept -> ISO clamp only (log 916ace52: x6.01 vs the replaced ZSL frame)
    a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); app(a, 13, 0, 'X96_092 ZSL: GCam PSL plan is x'); a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [13, 6])
    app(a, 13, 0, ' of the viewfinder exposure (> 1.0) -> viewfinder exposure kept, frame metadata at our delivered TET (X96_099)')
    a.inv(0x6e, sbt, [13]); a.mro(0); a.inv(0x71, lg, [0]); a.go('npl')
    a.L('plo')
    # X96_099: viewfinder exposure kept (dark < 0.2 / > 1.0) -> still tell the frame metadata step our frame's TET
    #   (X96ZM / X96ZET / X96ZISO, delivered ISO X96DISO first): log 132af481 tele 80 ms ISO 12800 ZSL frames, our 50 MP
    #   frames delivered ISO 3200 -> GCam's noise model 4x too high = merge too permissive = ghosts (HDR+e consistent)
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96ZET')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(13); a.cs(0, S('X96ZISO')); a.inv(0x72, mput, [9, 0, 13])
    a.cs(0, S('X96ZM')); a.inv(0x72, mput, [9, 0, 0])
    a.cs(0, S('X96ZH')); a.inv(0x72, mput, [9, 0, 0])   # X96_102: viewfinder exposure kept -> ISO clamp only (log 916ace52: x6.01 vs the replaced ZSL frame)
    a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); app(a, 13, 0, 'X96_076 ZSL: GCam PSL plan is x'); a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [13, 6])
    app(a, 13, 0, ' of the viewfinder exposure (< 0.2, dark scene) -> viewfinder exposure kept, frame metadata at our delivered TET (X96_099)')
    a.inv(0x6e, sbt, [13]); a.mro(0); a.inv(0x71, lg, [0]); a.go('npl')
    a.L('pok')
    # X96_079: ZSL at the PSL plan = 1 stop under it (ISO / 2, or ET / 2 below ISO 200). GCam's PSL plan comes from the
    #   viewfinder stats; the merged 50 MP base frame sees small highlights the 12 MP stats miss (zip 230953241: plan
    #   short 798 ms, base-frame AE wants 383 ms -> 'base frame overexposed 108%, 87% lighter, highlights blown').
    #   GCam can add gain to a darker burst but cannot recover clipped highlights.
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(6); a.b21(0x39, 6, 'zh0')
    a.t21(0x1f, 3, tINTc); a.inv(0x6e, ivl, [3]); a.mr(6); a.c16(7, 143); a.b22(0x34, 6, 7, 'zhe')
    a.raw(0xda | 6 << 8, 6 | 10 << 8); a.raw(0xdb | 6 << 8, 6 | 10 << 8); a.inv(0x71, ivo, [6]); a.mro(3); a.go('zh1')   # X96_091: ISO x1.0 (was X96_080 x0.7)
    a.L('zhe'); a.t21(0x1f, 2, tLNG); a.inv(0x6e, llv, [2]); a.mrw(6); a.raw(0x84 | 6 << 8 | 6 << 12); a.raw(0xdb | 6 << 8, 6 | 10 << 8); a.raw(0xda | 6 << 8, 6 | 10 << 8); a.raw(0x81 | 6 << 8 | 6 << 12)   # X96_091: ET x1.0 (was X96_080 x0.7) (ns fits int: /10 then x7)
    a.inv(0x71, lvo, [6, 7]); a.mro(2)
    a.L('zh1'); a.t21(0x22, 6, tSB); a.inv(0x70, sbi, [6]); app(a, 6, 7, 'X96_091 ZSL: at the PSL plan (x1.0, same exposure scale as 8.3)')
    a.inv(0x6e, sbt, [6]); a.mro(7); a.inv(0x71, lg, [7])
    a.L('zh0')
    # X96_100: HDR+e too. X96_101: HDR+e marked X96ZH -> only the ISO clamp is corrected (delivered / plan ISO): the
    #   replaced HDR+e frame's own TET is no reference (log c40ff229: x0.15 .. x1.97 -> noisy / wrong brightness)
    a.cs(0, S('X96ZET')); a.inv(0x72, mput, [9, 0, 2]); a.cs(0, S('X96ZISO')); a.inv(0x72, mput, [9, 0, 3])   # = GCam's plan
    a.cs(0, S('X96ZM')); a.inv(0x72, mput, [9, 0, 0])
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(6); a.b21(0x38, 6, 'pzm')
    a.cs(0, S('X96ZH')); a.inv(0x72, mput, [9, 0, 0])
    # X96_103: HDR+e exposure floor (owner: 'tell GCam the real exposure'). GCam 9.6 plans HDR+e far under the viewfinder
    #   (log a3e25b0b: 7.4 ms ISO 50 vs viewfinder 10 ms ISO 163 = x0.23 -> dark, blotchy lifted shadows; 8.3 plans
    #   near the viewfinder). k = 0.5 x viewfinder TET / plan TET; k > 1 -> ISO x k (max 3200, exposure time kept = no
    #   extra blur / ghosts). The metadata step (X96ZH) then tells GCam delivered / plan ISO = the real exposure.
    a.cs(0, S('X96ET')); a.inv(0x72, mget, [9, 0]); a.mro(0); a.b21(0x38, 0, 'pzm')
    a.t21(0x1f, 0, tLNG); a.inv(0x6e, llv, [0]); a.mrw(4); a.raw(0x86 | 4 << 8 | 4 << 12)                  # v4 = vf ET
    a.cs(0, S('X96ISO')); a.inv(0x72, mget, [9, 0]); a.mro(0); a.b21(0x38, 0, 'pzm')
    a.t21(0x1f, 0, tINTc); a.inv(0x6e, ivl, [0]); a.mr(0); a.raw(0x83 | 6 << 8 | 0 << 12); a.raw(0xcd | 4 << 8 | 6 << 12)   # v4 = vf TET
    # X96_118: no floor in bright light (viewfinder TET < 10 ms at ISO 100 = 1e9 ns*ISO): GCam's short plan protects the
    #   highlights (log 7cfd3879 14:13:31: floor ISO 50 -> 111, gain x2.22 -> clipped sky / 2.22 = grey, nothing above ~220)
    a.raw(0x18 | 6 << 8, 0, 0, 0xCD65, 0x41CD); a.raw(0x2f | 0 << 8, 4 | 6 << 8); a.b21(0x3a, 0, 'pzb')
    a.t21(0x1f, 2, tLNG); a.inv(0x6e, llv, [2]); a.mrw(6); a.raw(0x86 | 6 << 8 | 6 << 12); a.raw(0xce | 4 << 8 | 6 << 12)    # / plan ET
    a.t21(0x1f, 3, tINTc); a.inv(0x6e, ivl, [3]); a.mr(0); a.raw(0x83 | 6 << 8 | 0 << 12); a.raw(0xce | 4 << 8 | 6 << 12)    # / plan ISO
    a.raw(0x18 | 6 << 8, 0, 0, 0, 16352); a.raw(0xcd | 4 << 8 | 6 << 12)                                                             # v4 = k
    a.raw(0x18 | 6 << 8, 0, 0, 0, 16368); a.raw(0x2f | 0 << 8, 4 | 6 << 8); a.b21(0x3d, 0, 'pzm')                                   # k <= 1: plan kept
    a.inv(0x6e, ivl, [3]); a.mr(0); a.raw(0x83 | 6 << 8 | 0 << 12); a.raw(0xcd | 6 << 8 | 4 << 12); a.raw(0x8a | 0 << 8 | 6 << 12)
    a.c16(4, 3200); a.b22(0x37, 0, 4, 'hfc'); a.raw(0x01 | 0 << 8 | 4 << 12)
    a.L('hfc'); a.inv(0x71, ivo, [0]); a.mro(3)
    a.t21(0x22, 4, tSB); a.inv(0x70, sbi, [4]); app(a, 4, 5, 'X96_103 HDR+e floor: plan under 0.5 x the viewfinder TET -> ISO raised to ')
    a.inv(0x6e, sbI, [4, 0]); app(a, 4, 5, ', exposure kept; GCam told delivered / plan ISO'); a.inv(0x6e, sbt, [4]); a.mro(5); a.inv(0x71, lg, [5])
    a.go('pzm')
    a.L('pzb'); a.cs(0, S('X96_118 HDR+e floor skipped: bright scene (viewfinder TET < 10 ms @ ISO 100), GCam plan kept')); a.inv(0x71, lg, [0])
    # X96_143: One shared scene meter and capture exposure policy for ER/SR/GR.
    # The previous independent GR 2x, HDR+e ISO floor and ZSL plan branches
    # competed with one another. Override their outcome HERE, after they finished
    # deciding the frame metadata, and before the RAW50 AE_OFF requests are built.
    a.L('pzm'); a.go('x143pol')
    a.L('npl')
    a.cs(0, S('X96VET')); a.inv(0x72, mget, [9, 0]); a.mro(2); a.b21(0x38, 2, 'noae')
    a.cs(0, S('X96VISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.b21(0x38, 3, 'noae')
    # X96_147: restore X96_144 independent viewfinder exposure policy.
    a.L('x143pol')
    a.cs(0, S('X96VET')); a.inv(0x72, mget, [9, 0]); a.mro(6); a.b21(0x38, 6, 'x143save')
    a.cs(0, S('X96VISO')); a.inv(0x72, mget, [9, 0]); a.mro(7); a.b21(0x38, 7, 'x143save')
    a.iof(0, 6, tLNG); a.b21(0x38, 0, 'x143save')
    a.iof(0, 7, tINTc); a.b21(0x38, 0, 'x143save')
    # X96_144: Manual SS follows the actual GCam Pro shutter slider, not
    # CaptureResult.AE_MODE (which stayed ON for manually set 1/2 s).
    a.cs(0, S('X96MANUALNS')); a.inv(0x72, mget, [9, 0]); a.mro(8)
    a.iof(0, 8, tLNG); a.b21(0x38, 0, 'x143auto')
    a.raw(0x07 | 2 << 8 | 8 << 12)     # selected Long nanoseconds
    a.cs(0, S('X96PISO')); a.inv(0x72, mget, [9, 0]); a.mro(3); a.iof(0, 3, tINTc); a.b21(0x39, 0, 'mpiso204')   # X96_204: GCam manual ISO
    a.raw(0x07 | 3 << 8 | 7 << 12)     # preview ISO Integer (no plan ISO)
    a.L('mpiso204')
    a.t21(0x22, 0, tSB); a.inv(0x70, sbi, [0]); app(a, 0, 4, 'X96_147 MANUAL SS request ns=')
    a.inv(0x6e, sbo, [0, 2]); app(a, 0, 4, ' ISO=')
    a.inv(0x6e, sbo, [0, 3]); a.inv(0x6e, sbt, [0]); a.mro(0); a.inv(0x71, lg, [0])
    a.go('x143save')
    a.L('x143auto')
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(8)
    a.b21(0x38, 8, 'x143zsl')
    # HDR+ Enhanced: metered total exposure vET * vISO, independently of
    # GCam's mode-specific plan; analog ISO capped at 3200, SS at 200 ms.
    # Use double arithmetic to avoid 32-bit overflow (80ms * ISO 12800).
    a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(8)
    a.raw(0x01 | 0 << 8 | 8 << 12)       # target ISO = VF ISO
    a.c16(8, 3200); a.b22(0x37, 0, 8, 'x143ehiso')  # if <=3200
    a.raw(0x01 | 0 << 8 | 8 << 12)
    a.L('x143ehiso'); a.inv(0x71, g.M(ME, 'tele205', '(I)I'), [0]); a.mr(0)   # X96_205 tele gain cap
    a.c16(8, 50); a.b22(0x37, 8, 0, 'x143ehi2')  # if 50<=ISO
    a.raw(0x01 | 0 << 8 | 8 << 12)
    a.L('x143ehi2')
    a.t21(0x1f, 6, tLNG); a.inv(0x6e, llv, [6]); a.mrw(4)  # v4:v5 VF ET long
    a.raw(0x86 | 4 << 8 | 4 << 12)        # long-to-double v4:v5
    # VF ISO int stored in v8? Refresh from v7 was overwritten above; instead
    # original VF ISO is still available from properties as X96ISO.
    a.cs(8, S('X96VISO')); a.inv(0x72, mget, [9, 8]); a.mro(8)
    a.t21(0x1f, 8, tINTc); a.inv(0x6e, ivl, [8]); a.mr(8)
    a.raw(0x83 | 6 << 8 | 8 << 12)        # int-to-double v6:v7, v8 (VF ISO)
    a.raw(0xcd | 4 << 8 | 6 << 12)        # mul-double/2addr v4:v5, v6:v7
    a.raw(0x83 | 6 << 8 | 0 << 12)        # int-to-double v6:v7, v0 (target ISO)
    a.raw(0xce | 4 << 8 | 6 << 12)        # div-double/2addr v4:v5, v6:v7
    a.raw(0x8b | 4 << 8 | 4 << 12)        # double-to-long v4:v5
    # X96_144: Enhanced uses 2x preview exposure *time* (genuinely more
    # light instead of HDR+E = preview). GR/SR/ER share identical policy.
    a.raw(0x16 | 6 << 8, 2)              # const-wide/16 v6:v7, 2
    a.raw(0xbd | 4 << 8 | 6 << 12)       # mul-long/2addr v4:v5, v6:v7
    # Clamp target shutter at 200 ms.
    a.raw(0x18 | 6 << 8, 200000000 & 65535, (200000000 >> 16) & 65535, 0, 0)
    a.raw(0x31 | 8 << 8, 4 | 6 << 8)     # cmp-long v8, v4:v5, v6:v7
    a.b21(0x3d, 8, 'x143ehcap')          # if v8 <=0
    a.raw(0x04 | 4 << 8 | 6 << 12)       # move-wide v4,v6
    a.L('x143ehcap')
    a.c4(8, 1); a.inv(0x71, g.M(ME, 'balET212', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO212', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_212 (209 inside)
    a.inv(0x71, lvo, [4, 5]); a.mro(2)
    a.inv(0x71, ivo, [0]); a.mro(3)
    a.go('x143save')
    a.L('x143zsl')
    # ZSL: 50 ms cap for quicker frames; ISO 0.85 of current preview meter,
    # capped at 3200. This deliberately trades some brightness for speed.
    a.t21(0x1f, 7, tINTc); a.inv(0x6e, ivl, [7]); a.mr(0)
    a.c16(8, 3200); a.b22(0x37, 0, 8, 'x143ziso')
    a.raw(0x01 | 0 << 8 | 8 << 12)
    a.L('x143ziso'); a.inv(0x71, g.M(ME, 'tele205', '(I)I'), [0]); a.mr(0)   # X96_205 tele gain cap
    a.cs(8, S('x96_exp153.txt')); a.inv(0x71, flag154, [8]); a.mr(8); a.b21(0x39, 8, 'zold154')
    a.cs(8, S('X96_154 ZSL metered ISO retained (no 0.85 reduction)')); a.inv(0x71, lg, [8]); a.go('ziso154')
    a.L('zold154'); a.raw(0xda | 0 << 8, 0 | 17 << 8); a.raw(0xdb | 0 << 8, 0 | 20 << 8)
    a.L('ziso154'); a.c16(8, 50); a.b22(0x37, 8, 0, 'x143zisof')
    a.raw(0x01 | 0 << 8 | 8 << 12)
    a.L('x143zisof')
    a.t21(0x1f, 6, tLNG); a.inv(0x6e, llv, [6]); a.mrw(4)
    a.raw(0x18 | 6 << 8, 50000000 & 65535, (50000000 >> 16) & 65535, 0, 0)
    a.raw(0x31 | 8 << 8, 4 | 6 << 8)
    a.b21(0x3d, 8, 'x143zcap')  # if v4:v5<=50ms
    a.raw(0x04 | 4 << 8 | 6 << 12)
    a.L('x143zcap')
    a.c4(8, 0); a.inv(0x71, g.M(ME, 'balET212', '(JII)J'), [4, 5, 0, 8]); a.mrw(6); a.inv(0x71, g.M(ME, 'balISO212', '(JII)I'), [4, 5, 0, 8]); a.mr(0); a.raw(0x04 | 4 << 8 | 6 << 12)   # X96_212 (209 inside)
    a.inv(0x71, lvo, [4, 5]); a.mro(2)
    a.inv(0x71, ivo, [0]); a.mro(3)
    a.L('x143save'); a.inv(0x71, g.M(ME, 'freeze212', '()V'), [])   # X96_212
    # Record the actual chosen exposure as the metadata baseline. The sensor
    # delivered values are reconciled in X96_138/X96C callbacks as before.
    a.cs(0, S('X96ZET')); a.inv(0x72, mput, [9, 0, 2])
    a.cs(0, S('X96ZISO')); a.inv(0x72, mput, [9, 0, 3])
    a.cs(0, S('X96ZM')); a.inv(0x72, mput, [9, 0, 2])
    a.inv(0x71, g.M(ME, 'he', '()Z'), []); a.mr(8)
    a.b21(0x38, 8, 'x143noenh')
    a.cs(0, S('X96ZH')); a.inv(0x72, mput, [9, 0, 2]); a.go('x143enhdone')
    a.L('x143noenh'); a.cs(0, S('X96ZH')); a.inv(0x72, mrem, [9, 0])
    a.L('x143enhdone')
    a.cs(0, S('X96ET')); a.inv(0x72, mput, [9, 0, 2])
    a.cs(0, S('X96ISO')); a.inv(0x72, mput, [9, 0, 3])
    a.t21(0x22, 6, tSB); a.inv(0x70, sbi, [6])
    app(a, 6, 7, 'X96_147 POLICY_REQUEST enhanced=')
    a.inv(0x6e, sbz, [6, 8]); app(a, 6, 7, ' requestedETns=')
    a.inv(0x6e, sbo, [6, 2]); app(a, 6, 7, ' requestedISO=')
    a.inv(0x6e, sbo, [6, 3]); app(a, 6, 7, ' (independent VF policy; actual from SENSOR_RESULT)')
    a.inv(0x6e, sbt, [6]); a.mro(7); a.inv(0x71, lg, [7])
    a.cs(0, S('X96RISO')); a.inv(0x72, mput, [9, 0, 3])          # requested ISO frozen at fire
    a.raw(0x62 | 4 << 8, qAE); a.c4(5, 0); a.inv(0x71, ivo, [5]); a.mro(5); a.inv(0x6e, bset, [12, 4, 5])
    a.raw(0x62 | 4 << 8, qET); a.inv(0x6e, bset, [12, 4, 2]); a.raw(0x62 | 4 << 8, qISO); a.inv(0x6e, bset, [12, 4, 3])
    # X96_144: Manual 1/2s requires an explicit >= exposure frame duration.
    a.cs(4, S('X96MANUALNS')); a.inv(0x72, mget, [9, 4]); a.mro(4)
    a.iof(5, 4, tLNG); a.b21(0x38, 5, 'x144noFD')
    a.t21(0x1f, 4, tLNG); a.inv(0x6e, llv, [4]); a.mrw(6)
    a.raw(0x18 | 4 << 8, 10000000 & 0xffff, (10000000 >> 16) & 0xffff, 0, 0)
    a.raw(0xbb | 6 << 8 | 4 << 12)  # add-long/2addr v6:v7, v4:v5
    a.inv(0x71, lvo, [6, 7]); a.mro(4)
    a.raw(0x62 | 5 << 8, qFD); a.inv(0x6e, bset, [12, 5, 4])
    a.L('x144noFD')
    a.L('noae')
    # X96_076: focus lock. Our 50 MP request (STILL template) ran vivo's continuous-picture AF with no regions, so the lens
    #   could move away from where GCam focused (tap focus, AF lock). Now AF OFF + LENS_FOCUS_DISTANCE = the latest ZSL
    #   frame's focus distance (X96FD), i.e. exactly where the viewfinder was focused at the shutter.
    a.cs(0, S('X96FD')); a.inv(0x72, mget, [9, 0]); a.mro(2); a.b21(0x38, 2, 'nofd')
    # X96_076: focus lock removed (all frames came out soft on the f/1.85 main); the camera's own AF stays on.
    a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); app(a, 13, 3, 'X96_076 AF left on (no focus lock), viewfinder focus was '); a.inv(0x6e, sbo, [13, 2])
    a.inv(0x6e, sbt, [13]); a.mro(3); a.inv(0x71, lg, [3])
    a.L('nofd')
    a.t21(0x22, 2, tKEY); a.cs(3, S('vivo.control.forceSensorMode')); a.t21(0x1c, 4, tIARR); a.inv(0x70, kinit, [2, 3, 4])
    a.c4(5, 1); a.raw(0x23 | 3 << 8 | 5 << 12, tIARR); a.c4(4, 3)
    a.cs(6, S('X96ID')); a.inv(0x72, mget, [9, 6]); a.mro(6); a.b21(0x38, 6, 'rw')
    a.cs(5, S('5')); a.inv(0x6e, oeq, [5, 6]); a.mr(5); a.b21(0x38, 5, 'rw4'); a.c4(4, 1); a.go('rw')
    a.L('rw4'); a.cs(5, S('4')); a.inv(0x6e, oeq, [5, 6]); a.mr(5); a.b21(0x38, 5, 'rw'); a.c4(4, 4)
    a.L('rw'); a.c4(5, 0); a.raw(0x4b | 4 << 8, 3 | 5 << 8)
    # X96_105: 3-way remosaic switch = LMC's per-lens 'Sensor bayer pattern' (pref_sensor_bayer_pattern_key), which
    #   also sets GCam's StaticMetadata CFA (Ltbt.x): 0 default -> ER (quad + Ed's remosaic per frame), 1..4 Bayer ->
    #   SR (no forceSensorMode: vivo's HAL remosaic, frames to GCam as they come), 5..9 Quad -> GR (quad RAW to GCam,
    #   GCam remosaics after its merge).
    a.cs(5, S('quick_save')); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I'), [5]); a.mr(5); a.b21(0x38, 5, 'fsm')   # X96_106: global 0 ER / 1 SR / 2 GR
    a.c4(4, 2); a.b22(0x35, 5, 4, 'fsm')                                        # >= 5 (Quad, GR): quad mode as ER
    a.cs(4, S('X96_107 SR: no forceSensorMode on the 50 MP burst (vivo HAL remosaic)')); a.inv(0x71, lg, [4]); a.go('nfs')
    a.L('fsm')
    a.inv(0x6e, bset, [12, 2, 3])
    a.L('nfs')
    # 160 still AF: automatic main and physical ID5. Never freeze focus
    # or set a guessed distance. Check original request mode and idle trigger.
    a.cs(0,S('x96_still_af156.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'afdone156')
    a.cs(0,S('X96MANUALNS')); a.inv(0x72,mget,[9,0]); a.mro(0); a.b21(0x39,0,'afdone156')
    # Keep established main behavior; use real device ID (not the remapped X96ID) for ID5 only.
    a.cs(0,S('X96ID')); a.inv(0x72,mget,[9,0]); a.mro(0); a.cs(1,S('3')); a.inv(0x6e,oeq,[1,0]); a.mr(0); a.b21(0x39,0,'main212')   # X96_212
    a.inv(0x6e,devid,[14]); a.mro(0); a.cs(1,S('5')); a.inv(0x6e,oeq,[1,0]); a.mr(0); a.b21(0x38,0,'afdone156')
    a.cs(0,S('x96_tele_af159.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'afdone156')
    # X96_208: tele burst focus lock at the viewfinder focus (AF OFF + LENS_FOCUS_DISTANCE = X96FD Float >= 0).
    a.cs(0,S('x96_tele_aflock208_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'nolock208')
    a.cs(0,S('X96FD')); a.inv(0x72,mget,[9,0]); a.mro(2); a.iof(0,2,tFLT); a.b21(0x38,0,'nolock208'); a.t21(0x1f,2,tFLT)
    a.inv(0x6e,fltv,[2]); a.mr(0); a.c4(1,0); a.raw(0x2d|1<<8,0|1<<8); a.b21(0x3a,1,'nolock208')   # cmpl-float v1, v0, 0 ; < 0 / NaN -> no lock
    a.raw(0x62|0<<8,qAFM); a.c4(1,0); a.inv(0x71,ivo,[1]); a.mro(1); a.inv(0x6e,bset,[12,0,1])
    a.raw(0x62|0<<8,qLFD); a.inv(0x6e,bset,[12,0,2])
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_208 TELE_AF_LOCK AF OFF, focus distance '); a.inv(0x6e,sbo,[0,2]); app(a,0,1,' (viewfinder focus at shutter)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.go('afdone156')
    a.L('nolock208')
    a.cs(2,S('X96_160 STILL_AF picture->video (auto physical ID5, idle trigger)')); a.go('afcheck160')
    # X96_212: opt-in main burst focus pinned at the viewfinder focus (AF OFF + LENS_FOCUS_DISTANCE = X96FD Float >= 0)
    a.L('main212'); a.cs(0,S('x96_main_aflock212_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'afmain160')   # opt-in (X96_076: soft main frames)
    a.cs(0,S('X96FD')); a.inv(0x72,mget,[9,0]); a.mro(2); a.iof(0,2,tFLT); a.b21(0x38,0,'afmain160'); a.t21(0x1f,2,tFLT)
    a.inv(0x6e,fltv,[2]); a.mr(0); a.c4(1,0); a.raw(0x2d|1<<8,0|1<<8); a.b21(0x3a,1,'afmain160')   # < 0 / NaN -> continuous AF
    a.raw(0x62|0<<8,qAFM); a.c4(1,0); a.inv(0x71,ivo,[1]); a.mro(1); a.inv(0x6e,bset,[12,0,1])
    a.raw(0x62|0<<8,qLFD); a.inv(0x6e,bset,[12,0,2])
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_212 MAIN_AF_LOCK AF OFF, focus distance '); a.inv(0x6e,sbo,[0,2]); app(a,0,1,' (viewfinder focus at shutter)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.go('afdone156')
    a.L('afmain160'); a.cs(2,S('X96_157 STILL_AF picture->video (auto main ER/SR/GR, idle trigger)'))
    a.L('afcheck160')
    a.raw(0x62|0<<8,qAFM); a.inv(0x6e,bget,[12,0]); a.mro(1); a.iof(0,1,tINTc); a.b21(0x38,0,'afdone156'); a.t21(0x1f,1,tINTc); a.inv(0x6e,ivl,[1]); a.mr(0); a.c4(1,4); a.b22(0x33,0,1,'afdone156')
    a.raw(0x62|0<<8,g.Fd(CRQ,'CONTROL_AF_TRIGGER',QK)); a.inv(0x6e,bget,[12,0]); a.mro(1); a.iof(0,1,tINTc); a.b21(0x38,0,'afdone156'); a.t21(0x1f,1,tINTc); a.inv(0x6e,ivl,[1]); a.mr(0); a.b21(0x39,0,'afdone156')
    a.raw(0x62|0<<8,qAFM); a.c4(1,3); a.inv(0x71,ivo,[1]); a.mro(1); a.inv(0x6e,bset,[12,0,1]); a.inv(0x71,lg,[2])
    a.L('afdone156')
    a.inv(0x6e, irs, [11]); a.mro(13); a.inv(0x6e, badd, [12, 13]); a.inv(0x6e, bbuild, [12]); a.mro(13)
    a.inv(0x71, g.M(ME, 'bracket149', '('+BLD+CRQ+')'+CRQ), [12, 13]); a.mro(13)
    a.cs(0, S('X96REQ')); a.inv(0x72, mput, [9, 0, 13]); a.c16(1, 16); a.inv(0x71, ivo, [1]); a.mro(1)   # X96_076: 16 paced (12 + 16 = 28: 25 + 3 spare; 071 shot 1 lost 2 in the HAL)
    # X96_145: Manual >250 ms -> 6 full frames and zero paced extras.
    # Without this, 2 seconds * 28 frames > 56 seconds: X96 frame wait is 20s
    # and HDR+E can fail to save. Auto/ZSL/short SS retain 12+16.
    a.cs(2, S('X96MANUALNS')); a.inv(0x72, mget, [9, 2]); a.mro(2)
    a.iof(4, 2, tLNG); a.b21(0x38, 4, 'x145normalburst')
    a.t21(0x1f, 2, tLNG); a.inv(0x6e, llv, [2]); a.mrw(6)
    a.raw(0x18 | 4 << 8, 250000000 & 65535, (250000000 >> 16) & 65535, 0, 0)
    a.raw(0x31 | 5 << 8, 6 | 4 << 8); a.b21(0x3c, 5, 'x145longburst')
    a.L('x145normalburst')
    # 155: leave all manual shutter, HDR+E, ER/SR and other cameras untouched.
    # For auto main GR ZSL, move 8 of the 16 paced requests into the first batch.
    # Total requests and ImageReader capacity unchanged; optional conservative 16 and legacy 12.
    a.b21(0x39, 2, 'legacy155')   # X96MANUALNS present (even short manual SS)
    # 156: extend proven 20-frame main GR ZSL batch to automatic HDR+E.
    # Keep both immutable bracket requests and total frame count intact.
    a.inv(0x71, g.M(ME,'he','()Z'),[]); a.mr(6)
    a.b21(0x38,6,'cam156')
    a.cs(4,S('x96_hdrpace155.txt')); a.inv(0x71,flag154,[4]); a.mr(4); a.b21(0x39,4,'legacy155')
    a.L('cam156')
    a.cs(4,S('X96ID')); a.inv(0x72,mget,[9,4]); a.mro(4); a.cs(3,S('3')); a.inv(0x6e,oeq,[3,4]); a.mr(3); a.b21(0x39,3,'camok158')
    a.cs(3,S('5')); a.inv(0x6e,oeq,[3,4]); a.mr(3); a.b21(0x38,3,'legacy155')
    a.cs(4,S('x96_telepace157.txt')); a.inv(0x71,flag154,[4]); a.mr(4); a.b21(0x39,4,'legacy155')
    a.cs(3,S('X96_158 TELE_PACE eligible ID5')); a.inv(0x71,lg,[3]); a.L('camok158')
    a.cs(4,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[4]); a.mr(4); a.c4(3,2); a.b22(0x35,4,3,'mode157')
    a.b21(0x3a,4,'legacy155'); a.c4(3,1); a.b22(0x36,4,3,'legacy155')
    a.cs(4,S('x96_ersrpace156.txt')); a.inv(0x71,flag154,[4]); a.mr(4); a.b21(0x39,4,'legacy155')
    a.L('mode157')
    a.cs(4,S('x96_pace154.txt')); a.inv(0x71,g.M(ME,'flag154','('+STR+')Z'),[4]); a.mr(4); a.b21(0x39,4,'legacy155')
    a.cs(4,S('x96_pace16.txt')); a.inv(0x71,g.M(ME,'flag154','('+STR+')Z'),[4]); a.mr(4); a.b21(0x39,4,'mid155')
    a.c16(1,8); a.c16(4,20); a.b21(0x38,6,'z20_156'); a.cs(3,S('X96_158 PACE base initial=20 paced=8 total=28 auto eligible rear HDR+E')); a.go('set155')
    a.L('z20_156'); a.cs(3,S('X96_158 PACE base initial=20 paced=8 total=28 auto eligible rear ZSL')); a.go('set155')
    a.L('mid155'); a.c16(1,12); a.c16(4,16); a.b21(0x38,6,'z16_156'); a.cs(3,S('X96_158 PACE base initial=16 paced=12 total=28 auto eligible rear HDR+E')); a.go('set155')
    a.L('z16_156'); a.cs(3,S('X96_158 PACE base initial=16 paced=12 total=28 auto eligible rear ZSL')); a.go('set155')
    a.L('legacy155'); a.c16(1,16); a.c16(4,12); a.cs(3,S('X96_155 PACE initial=12 paced=16 total=28 legacy'))
    a.L('set155'); a.inv(0x71,lg,[3]); a.inv(0x71,g.M(ME,'init210','(I)V'),[4])   # X96_210
    a.c16(3,20); a.b22(0x33,4,3,'trimdone157')
    a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(3); a.b21(0x38,3,'trimdone157')
    a.cs(3,S('x96_trim156.txt')); a.inv(0x71,flag154,[3]); a.mr(3); a.b21(0x39,3,'trimdone157')
    a.cs(3,S('X96BRACKET157')); a.inv(0x72,mget,[9,3]); a.mro(3); a.b21(0x38,3,'trimdone157')
    a.cs(3,S('X96PSZ')); a.inv(0x72,mget,[9,3]); a.mro(3); a.iof(5,3,tLNG); a.b21(0x38,5,'trimdone157'); a.t21(0x1f,3,tLNG); a.inv(0x6e,llv,[3]); a.mrw(6)
    a.raw(0x16|2<<8,20); a.raw(0x31|5<<8,6|2<<8); a.b21(0x3a,5,'trimdone157')
    a.raw(0x16|2<<8,25); a.raw(0x31|5<<8,6|2<<8); a.b21(0x3c,5,'trimdone157')
    a.raw(0x84|3<<8|6<<12); a.raw(0xd8|1<<8,3|0xef<<8)  # plan+3-20 = plan-17
    a.t21(0x22,5,tSB); a.inv(0x70,sbi,[5]); app(a,5,2,'X96_157 TRIM initial=20 plan='); a.inv(0x6e,sbI,[5,3]); app(a,5,2,' paced='); a.inv(0x6e,sbI,[5,1]); a.inv(0x6e,sbt,[5]); a.mro(2); a.inv(0x71,lg,[2])
    a.L('trimdone157'); a.inv(0x71,ivo,[1]); a.mro(1)
    a.cs(0,S('X96N')); a.inv(0x72,mput,[9,0,1]); a.raw(0x01 | 1<<8 | 4<<12)
    a.go('x145burstready')
    a.L('x145longburst')
    a.c4(1, 0); a.inv(0x71, ivo, [1]); a.mro(1)
    a.cs(0, S('X96N')); a.inv(0x72, mput, [9, 0, 1])
    a.c16(1, 6)
    a.cs(0, S('X96_145 long manual SS: burst 6 frames, no paced extras'))
    a.inv(0x71, lg, [0])
    a.L('x145burstready')
    a.t21(0x22, 0, tCC); a.inv(0x70, ccinit, [0]); a.cs(5, S('X96CB148')); a.inv(0x72, mput, [9, 5, 0]); a.cs(5, S('X96H')); a.inv(0x72, mget, [9, 5]); a.mro(5); a.t21(0x1f, 5, tHND)
    # X96_077: the 12 in-flight captures go in ONE captureBurst: single capture() calls let the HAL slot a repeating
    #   (preview) request between the 1st and 2nd -> 66.7 ms gap after the first frame (log 56b691e2, every shot)
    a.inv(0x71, g.M(ME, 'tg', '()V'), [])   # X96_109: file name suffix again per shot (LMC's SetDefaults rebuilds the formatter)
    a.t21(0x22, 2, tAL); a.inv(0x70, g.M(AL, '<init>', '()V'), [2])
    a.cs(3, S('X96SHORT149')); a.inv(0x72, mrem, [9, 3]); a.mro(3); a.b21(0x38, 3, 'cl'); a.t21(0x1f, 3, tCRQ); a.inv(0x6e, aladd, [2, 3]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8)
    a.L('cl'); a.cs(3, S('X96UREQ189')); a.inv(0x72, mget, [9, 3]); a.mro(3); a.b21(0x38, 3, 'cl190'); a.t21(0x1f, 3, tCRQ); a.inv(0x6e, aladd, [2, 3]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8)   # X96_190: ultra first, one regular fewer
    a.L('cl190'); a.inv(0x6e, aladd, [2, 13]); a.raw(0xd8 | 1 << 8, 1 | 0xff << 8); a.b21(0x3c, 1, 'cl190')
    a.inv(0x71, g.M(ME, 'vparm191', '(' + SES + ')V'), [10])   # X96_191
    a.inv(0x6e, g.M(SES, 'captureBurst', '(' + LST + CB + HND + ')I'), [10, 2, 0, 5])
    a.cs(1,S('X96_150 FIRE generation callback installed')); a.inv(0x71,lg,[1])
    a.cs(0, S('X96_155 RAW50 initial captureBurst submitted; see PACE or long manual line for counts')); a.inv(0x71, lg, [0]); a.inv(0x71, g.M(ME, 'dg', '()V'), []); a.go('ret')
    a.L('nos'); a.cs(0, S('X96 fire: no main session / reader')); a.inv(0x71, lg, [0])
    a.L('t1')
    a.L('ret'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.t21(0x22, 1, tSB); a.inv(0x70, sbi, [1]); app(a, 1, 2, 'X96 fire EX ')
    a.inv(0x6e, sbo, [1, 0]); a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1]); a.raw(0x000e)
    w = a.done(); code_fire150 = (16, 2, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    a = A()
    def lgs(txt, reg=None, reg2=None):
        a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); a.cs(14, S(txt)); a.inv(0x6e, sbs, [13, 14])
        if reg is not None: a.inv(0x6e, sbI, [13, reg])
        if reg2 is not None: a.cs(14, S(' ')); a.inv(0x6e, sbs, [13, 14]); a.inv(0x6e, sbo, [13, reg2])
        a.inv(0x6e, sbt, [13]); a.mro(14); a.inv(0x71, lg, [14])
    # X96_076: GCam merges 10 different frames itself (HDR+ / Sabre get real hand-tremor shifts). Each quad frame is
    #   remosaiced on its own (Ed's ER, plus auto QSC / UW QSC) into a pool buffer and handed over as an X96F wrapper;
    #   the wrapper releases the pool buffer when GCam closes it. No pre-merge, GCam's own noise model.
    a.L('t0')
    # X96_105: ER only when the lens' 'Sensor bayer pattern' is default (0); SR (1..4) and GR (5..9) frames go to GCam as
    #   they come (SR already remosaiced by vivo, GR quad for GCam's own remosaic)
    a.cs(1, S('quick_save')); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I'), [1]); a.mr(1); a.b21(0x38, 1, 'er0')   # X96_106: global mode
    a.c4(2, 2); a.b22(0x35, 1, 2, 'gr0')
    a.t21(0x1f, 15, tPRW); a.inv(0x72, prwg, [15]); a.mro(3); a.c4(5, 0); a.inv(0x72, lget, [3, 5]); a.mro(3); a.t21(0x1f, 3, tPLV)   # X96_209 hot pixels (SR)
    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7)
    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_216 (SR)
    a.inv(0x71, g.M(ME, 'srdef217', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217: known stuck pairs (SR)
    a.c4(11, 0); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (SR, Bayer)
    a.inv(0x71, g.M(ME, 'dump214', '(' + OBJ + 'III)V'), [15, 9, 10, 11])   # X96_214
    a.inv(0x71, g.M(ME, 'hot209', '(' + BB + 'I)V'), [6, 7])
    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'plain')   # X96_113: merge 1 -> RAW16 unchanged
    lgs('X96_111 SR: vivo-remosaiced frame to GCam as RAW10')
    a.t21(0x1f, 15, tPRW); a.inv(0x72, prwg, [15]); a.mro(3); a.c4(5, 0); a.inv(0x72, lget, [3, 5]); a.mro(3); a.t21(0x1f, 3, tPLV)
    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7); a.raw(0x07 | 8 << 8 | 6 << 12)
    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, n_k, [6, 7, 9, 10]); a.mr(11); a.b21(0x39, 11, 'plain')
    a.t21(0x22, 3, tR); a.t21(0x1f, 15, tPNG); a.inv(0x70, rinit2, [3, 15, 6]); a.raw(0x11 | 3 << 8)
    # X96_110: GR + our per-colour auto QSC in place on the quad frame (N.c), then to GCam as quad
    a.L('gr0')
    a.t21(0x1f, 15, tPRW); a.inv(0x72, prwg, [15]); a.mro(3); a.c4(5, 0); a.inv(0x72, lget, [3, 5]); a.mro(3); a.t21(0x1f, 3, tPLV)
    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7)
    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'gr1lg')   # X96_217: GR3 RAW10 / GR1 RAW16
    lgs('X96_115 GR3: quad RAW to GCam as RAW10, merge 3, no QSC'); a.go('grgo')
    a.L('gr1lg'); lgs('X96_217 GR1: quad RAW16 to GCam, merge 1 (Sabre) with the quad CFA')
    a.L('grgo'); a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_215
    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10])   # X96_217: hot photosites / stuck pairs on GR too
    a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (GR, quad)
    a.inv(0x71, g.M(ME, 'dump214', '(' + OBJ + 'III)V'), [15, 9, 10, 11])   # X96_214
    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'plain')   # X96_217: GR1 = RAW16 as delivered
    a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, n_k, [6, 7, 9, 10]); a.mr(11); a.b21(0x39, 11, 'plain')
    a.t21(0x22, 3, tR); a.t21(0x1f, 15, tPNG); a.inv(0x70, rinit2, [3, 15, 6]); a.raw(0x11 | 3 << 8)
    a.L('er0')
    a.c4(14,0); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14])
    a.inv(0x71, getp, []); a.mro(0)
    a.t21(0x1f, 15, tPRW); a.inv(0x72, prwg, [15]); a.mro(3); a.c4(5, 0); a.inv(0x72, lget, [3, 5]); a.mro(3); a.t21(0x1f, 3, tPLV)
    a.inv(0x72, prvb, [3]); a.mro(6); a.inv(0x72, prvr, [3]); a.mr(7)
    a.inv(0x71, n_a, []); a.mro(8); a.b21(0x38, 8, 'nobuf')
    a.c16(9, 8160); a.c16(10, 6128)                                             # ER main: quad 8160 x 6128, mode 0 (Ed's remosaic)
    a.cs(1, S('X96ID')); a.inv(0x72, mget, [0, 1]); a.mro(3); a.b21(0x38, 3, 'dm')
    a.cs(1, S('5')); a.inv(0x6e, oeq, [1, 3]); a.mr(4); a.b21(0x38, 4, 'd4'); a.c16(10, 6144); a.go('dm')      # tele 8160 x 6144
    a.L('d4'); a.cs(1, S('4')); a.inv(0x6e, oeq, [1, 3]); a.mr(4); a.b21(0x38, 4, 'dm')
    a.c16(9, 8192); a.c16(10, 6144)                                             # UW 8192 x 6144 + QSC + focus weight
    a.cs(1, S('X96FD')); a.inv(0x72, mget, [0, 1]); a.mro(3); a.c4(5, 0); a.b21(0x38, 3, 'fk')
    a.iof(4, 3, tFLT); a.b21(0x38, 4, 'fk'); a.t21(0x1f, 3, tFLT); a.inv(0x6e, fltv, [3]); a.mr(4)
    a.raw(0x14 | 12 << 8, 35939, 16577); a.raw(0xc8 | 4 << 8 | 12 << 12)
    a.raw(0x14 | 12 << 8, 0, 16128); a.raw(0xc6 | 4 << 8 | 12 << 12); a.raw(0x87 | 5 << 8 | 4 << 12)
    a.b21(0x3b, 5, 'fk1'); a.c4(5, 0)
    a.L('fk1'); a.c16(12, 15); a.b22(0x37, 5, 12, 'fk'); a.c16(5, 15)
    a.L('fk'); a.raw(0xe0 | 5 << 8, 5 | 3 << 8); a.raw(0xde | 5 << 8, 5 | 4 << 8); a.raw(0xe0 | 5 << 8, 5 | 16 << 8); a.raw(0xb6 | 9 << 8 | 5 << 12)
    a.L('dm'); a.c4(11, 1); a.inv(0x71, g.M(ME, 'probe213', '(' + BB + 'IIII)V'), [6, 7, 9, 10, 11])   # X96_213 (ER, quad)
    a.inv(0x71, g.M(ME, 'dump214', '(' + OBJ + 'III)V'), [15, 9, 10, 11])   # X96_214
    a.inv(0x71, g.M(ME, 'hotq210', '(' + BB + 'III)V'), [6, 7, 9, 10]); a.c4(13, 0)   # X96_210 hot photosites (quad, before ER)
    a.L('qtry'); a.inv(0x71, n_q, [6, 7, 9, 10, 8]); a.mr(11); a.b21(0x38, 11, 'qok')
    a.c16(12, 22); a.b22(0x33, 11, 12, 'qfail')                     # rc 22 = native busy (another frame): wait, retry
    a.raw(0xd8 | 13 << 8, 13 | 1 << 8); a.c16(12, 250); a.b22(0x35, 13, 12, 'qfail')   # at most 250 x 20 ms
    a.c16(4, 20); a.raw(0x81 | 4 << 8 | 4 << 12); a.inv(0x71, sleep, [4, 5]); a.go('qtry')
    a.L('qok')
    a.c4(14,1); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14])
    a.c4(5, 7); a.raw(0x23 | 12 << 8 | 5 << 12, tTHRA); a.c4(4, 0)
    a.L('tl'); a.b22(0x35, 4, 5, 'tdn')
    a.t21(0x22, 13, tW); a.inv(0x70, winit, [13]); a.t21(0x22, 14, tTHR); a.inv(0x70, thi, [14, 13]); a.inv(0x6e, ths, [14])
    a.raw(0x4d | 14 << 8, 12 | 4 << 8); a.raw(0xd8 | 4 << 8, 4 | 1 << 8); a.go('tl')
    a.L('tdn'); a.c4(14,2); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14]); a.inv(0x71, n_w, []); a.c4(4, 0)
    a.L('jl'); a.b22(0x35, 4, 5, 'jdn'); a.raw(0x46 | 14 << 8, 12 | 4 << 8); a.inv(0x6e, thj, [14]); a.raw(0xd8 | 4 << 8, 4 | 1 << 8); a.go('jl')
    a.L('jdn'); a.c4(14,3); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14]); a.inv(0x71, n_f, []); a.mr(11); a.c4(14,4); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14])
    a.raw(0xd5 | 12 << 8 | 11 << 12, 0xff); a.b21(0x39, 12, 'ffail')
    a.cs(1, S('X96PFL')); a.inv(0x72, mget, [0, 1]); a.mro(3); a.b21(0x39, 3, 'inpl'); a.inv(0x72, mput, [0, 1, 1])
    a.inv(0x71, n_s, []); a.mro(3)
    lgs('X96_076 per-frame ER remosaic -> GCam merges the frames itself, f=', 11, 3)
    # X96_076: copy the remosaic back into the frame's own plane and free the pool slot at once, so a 21-frame
    #   burst uses one or two pool buffers instead of 21 x 100 MB (X96_050S was killed for memory after frame 21).
    a.L('inpl'); a.c16(12, 16384); a.b22(0x33, 7, 12, 'wrap')                   # plane stride must match the pool's
    BUF = 'Ljava/nio/Buffer;'
    a.inv(0x6e, g.M(BB, 'duplicate', '()' + BB), [6]); a.mro(1); a.inv(0x6e, g.M(BUF, 'clear', '()' + BUF), [1])
    a.inv(0x6e, g.M(BB, 'duplicate', '()' + BB), [8]); a.mro(2); a.inv(0x6e, g.M(BUF, 'clear', '()' + BUF), [2])
    a.inv(0x6e, g.M(BUF, 'remaining', '()I'), [1]); a.mr(4); a.inv(0x6e, g.M(BUF, 'remaining', '()I'), [2]); a.mr(5)
    a.b22(0x34, 5, 4, 'wrap')                                                   # pool smaller than plane: keep wrapper path
    a.inv(0x6e, g.M(BUF, 'limit', '(I)' + BUF), [2, 4])
    a.c4(14,5); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14]); a.inv(0x6e, g.M(BB, 'put', '(' + BB + ')' + BB), [1, 2]); a.c4(14,6); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14])
    a.inv(0x71, n_r, [8]); a.mr(4); a.raw(0x07 | 8 << 8 | 6 << 12)              # wrapper now holds the plane (N.r ignores it)
    a.inv(0x71, n_s, []); a.mro(3); lgs('X96_076 in-place, pool slots in use=', 4, 3)
    a.go('wrap')
    a.L('ffail'); a.inv(0x71, n_r, [8]); lgs('X96_076 remosaic finish rc=', 11); a.go('plain')
    a.L('qfail'); a.inv(0x71, n_r, [8]); lgs('X96_076 remosaic q rc=', 11); a.go('plain')   # no N.f: the job may be another frame's
    a.L('nobuf'); lgs('X96_076: no pool buffer'); a.go('plain')
    a.L('wrap'); a.c16(4, 16384); a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, g.M(ME, 'edge215', '(' + BB + 'III)V'), [8, 4, 9, 10])   # X96_216 (ER output)
    a.inv(0x71, g.M(ME, 'hot209', '(' + BB + 'I)V'), [8, 4])   # X96_209 hot pixels (ER)
    # X96_111: hand GCam packed RAW10 (merge3 / Sabre wants uint8) - pack in place (rows 16384 -> 10240 bytes)
    a.inv(0x71, g.M(ME, 'm3', '()Z'), []); a.mr(11); a.b21(0x38, 11, 'wr16')   # X96_113: merge 1 -> RAW16
    a.c4(14,7); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14]); a.c16(4, 16384); a.c16(9, 8192); a.c16(10, 6144); a.inv(0x71, n_k, [8, 4, 9, 10]); a.mr(11); a.c16(14,8); a.inv(0x71,g.M(ME,'stage163','(I)V'),[14]); a.b21(0x39, 11, 'wr16')
    a.t21(0x22, 3, tR); a.t21(0x1f, 15, tPNG); a.inv(0x70, rinit2, [3, 15, 8]); a.raw(0x11 | 3 << 8)
    a.L('wr16'); a.t21(0x22, 3, tF); a.t21(0x1f, 15, tPNG); a.inv(0x70, finit2, [3, 15, 8]); a.raw(0x11 | 3 << 8)
    a.L('plain'); a.raw(0x11 | 15 << 8)
    a.L('t1')
    a.L('h'); a.raw(0x0d | 0 << 8); a.t21(0x22, 13, tSB); a.inv(0x70, sbi, [13]); a.cs(14, S('X96 pre-merge EX ')); a.inv(0x6e, sbs, [13, 14])
    a.inv(0x6e, sbo, [13, 0]); a.inv(0x6e, sbt, [13]); a.mro(14); a.inv(0x71, lg, [14]); a.raw(0x11 | 15 << 8)
    w = a.done(); code_mg = (16, 1, 5, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # X96_161: timed wrapper, unchanged original native remosaic/packing implementation.
    code_mg160=code_mg
    clk=g.M('Landroid/os/SystemClock;','elapsedRealtime','()J')
    a=A(); a.inv(0x71,clk,[]); a.mrw(0); a.inv(0x71,g.M(ME,'mg160','('+OBJ+')'+OBJ),[6]); a.mro(5)
    a.L('t0'); a.inv(0x71,clk,[]); a.mrw(2); a.raw(0xbc|2<<8|0<<12); a.c16(1,9); a.inv(0x71,g.M(ME,'stage163','(I)V'),[1])
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_161 PREP_MS mode='); a.cs(1,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[1]); a.mr(1); a.inv(0x6e,sbI,[0,1]); app(a,0,1,' elapsed='); a.inv(0x6e,sbj,[0,2,3]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.L('t1'); a.raw(0x11|5<<8)
    a.L('h'); a.raw(0x0d); a.raw(0x11|5<<8); w=a.done(); code_mg=(7,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_032 dg(): which LMC lib patches are really in libgcastartup.so memory at shot time.
    #   lens suffix (LensValue.GetCurrentLens), lib base (/proc/self/maps, offset-0 mapping), for each patch: the pref value
    #   LMC stores (Pref.MenuValueString(key + suffix)), the address (RamPatcher$1.adr_*) and the 4 bytes in memory
    #   (/proc/self/mem), so we see whether the setting reached the library. Also the AWB profile prefs.
    STRc = STR
    a = A()
    a.L('t0')
    a.t21(0x22, 0, g.T(SB)); a.inv(0x70, sbi, [0]); a.cs(1, S('X96_076 libpatch lens=\'')); a.inv(0x6e, sbs, [0, 1])
    a.inv(0x71, g.M('Lmod/lens/LensValue;', 'GetCurrentLens', '()' + STR), []); a.mro(2); a.inv(0x6e, sbs, [0, 2])
    a.cs(1, S('\'')); a.inv(0x6e, sbs, [0, 1])
    FR = 'Ljava/io/FileReader;'; BR = 'Ljava/io/BufferedReader;'; RAF = 'Ljava/io/RandomAccessFile;'
    a.t21(0x22, 3, g.T(FR)); a.cs(8, S('/proc/self/maps')); a.inv(0x70, g.M(FR, '<init>', '(' + STR + ')V'), [3, 8])
    a.t21(0x22, 4, g.T(BR)); a.inv(0x70, g.M(BR, '<init>', '(Ljava/io/Reader;)V'), [4, 3])
    a.raw(0x16 | 6 << 8, 0)                                                     # base = 0L
    a.L('ml'); a.inv(0x6e, g.M(BR, 'readLine', '()' + STR), [4]); a.mro(5); a.b21(0x38, 5, 'md')
    ctn = g.M(STR, 'contains', '(Ljava/lang/CharSequence;)Z')
    a.cs(8, S('libgcastartup.so')); a.inv(0x6e, ctn, [5, 8]); a.mr(9); a.b21(0x38, 9, 'ml')
    a.cs(8, S(' 00000000 ')); a.inv(0x6e, ctn, [5, 8]); a.mr(9); a.b21(0x38, 9, 'ml')
    a.cs(8, S('-')); a.inv(0x6e, g.M(STR, 'indexOf', '(' + STR + ')I'), [5, 8]); a.mr(9); a.c4(10, 0)
    a.inv(0x6e, g.M(STR, 'substring', '(II)' + STR), [5, 10, 9]); a.mro(8); a.c16(9, 16)
    a.inv(0x71, g.M('Ljava/lang/Long;', 'parseLong', '(' + STR + 'I)J'), [8, 9]); a.mrw(6)
    a.L('md'); a.inv(0x6e, g.M(BR, 'close', '()V'), [4])
    a.cs(1, S(' base=0x')); a.inv(0x6e, sbs, [0, 1]); a.inv(0x71, g.M('Ljava/lang/Long;', 'toHexString', '(J)' + STR), [6, 7]); a.mro(1); a.inv(0x6e, sbs, [0, 1])
    # /proc/self/mem is blocked (SELinux): read with LMC's own native RamPatcher.readRegion(addr, len) on an
    #   instance made by Unsafe.allocateInstance (no constructor, so no re-patching)
    MTH_ = 'Ljava/lang/reflect/Method;'; FLD = 'Ljava/lang/reflect/Field;'; OA = '[' + OBJ; CA = '[' + CLS
    a.cs(8, S('sun.misc.Unsafe')); a.inv(0x71, fn, [8]); a.mro(3)
    a.cs(8, S('theUnsafe')); a.inv(0x6e, g.M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [3, 8]); a.mro(5)
    a.c4(9, 1); a.inv(0x6e, g.M(FLD, 'setAccessible', '(Z)V'), [5, 9]); a.c4(10, 0)
    a.inv(0x6e, g.M(FLD, 'get', '(' + OBJ + ')' + OBJ), [5, 10]); a.mro(5)                 # v5 = Unsafe
    a.c4(9, 1); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(CA))                                     # v8 = new Class[1]
    a.c4(10, 0); a.raw(0x1c | 9 << 8, g.T(CLS)); a.raw(0x4d | 9 << 8, 8 | 10 << 8)          # v8[0] = Class.class
    a.cs(9, S('allocateInstance')); a.inv(0x6e, g.M(CLS, 'getMethod', '(' + STR + CA + ')' + MTH_), [3, 9, 8]); a.mro(3)
    a.cs(8, S('com.RamPatcher')); a.inv(0x71, fn, [8]); a.mro(4)                           # v4 = RamPatcher.class
    a.c4(9, 1); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(OA)); a.c4(10, 0); a.raw(0x4d | 4 << 8, 8 | 10 << 8)
    a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [3, 5, 8]); a.mro(3)      # v3 = RamPatcher instance
    a.c4(9, 2); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(CA)); a.c4(10, 0)
    a.raw(0x62 | 9 << 8, g.Fd('Ljava/lang/Long;', 'TYPE', CLS)); a.raw(0x4d | 9 << 8, 8 | 10 << 8); a.c4(10, 1)
    a.raw(0x62 | 9 << 8, g.Fd(INT, 'TYPE', CLS)); a.raw(0x4d | 9 << 8, 8 | 10 << 8)
    a.cs(9, S('readRegion')); a.inv(0x6e, g.M(CLS, 'getDeclaredMethod', '(' + STR + CA + ')' + MTH_), [4, 9, 8]); a.mro(5)
    a.c4(9, 1); a.inv(0x6e, g.M(MTH_, 'setAccessible', '(Z)V'), [5, 9])                     # v5 = readRegion
    a.cs(8, S('com.RamPatcher$1')); a.inv(0x71, fn, [8]); a.mro(4)
    lvo = g.M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
    for fld, key in (('adr_lumadenose_skip', 'lib_lumadenose_skip_key'), ('adr_global_sharpening_switch', 'lib_global_sharpening_key'),
                     ('adr_SharpCoeff', 'lib_SharpCoeff_key'), ('adr_SabreDetail', 'lib_SabreDetail_key'),
                     ('adr_ExposureMinus', 'lib_ExposureMinus_key'), ('adr_ColorSatParamsShadow', 'lib_ColorSatParamsShadow_key'),
                     ('adr_ColorSatParamsLight', 'lib_ColorSatParamsLight_key'),
                     ('adr_Tuning_DenoiseParams_Level_Chroma', 'lib_Tuning_DenoiseParams_Level_Chroma_key')):
        a.cs(1, S(' | ' + key + '=')); a.inv(0x6e, sbs, [0, 1])
        a.cs(8, S(key)); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [8, 2]); a.mro(8)
        a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValueString', '(' + STR + ')' + STR), [8]); a.mro(8); a.inv(0x6e, sbs, [0, 8])
        a.cs(8, S(fld)); a.inv(0x6e, g.M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [4, 8]); a.mro(8)
        a.c4(9, 1); a.inv(0x6e, g.M(FLD, 'setAccessible', '(Z)V'), [8, 9]); a.c4(10, 0)
        a.inv(0x6e, g.M(FLD, 'getInt', '(' + OBJ + ')I'), [8, 10]); a.mr(9)
        a.cs(1, S(' adr=0x')); a.inv(0x6e, sbs, [0, 1]); a.inv(0x71, g.M(INT, 'toHexString', '(I)' + STR), [9]); a.mro(1); a.inv(0x6e, sbs, [0, 1])
        a.raw(0x81 | 10 << 8 | 9 << 12); a.raw(0xbb | 10 << 8 | 6 << 12)                       # v10:v11 = base + adr
        a.inv(0x71, lvo, [10, 11]); a.mro(10)
        a.c4(9, 2); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(OA)); a.c4(9, 0); a.raw(0x4d | 10 << 8, 8 | 9 << 8)
        a.c4(10, 4); a.inv(0x71, ivo, [10]); a.mro(10); a.c4(9, 1); a.raw(0x4d | 10 << 8, 8 | 9 << 8)
        a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [5, 3, 8]); a.mro(8)
        a.cs(1, S(' mem=')); a.inv(0x6e, sbs, [0, 1]); a.inv(0x6e, sbo, [0, 8])
    a.raw(0x07 | 15 << 8 | 5 << 12)                                                         # v15 = readRegion (kept)
    # X96_076: which library is really loaded: lib id string (0x49d256, LMC lib '695519190' / J0qZ 'J0qZ96xxx')
    #   and the GID14 T5 L1 luma denoise value (0x10a42a5: stock CDCCAC3F, J0qZ 00004040)
    for off, ln, tag in ((0x49d256, 9, ' | libid@49d256='), (0x10a42a5, 4, ' | gid14_t5_l1@10a42a5=')):
        a.cs(1, S(tag)); a.inv(0x6e, sbs, [0, 1])
        a.raw(0x14 | 9 << 8, off & 0xffff, off >> 16)                                       # const v9, off
        a.raw(0x81 | 10 << 8 | 9 << 12); a.raw(0xbb | 10 << 8 | 6 << 12)                       # v10:v11 = base + off
        a.inv(0x71, lvo, [10, 11]); a.mro(10)
        a.c4(9, 2); a.raw(0x23 | 8 << 8 | 9 << 12, g.T(OA)); a.c4(9, 0); a.raw(0x4d | 10 << 8, 8 | 9 << 8)
        a.c16(10, ln); a.inv(0x71, ivo, [10]); a.mro(10); a.c4(9, 1); a.raw(0x4d | 10 << 8, 8 | 9 << 8)
        a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [5, 3, 8]); a.mro(8); a.inv(0x6e, sbo, [0, 8])
    for key in ('pref_google_awb_key', 'number_of_lines_gawb_key', 'manual_google_awb_key_bg0'):
        a.cs(1, S(' | ' + key + '=')); a.inv(0x6e, sbs, [0, 1])
        a.cs(5, S(key)); a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValueString', '(' + STR + ')' + STR), [5]); a.mro(5); a.inv(0x6e, sbs, [0, 5])
        a.cs(1, S(' (lens ')); a.inv(0x6e, sbs, [0, 1])
        a.cs(5, S(key)); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [5, 2]); a.mro(5)
        a.inv(0x71, g.M('Lmod/Fix/Pref;', 'MenuValueString', '(' + STR + ')' + STR), [5]); a.mro(5); a.inv(0x6e, sbs, [0, 5])
        a.cs(1, S(')')); a.inv(0x6e, sbs, [0, 1])
    a.inv(0x6e, sbt, [0]); a.mro(1); a.inv(0x71, lg, [1])
    # X96_076 per-ISO sharpening: LMC's Main Sharpness Coefficient replaces GCam's per-ISO tuned value with one constant
    #   (same at ISO 100 and 6400). When the user set it, re-patch it for this shot from the requested ISO (X96RISO):
    #   < 800 x1.0, 800-1599 x0.85, 1600-3199 x0.7, >= 3200 x0.55 (table: sharp_table.py, nearest fmov immediate).
    #   Written with LMC's own native RamPatcher.setBytes(base + adr_SharpCoeff, bytes), read back with readRegion.
    import json, sharp_table
    TAB = sharp_table.table([(None, h) for h in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sharp_opts.json')))])
    concat = g.M(STR, 'concat', '(' + STR + ')' + STR); mvs = g.M('Lmod/Fix/Pref;', 'MenuValueString', '(' + STR + ')' + STR)
    a.inv(0x71, getp, []); a.mro(12); a.cs(8, S('X96RISO')); a.inv(0x72, mget, [12, 8]); a.mro(13); a.b21(0x38, 13, 't1')
    a.t21(0x1f, 13, tINTc); a.inv(0x6e, ivl, [13]); a.mr(13)
    a.c4(14, 0); a.c16(12, 800); a.b22(0x34, 13, 12, 'kd'); a.c4(14, 1); a.c16(12, 1600); a.b22(0x34, 13, 12, 'kd')
    a.c4(14, 2); a.c16(12, 3200); a.b22(0x34, 13, 12, 'kd'); a.c4(14, 3)
    a.L('kd')
    a.cs(8, S('lib_SharpCoeff_key')); a.inv(0x6e, concat, [8, 2]); a.mro(8); a.inv(0x71, mvs, [8]); a.mro(2)   # v2 = pref
    a.t21(0x22, 5, g.T(SB)); a.inv(0x70, sbi, [5]); a.cs(1, S('X96_076 sharp iso=')); a.inv(0x6e, sbs, [5, 1]); a.inv(0x6e, sbI, [5, 13])
    a.cs(1, S(' band=')); a.inv(0x6e, sbs, [5, 1]); a.inv(0x6e, sbI, [5, 14]); a.cs(1, S(' pref=')); a.inv(0x6e, sbs, [5, 1]); a.inv(0x6e, sbs, [5, 2])
    a.cs(9, S(';')); a.inv(0x6e, concat, [9, 2]); a.mro(9); a.cs(10, S(':')); a.inv(0x6e, concat, [9, 10]); a.mro(9)
    a.cs(10, S(TAB)); a.inv(0x6e, g.M(STR, 'indexOf', '(' + STR + ')I'), [10, 9]); a.mr(11); a.b21(0x3a, 11, 'nsh')
    a.raw(0xda | 12 << 8, 14 | 9 << 8); a.raw(0xb0 | 11 << 8 | 12 << 12)                    # v11 += band * 9
    a.raw(0xd8 | 11 << 8, 11 | 10 << 8); a.raw(0xd8 | 12 << 8, 11 | 8 << 8)                 # v11 += 10, v12 = v11 + 8
    a.inv(0x6e, g.M(STR, 'substring', '(II)' + STR), [10, 11, 12]); a.mro(8)                # v8 = patch for this band
    a.inv(0x6e, g.M(OBJ, 'getClass', '()' + CLS), [3]); a.mro(9)                            # v9 = RamPatcher.class
    a.c4(11, 1); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(CA)); a.c4(11, 0); a.t21(0x1c, 12, g.T(STR)); a.raw(0x4d | 12 << 8, 10 | 11 << 8)
    a.cs(12, S('hexStringToByteArray')); a.inv(0x6e, g.M(CLS, 'getDeclaredMethod', '(' + STR + CA + ')' + MTH_), [9, 12, 10]); a.mro(12)
    a.c4(11, 1); a.inv(0x6e, g.M(MTH_, 'setAccessible', '(Z)V'), [12, 11])
    a.c4(11, 1); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(OA)); a.c4(11, 0); a.raw(0x4d | 8 << 8, 10 | 11 << 8)
    a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [12, 3, 10]); a.mro(12)    # v12 = byte[]
    a.b21(0x38, 12, 'nsh')
    a.c4(11, 2); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(CA)); a.c4(11, 0)
    a.raw(0x62 | 1 << 8, g.Fd('Ljava/lang/Long;', 'TYPE', CLS)); a.raw(0x4d | 1 << 8, 10 | 11 << 8)
    a.c4(11, 1); a.t21(0x1c, 1, g.T('[B')); a.raw(0x4d | 1 << 8, 10 | 11 << 8)
    a.cs(11, S('setBytes')); a.inv(0x6e, g.M(CLS, 'getDeclaredMethod', '(' + STR + CA + ')' + MTH_), [9, 11, 10]); a.mro(9)
    a.c4(11, 1); a.inv(0x6e, g.M(MTH_, 'setAccessible', '(Z)V'), [9, 11])                   # v9 = setBytes
    a.cs(0, S('adr_SharpCoeff')); a.inv(0x6e, g.M(CLS, 'getDeclaredField', '(' + STR + ')' + FLD), [4, 0]); a.mro(0)
    a.c4(1, 1); a.inv(0x6e, g.M(FLD, 'setAccessible', '(Z)V'), [0, 1]); a.c4(1, 0)
    a.inv(0x6e, g.M(FLD, 'getInt', '(' + OBJ + ')I'), [0, 1]); a.mr(11)
    a.raw(0x81 | 0 << 8 | 11 << 12); a.raw(0xbb | 0 << 8 | 6 << 12)                         # v0:v1 = base + adr
    a.inv(0x71, lvo, [0, 1]); a.mro(0)                                                      # v0 = Long addr
    a.c4(11, 2); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(OA)); a.c4(11, 0); a.raw(0x4d | 0 << 8, 10 | 11 << 8)
    a.c4(11, 1); a.raw(0x4d | 12 << 8, 10 | 11 << 8)
    a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [9, 3, 10])                # setBytes(addr, bytes)
    a.c4(11, 2); a.raw(0x23 | 10 << 8 | 11 << 12, g.T(OA)); a.c4(11, 0); a.raw(0x4d | 0 << 8, 10 | 11 << 8)
    a.c4(11, 4); a.inv(0x71, ivo, [11]); a.mro(11); a.c4(12, 1); a.raw(0x4d | 11 << 8, 10 | 12 << 8)
    a.inv(0x6e, g.M(MTH_, 'invoke', '(' + OBJ + OA + ')' + OBJ), [15, 3, 10]); a.mro(1)    # read back
    a.cs(9, S(' set=')); a.inv(0x6e, sbs, [5, 9]); a.inv(0x6e, sbs, [5, 8]); a.cs(9, S(' mem=')); a.inv(0x6e, sbs, [5, 9]); a.inv(0x6e, sbo, [5, 1])
    a.go('slog')
    a.L('nsh'); a.cs(9, S(' -> not set (Default): GCam per-ISO tuning kept')); a.inv(0x6e, sbs, [5, 9])
    a.L('slog'); a.inv(0x6e, sbt, [5]); a.mro(1); a.inv(0x71, lg, [1])
    a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.t21(0x22, 1, g.T(SB)); a.inv(0x70, sbi, [1]); a.cs(2, S('X96_076 libpatch diag EX ')); a.inv(0x6e, sbs, [1, 2])
    a.inv(0x6e, sbo, [1, 0]); a.inv(0x6e, sbt, [1]); a.mro(2); a.inv(0x71, lg, [2]); a.raw(0x000e)
    w = a.done(); code_dg = (16, 0, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # 164: a real Portrait ZSL shot skips Liim's max-payload boundary. Arm the same
    # generation / burst machinery early. Never alter 12 MP or non-Portrait shots.
    a=A(); a.L('t0')
    a.iof(0,7,g.T('Lils;')); a.b21(0x38,0,'r'); a.raw(0x62|0<<8,g.Fd('Lils;','b','Lils;')); a.b22(0x33,0,7,'r')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x38,0,'r')
    a.cs(0,S('x96_portrait163.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,curt,[]); a.mro(0); a.inv(0x6e,gst,[0]); a.mro(0); a.raw(0x21|1<<8|0<<12); a.c4(2,0)
    a.L('scan'); a.b22(0x35,2,1,'r'); a.raw(0x46|3<<8,0|2<<8)
    a.inv(0x6e,g.M('Ljava/lang/StackTraceElement;','getClassName','()'+STR),[3]); a.mro(4); a.cs(5,S('ila')); a.inv(0x6e,oeq,[5,4]); a.mr(4); a.b21(0x38,4,'advance')
    a.inv(0x6e,g.M('Ljava/lang/StackTraceElement;','getMethodName','()'+STR),[3]); a.mro(4); a.cs(5,S('H')); a.inv(0x6e,oeq,[5,4]); a.mr(4); a.b21(0x39,4,'shot')
    a.L('advance'); a.raw(0xd8|2<<8,2|1<<8); a.go('scan')
    a.L('shot'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96S')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'r'); a.cs(1,S('X96R')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'r')
    a.cs(1,S('X96_164 PORTRAIT50 ZSL shot: initialize generation before payload')); a.inv(0x71,lg,[1]); a.inv(0x71,g.M(ME,'boundary150','()V'),[])
    a.cs(1,S('X96GEN150')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'r'); a.inv(0x71,g.M(ME,'start150','('+OBJ+')V'),[2])
    a.L('t1'); a.L('r'); a.raw(0x000e); a.L('h'); a.raw(0x0d|0<<8); a.cs(0,S('X96_164 PORTRAIT50 initialization exception')); a.inv(0x71,lg,[0]); a.raw(0x000e)
    w=a.done(); code_portrait164=(8,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # ---- X96_088 zs(ShotParams): 50 MP mode, digital zoom z = 4080 / crop width (last ZSL result, X96CW):
    #      z < 1.42 keep GCam's size; z < 2.4 -> 5792x4344 (25 MP); else 4096x3072 (12.6 MP).
    #      Sets the shot's AeShotParams target_width / target_height (GCam's final resample). ----
    SPz = 'Lcom/google/googlex/gcam/ShotParams;'; AEz = 'Lcom/google/googlex/gcam/AeShotParams;'; JNz = 'Lcom/google/googlex/gcam/GcamModuleJNI;'
    a = A()                                   # zs(ShotParams v10): zoom >= 1.42 -> 25 MP, >= 2.4 -> 12.5 MP final photo
    a.L('t0')
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'r')
    a.inv(0x71, getp, []); a.mro(1)
    a.cs(2, S('X96CW')); a.inv(0x72, mget, [1, 2]); a.mro(3); a.iof(0, 3, tINTc); a.b21(0x38, 0, 'r')
    a.t21(0x1f, 3, tINTc); a.inv(0x6e, g.M(INT, 'intValue', '()I'), [3]); a.mr(3)
    a.c16(5, 400); a.b22(0x34, 3, 5, 'r')
    a.c32(5, 1165950976); a.raw(0x82 | 6 << 8 | 3 << 12); a.raw(0xc9 | 5 << 8 | 6 << 12)        # v5 = z = 4080 / cw
    a.c32(6, 1068876431); a.raw(0x2d | 7 << 8, 5 | 6 << 8); a.b21(0x3a, 7, 'r')
    a.c16(7, 5792); a.c16(8, 4344)
    a.c32(6, 1075419546); a.raw(0x2d | 9 << 8, 5 | 6 << 8); a.b21(0x3a, 9, 'set')
    a.c16(7, 4096); a.c16(8, 3072)
    a.L('set')
    a.t21(0x1f, 10, g.T(SPz)); a.inv(0x6e, g.M(SPz, 'a', '()' + AEz), [10]); a.mro(4)
    a.raw(0x53 | 2 << 8 | 4 << 12, g.Fd(AEz, 'a', 'J'))                               # v2:v3 = cPtr (crop w no longer needed)
    a.inv(0x71, g.M(JNz, 'AeShotParams_target_width_set', '(J' + AEz + 'I)V'), [2, 3, 4, 7])
    a.inv(0x71, g.M(JNz, 'AeShotParams_target_height_set', '(J' + AEz + 'I)V'), [2, 3, 4, 8])
    a.t21(0x22, 2, tSB); a.inv(0x70, sbi, [2]); app(a, 2, 0, 'X96_088 shot output target ')
    a.inv(0x6e, sbI, [2, 7]); app(a, 2, 0, 'x'); a.inv(0x6e, sbI, [2, 8]); app(a, 2, 0, ' (digital zoom ')
    a.inv(0x6e, g.M(SB, 'append', '(F)' + SB), [2, 5]); app(a, 2, 0, 'x)')
    a.inv(0x6e, sbt, [2]); a.mro(2); a.inv(0x71, lg, [2])
    a.L('t1'); a.L('r'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); code_zs = (11, 1, 4, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    # ---- X96_093: df(YuvImage) static, v20 = image ----
    J = 'Lcom/google/googlex/gcam/GcamModuleJNI;'; RVw = 'Lcom/google/googlex/gcam/YuvReadView;'
    IV = 'Lcom/google/googlex/gcam/InterleavedReadViewU8;'; YWV = 'Lcom/google/googlex/gcam/YuvWriteView;'
    a = A(); a.cs(0, S('X96_120 df entry (final YuvImage)')); a.inv(0x71, lg, [0])   # X96_120: diagnosis, no X96_093 line in any log
    a.L('t0')
    a.inv(0x71, g.M('Ljava/lang/System;', 'nanoTime', '()J'), []); a.mrw(2)
    a.raw(0x08 | 4 << 8, 20)                                                     # move-object/from16 v4, v20
    a.raw(0x53 | 0 << 8 | 4 << 12, g.Fd(YIM, 'a', 'J'))                          # iget-wide v0, v4, YuvImage.a
    a.inv(0x71, g.M(J, 'YuvImage_ref', '(J' + YIM + ')J'), [0, 1, 4]); a.mrw(0)    # YuvWriteView*
    a.c4(4, 0)
    a.inv(0x71, g.M(J, 'YuvWriteView_cref', '(J' + YWV + ')J'), [0, 1, 4]); a.mrw(0)   # YuvReadView*
    a.inv(0x71, g.M(J, 'YuvReadView_luma', '(J' + RVw + ')J'), [0, 1, 4]); a.mrw(5)
    a.inv(0x71, g.M(J, 'YuvReadView_chroma', '(J' + RVw + ')J'), [0, 1, 4]); a.mrw(0)
    def plane(pr, rd, rw, rh, rx, ry, rc=None):
        a.inv(0x71, g.M(J, 'InterleavedReadViewU8_data', '(J' + IV + ')J'), [pr, pr + 1, 4]); a.mrw(rd)
        for r_, f_ in ((rw, 'width'), (rh, 'height'), (rx, 'x_stride'), (ry, 'y_stride'), (rc, 'c_stride')):
            if r_ is None: continue
            a.inv(0x71, g.M(J, 'InterleavedReadViewU8_' + f_, '(J' + IV + ')I'), [pr, pr + 1, 4]); a.mr(r_)
    plane(5, 7, 9, 10, 11, 12); plane(0, 13, 15, 16, 17, 18, 19)
    a.c16(20, DFS)
    a.invr(0x77, g.M(NCL, 'x', '(JIIIIJIIIIII)I'), 7, 14); a.mr(4)
    a.inv(0x71, g.M('Ljava/lang/System;', 'nanoTime', '()J'), []); a.mrw(0); a.raw(0x9c | 0 << 8, 0 | 2 << 8)
    a.t21(0x22, 2, tSB); a.inv(0x70, sbi, [2]); app(a, 2, 3, 'X96_093 defringe s=' + str(DFS) + ' n=')
    a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 4]); app(a, 2, 3, ' luma ')
    a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 9]); app(a, 2, 3, 'x'); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 10])
    app(a, 2, 3, ' chroma xs/ys/cs ')
    for r_ in (17, 18, 19):
        a.raw(0x02 | 5 << 8, r_); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 5]); app(a, 2, 3, '/' if r_ < 19 else ' ns ')
    a.inv(0x6e, g.M(SB, 'append', '(J)' + SB), [2, 0, 1])
    app(a, 2, 3, ' | X96_119 highlight stretch p99.9*1000+new='); a.inv(0x71, g.M(NCL, 'h', '()I'), []); a.mr(5); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [2, 5])
    a.inv(0x6e, sbt, [2]); a.mro(2); a.inv(0x71, lg, [2])
    a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x6e, ots, [0]); a.mro(0); a.cs(1, S('X96_120 df failed: ')); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(1); a.inv(0x71, lg, [1]); a.raw(0x0e)
    w = a.done(); code_df = (21, 1, 14, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
    # ---- X96_122: rg(InterleavedImageU8) static, v11 = image: native N.y on its pixels (in place) ----
    IIU = 'Lcom/google/googlex/gcam/InterleavedImageU8;'; IWV = 'Lcom/google/googlex/gcam/InterleavedWriteViewU8;'
    a = A(); a.L('t0')
    a.inv(0x71, g.M(IIU, 'e', '(' + IIU + ')J'), [11]); a.mrw(0)                  # X96_122b: static getCPtr (field b is private: IllegalAccessError)
    a.inv(0x71, g.M(J, 'InterleavedImageU8_write_view', '(J' + IIU + ')J'), [0, 1, 11]); a.mrw(0)
    a.c4(2, 0)
    a.inv(0x71, g.M(J, 'InterleavedWriteViewU8_read_view', '(J' + IWV + ')J'), [0, 1, 2]); a.mrw(0)
    a.inv(0x71, g.M(J, 'InterleavedReadViewU8_data', '(J' + IV + ')J'), [0, 1, 2]); a.mrw(3)
    for r_, f_ in ((5, 'width'), (6, 'height'), (7, 'x_stride'), (8, 'y_stride'), (9, 'c_stride'), (10, 'channels')):
        a.inv(0x71, g.M(J, 'InterleavedReadViewU8_' + f_, '(J' + IV + ')I'), [0, 1, 2]); a.mr(r_)
    a.c16(11, DFS)
    a.invr(0x77, g.M(NCL, 'y', '(JIIIIIII)I'), 3, 9); a.mr(0)
    a.t21(0x22, 1, tSB); a.inv(0x70, sbi, [1]); app(a, 1, 2, 'X96_123 final RGB: defringe s=' + str(DFS) + ' cells=')
    a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 0]); app(a, 1, 2, ' ')
    a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 5]); app(a, 1, 2, 'x'); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 6])
    app(a, 1, 2, ' ch='); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 10])
    app(a, 1, 2, ' | highlight stretch p99.9*1000+new='); a.inv(0x71, g.M(NCL, 'h', '()I'), []); a.mr(0); a.inv(0x6e, g.M(SB, 'append', '(I)' + SB), [1, 0])
    a.inv(0x6e, sbt, [1]); a.mro(1); a.inv(0x71, lg, [1])
    a.invr(0x77, g.M(ME, 'crg212', '(JIIIIII)I'), 3, 8); a.mr(11); a.inv(0x71, g.M(ME, 'sqlog217', '()V'), [])   # X96_212: night chroma NR + pink highlight fix, v11 = night level
    # X96_154: independent mild shadow-only curve, applied after existing RGB hook.
    a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38,0,'liftend154')
    a.inv(0x71, g.M(ME, 'he200', '()Z'), []); a.mr(0); a.b21(0x39,0,'liftend154')   # X96_200: mode at capture time
    a.cs(0, S('x96_tone153.txt')); a.inv(0x71, flag154, [0]); a.mr(0); a.b21(0x39,0,'liftend154')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(0)
    rear(a,0,1,'liftend154')
    a.cs(0,S('x96_ray212_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'lift212')   # X96_214: night skip only with the 212 cap
    a.c16(0,128); a.b22(0x35,11,0,'nolift212')
    a.L('lift212'); a.invr(0x77,g.M(LIFT154,'apply','(JIIIIII)I'),3,8); a.mr(0)
    a.t21(0x22,1,tSB); a.inv(0x70,sbi,[1]); app(a,1,2,'X96_154 SHADOW_CURVE status='); a.inv(0x6e,sbI,[1,0]); a.inv(0x6e,sbt,[1]); a.mro(1); a.inv(0x71,lg,[1])
    a.go('liftend154')
    a.L('nolift212'); a.cs(0,S('X96_212 SHADOW_CURVE skipped (night, Ray-style dark rendering)')); a.inv(0x71,lg,[0])
    a.L('liftend154'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d | 0 << 8); a.inv(0x6e, ots, [0]); a.mro(0); a.cs(1, S('X96_123 rg failed: ')); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [1, 0]); a.mro(1); a.inv(0x71, lg, [1]); a.raw(0x0e)
    w = a.done(); code_rg = (12, 1, 9, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])

    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x000e); code_init = (1, 1, 1, a.done())
    # X96_109: file name suffix like 8.3's tag: GCam's file-name formatter (Lpsu.a = Llxg.g = Llxc.e, one SimpleDateFormat,
    #   built by LMC Lmod/add.set_config_name_to_name_file from mod_time_format) gets "'_9.6-ER'" / SR / GR appended
    #   (previous suffix stripped); 12 MP mode (!on()): suffix removed.
    SDF = 'Ljava/text/SimpleDateFormat;'; fPSU = g.Fd('Lpsu;', 'a', SDF); MVg = g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I')
    a = A(); a.inv(0x71, g.M(ME, 'sq217', '()V'), [])   # X96_217: Sabre quad hook state at open / fire
    a.raw(0x62 | 0 << 8, fPSU); a.b21(0x38, 0, 'r')
    a.inv(0x6e, g.M(SDF, 'toPattern', '()' + STR), [0]); a.mro(1)
    a.cs(2, S("'_9.6-")); a.inv(0x6e, g.M(STR, 'indexOf', '(' + STR + ')I'), [1, 2]); a.mr(2); a.b21(0x3a, 2, 'nx')
    a.c4(3, 0); a.inv(0x6e, g.M(STR, 'substring', '(II)' + STR), [1, 3, 2]); a.mro(1)
    a.L('nx'); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(2); a.b21(0x38, 2, 'set')
    a.cs(2, S('quick_save')); a.inv(0x71, MVg, [2]); a.mr(2)
    a.cs(3, S("'_9.6-ER'")); a.b21(0x38, 2, 'ap')
    a.c4(4, 1); a.b22(0x33, 2, 4, 'gr'); a.cs(3, S("'_9.6-SR'")); a.go('ap')
    a.L('gr'); a.cs(3, S("'_9.6-GR3'")); a.c4(4, 3); a.b22(0x33, 2, 4, 'ap'); a.cs(3, S("'_9.6-GR1'"))   # X96_217
    a.L('ap'); a.inv(0x6e, g.M(STR, 'concat', '(' + STR + ')' + STR), [1, 3]); a.mro(1)
    a.L('set'); a.inv(0x6e, g.M(SDF, 'applyPattern', '(' + STR + ')V'), [0, 1])
    a.L('r'); a.raw(0x0e); code_tg = (5, 0, 3, a.done())
    # X96_106: toString() = the global remosaic mode label for the panel button, hashCode() = GCam's CFA override (5 GR)
    MVg = g.M('Lmod/Fix/Pref;', 'MenuValue', '(' + STR + ')I')
    a = A(); a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.b21(0x38, 0, 'e'); a.c4(1, 1); a.b22(0x32, 0, 1, 's')
    a.c4(1, 3); a.b22(0x32, 0, 1, 'g1'); a.cs(0, S('GR3')); a.raw(0x11)
    a.L('g1'); a.cs(0, S('GR1')); a.raw(0x11)   # X96_217
    a.L('s'); a.cs(0, S('SR')); a.raw(0x11)
    a.L('e'); a.cs(0, S('ER')); a.raw(0x11); code_ts = (3, 1, 1, a.done())
    # X96_124: CFA override only for the rear 50 MP session (front in GR got StandardToQuad on its plain Bayer and died)
    a = A(); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'z')
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96SM')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'z'); rear(a, 0, 1, 'z')   # X96_130: camera whose static metadata Ltbt.x is building (X96SM, set at its entry); X96CAM is still empty at app start   # X96_128: rear camera open (X96K40 is an Integer, '1'.equals never matched since X96_124)
    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x35, 0, 1, 'q')   # X96_217: GR3, GR1
    a.L('z'); a.c4(0, 0); a.raw(0x0f)
    a.L('q'); a.c4(0, 5); a.raw(0x0f); code_hc = (3, 1, 2, a.done())
    # X96_113: m3() = GCam merges with merge 3 (Sabre) this shot: GR mode (forced, see equals) or LMC's merge pref = 3
    #   -> frames go to GCam as RAW10 (merge 3 needs uint8); merge 1 needs RAW16. equals(o) = 50 MP and GR: the
    #   patched Lmod/add.merge_method_set then sets merge_method_override 3.
    a = A(); a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x32, 0, 1, 'y'); a.c4(1, 3); a.b22(0x32, 0, 1, 'n')   # X96_217: GR3 RAW10, GR1 RAW16
    a.cs(0, S('pref_merge_key')); a.inv(0x71, g.M('Lmod/lens/LensValue;', 'SetLensKeyValue', '(' + STR + ')' + STR), [0]); a.mro(0)
    a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 3); a.b22(0x33, 0, 1, 'n')
    a.L('y'); a.c4(0, 1); a.raw(0x0f)
    a.L('n'); a.c4(0, 0); a.raw(0x0f); code_m3 = (2, 0, 1, a.done())
    ACT217 = 'Landroid/app/Activity;'
    a = A(); a.iof(0, 3, g.T(ACT217)); a.b21(0x38, 0, 'eq217'); a.t21(0x1f, 3, g.T(ACT217)); a.inv(0x71, g.M(ME, 'mode217', '(' + ACT217 + ')V'), [3]); a.c4(0, 0); a.raw(0x0f)   # X96_217: panel list
    a.L('eq217'); a.inv(0x71, g.M(ME, 'on', '()Z'), []); a.mr(0); a.b21(0x38, 0, 'n')
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CAM')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'gq'); rear(a, 0, 1, 'n'); a.L('gq')   # X96_134: no camera opened yet counts as rear (RamPatcher.NoiseModelLock writes the Sabre fix bytes at app start)
    a.cs(0, S('quick_save')); a.inv(0x71, MVg, [0]); a.mr(0); a.c4(1, 2); a.b22(0x32, 0, 1, 'y')   # X96_217: GR3 only
    a.L('n'); a.c4(0, 0); a.raw(0x0f)
    a.L('y'); a.cs(0, S('X96_116 GR (50 MP): merge 3 + Sabre MTK fix off (merge_method_set / RamPatcher)')); a.inv(0x71, g.M(ME, 'lg', '(' + STR + ')V'), [0]); a.c4(0, 1); a.raw(0x0f)
    code_eq = (4, 2, 2, a.done())   # X96_122a: outs 2 (Map.get added; 1 failed to verify)
    # X96_148: exact timestamp mapping, callback-owned per-burst maps. No preview-only gain adjustments.
    a = A(); a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CB148')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'r')
    a.t21(0x1f, 0, tCC); a.raw(0x54 | 0 << 8 | 0 << 12, fMM)
    a.inv(0x72, g.M(PRW, 'd', '()J'), [6]); a.mrw(1); a.inv(0x71, lvo, [1, 2]); a.mro(1)
    a.inv(0x6e, g.M(PNG, 'd', '()J'), [7]); a.mrw(2); a.inv(0x71, lvo, [2, 3]); a.mro(2)
    a.inv(0x72, mput, [0, 1, 2]); a.L('r'); a.raw(0x000e); code_map148 = (8, 2, 3, a.done())
    a = A(); a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CB148')); a.inv(0x72, mget, [0, 1]); a.mro(0); a.b21(0x38, 0, 'none')
    a.t21(0x1f, 0, tCC); a.raw(0x54 | 1 << 8 | 0 << 12, fMM)
    a.raw(0x62 | 2 << 8, cTS148); a.inv(0x72, proa, [8, 2]); a.mro(2); a.b21(0x38, 2, 'none')
    a.inv(0x72, mrem, [1, 2]); a.mro(3); a.b21(0x38, 3, 'none')
    a.raw(0x54 | 1 << 8 | 0 << 12, fCM); a.inv(0x71, g.M(ME, 'await149', '('+MAP+OBJ+')'+OBJ), [1, 3]); a.mro(4); a.inv(0x71,g.M(ME,'remember163','('+PRO+OBJ+OBJ+OBJ+')V'),[8,2,3,4])
    a.t21(0x22, 5, tSB); a.inv(0x70, sbi, [5]); app(a, 5, 6, 'X96_148 META_JOIN originalTS='); a.inv(0x6e, sbo, [5, 2]); app(a, 5, 6, ' rawTS='); a.inv(0x6e, sbo, [5, 3]); app(a, 5, 6, ' actual='); a.inv(0x6e, sbo, [5, 4]); a.inv(0x6e, sbt, [5]); a.mro(6); a.inv(0x71, lg, [6])
    a.t21(0x1f, 4, tPair148); a.raw(0x11 | 4 << 8)
    a.L('none'); a.c4(4, 0); a.raw(0x11 | 4 << 8); code_lookup148 = (9, 1, 4, a.done())
    # X96_149: record exactly two distinct plan groups; reject a third distinct group.
    # This is a two-group experiment, not a complete arbitrary FrameRequestVector replay.
    a = A(); a.inv(0x71, getp, []); a.mro(0)
    a.cs(1, S('X96PET')); a.inv(0x72, mget, [0,1]); a.mro(2); a.b21(0x38,2,'r')
    a.cs(1, S('X96PISO')); a.inv(0x72, mget, [0,1]); a.mro(3); a.b21(0x38,3,'r')
    a.inv(0x6e, oeq, [2,6]); a.mr(4); a.b21(0x38,4,'second')
    a.inv(0x6e, oeq, [3,7]); a.mr(4); a.b21(0x39,4,'r')
    a.L('second'); a.cs(1,S('X96P2')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x39,2,'existing')
    a.t21(0x22,3,tPair148); a.inv(0x70,g.M(P148,'<init>','('+OBJ+OBJ+')V'),[3,6,7]); a.inv(0x72,mput,[0,1,3]); a.go('r')
    a.L('existing'); a.t21(0x1f,2,tPair148); a.raw(0x54 | 3<<8 | 2<<12,g.Fd(P148,'first',OBJ)); a.inv(0x6e,oeq,[3,6]); a.mr(4); a.b21(0x38,4,'bad')
    a.raw(0x54 | 3<<8 | 2<<12,g.Fd(P148,'second',OBJ)); a.inv(0x6e,oeq,[3,7]); a.mr(4); a.b21(0x39,4,'r')
    a.L('bad'); a.cs(1,S('X96P2BAD')); a.inv(0x72,mput,[0,1,1]); a.L('r'); a.raw(0x000e); code_plan149=(8,2,3,a.done())
    # Validate the camera request range and return a safe 64-bit exposure product.
    a=A(); a.iof(0,6,tLNG); a.b21(0x38,0,'bad'); a.iof(0,7,tINTc); a.b21(0x38,0,'bad')
    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(0)
    a.t21(0x1f,7,tINTc); a.inv(0x6e,ivl,[7]); a.mr(2)
    a.c16(3,50); a.b22(0x34,2,3,'bad'); a.c16(3,3200); a.b22(0x36,2,3,'bad')
    a.raw(0x16 | 4<<8,1000); a.raw(0x31 | 3<<8,0 | 4<<8); a.b21(0x3a,3,'bad')
    a.raw(0x17 | 4<<8,200000000&65535,200000000>>16); a.raw(0x31 | 3<<8,0 | 4<<8); a.b21(0x3c,3,'bad')
    a.raw(0x81 | 4<<8 | 2<<12); a.raw(0xbd | 0<<8 | 4<<12); a.raw(0x10)
    a.L('bad'); a.raw(0x16,0); a.raw(0x10); code_valid149=(8,2,1,a.done())
    prod149=g.M(ME,'valid149','('+OBJ+OBJ+')J')
    teleExp158=g.M(ME,'teleExp158','()Z'); vf158=g.M(ME,'vf158','('+OBJ+OBJ+')J'); cap158=g.M(ME,'cap158','('+BLD+CRQ+')'+CRQ)
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(0); a.cs(1,S('5')); a.inv(0x6e,oeq,[1,0]); a.mr(0); a.b21(0x38,0,'no')
    a.cs(1,S('x96_telexp157.txt')); a.inv(0x71,flag154,[1]); a.mr(0); a.b21(0x39,0,'no'); a.c4(0,1); a.raw(0x0f); a.L('no'); a.c4(0,0); a.raw(0x0f); code_teleExp158=(2,0,2,a.done())
    # Keep main and other IDs exactly on the old validator. ID5 preview is a meter, not a still request.
    a=A(); a.inv(0x71,teleExp158,[]); a.mr(0); a.b21(0x39,0,'tele'); a.inv(0x71,prod149,[6,7]); a.mrw(0); a.raw(0x10)
    a.L('tele'); a.iof(0,6,tLNG); a.b21(0x38,0,'bad'); a.iof(0,7,tINTc); a.b21(0x38,0,'bad')
    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(0); a.t21(0x1f,7,tINTc); a.inv(0x6e,ivl,[7]); a.mr(2)
    a.c16(3,1); a.b22(0x34,2,3,'bad'); a.raw(0x14|3<<8,65535,0); a.b22(0x36,2,3,'bad')
    a.raw(0x16|4<<8,1000); a.raw(0x31|3<<8,0|4<<8); a.b21(0x3a,3,'bad')
    a.raw(0x17|4<<8,1000000000&65535,1000000000>>16); a.raw(0x31|3<<8,0|4<<8); a.b21(0x3c,3,'bad')
    a.raw(0x81|4<<8|2<<12); a.raw(0xbd|0<<8|4<<12); a.raw(0x10)
    a.L('bad'); a.raw(0x16,0); a.raw(0x10); code_vf158=(8,2,2,a.done())
    # Called ONLY from fresh, valid first-group ratio/invalid-meter rejection paths.
    # Keep immutable baseline unless its physical exposure product exceeds valid plan first group.
    # If dual-group rejected, cap to short (highlight safety), never mark validated or trim.
    a=A(); a.L('t0'); a.inv(0x71,teleExp158,[]); a.mr(0); a.b21(0x38,0,'ret')
    a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('X96PET')); a.inv(0x72,mget,[0,1]); a.mro(6); a.cs(1,S('X96PISO')); a.inv(0x72,mget,[0,1]); a.mro(7)
    a.inv(0x71,prod149,[6,7]); a.mrw(2); a.raw(0x16|4<<8,0); a.raw(0x31|1<<8,2|4<<8); a.b21(0x3d,1,'ret')
    a.cs(1,S('X96ZET')); a.inv(0x72,mget,[0,1]); a.mro(4); a.cs(1,S('X96ZISO')); a.inv(0x72,mget,[0,1]); a.mro(5); a.inv(0x71,prod149,[4,5]); a.mrw(4)
    a.raw(0x31|1<<8,4|2<<8); a.b21(0x3d,1,'ret')
    a.raw(0x62|1<<8,qET); a.inv(0x6e,bset,[10,1,6]); a.raw(0x62|1<<8,qISO); a.inv(0x6e,bset,[10,1,7]); a.inv(0x6e,bbuild,[10]); a.mro(8)
    for key,reg in [('X96ZET',6),('X96ZISO',7),('X96RISO',7)]:
        a.cs(1,S(key)); a.inv(0x72,mput,[0,1,reg])
    a.cs(1,S('X96SHORT149')); a.inv(0x72,mrem,[0,1]); a.cs(1,S('X96BRACKET157')); a.inv(0x72,mrem,[0,1])
    a.t21(0x22,2,tSB); a.inv(0x70,sbi,[2]); app(a,2,1,'X96_158 TELE_FALLBACK_CAP ET='); a.inv(0x6e,sbo,[2,6]); app(a,2,1,' ISO='); a.inv(0x6e,sbo,[2,7]); a.inv(0x6e,sbt,[2]); a.mro(1); a.inv(0x71,lg,[1]); a.L('t1'); a.raw(0x11|8<<8)
    a.L('ret'); a.raw(0x11|11<<8); a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_158 TELE_FALLBACK_CAP exception; baseline retained')); a.inv(0x71,lg,[1]); a.raw(0x11|11<<8)
    w=a.done(); code_cap158=(12,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # ID5 only, independently reversible; inherits 158's tele policy gate.
    tele159=g.M(ME,'tele159','()Z'); clamp159=g.M(ME,'clamp159','('+OBJ+')'+OBJ)
    a=A(); a.inv(0x71,teleExp158,[]); a.mr(0); a.b21(0x38,0,'off')
    a.cs(0,S('x96_telebracket158.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'off'); a.c4(0,1); a.raw(0x0f); a.L('off'); a.c4(0,0); a.raw(0x0f); code_tele159=(1,0,1,a.done())
    # Only clamp the second group's Integer ISO, not ET or short group. Leave original plan map intact.
    a=A(); a.inv(0x71,tele159,[]); a.mr(0); a.b21(0x38,0,'keep'); a.iof(0,4,tINTc); a.b21(0x38,0,'keep'); a.t21(0x1f,4,tINTc); a.inv(0x6e,ivl,[4]); a.mr(0)
    a.c16(1,3200); a.b22(0x37,0,1,'keep'); a.raw(0x14|2<<8,65535,0); a.b22(0x36,0,2,'keep')
    a.t21(0x22,2,tSB); a.inv(0x70,sbi,[2]); app(a,2,3,'X96_159 TELE_LONG_ISO_CLAMP planned='); a.inv(0x6e,sbo,[2,4]); app(a,2,3,' actualRequest=3200'); a.inv(0x6e,sbt,[2]); a.mro(3); a.inv(0x71,lg,[3]); a.inv(0x71,ivo,[1]); a.mro(0); a.raw(0x11)
    a.L('keep'); a.raw(0x11|4<<8); code_clamp159=(5,1,2,a.done())
    # X96_161: matched frame's original timestamp, physical exposure, final native gains.
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_161 GAIN_OUTPUT originalTS='); a.raw(0x62|2<<8,cTS148); a.inv(0x72,proa,[4,2]); a.mro(2); a.inv(0x6e,sbo,[0,2]); app(a,0,1,' rawET='); a.raw(0x54|2<<8|6<<12,g.Fd(P148,'first',OBJ)); a.inv(0x6e,sbo,[0,2]); app(a,0,1,' rawISO='); a.raw(0x54|2<<8|6<<12,g.Fd(P148,'second',OBJ)); a.inv(0x6e,sbo,[0,2]); app(a,0,1,' gains='); a.inv(0x71,g.M('Ljava/util/Arrays;','toString','([F)'+STR),[5]); a.mro(2); a.inv(0x6e,sbs,[0,2]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_gain161=(7,3,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_162 read-only metadata audit after populateExif; correlate reference timestamp to existing joins offline.
    EX162='Lcom/google/android/libraries/camera/exif/ExifInterface;'
    # X96_172: nominal TC focal length in 35mm equivalent only. Leave actual optical focal length unchanged.
    a=A(); a.L('t0'); a.raw(0x54|0<<8|6<<12,g.Fd('Linl;','f',PRO)); a.b21(0x38,0,'r')
    a.inv(0x72,g.M(PRO,'b','()'+STR),[0]); a.mro(0); a.cs(1,S('9')); a.inv(0x6e,oeq,[1,0]); a.mr(1); a.b21(0x38,1,'r')
    a.raw(0x60|1<<8,g.Fd(EX162,'aB','I')); a.c16(2,200); a.inv(0x71,ivo,[2]); a.mro(2)
    a.inv(0x6e,g.M(EX162,'i','(I'+OBJ+')Lpft;'),[7,1,2]); a.mro(2); a.b21(0x38,2,'r'); a.inv(0x6e,g.M(EX162,'y','(Lpft;)V'),[7,2])
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,4,'X96_172 TC_EXIF focal35mm='); a.inv(0x6e,g.M(EX162,'b','(I)Ljava/lang/Integer;'),[7,1]); a.mro(4); a.inv(0x6e,sbo,[3,4]); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3]); a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_tc172=(8,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'tc172','(Linl;'+EX162+')V'),[6,7]); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_162 JPEG_EXIF shotTime='); a.raw(0x53|2<<8|6<<12,g.Fd('Linl;','g','J')); a.inv(0x6e,sbj,[0,2,3])
    app(a,0,1,' exifISO='); a.raw(0x60|1<<8,g.Fd(EX162,'J','I')); a.inv(0x6e,g.M(EX162,'b','(I)Ljava/lang/Integer;'),[7,1]); a.mro(1); a.inv(0x6e,sbo,[0,1])
    app(a,0,1,' exifET='); a.raw(0x60|1<<8,g.Fd(EX162,'F','I')); a.inv(0x6e,g.M(EX162,'a','(I)Lpch;'),[7,1]); a.mro(1); a.inv(0x6e,sbo,[0,1])
    a.raw(0x54|4<<8|6<<12,g.Fd('Linl;','f',PRO)); a.b21(0x38,4,'missing162')
    app(a,0,1,' refCamera='); a.inv(0x72,g.M(PRO,'b','()'+STR),[4]); a.mro(1); a.inv(0x6e,sbo,[0,1])
    for key,f in [(' refTS=',cTS148),(' refET=',cET),(' refISO=',cISO),(' refBoost=',g.Fd(C153,'CONTROL_POST_RAW_SENSITIVITY_BOOST',CRK))]:
        app(a,0,1,key); a.raw(0x62|1<<8,f); a.inv(0x72,proa,[4,1]); a.mro(1); a.inv(0x6e,sbo,[0,1])
    a.go('log162'); a.L('missing162'); app(a,0,1,' refMetadata=null'); a.L('log162'); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.inv(0x71,g.M(ME,'exif163','(Linl;'+EX162+')V'),[6,7]); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_exif162=(8,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_163: bounded process-local exact timestamp index; values contain only camera string and immutable ET/ISO pair.
    # Conflicting timestamp entries are poisoned; missing or evicted reference -> leave original EXIF.
    CSLM='Ljava/util/concurrent/ConcurrentSkipListMap;'; tCSLM=g.T(CSLM); TL='Ljava/lang/ThreadLocal;'; tTL=g.T(TL)
    propPutIf=g.M('Ljava/util/Properties;','putIfAbsent','('+OBJ+OBJ+')'+OBJ)
    cache163=g.M(ME,'cache163','()'+CSLM); store163=g.M(ME,'store163','('+STR+OBJ+P148+')V')
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96EXIF163')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x39,2,'ready'); a.t21(0x22,2,tCSLM); a.inv(0x70,g.M(CSLM,'<init>','()V'),[2]); a.inv(0x6e,propPutIf,[0,1,2]); a.mro(3); a.b21(0x38,3,'ready'); a.raw(0x07|2<<8|3<<12); a.L('ready'); a.t21(0x1f,2,tCSLM); a.raw(0x11|2<<8); code_cache163=(4,0,3,a.done())
    # store(camera, timestamp, actualPair), exact timestamp key, camera inside value, conflicting pair -> sentinel.
    a=A(); a.iof(0,5,tLNG); a.b21(0x38,0,'r'); a.inv(0x71,cache163,[]); a.mro(0); a.t21(0x22,1,tPair148); a.inv(0x70,g.M(P148,'<init>','('+OBJ+OBJ+')V'),[1,4,6]); a.inv(0x6e,g.M(CSLM,'putIfAbsent','('+OBJ+OBJ+')'+OBJ),[0,5,1]); a.mro(2); a.b21(0x38,2,'size'); a.inv(0x6e,oeq,[1,2]); a.mr(3); a.b21(0x39,3,'size'); a.cs(3,S('conflict')); a.inv(0x6e,g.M(CSLM,'put','('+OBJ+OBJ+')'+OBJ),[0,5,3]); a.L('size'); a.inv(0x6e,g.M(CSLM,'size','()I'),[0]); a.mr(2); a.c16(3,2048); a.b22(0x37,2,3,'r'); a.inv(0x6e,g.M(CSLM,'pollFirstEntry','()Ljava/util/Map$Entry;'),[0]); a.L('r'); a.raw(0x0e); code_store163=(7,3,3,a.done())
    # remember actual only from confirmed map/overlay, never guesses or global last-frame exposure.
    a=A(); a.L('t0'); a.iof(0,7,tPair148); a.b21(0x38,0,'r'); a.t21(0x1f,7,tPair148); a.inv(0x72,g.M(PRO,'b','()'+STR),[4]); a.mro(1); a.b21(0x38,1,'r'); rear(a,1,0,'r'); a.inv(0x71,store163,[1,5,7]); a.inv(0x71,store163,[1,6,7]); a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_remember163=(8,4,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # JPEG stage: exact reference timestamp AND camera; require shotTime equal reference timestamp.
    # Both new tags must construct successfully before writing either. Rollback marker leaves original tags.
    a=A(); a.L('t0'); a.cs(0,S('x96_exif162.txt')); a.inv(0x71,g.M(ME,'marker153','('+STR+')Z'),[0]); a.mr(0); a.b21(0x39,0,'r')
    a.raw(0x54|0<<8|14<<12,g.Fd('Linl;','f',PRO)); a.b21(0x38,0,'r'); a.raw(0x62|1<<8,cTS148); a.inv(0x72,proa,[0,1]); a.mro(1); a.iof(2,1,tLNG); a.b21(0x38,2,'r'); a.t21(0x1f,1,tLNG); a.inv(0x6e,llv,[1]); a.mrw(2); a.raw(0x53|4<<8|14<<12,g.Fd('Linl;','g','J')); a.raw(0x31|6<<8,2|4<<8); a.b21(0x39,6,'r')
    a.inv(0x72,g.M(PRO,'b','()'+STR),[0]); a.mro(0); a.b21(0x38,0,'r'); rear(a,0,6,'r'); a.inv(0x71,cache163,[]); a.mro(6); a.inv(0x6e,g.M(CSLM,'get','('+OBJ+')'+OBJ),[6,1]); a.mro(6); a.iof(7,6,tPair148); a.b21(0x38,7,'miss'); a.t21(0x1f,6,tPair148); a.raw(0x54|7<<8|6<<12,g.Fd(P148,'first',OBJ)); a.inv(0x6e,oeq,[0,7]); a.mr(7); a.b21(0x38,7,'miss'); a.raw(0x54|6<<8|6<<12,g.Fd(P148,'second',OBJ)); a.iof(7,6,tPair148); a.b21(0x38,7,'miss'); a.t21(0x1f,6,tPair148)
    a.raw(0x54|7<<8|6<<12,g.Fd(P148,'first',OBJ)); a.iof(8,7,tLNG); a.b21(0x38,8,'miss'); a.t21(0x1f,7,tLNG); a.inv(0x6e,llv,[7]); a.mrw(8)
    a.raw(0x54|7<<8|6<<12,g.Fd(P148,'second',OBJ)); a.iof(10,7,tINTc); a.b21(0x38,10,'miss'); a.t21(0x1f,7,tINTc); a.inv(0x6e,ivl,[7]); a.mr(10); a.b21(0x3d,10,'miss'); a.c32(11,65535); a.b22(0x36,10,11,'miss')
    a.c32(11,1000000000); a.raw(0x81|11<<8|11<<12); a.raw(0x31|10<<8,8|11<<8); a.b21(0x3c,10,'miss'); a.raw(0x16|2<<8,1); a.raw(0x31|13<<8,8|2<<8); a.b21(0x3a,13,'miss')
    # Exact nanoseconds as unsigned rational with 1e9 denominator; no double rounding.
    a.t21(0x22,10,g.T('Lpch;')); a.inv(0x70,g.M('Lpch;','<init>','(JJ)V'),[10,8,9,11,12]); a.raw(0x60|11<<8,g.Fd(EX162,'F','I')); a.inv(0x6e,g.M(EX162,'i','(I'+OBJ+')Lpft;'),[15,11,10]); a.mro(11); a.b21(0x38,11,'miss'); a.raw(0x60|12<<8,g.Fd(EX162,'J','I')); a.inv(0x6e,g.M(EX162,'i','(I'+OBJ+')Lpft;'),[15,12,7]); a.mro(12); a.b21(0x38,12,'miss'); a.inv(0x6e,g.M(EX162,'y','(Lpft;)V'),[15,11]); a.inv(0x6e,g.M(EX162,'y','(Lpft;)V'),[15,12])
    a.t21(0x22,4,tSB); a.inv(0x70,sbi,[4]); app(a,4,5,'X96_163 EXIF_PHYSICAL refTS='); a.inv(0x6e,sbo,[4,1]); app(a,4,5,' camera='); a.inv(0x6e,sbo,[4,0]); app(a,4,5,' ETns='); a.inv(0x6e,sbj,[4,8,9]); app(a,4,5,' ISO='); a.inv(0x6e,sbo,[4,7]); app(a,4,5,' readbackET='); a.raw(0x60|5<<8,g.Fd(EX162,'F','I')); a.inv(0x6e,g.M(EX162,'a','(I)Lpch;'),[15,5]); a.mro(5); a.inv(0x6e,sbo,[4,5]); app(a,4,5,' readbackISO='); a.raw(0x60|5<<8,g.Fd(EX162,'J','I')); a.inv(0x6e,g.M(EX162,'b','(I)Ljava/lang/Integer;'),[15,5]); a.mro(5); a.inv(0x6e,sbo,[4,5]); a.inv(0x6e,sbt,[4]); a.mro(4); a.inv(0x71,lg,[4]); a.go('r')
    a.L('miss'); a.cs(0,S('X96_163 EXIF_SKIP no unique valid physical reference; original tags retained')); a.inv(0x71,lg,[0]); a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_exif163=(16,2,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # ER timing: per-thread 9 timestamp slots. No file logging during kernel work; flush once after mg160 returns.
    # 0=ER entry, 1=q ready, 2=workers launched, 3=all joined, 4=f returned, 5=copy start, 6=copy end, 7=pack start, 8=pack end. Zero = not executed.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ERSTAGE163')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x39,2,'tlready'); a.t21(0x22,2,tTL); a.inv(0x70,g.M(TL,'<init>','()V'),[2]); a.inv(0x6e,propPutIf,[0,1,2]); a.mro(3); a.b21(0x38,3,'tlready'); a.raw(0x07|2<<8|3<<12); a.L('tlready'); a.t21(0x1f,2,tTL)
    a.b21(0x39,7,'getstage'); a.c16(3,9); a.raw(0x23|3<<8|3<<12,g.T('[J')); a.inv(0x6e,g.M(TL,'set','('+OBJ+')V'),[2,3]); a.go('stamp')
    a.L('getstage'); a.inv(0x6e,g.M(TL,'get','()'+OBJ),[2]); a.mro(3); a.b21(0x38,3,'r'); a.t21(0x1f,3,g.T('[J')); a.c16(4,9); a.b22(0x32,7,4,'flush'); a.L('stamp'); a.inv(0x71,clk,[]); a.mrw(4); a.raw(0x4c|4<<8,3|7<<8); a.go('r')
    a.L('flush'); a.inv(0x6e,g.M(TL,'remove','()V'),[2]); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_163 ER_STAGE_MS ticks='); a.inv(0x71,g.M('Ljava/util/Arrays;','toString','([J)'+STR),[3]); a.mro(1); a.inv(0x6e,sbs,[0,1]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_stage163=(8,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_161: deterministic dry-run of real clamp function; never changes actual plan/request.
    probe161=g.M(ME,'probe161','()V')
    a=A(); a.L('t0'); a.inv(0x71,tele159,[]); a.mr(0); a.b21(0x38,0,'ret')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96CAM')); a.inv(0x72,mget,[0,1]); a.mro(0); a.cs(1,S('5')); a.inv(0x6e,oeq,[1,0]); a.mr(0); a.b21(0x38,0,'ret')
    a.cs(0,S('Download')); a.inv(0x71,pubdir,[0]); a.mro(0); a.t21(0x22,1,tFILE); a.cs(2,S('x96_clamp_probe.txt')); a.inv(0x70,finit,[1,0,2]); a.inv(0x6e,g.M(FILE,'exists','()Z'),[1]); a.mr(0); a.b21(0x38,0,'ret')
    a.cs(0,S('X96_161 CLAMP_PROBE synthetic input only; no capture override')); a.inv(0x71,lg,[0])
    a.c16(0,3524); a.inv(0x71,ivo,[0]); a.mro(0); a.inv(0x71,clamp159,[0]); a.mro(0); a.t21(0x1f,0,tINTc); a.inv(0x6e,ivl,[0]); a.mr(0); a.c16(1,3200); a.b22(0x33,0,1,'bad')
    a.cs(0,S('X96_161 CLAMP_PROBE PASS 3524 -> 3200; real plan unchanged')); a.inv(0x71,lg,[0]); a.go('ret')
    a.L('bad'); a.cs(0,S('X96_161 CLAMP_PROBE FAIL unexpected clamp result')); a.inv(0x71,lg,[0]); a.L('t1'); a.L('ret'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d); a.raw(0x0e); w=a.done(); code_probe161=(3,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_187: GR metering frame standard -> quad pixel order (native, in place). Param v19 = Object (Lprw).
    PRWa=g.M(PRW,'a','()I'); PRWb=g.M(PRW,'b','()I'); PRWc=g.M(PRW,'c','()I'); PRWd=g.M(PRW,'d','()J')
    HS187='Ljava/util/HashSet;'; tHS187=g.T(HS187); BU187=g.M('Lcom/google/googlex/gcam/BufferUtils;','a','(Ljava/nio/Buffer;)J')
    nano187=g.M('Ljava/lang/System;','nanoTime','()J'); q187=g.M('LX96Cfa187;','q','(JIIII)I')
    a=A(); a.L('t0'); a.raw(0x08|11<<8,19); a.iof(0,11,tPRW); a.b21(0x38,0,'r'); a.t21(0x1f,11,tPRW); a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('quick_save')); a.inv(0x71,MVg,[1]); a.mr(1); a.c4(2,2); a.b22(0x34,1,2,'r')   # X96_217: GR3 and GR1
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
    # X96_186: ZSL burst at GCam's PSL plan (larger group, x1.0). (builder v14, baseline v15) -> request.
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
    a.raw(0x16|10<<8,2); a.raw(0xbd|10<<8|4<<12); a.raw(0x31|1<<8,2|10<<8); a.b21(0x3c,1,'k_above_vf')   # X96_188: plan <= 2x VF TET
    a.raw(0x17|10<<8,1000000000&65535,1000000000>>16); a.raw(0x31|1<<8,4|10<<8); a.b21(0x3d,1,'build186')
    a.raw(0x16|10<<8,16); a.raw(0xbd|10<<8|2<<12); a.raw(0x31|1<<8,10|4<<8); a.b21(0x3a,1,'k_dark')
    a.L('build186')
    # X96_189: Bento ultrashort = GCam's first plan frame when it is the smaller group (ultrashort-first plan).
    a.cs(1,S('x96_bento189_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'u189done')
    a.cs(1,S('X96P2')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'u189done')
    a.cs(1,S('X96PET')); a.inv(0x72,mget,[0,1]); a.mro(8); a.cs(1,S('X96PISO')); a.inv(0x72,mget,[0,1]); a.mro(9)
    a.b22(0x32,6,8,'u189order')
    a.inv(0x71,g.M(ME,'u191','('+OBJ+OBJ+OBJ+OBJ+')'+OBJ),[6,7,8,9]); a.mro(10); a.b21(0x38,10,'u191plan'); a.raw(0x07|8<<8|10<<12); a.raw(0x07|9<<8|7<<12); a.L('u191plan')   # X96_191
    a.raw(0x62|1<<8,qET); a.inv(0x6e,bset,[14,1,8]); a.raw(0x62|1<<8,qISO); a.inv(0x6e,bset,[14,1,9]); a.inv(0x6e,bbuild,[14]); a.mro(13); a.cs(1,S('X96UREQ189')); a.inv(0x72,mput,[0,1,13])
    a.t21(0x22,13,tCHM); a.inv(0x70,g.M(CHM,'<init>','()V'),[13]); a.cs(1,S('X96USET189')); a.inv(0x72,mput,[0,1,13])
    a.t21(0x22,12,tSB); a.inv(0x70,sbi,[12]); app(a,12,1,'X96_189 BENTO_ULTRA plan ET='); a.inv(0x6e,sbo,[12,8]); app(a,12,1,' ISO='); a.inv(0x6e,sbo,[12,9]); app(a,12,1,' (one frame, GCam ultrashort PSL slot)'); a.inv(0x6e,sbt,[12]); a.mro(1); a.inv(0x71,lg,[1]); a.go('u189done')
    a.L('u189order'); a.cs(1,S('X96_189 BENTO_ULTRA not used: plan is not ultrashort-first')); a.inv(0x71,lg,[1]); a.go('u189done')
    a.L('u189done')
    # X96_202: ER/SR ZSL opt-in exposure x0.6 (MSL highlight exposure idea)
    a.cs(1,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[1]); a.mr(1); a.c4(10,2); a.b22(0x35,1,10,'ev202done')
    a.cs(1,S('x96_ersr_ev_on215.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'ev202done')   # X96_215: opt-in
    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(8); a.raw(0x16|10<<8,6); a.raw(0xbd|8<<8|10<<12); a.raw(0x16|10<<8,10); a.raw(0xbe|8<<8|10<<12)
    a.inv(0x71,lvo,[8,9]); a.mro(6); a.cs(1,S('X96_202 ER/SR ZSL exposure x0.6 (-0.74 EV, ISO kept)')); a.inv(0x71,lg,[1])
    a.L('ev202done')
    a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(8); a.t21(0x1f,7,tINTc); a.inv(0x6e,ivl,[7]); a.mr(10); a.c4(12,0)   # X96_209
    a.inv(0x71,g.M(ME,'balISO212','(JII)I'),[8,9,10,12]); a.mr(13); a.inv(0x71,g.M(ME,'balET212','(JII)J'),[8,9,10,12]); a.mrw(8)   # X96_212
    a.inv(0x71,lvo,[8,9]); a.mro(6); a.inv(0x71,ivo,[13]); a.mro(7)
    a.raw(0x62|1<<8,qET); a.inv(0x6e,bset,[14,1,6]); a.raw(0x62|1<<8,qISO); a.inv(0x6e,bset,[14,1,7]); a.inv(0x6e,bbuild,[14]); a.mro(11)
    a.inv(0x71,g.M(ME,'freeze212','()V'),[]); a.cs(1,S('X96ZET')); a.inv(0x72,mput,[0,1,6]); a.cs(1,S('X96ZISO')); a.inv(0x72,mput,[0,1,7]); a.cs(1,S('X96RISO')); a.inv(0x72,mput,[0,1,7]); a.cs(1,S('X96SHORT149')); a.inv(0x72,mrem,[0,1])
    a.t21(0x22,12,tSB); a.inv(0x70,sbi,[12]); app(a,12,1,'X96_186 ZSL_PLAN ET='); a.inv(0x6e,sbo,[12,6]); app(a,12,1,' ISO='); a.inv(0x6e,sbo,[12,7]); app(a,12,1,' planTET='); a.inv(0x6e,sbj,[12,2,3]); app(a,12,1,' vfTET='); a.inv(0x6e,sbj,[12,4,5]); app(a,12,1,' (GCam PSL plan x1.0, larger group)'); a.inv(0x6e,sbt,[12]); a.mro(1); a.inv(0x71,lg,[1])
    a.L('t1'); a.raw(0x11|11<<8)
    for reason in ('disabled','manual','third_group','missing_time','stale','future_time','missing_size','invalid_plan','invalid_second','long_et','invalid_vf','above_vf','dark'):
        a.L('k_'+reason); a.cs(1,S('X96_186 ZSL_PLAN not used reason='+reason+'; 174 viewfinder policy kept')); a.inv(0x71,lg,[1]); a.raw(0x11|15<<8)
    a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_186 ZSL_PLAN exception; 174 viewfinder policy kept')); a.inv(0x71,lg,[1]); a.raw(0x11|15<<8)
    w=a.done(); code_zsl186=(16,2,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_174: a valid, fresh dark GR plan must not become a brighter VF fallback.
    # Only main physical camera ID3, GR (quick_save=2), only after lower-bound failure.
    # v0 = property map; v1/v10 scratch. No mutation of plan or request in this gate.
    def grlow174(a, reason, accepted):
        reject='reject157_'+reason
        a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(10)
        a.cs(1,S('3')); a.inv(0x6e,oeq,[1,10]); a.mr(1); a.b21(0x38,1,reject)
        a.cs(1,S('quick_save')); a.inv(0x71,MVg,[1]); a.mr(1); a.c4(10,2); a.b22(0x34,1,10,reject)
        a.cs(1,S('x96_gr_exp173.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,reject)
        a.cs(1,S('X96_174 GR_ACCEPT_DARK_PLAN '+reason)); a.inv(0x71,lg,[1]); a.go(accepted)
    # Read plan only for auto HDR+E, fresh vector with exactly two observed exposure groups.
    # First group must be shorter in exposure product, second must be between 0.2 and 1.5x VF TET.
    # Baseline request was built before modifying builder, so any exception falls back to it.
    a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x38,0,'zsl186')
    a.inv(0x71,getp,[]); a.mro(0)
    a.cs(1,S('X96MANUALNS')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x39,1,'reject157_manual')
    a.cs(1,S('X96P2BAD')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x39,1,'reject157_third_group')
    a.cs(1,S('X96PT')); a.inv(0x72,mget,[0,1]); a.mro(1); a.iof(2,1,tLNG); a.b21(0x38,2,'reject157_missing_time'); a.t21(0x1f,1,tLNG); a.inv(0x6e,llv,[1]); a.mrw(2)
    a.inv(0x71,now,[]); a.mrw(4); a.raw(0xbc | 4<<8 | 2<<12); a.raw(0x16 | 2<<8,1500); a.raw(0x31 | 1<<8,4 | 2<<8); a.b21(0x3c,1,'reject157_stale')
    a.raw(0x16 | 2<<8,0); a.raw(0x31 | 1<<8,4 | 2<<8); a.b21(0x3a,1,'reject157_future_time')
    a.cs(1,S('X96PSZ')); a.inv(0x72,mget,[0,1]); a.mro(1); a.iof(2,1,tLNG); a.b21(0x38,2,'reject157_missing_size'); a.t21(0x1f,1,tLNG); a.inv(0x6e,llv,[1]); a.mrw(2); a.raw(0x16 | 4<<8,3); a.raw(0x31 | 1<<8,2 | 4<<8); a.b21(0x3a,1,'reject157_small_vector')
    a.cs(1,S('X96PET')); a.inv(0x72,mget,[0,1]); a.mro(6); a.cs(1,S('X96PISO')); a.inv(0x72,mget,[0,1]); a.mro(7)
    a.cs(1,S('X96P2')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'single151'); a.t21(0x1f,1,tPair148)
    a.raw(0x54 | 8<<8 | 1<<12,g.Fd(P148,'first',OBJ)); a.raw(0x54 | 9<<8 | 1<<12,g.Fd(P148,'second',OBJ))
    a.inv(0x71,prod149,[6,7]); a.mrw(2)
    # Check the original short first, then safely cap long ISO before validating product order.
    a.raw(0x16|10<<8,0); a.raw(0x31|1<<8,2|10<<8); a.b21(0x3d,1,'reject157_invalid_short')
    a.inv(0x71,probe161,[]); a.inv(0x71,clamp159,[9]); a.mro(9); a.inv(0x71,prod149,[8,9]); a.mrw(4)
    a.raw(0x16 | 10<<8,0); a.raw(0x31 | 1<<8,2 | 10<<8); a.b21(0x3d,1,'reject157_invalid_short'); a.raw(0x31 | 1<<8,2 | 4<<8); a.b21(0x3b,1,'reject157_product_order')
    # Physical short frame must also have lower shutter time (not merely lower ISO).
    a.t21(0x1f,6,tLNG); a.t21(0x1f,8,tLNG); a.inv(0x6e,llv,[6]); a.mrw(2); a.inv(0x6e,llv,[8]); a.mrw(10); a.raw(0x31 | 1<<8,2 | 10<<8); a.b21(0x3b,1,'reject157_shutter_order')
    # 64-bit products: 5*long >= VF and 2*long <= 3*VF.
    a.cs(1,S('X96VET')); a.inv(0x72,mget,[0,1]); a.mro(2); a.cs(1,S('X96VISO')); a.inv(0x72,mget,[0,1]); a.mro(3); a.inv(0x71,vf158,[2,3]); a.mrw(2)
    a.raw(0x16 | 10<<8,0); a.raw(0x31 | 1<<8,2 | 10<<8); a.b21(0x3d,1,'reject157_invalid_vf')
    a.raw(0x16 | 10<<8,5); a.raw(0xbd | 10<<8 | 4<<12); a.raw(0x31 | 1<<8,10 | 2<<8); a.b21(0x3b,1,'longupper174')
    grlow174(a,'long_below_min','longupper174'); a.L('longupper174')
    # 157: cap valid two-group long exposure at 2x VF (old 1.5x optional).
    a.cs(1,S('x96_bracket156.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'oldratio157')
    a.raw(0x16|10<<8,2); a.raw(0xbd|10<<8|2<<12); a.raw(0x31|1<<8,4|10<<8); a.b21(0x3c,1,'reject157_long_above_max'); a.go('ratiook157')
    a.L('oldratio157'); a.raw(0x16 | 10<<8,2); a.raw(0xbd | 10<<8 | 4<<12); a.raw(0x16 | 4<<8,3); a.raw(0xbd | 4<<8 | 2<<12); a.raw(0x31 | 1<<8,10 | 4<<8); a.b21(0x3c,1,'reject157_long_above_max')
    a.L('ratiook157')
    # Build two immutable requests, keeping all vendor keys, AF, targets and AE_OFF from baseline.
    a.raw(0x62 | 1<<8,qET); a.inv(0x6e,bset,[13,1,6]); a.raw(0x62 | 1<<8,qISO); a.inv(0x6e,bset,[13,1,7]); a.inv(0x6e,bbuild,[13]); a.mro(12)
    a.raw(0x62 | 1<<8,qET); a.inv(0x6e,bset,[13,1,8]); a.raw(0x62 | 1<<8,qISO); a.inv(0x6e,bset,[13,1,9]); a.inv(0x6e,bbuild,[13]); a.mro(11)
    a.t21(0x22,2,tSB); a.inv(0x70,sbi,[2]); app(a,2,1,'X96_149 BRACKET shortET='); a.inv(0x6e,sbo,[2,6]); app(a,2,1,' shortISO='); a.inv(0x6e,sbo,[2,7]); app(a,2,1,' longET='); a.inv(0x6e,sbo,[2,8]); app(a,2,1,' longISO='); a.inv(0x6e,sbo,[2,9]); a.inv(0x6e,sbt,[2]); a.mro(1); a.inv(0x71,lg,[1])
    a.inv(0x71,g.M(ME,'freeze212','()V'),[]); a.cs(1,S('X96ZET')); a.inv(0x72,mput,[0,1,6]); a.cs(1,S('X96ZISO')); a.inv(0x72,mput,[0,1,7]); a.cs(1,S('X96RISO')); a.inv(0x72,mput,[0,1,9]); a.cs(1,S('X96SHORT149')); a.inv(0x72,mput,[0,1,12]); a.cs(1,S('X96BRACKET157')); a.inv(0x72,mput,[0,1,1]); a.raw(0x11 | 11<<8)
    # X96_151: no second distinct group in fresh plan. Use validated first pair,
    # including in bright scenes where the VF policy would clip highlights.
    # Require valid VF product and <=1.5x VF; in darker scenes reject <0.2x VF.
    a.L('single151'); a.inv(0x71,prod149,[6,7]); a.mrw(4)
    a.raw(0x16 | 10<<8,0); a.raw(0x31 | 1<<8,4 | 10<<8); a.b21(0x3d,1,'reject157_invalid_single')
    a.cs(1,S('X96VET')); a.inv(0x72,mget,[0,1]); a.mro(2); a.cs(1,S('X96VISO')); a.inv(0x72,mget,[0,1]); a.mro(3); a.inv(0x71,vf158,[2,3]); a.mrw(2)
    a.raw(0x16 | 10<<8,0); a.raw(0x31 | 1<<8,2 | 10<<8); a.b21(0x3d,1,'reject157_invalid_vf_single')
    a.raw(0x16 | 10<<8,2); a.raw(0xbd | 10<<8 | 4<<12); a.raw(0x16 | 8<<8,3); a.raw(0xbd | 8<<8 | 2<<12); a.raw(0x31 | 1<<8,10 | 8<<8); a.b21(0x3c,1,'reject157_single_above_max')
    # Bright VF TET <= 1e9 ns*ISO: no lower bound (highlight safety).
    a.raw(0x17 | 10<<8,1000000000&65535,1000000000>>16); a.raw(0x31 | 1<<8,2 | 10<<8); a.b21(0x3d,1,'singlebuild151')
    a.raw(0x16 | 10<<8,5); a.raw(0xbd | 10<<8 | 4<<12); a.raw(0x31 | 1<<8,10 | 2<<8); a.b21(0x3b,1,'singlebuild151')
    grlow174(a,'single_below_min','singlebuild151')
    a.L('singlebuild151'); a.raw(0x62 | 1<<8,qET); a.inv(0x6e,bset,[13,1,6]); a.raw(0x62 | 1<<8,qISO); a.inv(0x6e,bset,[13,1,7]); a.inv(0x6e,bbuild,[13]); a.mro(11)
    a.t21(0x22,2,tSB); a.inv(0x70,sbi,[2]); app(a,2,1,'X96_151 SINGLE_GROUP ET='); a.inv(0x6e,sbo,[2,6]); app(a,2,1,' ISO='); a.inv(0x6e,sbo,[2,7]); a.inv(0x6e,sbt,[2]); a.mro(1); a.inv(0x71,lg,[1])
    a.inv(0x71,g.M(ME,'freeze212','()V'),[]); a.cs(1,S('X96ZET')); a.inv(0x72,mput,[0,1,6]); a.cs(1,S('X96ZISO')); a.inv(0x72,mput,[0,1,7]); a.cs(1,S('X96RISO')); a.inv(0x72,mput,[0,1,7]); a.cs(1,S('X96SHORT149')); a.inv(0x72,mrem,[0,1]); a.cs(1,S('X96BRACKET157')); a.inv(0x72,mput,[0,1,1]); a.L('t1'); a.raw(0x11 | 11<<8)
    a.L('zsl186'); a.inv(0x71,zsl186m,[13,14]); a.mro(11); a.raw(0x11|11<<8)
    for reason in ['manual', 'third_group', 'missing_time', 'stale', 'future_time', 'missing_size', 'small_vector', 'invalid_short', 'product_order', 'shutter_order', 'invalid_vf', 'long_below_min', 'long_above_max', 'invalid_single', 'invalid_vf_single', 'single_above_max', 'single_below_min']:
        a.L('reject157_'+reason); a.cs(1,S('X96_157 BRACKET fallback reason='+reason)); a.inv(0x71,lg,[1])
        if reason in ('invalid_vf','long_below_min','long_above_max','invalid_vf_single','single_above_max','single_below_min'):
            a.inv(0x71,cap158,[13,14]); a.mro(11); a.raw(0x11|11<<8)
        elif reason=='product_order':
            a.inv(0x71,tele159,[]); a.mr(1); a.b21(0x38,1,'productLegacy159'); a.inv(0x71,cap158,[13,14]); a.mro(11); a.raw(0x11|11<<8); a.L('productLegacy159'); a.raw(0x11|14<<8)
        else: a.raw(0x11|14<<8)
    a.L('h'); a.raw(0x0d | 1<<8); a.cs(1,S('X96_149 BRACKET exception, baseline request kept')); a.inv(0x71,lg,[1]); a.raw(0x11 | 14<<8)
    w=a.done(); code_bracket149=(15,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # Bounded wait only on a different looper; callback and image listener share X96H.
    a=A(); a.inv(0x72,mget,[7,8]); a.mro(0); a.b21(0x39,0,'return')
    a.inv(0x71,getp,[]); a.mro(1); a.cs(2,S('X96H')); a.inv(0x72,mget,[1,2]); a.mro(1); a.iof(2,1,tHND); a.b21(0x38,2,'return'); a.t21(0x1f,1,tHND)
    a.inv(0x6e,g.M(HND,'getLooper','()'+LOOP),[1]); a.mro(1); a.inv(0x71,g.M(LOOP,'myLooper','()'+LOOP),[]); a.mro(2); a.b22(0x32,1,2,'same')
    a.c16(3,30); a.L('wait'); a.raw(0x16 | 4<<8,10); a.inv(0x71,g.M('Landroid/os/SystemClock;','sleep','(J)V'),[4,5]); a.inv(0x72,mget,[7,8]); a.mro(0); a.b21(0x39,0,'found'); a.raw(0xd8 | 3<<8,3 | 0xff<<8); a.b21(0x3c,3,'wait')
    a.cs(1,S('X96_149 META_WAIT timeout (300ms), no correction')); a.inv(0x71,lg,[1]); a.go('return')
    a.L('found'); a.cs(1,S('X96_149 META_WAIT matched after retry')); a.inv(0x71,lg,[1]); a.go('return')
    a.L('same'); a.cs(1,S('X96_149 META_WAIT skipped on callback looper')); a.inv(0x71,lg,[1]); a.L('return'); a.raw(0x11); code_await149=(9,2,2,a.done())
    # X96_150. All state changes and queue admission serialized on acquire.class.
    # The callback object is a unique burst identity; the epoch token is set BEFORE any new frame request.
    def locked150(name,proto,params,retobj=False):
        a=A(); a.t21(0x1c,0,tME); a.raw(0x1d); a.L('t0')
        a.inv(0x71,g.M(ME,name,proto),list(range(2,2+params)))
        if retobj: a.mro(1)
        a.L('t1'); a.raw(0x1e); a.raw(0x11|1<<8 if retobj else 0x000e)
        a.L('h'); a.raw(0x0d|1<<8,0x1e,0x27|1<<8)
        w=a.done(); return (2+params,params,params,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # Invalidate before releasing any buffer. Close only queued/unconsumed buffers; never touch those given to GCam.
    a=A(); a.inv(0x71,getp,[]); a.mro(0)
    for k in ('X96GEN150','X96CB148','X96T','X96N','X96REQ','X96OUT','X96SKIP','X96LTS','X96FTS','X96PT','X96PSZ','X96PET','X96PISO','X96P2','X96P2BAD','X96BRACKET157','X96RETRY179','X96RETRYSEEN179','X96LOST199','X96PACED199','X96UREQ189','X96USET189','X96FIRETS189','X96UGIVEN189','X96UWAIT189','X96VPL191','X96WATER150','X96CL','X96DISO','X96RET','X96ZET','X96ZISO','X96RISO','X96ZM','X96ZL','X96ZH','X96ET','X96ISO'):
        a.cs(1,S(k)); a.inv(0x72,mrem,[0,1])
    for k,typ,closer,label in [('X96Q',tPNG,pngc,'q'),('X96PENDING150',g.T(IMG),imc,'p')]:
        a.cs(1,S(k)); a.inv(0x72,mrem,[0,1]); a.mro(2); a.b21(0x38,2,label+'end'); a.t21(0x1f,2,tCLQ)
        a.L(label+'loop'); a.inv(0x6e,clqp,[2]); a.mro(3); a.b21(0x38,3,label+'end'); a.t21(0x1f,3,typ); a.inv(0x6e,closer,[3]); a.go(label+'loop'); a.L(label+'end')
    a.cs(1,S('X96_150 RESET invalidated previous burst and drained buffers')); a.inv(0x71,lg,[1]); a.raw(0x000e); code_clear150=(4,0,2,a.done())
    code_reset150=locked150('clear150','()V',0)
    a=A(); a.inv(0x71,g.M(ME,'clear150','()V'),[]); a.inv(0x71,getp,[]); a.mro(0); a.t21(0x22,1,g.T(OBJ)); a.inv(0x70,oinit,[1]); a.cs(2,S('X96GEN150')); a.inv(0x72,mput,[0,2,1]); a.t21(0x22,1,tCLQ); a.inv(0x70,clqi,[1]); a.cs(2,S('X96PENDING150')); a.inv(0x72,mput,[0,2,1]); a.t21(0x22,1,tCLQ); a.inv(0x70,clqi,[1]); a.cs(2,S('X96Q')); a.inv(0x72,mput,[0,2,1]); a.cs(1,S('X96_150 BEGIN new generation')); a.inv(0x71,lg,[1]); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(1); a.inv(0x71,g.M('Ljava/lang/Boolean;','valueOf','(Z)Ljava/lang/Boolean;'),[1]); a.mro(1); a.cs(2,S('X96HE200')); a.inv(0x72,mput,[0,2,1])   # X96_200
    a.raw(0x000e); code_begin150=(3,0,3,a.done())
    # Boundary only in 50MP rear; front/12MP untouched. The max-payload hook is once per shot in observed logs.
    a=A(); a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x38,0,'r'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96S')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'r'); a.inv(0x71,g.M(ME,'begin150','()V'),[]); a.L('r'); a.raw(0x000e); code_boundaryInner150=(2,0,2,a.done())
    code_boundary150=locked150('boundaryInner150','()V',0)
    code_fi=locked150('fire150','('+OBJ+OBJ+')V',2)
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96GEN150')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b22(0x33,1,2,'r'); a.c4(1,0); a.inv(0x71,g.M(ME,'fire150','('+OBJ+OBJ+')V'),[1,1]); a.L('r'); a.raw(0x000e); code_startInner150=(3,1,2,a.done())
    code_start150=locked150('startInner150','('+OBJ+')V',1)
    # Receive Image only from current ImageReader, with active generation and callback. Queue pending until its result arrives.
    a=A(); a.inv(0x6e,iracq,[5]); a.mro(0); a.b21(0x38,0,'r'); a.inv(0x71,getp,[]); a.mro(1)
    a.cs(2,S('X96R')); a.inv(0x72,mget,[1,2]); a.mro(2); a.b22(0x33,2,5,'drop')
    a.cs(2,S('X96CB148')); a.inv(0x72,mget,[1,2]); a.mro(2); a.b21(0x38,2,'drop')
    a.cs(2,S('X96PENDING150')); a.inv(0x72,mget,[1,2]); a.mro(2); a.b21(0x38,2,'drop'); a.t21(0x1f,2,tCLQ)
    a.inv(0x6e,clqo,[2,0]); a.inv(0x71,g.M(ME,'drain150','()V'),[]); a.go('r')
    a.L('drop'); a.inv(0x6e,imc,[0]); a.cs(3,S('X96_150 DROP image without active reader/burst')); a.inv(0x71,lg,[3]); a.L('r'); a.raw(0x000e); code_receive150=(6,1,2,a.done())
    # Wrapper for listener (v2 this, v3 reader); lock protects against reset and fire.
    a=A(); a.t21(0x1c,0,tME); a.raw(0x1d); a.L('t0'); a.inv(0x71,g.M(ME,'receive150','('+IR+')V'),[3]); a.L('t1'); a.raw(0x1e,0x000e); a.L('h'); a.raw(0x0d|1<<8,0x1e); a.cs(1,S('X96_150 receive exception')); a.inv(0x71,lg,[1]); a.raw(0x000e); w=a.done(); code_oia=(4,2,1,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # Remember newest valid timestamp; no inference of ownership from it. Exact result required for acceptance.
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96WATER150')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'set'); a.t21(0x1f,2,tLNG); a.t21(0x1f,7,tLNG); a.inv(0x6e,llv,[2]); a.mrw(3); a.inv(0x6e,llv,[7]); a.mrw(5); a.raw(0x31|2<<8,5|3<<8); a.b21(0x3d,2,'r'); a.L('set'); a.inv(0x72,mput,[0,1,7]); a.L('r'); a.raw(0x000e); code_water150=(8,1,3,a.done())
    # Drain pending in sensor arrival order. If head unmatched and older than current result high-water, drop it;
    # otherwise wait for next callback. Delayed/out-of-order results may cause a drop but cannot admit stale pixels.
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96PENDING150')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'r'); a.t21(0x1f,1,tCLQ)
    a.cs(2,S('X96CB148')); a.inv(0x72,mget,[0,2]); a.mro(2); a.b21(0x38,2,'r'); a.t21(0x1f,2,tCC); a.raw(0x54|2<<8|2<<12,fCM)
    a.L('loop'); a.inv(0x6e,g.M(CLQ,'peek','()'+OBJ),[1]); a.mro(3); a.b21(0x38,3,'r'); a.t21(0x1f,3,g.T(IMG)); a.inv(0x6e,imts,[3]); a.mrw(4); a.inv(0x71,lvo,[4,5]); a.mro(6); a.inv(0x72,mget,[2,6]); a.mro(6); a.b21(0x39,6,'accept')
    a.cs(6,S('X96WATER150')); a.inv(0x72,mget,[0,6]); a.mro(6); a.b21(0x38,6,'r'); a.t21(0x1f,6,tLNG); a.inv(0x6e,llv,[6]); a.mrw(6); a.raw(0x31|8<<8,4|6<<8); a.b21(0x3b,8,'r')
    a.inv(0x6e,clqp,[1]); a.inv(0x6e,imc,[3]); a.cs(8,S('X96_150 DROP unmatched/old image before active result high-water')); a.inv(0x71,lg,[8]); a.go('loop')
    a.L('accept'); a.inv(0x6e,clqp,[1]); a.inv(0x71,g.M(ME,'accept150','('+IMG+')V'),[3]); a.go('loop'); a.L('r'); a.raw(0x000e); code_drain150=(9,0,3,a.done())
    # Locked pop maps original timestamp to physical timestamp while the same generation is still active.
    # X96_189: role-aware pop. v14 = generation, v15 = GCam's original frame (Lprw). No ultra request -> old FIFO poll.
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
    a.cs(3,S('X96FIRETS189')); a.inv(0x72,mget,[0,3]); a.mro(4); a.b21(0x39,4,'hasfire'); a.inv(0x72,mput,[0,3,2]); a.L('hasfire')   # X96_190: Bento boundary = ultra frame ts
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,4,'X96_189 BENTO_ULTRA result ts='); a.inv(0x6e,sbo,[3,2]); a.inv(0x6e,sbt,[3]); a.mro(4); a.inv(0x71,lg,[4])
    a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d|1<<8); a.raw(0x0e)
    w=a.done(); code_ultra189=(7,2,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_191: u191(regET, regISO, planET, planISO) -> Long ultra ET (ISO = regular) or null = keep GCam's plan.
    #   regs 16, ins 4: v12 regET, v13 regISO, v14 planET, v15 planISO.
    a=A(); a.L('t0'); a.cs(1,S('x96_bento16_on197.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'off')   # X96_197: /16 opt-in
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
    # X96_200: he200(): HDR+E flag stored at the burst start (X96HE200), else live he()
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96HE200')); a.inv(0x72,mget,[0,1]); a.mro(0); a.b21(0x38,0,'live')
    a.t21(0x1f,0,g.T('Ljava/lang/Boolean;')); a.inv(0x6e,g.M('Ljava/lang/Boolean;','booleanValue','()Z'),[0]); a.mr(0); a.raw(0x0f)
    a.L('live'); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.raw(0x0f); code_he200=(2,0,2,a.done())
    # X96_199: lost199(): X96LOST199++ (per generation, cleared by clear150)
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96LOST199')); a.inv(0x72,mget,[0,1]); a.mro(2); a.c4(3,0); a.b21(0x38,2,'z')
    a.t21(0x1f,2,tINT2); a.inv(0x6e,ivl,[2]); a.mr(3); a.L('z'); a.raw(0xd8|3<<8,3|1<<8); a.inv(0x71,ivo,[3]); a.mro(2); a.inv(0x72,mput,[0,1,2])
    a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d|0<<8); a.raw(0x0e)
    w=a.done(); code_lost199=(4,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_192: bento192(ShotParams v7): opt-in GCam Bento enabled + force_apply for ZSL shots.
    SP192='Lcom/google/googlex/gcam/ShotParams;'; JN192='Lcom/google/googlex/gcam/GcamModuleJNI;'
    a=A(); a.L('t0'); a.cs(0,S('x96_bento_force_off193.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')   # X96_193: default ON
    a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x39,0,'r')
    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(1,2); a.b22(0x32,0,1,'gr201')   # X96_194: GR; X96_201: ER/SR opt-in
    a.cs(0,S('x96_bento_ersr201_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r'); a.L('gr201')
    a.t21(0x1f,7,g.T(SP192)); a.raw(0x53|2<<8|7<<12,g.Fd(SP192,'a','J')); a.c4(4,1)
    a.inv(0x71,g.M(JN192,'ShotParams_bento_enabled_set','(J'+SP192+'Z)V'),[2,3,7,4])
    a.inv(0x71,g.M(JN192,'ShotParams_bento_force_apply_set','(J'+SP192+'Z)V'),[2,3,7,4])
    a.cs(0,S('X96_192 BENTO_FORCE ZSL ShotParams bento_enabled=1 bento_force_apply=1')); a.inv(0x71,lg,[0])
    a.L('t1'); a.L('r'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.cs(0,S('X96_192 BENTO_FORCE exception; GCam setting kept')); a.inv(0x71,lg,[0]); a.raw(0x0e)
    w=a.done(); code_bento192=(8,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_192: tcr192() = ZSL and no x96_tcr_legacy182.txt (182 physical TCR / dynamic levels / noise profile).
    a=A(); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x39,0,'no'); a.cs(0,S('x96_tcr_legacy182.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'no')
    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(1,2); a.b22(0x34,0,1,'no')   # X96_194: GR only (X96_217: GR3, GR1)
    a.c4(0,1); a.raw(0x0f); a.L('no'); a.c4(0,0); a.raw(0x0f); code_tcr192=(2,0,1,a.done())

    # X96_210: initial burst size for the 199 pace gate.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96INIT210')); a.inv(0x71,ivo,[3]); a.mro(2); a.inv(0x72,mput,[0,1,2]); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_init210=(4,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_210: hot photosites on the main quad frame before ER remosaic. (ByteBuffer v16, I rs v17, I w v18, I h v19)
    hotq210n=g.M('LX96Cfa187;','g','(JIII)I')
    a=A(); a.raw(0x08|9<<8,16); a.raw(0x02|7<<8,17); a.raw(0x02|12<<8,18); a.raw(0x02|13<<8,19)
    a.L('t0'); a.cs(0,S('x96_hotpix209_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('3')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.b21(0x38,2,'r')
    a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r'); a.inv(0x6e,g.M(BB,'isReadOnly','()Z'),[9]); a.mr(2); a.b21(0x39,2,'r')
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,7,2,'r')                                         # rs >= 2 * w
    a.raw(0x92|2<<8,7|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')   # capacity >= rs * h
    a.inv(0x71,BU187,[9]); a.mrw(10); a.raw(0x01|14<<8|7<<12)
    a.invr(0x77,hotq210n,10,5); a.mr(2); a.b21(0x3d,2,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_210 HOT_QUAD fixed='); a.inv(0x6e,sbI,[0,2]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_hotq210=(20,4,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_209: per-lens analog ISO ceiling (tele 800 / main 1600) -> longer ET, same ET*ISO. (J et v10:v11, I iso v12, I mode v13: 0 ZSL, 1 HDR+E)
    def bal209(want_et):
        a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('5')); a.inv(0x6e,oeq,[2,1]); a.mr(2)
        a.c16(3,1600); a.b21(0x38,2,'c1'); a.c16(3,800); a.L('c1')
        a.b22(0x37,12,3,'keep')
        a.cs(0,S('x96_iso_cap209_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'keep')
        a.b21(0x38,13,'zsl'); a.raw(0x17|4<<8,200000000&65535,200000000>>16); a.go('capset')
        a.L('zsl'); a.b21(0x38,2,'zm'); a.raw(0x17|4<<8,66666667&65535,66666667>>16); a.go('capset')
        a.L('zm'); a.raw(0x17|4<<8,100000000&65535,100000000>>16); a.L('capset')
        a.raw(0x81|6<<8|12<<12); a.raw(0xbd|6<<8|10<<12)                     # v6:v7 = P = iso * et
        a.raw(0x81|0<<8|3<<12); a.raw(0x04|8<<8|6<<12); a.raw(0xbe|8<<8|0<<12)   # v8:v9 = P / ceiling
        a.raw(0x31|0<<8,8|4<<8); a.b21(0x3d,0,'capok'); a.raw(0x04|8<<8|4<<12); a.L('capok')
        a.raw(0x31|0<<8,8|10<<8); a.b21(0x3d,0,'keep')                     # new ET must be longer than the old
        a.raw(0xbe|6<<8|8<<12); a.raw(0x84|1<<8|6<<12)                     # v1 = (int)(P / newET)
        if want_et:
            a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,5,'X96_209 ISO_CAP '); a.b21(0x38,2,'lm'); app(a,0,5,'tele<=800'); a.go('lk'); a.L('lm'); app(a,0,5,'main<=1600'); a.L('lk')
            a.b21(0x38,13,'lz'); app(a,0,5,' HDR+E'); a.go('lz2'); a.L('lz'); app(a,0,5,' ZSL'); a.L('lz2')
            app(a,0,5,' ET='); a.inv(0x6e,sbj,[0,10,11]); app(a,0,5,' ISO='); a.inv(0x6e,sbI,[0,12]); app(a,0,5,' -> ET='); a.inv(0x6e,sbj,[0,8,9]); app(a,0,5,' ISO='); a.inv(0x6e,sbI,[0,1])
            a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.raw(0x10|8<<8)
        else:
            a.raw(0x0f|1<<8)
        a.L('keep'); a.L('t1')
        a.raw(0x10|10<<8) if want_et else a.raw(0x0f|12<<8)
        a.L('h'); a.raw(0x0d)
        a.raw(0x10|10<<8) if want_et else a.raw(0x0f|12<<8)
        w=a.done(); return (14,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_balET209=bal209(True); code_balISO209=bal209(False)

    # X96_212: Ray-style hard analog ISO 800 on main ('3') and tele ('5'). (J et v10:v11, I iso v12, I mode v13: 0 ZSL, 1 HDR+E)
    # ET = et * iso / 800, capped (HDR+E 200 ms, ZSL tele 66.7 ms, ZSL main 100 ms), never shorter than et; ISO 800.
    # UW, or Download/x96_ray212_off.txt -> bal209.
    def bal212(want_et):
        old = g.M(ME, 'balET209', '(JII)J') if want_et else g.M(ME, 'balISO209', '(JII)I')
        a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1)
        a.cs(2,S('5')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.cs(3,S('3')); a.inv(0x6e,oeq,[3,1]); a.mr(3); a.raw(0xb6|3<<8|2<<12); a.b21(0x38,3,'old')
        a.cs(0,S('x96_ray212_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'old')   # X96_214: opt-in
        a.c16(3,800); a.b22(0x37,12,3,'keep')
        a.b21(0x38,13,'zsl'); a.raw(0x17|4<<8,200000000&65535,200000000>>16); a.go('capset')
        a.L('zsl'); a.b21(0x38,2,'zm'); a.raw(0x17|4<<8,66666667&65535,66666667>>16); a.go('capset')
        a.L('zm'); a.raw(0x17|4<<8,100000000&65535,100000000>>16); a.L('capset')
        a.raw(0x81|6<<8|12<<12); a.raw(0xbd|6<<8|10<<12)                          # v6:v7 = P = iso * et
        a.raw(0x81|0<<8|3<<12); a.raw(0x04|8<<8|6<<12); a.raw(0xbe|8<<8|0<<12)    # v8:v9 = P / 800
        a.raw(0x31|0<<8,8|4<<8); a.b21(0x3d,0,'capok'); a.raw(0x04|8<<8|4<<12); a.L('capok')     # <= ET cap
        a.raw(0x31|0<<8,8|10<<8); a.b21(0x3b,0,'etok'); a.raw(0x04|8<<8|10<<12); a.L('etok')     # >= requested ET
        if want_et:
            a.raw(0x17|4<<8,80000&65535,80000>>16); a.raw(0x04|0<<8|8<<12); a.raw(0xbd|0<<8|4<<12); a.raw(0xbe|0<<8|6<<12); a.raw(0x84|4<<8|0<<12)   # v4 = exposure kept %
            a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,5,'X96_212 RAY_ISO '); a.b21(0x38,2,'lm'); app(a,0,5,'tele'); a.go('lk'); a.L('lm'); app(a,0,5,'main'); a.L('lk')
            a.b21(0x38,13,'lz'); app(a,0,5,' HDR+E'); a.go('lz2'); a.L('lz'); app(a,0,5,' ZSL'); a.L('lz2')
            app(a,0,5,' ET='); a.inv(0x6e,sbj,[0,10,11]); app(a,0,5,' ISO='); a.inv(0x6e,sbI,[0,12]); app(a,0,5,' -> ET='); a.inv(0x6e,sbj,[0,8,9]); app(a,0,5,' ISO=800 exposure kept=')
            a.inv(0x6e,sbI,[0,4]); app(a,0,5,'%'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.raw(0x10|8<<8)
        else:
            a.raw(0x0f|3<<8)
        a.L('keep'); a.L('t1')
        a.raw(0x10|10<<8) if want_et else a.raw(0x0f|12<<8)
        a.L('old'); a.inv(0x71,old,[10,11,12,13])
        if want_et: a.mrw(0); a.raw(0x10|0<<8)
        else: a.mr(0); a.raw(0x0f|0<<8)
        a.L('h'); a.raw(0x0d)
        a.raw(0x10|10<<8) if want_et else a.raw(0x0f|12<<8)
        w=a.done(); return (14,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_balET212=bal212(True); code_balISO212=bal212(False)

    # X96_217: srdef217(ByteBuffer v16, I rs v17, I w v18, I h v19): native k() = known stuck pairs on SR (main camera)
    k217n=g.M('LX96Cfa187;','k','(JIII)I')
    a=A(); a.raw(0x08|9<<8,16); a.raw(0x02|7<<8,17); a.raw(0x02|12<<8,18); a.raw(0x02|13<<8,19)
    a.L('t0'); a.cs(0,S('x96_hotpix209_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('3')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.b21(0x38,2,'r')
    a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r'); a.inv(0x6e,g.M(BB,'isReadOnly','()Z'),[9]); a.mr(2); a.b21(0x39,2,'r')
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,7,2,'r')
    a.raw(0x92|2<<8,7|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')
    a.inv(0x71,BU187,[9]); a.mrw(10); a.raw(0x01|14<<8|7<<12)      # k(J addr v10:v11, I w v12, I h v13, I rs v14)
    a.invr(0x77,k217n,10,5); a.mr(2); a.b21(0x3d,2,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_217 SR_DEFECT fixed='); a.inv(0x6e,sbI,[0,2]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_srdef217=(20,4,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_217: sq217() - Sabre quad hook on (default) / off (x96_sabrequad217_off.txt), force QUAD_BAYER opt-in
    #   (x96_sabreforcequad217_on.txt); installs once; logs the install result once.
    s217n=g.M('LX96Cfa187;','s','(I)I'); u217n=g.M('LX96Cfa187;','u','(I)I')
    a=A(); a.L('t0'); a.c4(1,1)
    a.cs(0,S('x96_sabrequad217_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'on'); a.c4(1,0)
    a.L('on'); a.cs(0,S('x96_sabreforcequad217_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'nf'); a.raw(0xde|1<<8,1|2<<8)
    a.L('nf'); a.c4(2,0); a.inv(0x71,u217n,[2]); a.mr(2)   # previous install rc
    a.inv(0x71,s217n,[1]); a.mr(3); a.b22(0x32,2,3,'r')   # rc unchanged -> already logged
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,4,'X96_217 SABRE_QUAD hook rc='); a.inv(0x6e,sbI,[0,3]); app(a,0,4,' mode='); a.inv(0x6e,sbI,[0,1])
    app(a,0,4,' (rc 1 installed on GCam glShaderSource / glCompileShader; mode 1 on, 2 force QUAD_BAYER, 0 off)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_sq217=(5,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_217: sqlog217() - after a GR1 shot's final RGB: the hook counters (+ compile log if a rewrite failed)
    a=A(); a.L('t0'); a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(0); a.c4(1,3); a.b22(0x33,0,1,'r')
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_217 SABRE_QUAD')
    for lab,idx in ((' hook=',0),(' on=',7),(' force=',12),(' shaderSources=',1),(' sabreMerge=',8),(' sabreGuide=',9),(' quadBayer=',2),(' mergeQuadFixed=',3),(' guideQuadFixed=',4),(' compiledOK=',10),(' compileFailedPutBack=',5),(' forcedQuad=',6),(' tableFull=',11)):
        app(a,0,1,lab); a.c16(2,idx); a.inv(0x71,u217n,[2]); a.mr(2); a.inv(0x6e,sbI,[0,2])
    a.c4(2,5); a.inv(0x71,u217n,[2]); a.mr(2); a.b21(0x38,2,'out')
    app(a,0,1,' | log: '); a.c16(3,100)
    a.L('cl'); a.inv(0x71,u217n,[3]); a.mr(2); a.b21(0x38,2,'out'); a.raw(0x8e|2<<8|2<<12); a.inv(0x6e,g.M(SB,'append','(C)'+SB),[0,2])
    a.raw(0xd8|3<<8,3|1<<8); a.c16(2,340); a.b22(0x34,3,2,'cl')
    a.L('out'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_sqlog217=(4,0,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_217: mode217(Activity) - the panel's 50 MP mode list (ER / SR / GR3 / GR1), LMC's dialog theme
    ADB='Landroid/app/AlertDialog$Builder;'; CSQ='Ljava/lang/CharSequence;'; DOCL='Landroid/content/DialogInterface$OnClickListener;'
    a=A(); a.L('t0'); a.b21(0x38,8,'r')
    a.t21(0x22,0,g.T(ADB)); a.c32(1,2132083138); a.inv(0x70,g.M(ADB,'<init>','(Landroid/content/Context;I)V'),[0,8,1])
    a.cs(1,S('50 MP mode')); a.inv(0x6e,g.M(ADB,'setTitle','('+CSQ+')'+ADB),[0,1])
    a.c4(2,4); a.raw(0x23|3<<8|2<<12,g.T('['+CSQ))
    for i,txt in enumerate(('ER (Ed remosaic, merge 1)','SR (vivo remosaic, merge 1)','GR3 (quad RAW, merge 3)','GR1 (quad RAW, Sabre merge 1)')):
        a.c4(4,i); a.cs(5,S(txt)); a.raw(0x4d|5<<8,3|4<<8)
    a.cs(4,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[4]); a.mr(4)
    a.b21(0x3a,4,'z'); a.c4(5,3); a.b22(0x37,4,5,'ok'); a.L('z'); a.c4(4,0); a.L('ok')
    a.t21(0x22,6,tME); a.inv(0x70,g.M(ME,'<init>','()V'),[6])
    a.inv(0x6e,g.M(ADB,'setSingleChoiceItems','(['+CSQ+'I'+DOCL+')'+ADB),[0,3,4,6])
    a.cs(1,S('Cancel')); a.c4(2,0); a.inv(0x6e,g.M(ADB,'setNegativeButton','('+CSQ+DOCL+')'+ADB),[0,1,2])
    a.inv(0x6e,g.M(ADB,'show','()Landroid/app/AlertDialog;'),[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_mode217=(9,1,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_217: onClick(DialogInterface v4, I which v5) - list choice -> quick_save (commit), fast restart, dismiss
    a=A(); a.L('t0'); a.b21(0x3a,5,'r'); a.c4(0,3); a.b22(0x36,5,0,'r')
    a.cs(0,S('quick_save')); a.inv(0x71,g.M(STR,'valueOf','(I)'+STR),[5]); a.mro(1)
    a.inv(0x71,g.M('Lmod/Fix/Pref;','setKeyStringSync','('+STR+STR+')V'),[0,1])
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_217 50 MP mode -> '); a.inv(0x6e,sbI,[0,5]); app(a,0,1,' (0 ER, 1 SR, 2 GR3, 3 GR1), camera restart'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.c4(0,1); a.raw(0x67|0<<8,g.Fd('Lmod/add;','camera_fast_restart','I')); a.inv(0x71,g.M('Lmod/add;','onRestart','()I'),[])
    a.b21(0x38,4,'r'); a.inv(0x72,g.M('Landroid/content/DialogInterface;','dismiss','()V'),[4])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_click217=(6,3,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_215: edge215(ByteBuffer v16, I rs v17, I w v18, I h v19): native e() fills zero right-edge columns
    e215n=g.M('LX96Cfa187;','e','(JIII)I')
    a=A(); a.L('t0'); a.cs(0,S('x96_edge215_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.raw(0x08|9<<8,16); a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r')
    a.raw(0x02|12<<8,18); a.raw(0x02|13<<8,19); a.raw(0x02|14<<8,17)
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,14,2,'r')
    a.raw(0x92|2<<8,14|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')
    a.inv(0x71,BU187,[9]); a.mrw(10)
    a.invr(0x77,e215n,10,5); a.mr(2); a.raw(0x15|3<<8,1); a.b22(0x34,2,3,'r')                    # < 65536: no log
    a.raw(0xb1|2<<8|3<<12)                                                                         # sub-int/2addr v2, v3: columns + 512 x rows
    a.raw(0xd3|4<<8|2<<12,512); a.raw(0xd2|5<<8|4<<12,512); a.raw(0xb1|2<<8|5<<12)                # X96_216: v4 rows, v2 columns
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,3,'X96_216 EDGE_FILL '); a.inv(0x6e,sbI,[0,2]); app(a,0,3,' columns, ')
    a.inv(0x6e,sbI,[0,4]); app(a,0,3,' rows filled (RAW smaller than its buffer)')
    a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_edge215=(20,4,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_214: dump214(Object frame v12, I w v13, I h v14, I quad v15): opt-in RAW16 frame -> Download, once per 8 s
    FOS214='Ljava/io/FileOutputStream;'; FCH214='Ljava/nio/channels/FileChannel;'; BUF214='Ljava/nio/Buffer;'
    a=A(); a.L('t0'); a.cs(0,S('x96_rawdump214_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')
    a.raw(0x02|9<<8,13); a.raw(0x02|10<<8,14); a.c16(0,16384); a.b22(0x34,0,9,'r'); a.b22(0x34,0,10,'r')     # w, h <= 16384 (UW dm packs flags)
    a.inv(0x71,getp,[]); a.mro(8)
    a.inv(0x71,now,[]); a.mrw(0); a.cs(2,S('X96DUMP214')); a.inv(0x72,mget,[8,2]); a.mro(3); a.iof(4,3,tLNG); a.b21(0x38,4,'go')
    a.t21(0x1f,3,tLNG); a.inv(0x6e,llv,[3]); a.mrw(4); a.raw(0x9c|6<<8,0|4<<8); a.raw(0x16|4<<8,8000); a.raw(0x31|3<<8,6|4<<8); a.b21(0x3a,3,'r')
    a.L('go'); a.inv(0x71,lvo,[0,1]); a.mro(3); a.inv(0x72,mput,[8,2,3])
    a.t21(0x1f,12,tPRW); a.inv(0x72,prwg,[12]); a.mro(3); a.c4(5,0); a.inv(0x72,lget,[3,5]); a.mro(3); a.t21(0x1f,3,tPLV)
    a.inv(0x72,prvb,[3]); a.mro(9); a.inv(0x72,prvr,[3]); a.mr(10); a.b21(0x38,9,'r')
    a.inv(0x72,g.M(PRW,'d','()J'),[12]); a.mrw(4)
    a.raw(0x92|11<<8,10|14<<8); a.inv(0x6e,g.M(BUF214,'capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,11,'r')   # capacity >= rs * h
    a.cs(0,S('quick_save')); a.inv(0x71,g.M('Lmod/Fix/Pref;','MenuValue','('+STR+')I'),[0]); a.mr(7)
    a.cs(1,S('X96ID')); a.inv(0x72,mget,[8,1]); a.mro(1)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,2,'X96RAW_'); a.inv(0x6e,sbj,[0,4,5]); app(a,0,2,'_id'); a.inv(0x6e,sbo,[0,1])
    app(a,0,2,'_'); a.inv(0x6e,sbI,[0,13]); app(a,0,2,'x'); a.inv(0x6e,sbI,[0,14]); app(a,0,2,'_rs'); a.inv(0x6e,sbI,[0,10])
    app(a,0,2,'_q'); a.inv(0x6e,sbI,[0,15]); app(a,0,2,'_m'); a.inv(0x6e,sbI,[0,7]); app(a,0,2,'.raw16'); a.inv(0x6e,sbt,[0]); a.mro(6)
    a.cs(1,S('Download')); a.inv(0x71,pubdir,[1]); a.mro(1); a.t21(0x22,2,tFILE); a.inv(0x70,finit,[2,1,6])
    a.inv(0x71,now,[]); a.mrw(4)
    a.inv(0x6e,g.M(BB,'duplicate','()'+BB),[9]); a.mro(3); a.c4(7,0)
    a.inv(0x6e,g.M(BUF214,'position','(I)'+BUF214),[3,7]); a.inv(0x6e,g.M(BUF214,'limit','(I)'+BUF214),[3,11])
    a.t21(0x22,1,g.T(FOS214)); a.inv(0x70,g.M(FOS214,'<init>','('+FILE+')V'),[1,2]); a.inv(0x6e,g.M(FOS214,'getChannel','()'+FCH214),[1]); a.mro(7)
    a.L('lp'); a.inv(0x6e,g.M(FCH214,'write','('+BB+')I'),[7,3]); a.inv(0x6e,g.M(BUF214,'hasRemaining','()Z'),[3]); a.mr(0); a.b21(0x39,0,'lp')
    a.inv(0x6e,g.M(FOS214,'close','()V'),[1])
    a.inv(0x71,now,[]); a.mrw(0); a.raw(0xbc|0<<8|4<<12); a.raw(0x84|0<<8|0<<12)
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,2,'X96_214 RAW_DUMP saved Download/'); a.inv(0x6e,sbs,[3,6]); app(a,3,2,' bytes='); a.inv(0x6e,sbI,[3,11])
    app(a,3,2,' ms='); a.inv(0x6e,sbI,[3,0]); app(a,3,2,' (16-bit LE, 10-bit samples, black 64; q1 quad Bayer, q0 Bayer; m 0 ER 1 SR 2 GR)'); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3])
    a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,2,'X96_214 RAW_DUMP meta')
    for key in ('X96ZET','X96ZISO','X96VET','X96VISO','X96SVISO212'):
        app(a,3,2,' '+key+'='); a.cs(2,S(key)); a.inv(0x72,mget,[8,2]); a.mro(1); a.inv(0x6e,sbo,[3,1])
    app(a,3,2,' hdrE='); a.inv(0x71,g.M(ME,'he200','()Z'),[]); a.mr(1); a.inv(0x6e,sbI,[3,1]); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3])
    a.L('r'); a.L('t1'); a.raw(0x0e)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_214 RAW_DUMP failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e)
    w=a.done(); code_dump214=(16,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

    # X96_213: dlog213(String head v6, I from v7, I n v8): lg(head + ' ' + d(from) + ' ' + d(from+1) ...)
    d213n=g.M('LX96Cfa187;','d','(I)I')
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); a.inv(0x6e,sbs,[0,6]); a.raw(0x01|2<<8|7<<12); a.raw(0x90|3<<8,7|8<<8)
    a.L('lp'); a.b22(0x35,2,3,'end'); a.cs(1,S(' ')); a.inv(0x6e,sbs,[0,1]); a.inv(0x71,d213n,[2]); a.mr(4); a.inv(0x6e,sbI,[0,4]); a.raw(0xd8|2<<8,2|1<<8); a.go('lp')
    a.L('end'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0]); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_dlog213=(9,3,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_213: probe213(ByteBuffer v16, I rs v17, I w v18, I h v19, I quad v20): native p() on the RAW16 frame, read-only
    p213n=g.M('LX96Cfa187;','p','(JIIII)I')
    a=A(); a.L('t0'); a.cs(0,S('x96_probe213_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.raw(0x08|9<<8,16); a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r')
    a.raw(0x02|12<<8,18); a.raw(0x02|13<<8,19); a.raw(0x02|14<<8,17); a.raw(0x02|15<<8,20)
    a.raw(0xda|2<<8,12|2<<8); a.b22(0x34,14,2,'r')                                              # rs >= 2 * w
    a.raw(0x92|2<<8,14|13<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')   # capacity >= rs * h
    a.inv(0x71,BU187,[9]); a.mrw(10)
    a.invr(0x77,p213n,10,6); a.mr(2); a.b21(0x3d,2,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,3,'X96_213 RAW_PROBE id='); a.inv(0x6e,sbo,[0,1]); app(a,0,3,' quad='); a.inv(0x6e,sbI,[0,15])
    app(a,0,3,' | darkest-2%-blocks x10 R Gr Gb B, p0.5 R Gr Gb B, blocks, outliers (x y v neighbour) x3:'); a.inv(0x6e,sbt,[0]); a.mro(0)
    a.c4(1,2); a.c16(2,21); a.inv(0x71,g.M(ME,'dlog213','('+STR+'II)V'),[0,1,2])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_probe213=(21,5,6,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_212: freeze212(): viewfinder ISO at the shutter, X96VISO -> X96SVISO212 (read by crg212 when the shot is processed)
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96VISO')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'r')
    a.cs(1,S('X96SVISO212')); a.inv(0x72,mput,[0,1,2]); a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_freeze212=(3,0,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_212: crg212(J data, I w, I h, I xs, I ys, I cs, I ch) on GCam's final RGB (params v14:v15, v16..v21) -> night level s.
    # s = (viewfinder ISO at the shutter - 800) * 256 / 2400 in 0..256 (0 with x96_ray212_off.txt); native c(): flags 1 chroma NR
    # (strength s), 2 pale magenta clipped highlights. Rear cameras, X96 on, >= 3 channels.
    c212n=g.M('LX96Cfa187;','c','(JIIIIIII)I'); nano212=g.M('Ljava/lang/System;','nanoTime','()J')
    a=A(); a.L('t0')
    a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(9); a.b21(0x38,9,'z')
    a.inv(0x71,getp,[]); a.mro(10); a.cs(11,S('X96ID')); a.inv(0x72,mget,[10,11]); a.mro(11)
    rear(a,11,9,'z')
    a.raw(0x02|9<<8,21); a.c4(12,3); a.b22(0x34,9,12,'z')                                   # channels >= 3
    a.c4(13,0); a.c4(12,0)
    a.cs(9,S('x96_ray212_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'lvl')
    a.cs(11,S('X96SVISO212')); a.inv(0x72,mget,[10,11]); a.mro(12); a.iof(9,12,tINTc); a.b21(0x39,9,'iso')
    a.cs(11,S('X96VISO')); a.inv(0x72,mget,[10,11]); a.mro(12); a.iof(9,12,tINTc); a.b21(0x39,9,'iso'); a.c4(12,0); a.go('lvl')
    a.L('iso'); a.t21(0x1f,12,tINTc); a.inv(0x6e,ivl,[12]); a.mr(12)
    a.raw(0xd0|13<<8|12<<12,(-800)&0xffff); a.raw(0xd2|13<<8|13<<12,256); a.raw(0xd3|13<<8|13<<12,2400)   # s = (iso - 800) * 256 / 2400
    a.b21(0x3b,13,'s0'); a.c4(13,0); a.L('s0'); a.c16(9,256); a.b22(0x37,13,9,'lvl'); a.raw(0x01|13<<8|9<<12)
    a.L('lvl'); a.c4(8,0); a.b21(0x38,13,'nocnr')
    a.cs(9,S('x96_cnr212_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'nocnr'); a.c4(8,1)
    a.L('nocnr'); a.cs(9,S('x96_hlpink212_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'nohl'); a.raw(0xde|8<<8,8|2<<8)
    a.L('nohl'); a.cs(9,S('x96_tint213_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'notint'); a.raw(0xde|8<<8,8|4<<8)   # X96_213
    a.L('notint'); a.cs(9,S('x96_shadowcnr215_off.txt')); a.inv(0x71,flag154,[9]); a.mr(9); a.b21(0x39,9,'noshadow'); a.raw(0xde|8<<8,8|8<<8)   # X96_215
    a.L('noshadow'); a.b21(0x38,8,'ret')
    a.raw(0x05|0<<8,14); a.raw(0x02|2<<8,16); a.raw(0x02|3<<8,17); a.raw(0x02|4<<8,18); a.raw(0x02|5<<8,19); a.raw(0x02|6<<8,20); a.raw(0x01|7<<8|13<<12)
    a.inv(0x71,nano212,[]); a.mrw(10)
    a.invr(0x77,c212n,0,9); a.mr(9)
    a.inv(0x71,nano212,[]); a.mrw(0); a.raw(0xbc|0<<8|10<<12); a.raw(0x17|10<<8,1000000&65535,1000000>>16); a.raw(0xbe|0<<8|10<<12); a.raw(0x84|2<<8|0<<12)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_212 NIGHT_RGB s='); a.inv(0x6e,sbI,[0,13]); app(a,0,1,' flags='); a.inv(0x6e,sbI,[0,8])
    app(a,0,1,' viewfinderISO='); a.inv(0x6e,sbI,[0,12]); app(a,0,1,' changed='); a.inv(0x6e,sbI,[0,9]); app(a,0,1,' ms='); a.inv(0x6e,sbI,[0,2])
    app(a,0,1,' (flags 1 chroma NR, 2 pink highlight fix, 4 shadow tint, 8 deep-shadow chroma NR)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.cs(0,S('X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied:')); a.c16(1,30); a.c4(2,7); a.inv(0x71,g.M(ME,'dlog213','('+STR+'II)V'),[0,1,2])
    a.L('ret'); a.L('t1'); a.raw(0x0f|13<<8)
    a.L('z'); a.c4(13,0); a.raw(0x0f|13<<8)
    a.L('h'); a.raw(0x0d|0<<8); a.inv(0x6e,ots,[0]); a.mro(0); a.cs(1,S('X96_212 NIGHT_RGB failed: ')); a.inv(0x6e,g.M(STR,'concat','('+STR+')'+STR),[1,0]); a.mro(1); a.inv(0x71,lg,[1]); a.c4(13,0); a.raw(0x0f|13<<8)
    w=a.done(); code_crg212=(22,8,9,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_209: hot pixels on a main 50 MP RAW16 Bayer buffer (8192 x 6144, row stride v15). (ByteBuffer v14, I rs v15)
    hot209n=g.M('LX96Cfa187;','h','(JIII)I')
    a=A(); a.raw(0x08|9<<8,16); a.raw(0x02|7<<8,17)   # v9 = ByteBuffer, v7 = row stride (params v16/v17)
    a.L('t0'); a.cs(0,S('x96_hotpix209_off.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96ID')); a.inv(0x72,mget,[0,1]); a.mro(1); a.cs(2,S('3')); a.inv(0x6e,oeq,[2,1]); a.mr(2); a.b21(0x38,2,'r')
    a.b21(0x38,9,'r'); a.inv(0x6e,g.M(BB,'isDirect','()Z'),[9]); a.mr(2); a.b21(0x38,2,'r'); a.inv(0x6e,g.M(BB,'isReadOnly','()Z'),[9]); a.mr(2); a.b21(0x39,2,'r')
    a.c16(2,16384); a.b22(0x34,7,2,'r')                                                   # rs >= 2 * 8192
    a.c16(5,6144); a.raw(0x92|2<<8,7|5<<8); a.inv(0x6e,g.M('Ljava/nio/Buffer;','capacity','()I'),[9]); a.mr(3); a.b22(0x34,3,2,'r')   # capacity >= rs * h
    a.inv(0x71,BU187,[9]); a.mrw(10); a.c16(12,8192); a.c16(13,6144); a.raw(0x01|14<<8|7<<12)
    a.invr(0x77,hot209n,10,5); a.mr(2); a.b21(0x3d,2,'r')                                # h(addr v10:v11, w, h, rs)
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_209 HOT_PIXEL fixed='); a.inv(0x6e,sbI,[0,2]); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.L('r'); a.L('t1'); a.raw(0x0e); a.L('h'); a.raw(0x0d); a.raw(0x0e)
    w=a.done(); code_hot209=(18,2,5,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])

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
    a.c16(1,2040); a.b22(0x37,4,1,'r'); a.cs(2,S('x96_tele_gain_on206.txt')); a.inv(0x71,flag154,[2]); a.mr(2); a.b21(0x38,2,'r')   # X96_206: opt-in
    a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,2,'X96_205 TELE gain cap ISO '); a.inv(0x6e,sbI,[0,4]); app(a,0,2,' -> 2040 (GCam max gain 102 x tele min ISO 20)'); a.inv(0x6e,sbt,[0]); a.mro(0); a.inv(0x71,lg,[0])
    a.raw(0x01|4<<8|1<<12); a.L('r'); a.L('t1'); a.raw(0x0f|4<<8); a.L('h'); a.raw(0x0d); a.raw(0x0f|4<<8); w=a.done(); code_tele205=(5,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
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
    code_take150=locked150('takeInner150','('+OBJ+PRW+')'+PNG,2,True)
    # Consumer snapshots generation; never waits on sensor callback looper and never follows later generations.
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96GEN150')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b21(0x38,2,'none')
    a.cs(1,S('X96H')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'none'); a.t21(0x1f,1,tHND); a.inv(0x6e,g.M(HND,'getLooper','()'+LOOP),[1]); a.mro(1); a.inv(0x71,g.M(LOOP,'myLooper','()'+LOOP),[]); a.mro(3); a.b22(0x32,1,3,'none')
    a.inv(0x71,g.M('Landroid/os/SystemClock;','elapsedRealtime','()J'),[]); a.mrw(3)
    a.L('wait'); a.cs(1,S('X96GEN150')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b22(0x33,1,2,'none'); a.inv(0x71,g.M(ME,'take150','('+OBJ+PRW+')'+PNG),[2,10]); a.mro(1); a.b21(0x39,1,'got')
    a.inv(0x71,g.M('Landroid/os/SystemClock;','elapsedRealtime','()J'),[]); a.mrw(5); a.raw(0x9c|5<<8,5|3<<8); a.raw(0x16|7<<8,100); a.raw(0x31|9<<8,5|7<<8); a.b21(0x3a,9,'shortwait'); a.cs(1,S('X96T')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x39,1,'shortwait'); a.inv(0x71,g.M(ME,'start150','('+OBJ+')V'),[2]); a.L('shortwait'); a.raw(0x16|7<<8,4000); a.raw(0x31|9<<8,5|7<<8); a.b21(0x3b,9,'none'); a.raw(0x16|5<<8,10); a.inv(0x71,g.M('Landroid/os/SystemClock;','sleep','(J)V'),[5,6]); a.go('wait')
    a.L('got'); a.raw(0x11|1<<8); a.L('none'); a.cs(1,S('X96_150 NO_MATCH generation changed/no ready frame/timeout')); a.inv(0x71,lg,[1]); a.c4(1,0); a.raw(0x11|1<<8); code_next150=(11,1,2,a.done())
    # X96_153: payload-local CaptureResult overlay, no global replacement of preview metadata.
    # Preserve GCam's request/shot identities, slot order, metering and geometry. Only same-generation exact join.
    a=A(); a.L('t0'); a.cs(0,S('Download')); a.inv(0x71,pubdir,[0]); a.mro(0); a.t21(0x22,1,tFILE); a.inv(0x70,finit,[1,0,3]); a.inv(0x6e,g.M(FILE,'exists','()Z'),[1]); a.mr(0); a.L('t1'); a.raw(0x0f); a.L('h'); a.raw(0x0d|1<<8); a.c4(0,1); a.raw(0x0f)
    w=a.done(); code_marker153=(4,1,3,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    marker153=g.M(ME,'marker153','('+STR+')Z')
    a=A(); a.inv(0x71,getp,[]); a.mro(0); a.inv(0x72,mget,[0,4]); a.mro(1); a.b21(0x38,1,'new154'); a.t21(0x1f,1,g.T('Ljava/lang/Boolean;')); a.inv(0x6e,g.M('Ljava/lang/Boolean;','booleanValue','()Z'),[1]); a.mr(2); a.raw(0x0f|2<<8)
    a.L('new154'); a.inv(0x71,marker153,[4]); a.mr(2); a.inv(0x71,g.M('Ljava/lang/Boolean;','valueOf','(Z)Ljava/lang/Boolean;'),[2]); a.mro(1); a.inv(0x72,mput,[0,4,1]); a.raw(0x0f|2<<8); code_flag154=(5,1,3,a.done())
    # X96_185: X96_179 retry ported to 174. Called under acquire.class lock (retry179 wrapper).
    # Only the current generation's RAW50 callback and session; ERROR failures and lost buffers; max 3 per shot,
    # one per frame number. Rollback: Download/x96_retry185_off.txt.
    a=A(); a.L('t0'); a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96CB148')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b22(0x33,2,9,'r'); a.cs(1,S('X96S')); a.inv(0x72,mget,[0,1]); a.mro(2); a.b22(0x33,2,10,'r'); a.cs(1,S('X96H')); a.inv(0x72,mget,[0,1]); a.mro(3); a.b21(0x38,3,'r'); a.t21(0x1f,3,tHND)
    a.cs(1,S('x96_retry185_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'on185'); a.cs(1,S('X96_185 RETRY disabled by marker')); a.inv(0x71,lg,[1]); a.go('r'); a.L('on185')
    a.cs(1,S('X96RETRY179')); a.inv(0x72,mget,[0,1]); a.mro(2); a.c4(4,0); a.b21(0x38,2,'count'); a.t21(0x1f,2,tINTc); a.inv(0x6e,ivl,[2]); a.mr(4); a.L('count'); a.c4(5,3); a.b22(0x35,4,5,'limit'); a.cs(5,S('X96RETRYSEEN179')); a.inv(0x72,mget,[0,5]); a.mro(6); a.b21(0x39,6,'seen179'); a.t21(0x22,6,g.T('Ljava/util/HashSet;')); a.inv(0x70,g.M('Ljava/util/HashSet;','<init>','()V'),[6]); a.inv(0x72,mput,[0,5,6]); a.L('seen179'); a.t21(0x1f,6,g.T('Ljava/util/HashSet;')); a.inv(0x71,lvo,[12,13]); a.mro(5); a.inv(0x6e,g.M('Ljava/util/HashSet;','add','('+OBJ+')Z'),[6,5]); a.mr(5); a.b21(0x38,5,'dup'); a.raw(0xd8|4<<8,4|1<<8); a.inv(0x71,ivo,[4]); a.mro(2); a.inv(0x72,mput,[0,1,2]); a.inv(0x6e,sescap,[10,11,9,3]); a.cs(1,S('X96_185 RETRY same immutable request (179 port)')); a.inv(0x71,lg,[1]); a.go('r')
    a.L('limit'); a.cs(1,S('X96_185 RETRY limit 3 reached; not resubmitted')); a.inv(0x71,lg,[1]); a.go('r')
    a.L('dup'); a.cs(1,S('X96_185 RETRY frame already resubmitted; duplicate ignored')); a.inv(0x71,lg,[1])
    a.L('t1'); a.L('r'); a.raw(0x0e); a.L('h'); a.raw(0x0d|1<<8); a.cs(1,S('X96_185 RETRY submission exception')); a.inv(0x71,lg,[1]); a.raw(0x0e); w=a.done(); code_retryInner179=(14,5,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    code_retry179=locked150('retryInner179','('+CCC+SES+CRQ+'J)V',5)
    a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'on','()Z'),[]); a.mr(0); a.b21(0x38,0,'orig'); a.cs(0,S('x96_meta_legacy.txt')); a.inv(0x71,marker153,[0]); a.mr(0); a.b21(0x39,0,'orig')
    # By default only ZSL; HDR+E opt-in for independent A/B, not mixed into first test.
    a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(0); a.b21(0x38,0,'zsl'); a.cs(0,S('x96_meta_hdr.txt')); a.inv(0x71,marker153,[0]); a.mr(0); a.b21(0x38,0,'orig'); a.L('zsl')
    a.inv(0x71,getp,[]); a.mro(0); a.cs(1,S('X96CB148')); a.inv(0x72,mget,[0,1]); a.mro(1); a.b21(0x38,1,'orig'); a.t21(0x1f,1,tCC)
    a.raw(0x62|2<<8,cTS148); a.inv(0x72,proa,[12,2]); a.mro(2); a.b21(0x38,2,'miss')
    a.raw(0x54|3<<8|1<<12,fMM); a.inv(0x72,mget,[3,2]); a.mro(3); a.b21(0x38,3,'miss')
    a.inv(0x72,g.M(PRW,'d','()J'),[13]); a.mrw(4); a.inv(0x71,lvo,[4,5]); a.mro(4); a.inv(0x6e,oeq,[3,4]); a.mr(5); a.b21(0x38,5,'miss')
    a.raw(0x54|5<<8|1<<12,fFull153); a.inv(0x72,mget,[5,3]); a.mro(5); a.b21(0x38,5,'miss'); a.t21(0x1f,5,tT153)
    # Ensure physical metadata map does not override the joined result for another camera.
    a.inv(0x72,g.M(PRO,'i','()'+MAP),[12]); a.mro(6); a.b21(0x38,6,'miss'); a.inv(0x72,g.M(MAP,'isEmpty','()Z'),[6]); a.mr(7); a.b21(0x39,7,'physicalok')
    a.inv(0x72,g.M(MAP,'size','()I'),[6]); a.mr(7); a.c4(8,1); a.b22(0x33,7,8,'miss'); a.inv(0x72,g.M(PRO,'b','()'+STR),[12]); a.mro(7); a.inv(0x72,g.M(MAP,'containsKey','('+OBJ+')Z'),[6,7]); a.mr(7); a.b21(0x38,7,'miss')
    a.L('physicalok')
    # Require actual exposure/ISO and timestamp; do not manufacture those from original frame.
    for f in (cET,cISO,cTS148):
        a.raw(0x62|6<<8,f); a.inv(0x6e,get153,[5,6]); a.mro(6); a.b21(0x38,6,'miss')
    # Check callback still current; no cross-burst overlay.
    a.cs(6,S('X96CB148')); a.inv(0x72,mget,[0,6]); a.mro(6); a.b22(0x33,6,1,'miss')
    a.t21(0x22,7,tM153); a.inv(0x70,g.M(M153,'<init>','('+PRO+T153+')V'),[7,12,5])
    a.raw(0x54|6<<8|1<<12,fCM); a.inv(0x72,mget,[6,3]); a.mro(6); a.inv(0x71,g.M(ME,'remember163','('+PRO+OBJ+OBJ+OBJ+')V'),[12,2,3,6])
    a.t21(0x22,8,tSB); a.inv(0x70,sbi,[8]); app(a,8,9,'X96_153 JOIN originalTS='); a.inv(0x6e,sbo,[8,2]); app(a,8,9,' rawTS='); a.inv(0x6e,sbo,[8,3])
    for f,key in ((cET,' origET='),(cISO,' origISO=')):
        app(a,8,9,key); a.raw(0x62|9<<8,f); a.inv(0x72,proa,[12,9]); a.mro(9); a.inv(0x6e,sbo,[8,9])
    app(a,8,9,' enhanced='); a.inv(0x71,g.M(ME,'he','()Z'),[]); a.mr(9); a.inv(0x6e,sbz,[8,9])
    for key in ('SENSOR_EXPOSURE_TIME','SENSOR_SENSITIVITY','SENSOR_FRAME_DURATION','SENSOR_ROLLING_SHUTTER_SKEW','LENS_FOCUS_DISTANCE','COLOR_CORRECTION_GAINS','STATISTICS_OIS_DATA_MODE'):
        app(a,8,9,' '+key+'='); a.raw(0x62|9<<8,g.Fd(C153,key,CRK)); a.inv(0x6e,get153,[5,9]); a.mro(9); a.inv(0x6e,sbo,[8,9])
    app(a,8,9,' LSC_present='); a.raw(0x62|9<<8,g.Fd(C153,'STATISTICS_LENS_SHADING_CORRECTION_MAP',CRK)); a.inv(0x6e,get153,[5,9]); a.mro(9); a.b21(0x38,9,'lscnone154'); a.c4(9,1); a.go('lsclog154'); a.L('lscnone154'); a.c4(9,0); a.L('lsclog154'); a.inv(0x6e,sbz,[8,9])
    a.inv(0x6e,sbt,[8]); a.mro(9); a.inv(0x71,lg,[9]); a.raw(0x11|7<<8)
    a.L('miss'); a.cs(9,S('X96_153 JOIN_MISS legacy metadata retained')); a.inv(0x71,lg,[9]); a.L('orig'); a.L('t1'); a.raw(0x11|12<<8)
    a.L('h'); a.raw(0x0d|0<<8); a.cs(0,S('X96_153 JOIN_EXCEPTION legacy metadata retained')); a.inv(0x71,lg,[0]); a.raw(0x11|12<<8)
    w=a.done(); code_wrap153=(14,2,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # Wrapper implements public Lpro. Preserve original frame number / request / capture session identity.
    fOrig153=g.Fd(M153,'orig',PRO); fResult153=g.Fd(M153,'result',T153)
    a=A(); a.inv(0x70,oinit,[0]); a.raw(0x5b|1<<8,fOrig153); a.raw(0x5b|2<<8,fResult153); a.raw(0x000e); ctor153=(3,3,1,a.done())
    virt153=[]
    # Standard keys with same-frame values. Keep original crop, vendor tuning, faces, noise profile and request data.
    # Missing ordinary optional values fall back. Missing OIS data must NOT use stale preview motion.
    actual_keys=('SENSOR_TIMESTAMP','SENSOR_EXPOSURE_TIME','SENSOR_SENSITIVITY','SENSOR_FRAME_DURATION','SENSOR_ROLLING_SHUTTER_SKEW','LENS_FOCUS_DISTANCE','LENS_STATE','LENS_FOCUS_RANGE','LENS_APERTURE','LENS_FOCAL_LENGTH','LENS_OPTICAL_STABILIZATION_MODE','CONTROL_POST_RAW_SENSITIVITY_BOOST','COLOR_CORRECTION_GAINS','COLOR_CORRECTION_TRANSFORM','STATISTICS_LENS_SHADING_CORRECTION_MAP','BLACK_LEVEL_LOCK')
    a=A(); a.L('t0'); a.b21(0x38,5,'fallback')
    for key in actual_keys:
        a.raw(0x62|0<<8,g.Fd(C153,key,CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x39,1,'actual')
    a.inv(0x71,g.M(ME,'tcr192','()Z'),[]); a.mr(0); a.b21(0x38,0,'motionkeys182')   # X96_192 (182 port)
    for key in ('SENSOR_DYNAMIC_BLACK_LEVEL','SENSOR_DYNAMIC_WHITE_LEVEL','SENSOR_NOISE_PROFILE'):
        a.raw(0x62|0<<8,g.Fd(C153,key,CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x39,1,'actual')
    a.L('motionkeys182')
    # Do not associate old OIS vectors with new timestamps. Use actual mode and samples where delivered.
    for key in ('STATISTICS_OIS_DATA_MODE','STATISTICS_OIS_SAMPLES'):
        a.raw(0x62|0<<8,g.Fd(C153,key,CRK)); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x39,1,'motion')
    # Known vendor float sensitivity and OIS arrays: use matched result or null (standard ISO fallback / no stale samples).
    for cls,key in (('Lnyn;','t'),('Lnyo;','r'),('Lnyo;','s'),('Lnyo;','t')):
        a.raw(0x62|0<<8,g.Fd(cls,key,CRK)); a.b21(0x38,0,'skip_'+cls+key); a.inv(0x6e,oeq,[0,5]); a.mr(1); a.b21(0x39,1,'motion'); a.L('skip_'+cls+key)
    a.go('fallback')
    a.L('actual'); a.raw(0x54|0<<8|4<<12,fResult153); a.inv(0x6e,get153,[0,5]); a.mro(0); a.b21(0x38,0,'fallback'); a.raw(0x11)
    a.L('t1'); a.L('motion'); a.raw(0x54|0<<8|4<<12,fResult153); a.inv(0x6e,get153,[0,5]); a.mro(0); a.raw(0x11)
    a.L('m1'); a.L('fallback'); a.raw(0x54|0<<8|4<<12,fOrig153); a.inv(0x72,proa,[0,5]); a.mro(0); a.raw(0x11)
    a.L('h'); a.raw(0x0d|0<<8); a.go('fallback'); a.L('mh'); a.raw(0x0d|0<<8); a.c4(0,0); a.raw(0x11); w=a.done(); virt153.append(('a','('+CRK+')'+OBJ,1,(6,2,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h']),(a.lab['motion'],a.lab['m1']-a.lab['motion'],a.lab['mh'])])))
    for nm,ret in (('b',STR),('d','I'),('e','J'),('f','Lprj;'),('g',LST),('h',MAP)):
        a=A(); a.raw(0x54|0<<8|2<<12,fOrig153); a.inv(0x72,g.M(PRO,nm,'()'+ret),[0]);
        if ret=='J': a.mrw(0); a.raw(0x10)
        elif ret=='I': a.mr(0); a.raw(0x0f)
        else: a.mro(0); a.raw(0x11)
        virt153.append((nm,'()'+ret,1,(3,1,1,a.done())))
    # X96_192 (182 port): j() -> Lpic around the physical TCR of the matched 50 MP frame.
    a=A(); a.L('t0'); a.inv(0x71,g.M(ME,'tcr192','()Z'),[]); a.mr(0); a.b21(0x38,0,'old'); a.raw(0x54|1<<8|5<<12,fResult153); a.b21(0x38,1,'old'); a.t21(0x22,2,tPIC); a.inv(0x70,g.M(PIC,'<init>','('+OBJ+')V'),[2,1]); a.t21(0x22,3,tSB); a.inv(0x70,sbi,[3]); app(a,3,4,'X96_192 NATIVE_TCR physicalTS='); a.raw(0x62|4<<8,cTS148); a.inv(0x6e,get153,[1,4]); a.mro(4); a.inv(0x6e,sbo,[3,4]); app(a,3,4,' originalTS='); a.raw(0x54|1<<8|5<<12,fOrig153); a.raw(0x62|4<<8,cTS148); a.inv(0x72,proa,[1,4]); a.mro(4); a.inv(0x6e,sbo,[3,4]); a.inv(0x6e,sbt,[3]); a.mro(3); a.inv(0x71,lg,[3]); a.raw(0x11|2<<8); a.L('t1'); a.L('old'); a.raw(0x54|0<<8|5<<12,fOrig153); a.inv(0x72,g.M(PRO,'j','()'+PIC),[0]); a.mro(0); a.raw(0x11); a.L('h'); a.raw(0x0d); a.go('old'); w=a.done(); virt153.append(('j','()'+PIC,1,(6,1,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])))
    # The accepted physical-map case is single-camera; prevent Ltbt.j from substituting stale metadata.
    a=A(); a.inv(0x71,g.M('Ljava/util/Collections;','emptyMap','()'+MAP),[]); a.mro(0); a.raw(0x11); virt153.append(('i','()'+MAP,1,(2,1,0,a.done())))
    a=A(); a.raw(0x54|0<<8|1<<12,fOrig153); a.inv(0x72,g.M(PRO,'dy','('+CLS+')'+OBJ),[0,2]); a.mro(0); a.raw(0x11); virt153.append(('dy','('+CLS+')'+OBJ,1,(3,2,2,a.done())))
    g.cls(M153,OBJ,1,[('<init>','('+PRO+T153+')V',0x10001,ctor153)],virt153,[PRO],[('orig',PRO),('result',T153)])
    g.cls(ME, OBJ, 0x1, [('<init>', '()V', 0x10001, code_init), ('lg', '(' + STR + ')V', 0x9, code_lg), ('m3', '()Z', 0x9, code_m3), ('rg', '(Lcom/google/googlex/gcam/InterleavedImageU8;)V', 0x9, code_rg),
                         ('sz', '(' + SB + STR + ')V', 0x9, code_sz), ('on', '()Z', 0x9, code_on), ('he', '()Z', 0x9, code_he), ('zf', '(' + PNG + PRW + ')Z', 0x9, code_zf), ('chk', '()V', 0x9, code_chk), ('reg', '()V', 0x9, code_reg), ('pf', '()Z', 0x9, code_pf), ('rst', '()V', 0x9, code_rst), ('gate', '()' + OBJ, 0x9, code_gate), ('gate0', '()' + OBJ, 0x9, code_gate0), ('tg', '()V', 0x9, code_tg),
                         ('marker153','('+STR+')Z',0x9,code_marker153), ('flag154','('+STR+')Z',0x9,code_flag154), ('init210','(I)V',0x9,code_init210), ('hotq210','('+BB+'III)V',0x9,code_hotq210), ('balET209','(JII)J',0x9,code_balET209), ('balISO209','(JII)I',0x9,code_balISO209), ('balET212','(JII)J',0x9,code_balET212), ('balISO212','(JII)I',0x9,code_balISO212), ('freeze212','()V',0x9,code_freeze212), ('crg212','(JIIIIII)I',0x9,code_crg212), ('dlog213','('+STR+'II)V',0x9,code_dlog213), ('probe213','('+BB+'IIII)V',0x9,code_probe213), ('dump214','('+OBJ+'III)V',0x9,code_dump214), ('edge215','('+BB+'III)V',0x9,code_edge215), ('srdef217','('+BB+'III)V',0x9,code_srdef217), ('sq217','()V',0x9,code_sq217), ('sqlog217','()V',0x9,code_sqlog217), ('mode217','(Landroid/app/Activity;)V',0x9,code_mode217), ('hot209','('+BB+'I)V',0x9,code_hot209), ('darkET207','(JI)J',0x9,code_darkET207), ('darkISO207','(JI)I',0x9,code_darkISO207), ('startGyro205','('+STR+')V',0x9,code_startGyro205), ('stopGyro205','()V',0x9,code_stopGyro205), ('gyro205','()'+OBJ,0x9,code_gyro205), ('tele205','(I)I',0x9,code_tele205), ('retryInner179','('+CCC+SES+CRQ+'J)V',0x9,code_retryInner179), ('retry179','('+CCC+SES+CRQ+'J)V',0x9,code_retry179), ('wrap153','('+PRO+PRW+')'+PRO,0x9,code_wrap153), ('startInner150','('+OBJ+')V',0x9,code_startInner150), ('start150','('+OBJ+')V',0x9,code_start150), ('clear150','()V',0x9,code_clear150), ('reset150','()V',0x9,code_reset150), ('begin150','()V',0x9,code_begin150), ('boundaryInner150','()V',0x9,code_boundaryInner150), ('boundary150','()V',0x9,code_boundary150), ('fire150','('+OBJ+OBJ+')V',0x9,code_fire150), ('receive150','('+IR+')V',0x9,code_receive150), ('accept150','('+IMG+')V',0x9,code_accept150), ('water150','('+OBJ+')V',0x9,code_water150), ('drain150','()V',0x9,code_drain150), ('takeInner150','('+OBJ+PRW+')'+PNG,0x9,code_takeInner150), ('take150','('+OBJ+PRW+')'+PNG,0x9,code_take150), ('next150','('+PRW+')'+PNG,0x9,code_next150), ('plan149', '('+OBJ+OBJ+')V', 0x9, code_plan149), ('valid149', '('+OBJ+OBJ+')J', 0x9, code_valid149), ('teleExp158','()Z',0x9,code_teleExp158), ('vf158','('+OBJ+OBJ+')J',0x9,code_vf158), ('cap158','('+BLD+CRQ+')'+CRQ,0x9,code_cap158), ('tele159','()Z',0x9,code_tele159), ('clamp159','('+OBJ+')'+OBJ,0x9,code_clamp159), ('bracket149', '('+BLD+CRQ+')'+CRQ, 0x9, code_bracket149), ('zsl186','('+BLD+CRQ+')'+CRQ,0x9,code_zsl186), ('ultra189','(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V',0x9,code_ultra189), ('u191','('+OBJ+OBJ+OBJ+OBJ+')'+OBJ,0x9,code_u191), ('lost199','()V',0x9,code_lost199), ('he200','()Z',0x9,code_he200), ('bento192','('+OBJ+')V',0x9,code_bento192), ('tcr192','()Z',0x9,code_tcr192), ('vparm191','('+SES+')V',0x9,code_vparm191), ('pause191','('+SES+')V',0x9,code_pause191), ('meter187','('+OBJ+')V',0x9,code_meter187), ('await149', '('+MAP+OBJ+')'+OBJ, 0x9, code_await149), ('map148', '(' + PRW + PNG + ')V', 0x9, code_map148), ('lookup148', '(' + PRO + ')' + P148, 0x9, code_lookup148), ('fi', '(' + OBJ + OBJ + ')V', 0x9, code_fi), ('mg', '(' + OBJ + ')' + OBJ, 0x9, code_mg), ('mg160','('+OBJ+')'+OBJ,0x9,code_mg160), ('probe161','()V',0x9,code_probe161), ('gain161','('+PRO+'[F'+P148+')V',0x9,code_gain161), ('exif162','(Linl;Lcom/google/android/libraries/camera/exif/ExifInterface;)V',0x9,code_exif162), ('tc172','(Linl;'+EX162+')V',0x9,code_tc172), ('cache163','()'+CSLM,0x9,code_cache163), ('store163','('+STR+OBJ+P148+')V',0x9,code_store163), ('remember163','('+PRO+OBJ+OBJ+OBJ+')V',0x9,code_remember163), ('exif163','(Linl;'+EX162+')V',0x9,code_exif163), ('stage163','(I)V',0x9,code_stage163), ('portrait164','('+OBJ+')V',0x9,code_portrait164),
                         ('dg', '()V', 0x9, code_dg), ('zs', '(' + OBJ + ')V', 0x9, code_zs), ('df', '(Lcom/google/googlex/gcam/YuvImage;)V', 0x9, code_df)],
          [('run', '()V', 0x1, code_run), ('apply', '(' + OBJ + OBJ + ')' + OBJ, 0x1, code_apply), ('toString', '()' + STR, 0x1, code_ts), ('hashCode', '()I', 0x1, code_hc), ('equals', '(' + OBJ + ')Z', 0x1, code_eq),
           ('onImageAvailable', '(' + IR + ')V', 0x1, code_oia),
           ('onSharedPreferenceChanged', '(Landroid/content/SharedPreferences;' + STR + ')V', 0x1, code_spc),
           ('onClick', '(Landroid/content/DialogInterface;I)V', 0x1, code_click217)],
          ['Ljava/lang/Runnable;', 'Ljava/util/function/BiFunction;', OIAL, 'Landroid/content/SharedPreferences$OnSharedPreferenceChangeListener;', 'Landroid/content/DialogInterface$OnClickListener;'])
    # X96C: CaptureCallback for our 50 MP requests: logs the first frame's real exposure / ISO per shot
    CRS = 'Landroid/hardware/camera2/CaptureResult;'; TCR = 'Landroid/hardware/camera2/TotalCaptureResult;'
    crget = g.M(CRS, 'get', '(' + CRK + ')' + OBJ)
    a = A(); a.inv(0x70, g.M(CCB, '<init>', '()V'), [1]);
    for fld in (fCM, fMM, fFull153):
        a.t21(0x22, 0, tCHM); a.inv(0x70, g.M(CHM, '<init>', '()V'), [0]); a.raw(0x5b | 0 << 8 | 1 << 12, fld)
    a.raw(0x000e); c_ci = (2, 1, 1, a.done())
    a = A()
    a.L('t0')
    a.inv(0x71, getp, []); a.mro(0); a.cs(1, S('X96CB148')); a.inv(0x72, mget, [0, 1]); a.mro(1); a.b22(0x33, 1, 6, 'old150')
    # callback v6=this. Store an atomic ET/ISO pair keyed by exact SENSOR_TIMESTAMP.
    a.raw(0x62 | 1 << 8, cET); a.inv(0x6e, crget, [9, 1]); a.mro(2); a.b21(0x38, 2, 'diag')
    a.raw(0x62 | 1 << 8, cISO); a.inv(0x6e, crget, [9, 1]); a.mro(3); a.b21(0x38, 3, 'diag')
    a.raw(0x62 | 1 << 8, cTS148); a.inv(0x6e, crget, [9, 1]); a.mro(1); a.b21(0x38, 1, 'diag')
    a.t21(0x22, 4, tPair148); a.inv(0x70, g.M(P148, '<init>', '(' + OBJ + OBJ + ')V'), [4, 2, 3]); a.raw(0x54 | 5 << 8 | 6 << 12, fCM); a.inv(0x72, mput, [5, 1, 4])
    a.raw(0x54 | 5 << 8 | 6 << 12, fFull153); a.inv(0x72,mput,[5,1,9])  # before admission/drain
    a.inv(0x71, g.M(ME, 'ultra189', '(Landroid/hardware/camera2/CaptureRequest;Landroid/hardware/camera2/TotalCaptureResult;)V'), [8, 9])   # X96_189
    a.inv(0x71, g.M(ME, 'pause191', '(' + SES + ')V'), [7])   # X96_191
    a.inv(0x71,g.M(ME,'water150','('+OBJ+')V'),[1])
    a.inv(0x71,g.M(ME,'drain150','()V'),[])
    a.cs(1, S('X96CL')); a.inv(0x72, mget, [0, 1]); a.mro(2); a.b21(0x39, 2, 'diag')
    a.inv(0x72, mput, [0, 1, 1])
    a.raw(0x62 | 1 << 8, cET); a.inv(0x6e, crget, [9, 1]); a.mro(2); a.raw(0x62 | 1 << 8, cISO); a.inv(0x6e, crget, [9, 1]); a.mro(3)
    a.t21(0x22, 4, tSB); a.inv(0x70, sbi, [4]); a.cs(5, S('X96 RAW50 result (sensor delivered) exp=')); a.inv(0x6e, sbs, [4, 5])
    a.inv(0x6e, sbo, [4, 2]); a.cs(5, S(' iso=')); a.inv(0x6e, sbs, [4, 5]); a.inv(0x6e, sbo, [4, 3])
    a.inv(0x6e, sbt, [4]); a.mro(5); a.inv(0x71, lg, [5])
    a.t21(0x22, 4, tSB); a.inv(0x70, sbi, [4]); app(a, 4, 5, 'X96_147 SENSOR_RESULT requestedET=')
    a.cs(1, S('X96ZET')); a.inv(0x72, mget, [0, 1]); a.mro(5); a.inv(0x6e, sbo, [4, 5])
    app(a, 4, 5, ' requestedISO='); a.cs(1, S('X96ZISO')); a.inv(0x72, mget, [0, 1]); a.mro(5)
    a.inv(0x6e, sbo, [4, 5]); app(a, 4, 5, ' deliveredET='); a.inv(0x6e, sbo, [4, 2])
    app(a, 4, 5, ' deliveredISO='); a.inv(0x6e, sbo, [4, 3])
    a.inv(0x6e, sbt, [4]); a.mro(5); a.inv(0x71, lg, [5])
    a.b21(0x38, 3, 'r'); a.cs(1, S('X96DISO')); a.inv(0x72, mput, [0, 1, 3])
    # X96_137: actual delivered exposure time, paired with delivered ISO, for 50MP ZSL metadata.
    a.b21(0x38, 2, 'r'); a.cs(1, S('X96RET')); a.inv(0x72, mput, [0, 1, 2])
    a.L('diag')
    # X96_138: all RAW50 CaptureResults, unchanged first-result semantics.
    a.raw(0x62 | 1 << 8, cET); a.inv(0x6e, crget, [9, 1]); a.mro(2)
    a.raw(0x62 | 1 << 8, cISO); a.inv(0x6e, crget, [9, 1]); a.mro(3)
    a.t21(0x22, 4, tSB); a.inv(0x70, sbi, [4])
    app(a, 4, 5, 'X96_138 CBACK ET='); a.inv(0x6e, sbo, [4, 2])
    app(a, 4, 5, ' ISO='); a.inv(0x6e, sbo, [4, 3])
    app(a, 4, 5, ' SENSOR_TIMESTAMP=')
    a.raw(0x62 | 1 << 8, g.Fd(CRS, 'SENSOR_TIMESTAMP', CRK)); a.inv(0x6e, crget, [9, 1]); a.mro(2)
    a.inv(0x6e, sbo, [4, 2]); a.inv(0x6e, sbt, [4]); a.mro(5); a.inv(0x71, lg, [5])
    a.inv(0x71,g.M(CCC,'af151','('+CRQ+TCR+')V'),[8,9]); a.go('r'); a.L('old150'); a.cs(1,S('X96_150 DROP obsolete capture result')); a.inv(0x71,lg,[1]); a.L('t1'); a.L('r'); a.raw(0x000e)
    a.L('h'); a.raw(0x000e)
    w = a.done(); c_cc = (10, 4, 3, w, [(a.lab['t0'], a.lab['t1'] - a.lab['t0'], a.lab['h'])])
    # Callback and listener share class monitor with reset/fire/take. No monitor held during consumer wait.
    cp='('+SES+CRQ+TCR+')V'
    a=A(); a.t21(0x1c,0,tME); a.raw(0x1d); a.L('t0'); a.inv(0x6e,g.M(CCC,'result150',cp),[2,3,4,5]); a.L('t1'); a.raw(0x1e,0x000e); a.L('h'); a.raw(0x0d|1<<8,0x1e,0x27|1<<8)
    w=a.done(); c_wrap150=(6,4,4,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # Read-only RAW50 AF trace. Null values are printed as null; no camera settings touched.
    a=A(); a.L('t0'); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_151 AF_RAW')
    qget151=g.M(CRQ,'get','('+QK+')'+OBJ)
    for key in ('CONTROL_AF_MODE','CONTROL_AF_TRIGGER','LENS_FOCUS_DISTANCE'):
        app(a,0,1,' req_'+key+'='); a.raw(0x62|1<<8,g.Fd(CRQ,key,QK)); a.inv(0x6e,qget151,[4,1]); a.mro(2); a.inv(0x6e,sbo,[0,2])
    for key in ('SENSOR_TIMESTAMP','CONTROL_AF_STATE','CONTROL_AF_MODE','LENS_STATE','LENS_FOCUS_DISTANCE','CONTROL_AE_STATE','SENSOR_EXPOSURE_TIME','SENSOR_SENSITIVITY'):
        app(a,0,1,' '+key+'='); a.raw(0x62|1<<8,g.Fd(CRS,key,CRK)); a.inv(0x6e,crget,[5,1]); a.mro(2); a.inv(0x6e,sbo,[0,2])
    a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.L('t1'); a.raw(0x000e)
    a.L('h'); a.raw(0x0d|1<<8); a.raw(0x000e); w=a.done(); c_af151=(6,2,2,w,[(a.lab['t0'],a.lab['t1']-a.lab['t0'],a.lab['h'])])
    # X96_185 (from 179): OnCaptureFailed, buffer lost and sequence events from this helper's own callback.
    CF179='Landroid/hardware/camera2/CaptureFailure;'
    a=A(); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_179 CAPTURE_FAILED frame='); a.inv(0x6e,g.M(CF179,'getFrameNumber','()J'),[7]); a.mrw(1); a.inv(0x6e,sbj,[0,1,2]); app(a,0,1,' reason='); a.inv(0x6e,g.M(CF179,'getReason','()I'),[7]); a.mr(1); a.inv(0x6e,sbI,[0,1]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.inv(0x6e,g.M(CF179,'getReason','()I'),[7]); a.mr(1); a.b21(0x39,1,'r'); a.inv(0x6e,g.M(CF179,'getFrameNumber','()J'),[7]); a.mrw(1); a.inv(0x71,g.M(ME,'retry179','('+CCC+SES+CRQ+'J)V'),[4,5,6,1,2]); a.L('r'); a.raw(0x0e); c_fail179=(8,4,5,a.done())
    a=A(); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_179 BUFFER_LOST frame='); a.inv(0x6e,sbj,[0,8,9]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.inv(0x71,g.M(ME,'lost199','()V'),[]); a.inv(0x71,g.M(ME,'retry179','('+CCC+SES+CRQ+'J)V'),[4,5,6,8,9]); a.raw(0x0e); c_lost179=(10,6,5,a.done())
    a=A(); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_179 SEQUENCE_COMPLETED id='); a.inv(0x6e,sbI,[0,5]); app(a,0,1,' lastFrame='); a.inv(0x6e,sbj,[0,6,7]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e); c_seq179=(8,5,3,a.done())
    a=A(); a.t21(0x22,0,tSB); a.inv(0x70,sbi,[0]); app(a,0,1,'X96_179 SEQUENCE_ABORTED id='); a.inv(0x6e,sbI,[0,5]); a.inv(0x6e,sbt,[0]); a.mro(1); a.inv(0x71,lg,[1]); a.raw(0x0e); c_abort179=(6,3,2,a.done())
    g.cls(CCC, CCB, 0x1, [('<init>', '()V', 0x10001, c_ci), ('af151','('+CRQ+TCR+')V',0x9,c_af151)],
          [('onCaptureCompleted', cp, 0x1, c_wrap150), ('result150', cp, 0x1, c_cc), ('onCaptureFailed','('+SES+CRQ+CF179+')V',0x1,c_fail179), ('onCaptureBufferLost','('+SES+CRQ+SURF+'J)V',0x1,c_lost179), ('onCaptureSequenceCompleted','('+SES+'IJ)V',0x1,c_seq179), ('onCaptureSequenceAborted','('+SES+'I)V',0x1,c_abort179)], [], [('meta', CHM), ('mapping', CHM), ('full153', CHM)])
    # Separate native shadow curve; no change to existing libtbin.
    a=A(); a.cs(0,S('x96shadow154')); a.inv(0x71,g.M('Ljava/lang/System;','loadLibrary','('+STR+')V'),[0]); a.raw(0x000e); c_lift154=(1,0,1,a.done())
    g.cls(LIFT154,OBJ,0x1,[('<clinit>','()V',0x10008,c_lift154),('apply','(JIIIIII)I',0x109,None)])
    a=A(); a.cs(0,S('x96cfa187')); a.inv(0x71,g.M('Ljava/lang/System;','loadLibrary','('+STR+')V'),[0]); a.raw(0x000e); c_cfa187=(1,0,1,a.done())
    g.cls('LX96Cfa187;',OBJ,0x1,[('<clinit>','()V',0x10008,c_cfa187),('q','(JIIII)I',0x109,None),('h','(JIII)I',0x109,None),('g','(JIII)I',0x109,None),('c','(JIIIIIII)I',0x109,None),('p','(JIIII)I',0x109,None),('d','(I)I',0x109,None),('e','(JIII)I',0x109,None),('k','(JIII)I',0x109,None),('s','(I)I',0x109,None),('u','(I)I',0x109,None)])   # X96_187 libx96cfa187.so
    # TemporalBinning$N: libtbin natives (JNI names Java_TemporalBinning_00024N_*), loads libtbin.so
    loadl = g.M('Ljava/lang/System;', 'loadLibrary', '(' + STR + ')V')
    a = A(); a.cs(0, S('tbin')); a.inv(0x71, loadl, [0]); a.raw(0x000e); code_cl = (1, 0, 1, a.done())
    g.cls(NCL, OBJ, 0x1, [('<clinit>', '()V', 0x10008, code_cl), ('n', '(II)V', 0x109, None), ('p', '(' + BB + 'I)I', 0x109, None), ('x', '(JIIIIJIIIIII)I', 0x109, None),
                          ('q', '(' + BB + 'III' + BB + ')I', 0x109, None), ('a', '()' + BB, 0x109, None),
                          ('r', '(' + BB + ')I', 0x109, None), ('w', '()V', 0x109, None), ('f', '()I', 0x109, None),
                          ('s', '()' + STR, 0x109, None), ('c', '(' + BB + 'III)I', 0x109, None), ('k', '(' + BB + 'III)I', 0x109, None), ('h', '()I', 0x109, None), ('y', '(JIIIIIII)I', 0x109, None)])
    # TemporalBinning$W: worker thread -> N.w()
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x000e); c_wi = (1, 1, 1, a.done())
    a = A(); a.inv(0x71, n_w, []); a.raw(0x000e); c_wr = (1, 1, 0, a.done())
    g.cls(WCL, OBJ, 0x1, [('<init>', '()V', 0x10001, c_wi)], [('run', '()V', 0x1, c_wr)], ['Ljava/lang/Runnable;'])
    # X96P: Lprv plane over the merged buffer (RAW16, 8192 px rows)
    fPb = g.Fd(PCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fPb); a.raw(0x000e); c_pi = (2, 2, 1, a.done())
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fPb); a.raw(0x11); c_pb = (2, 1, 0, a.done())
    a = A(); a.c16(0, 16384); a.raw(0x0f); c_pr = (2, 1, 0, a.done())
    a = A(); a.c4(0, 2); a.raw(0x0f); c_pp = (2, 1, 0, a.done())
    g.cls(PCL, OBJ, 0x1, [('<init>', '(' + BB + ')V', 0x10001, c_pi)],
          [('getBuffer', '()' + BB, 0x1, c_pb), ('getRowStride', '()I', 0x1, c_pr), ('getPixelStride', '()I', 0x1, c_pp)],
          [PRV], [('b', BB)])
    # X96F: Lprw frame = GCam's 50 MP Lpng with its pixels replaced by the merged buffer (no HardwareBuffer, so GCam
    #   reads the RawWriteView of our plane)
    PNGc = 'Lpng;'; fFi = g.Fd(FCL, 'i', PNGc); fFb = g.Fd(FCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fFi); a.raw(0x5b | 2 << 8 | 0 << 12, fFb); a.raw(0x000e)
    c_fi = (3, 3, 1, a.done())
    virt = []
    for nm, ret in (('a', 'I'), ('b', 'I'), ('c', 'I'), ('i', 'Z')):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, nm, '()' + ret), [0]); a.mr(0); a.raw(0x0f)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    fFk = g.Fd(FCL, 'k', 'I')
    a = A(); a.raw(0x54 | 0 << 8 | 3 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'd', '()J'), [0]); a.mrw(0)
    a.raw(0x52 | 2 << 8 | 3 << 12, fFk); a.raw(0x81 | 2 << 8 | 2 << 12); a.raw(0xbb | 0 << 8 | 2 << 12); a.raw(0x10)
    virt.append(('d', '()J', 0x1, (4, 1, 1, a.done())))
    for nm, ret in (('e', 'Landroid/graphics/Rect;'), ('j', 'Lpic;'), ('toString', STR)):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, nm, '()' + ret), [0]); a.mro(0); a.raw(0x11)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    a = A(); a.c4(0, 0); a.raw(0x11); virt.append(('f', '()Landroid/hardware/HardwareBuffer;', 0x1, (2, 1, 0, a.done())))
    a = A(); a.raw(0x52 | 0 << 8 | 1 << 12, fFk); a.b21(0x39, 0, 'cr')
    a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'close', '()V'), [0]); a.raw(0x54 | 0 << 8 | 1 << 12, fFb); a.inv(0x71, n_r, [0]); a.L('cr'); a.raw(0x000e)
    virt.append(('close', '()V', 0x1, (2, 1, 1, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'h', '(Lprs;)V'), [0, 2]); a.raw(0x000e)
    virt.append(('h', '(Lprs;)V', 0x1, (3, 2, 2, a.done())))
    a = A(); a.t21(0x22, 0, tP); a.raw(0x54 | 1 << 8 | 2 << 12, fFb); a.inv(0x70, pinit, [0, 1])
    a.inv(0x71, g.M('Ljava/util/Collections;', 'singletonList', '(' + OBJ + ')' + LST), [0]); a.mro(0); a.raw(0x11)
    virt.append(('g', '()' + LST, 0x1, (3, 1, 2, a.done())))
    g.cls(FCL, OBJ, 0x1, [('<init>', '(' + PNGc + BB + ')V', 0x10001, c_fi)], virt, ['Lprw;'], [('i', PNGc), ('b', BB), ('k', 'I')])
    # X96_111 X96Q: Lprv plane, RAW10 packed rows (10240 bytes)
    fQb = g.Fd(QCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fQb); a.raw(0x000e); c_qi = (2, 2, 1, a.done())
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fQb); a.raw(0x11); c_qb = (2, 1, 0, a.done())
    a = A(); a.c16(0, 10240); a.raw(0x0f); c_qr = (2, 1, 0, a.done())
    a = A(); a.c4(0, 0); a.raw(0x0f); c_qp = (2, 1, 0, a.done())
    g.cls(QCL, OBJ, 0x1, [('<init>', '(' + BB + ')V', 0x10001, c_qi)],
          [('getBuffer', '()' + BB, 0x1, c_qb), ('getRowStride', '()I', 0x1, c_qr), ('getPixelStride', '()I', 0x1, c_qp)],
          [PRV], [('b', BB)])
    # X96_111 X96R: as X96F but RAW10 (packed in place by N.k) - X96F: Lprw frame = GCam's 50 MP Lpng with its pixels replaced by the merged buffer (no HardwareBuffer, so GCam
    #   reads the RawWriteView of our plane)
    PNGc = 'Lpng;'; fFi = g.Fd(RCL, 'i', PNGc); fFb = g.Fd(RCL, 'b', BB)
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fFi); a.raw(0x5b | 2 << 8 | 0 << 12, fFb); a.raw(0x000e)
    c_fi = (3, 3, 1, a.done())
    virt = []
    a = A(); a.c16(0, 37); a.raw(0x0f); virt.append(('a', '()I', 0x1, (2, 1, 0, a.done())))   # X96_111: ImageFormat.RAW10
    for nm, ret in (('b', 'I'), ('c', 'I'), ('i', 'Z')):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, nm, '()' + ret), [0]); a.mr(0); a.raw(0x0f)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    fFk = g.Fd(RCL, 'k', 'I')
    a = A(); a.raw(0x54 | 0 << 8 | 3 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'd', '()J'), [0]); a.mrw(0)
    a.raw(0x52 | 2 << 8 | 3 << 12, fFk); a.raw(0x81 | 2 << 8 | 2 << 12); a.raw(0xbb | 0 << 8 | 2 << 12); a.raw(0x10)
    virt.append(('d', '()J', 0x1, (4, 1, 1, a.done())))
    for nm, ret in (('e', 'Landroid/graphics/Rect;'), ('j', 'Lpic;'), ('toString', STR)):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, nm, '()' + ret), [0]); a.mro(0); a.raw(0x11)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    a = A(); a.c4(0, 0); a.raw(0x11); virt.append(('f', '()Landroid/hardware/HardwareBuffer;', 0x1, (2, 1, 0, a.done())))
    a = A(); a.raw(0x52 | 0 << 8 | 1 << 12, fFk); a.b21(0x39, 0, 'cr')
    a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'close', '()V'), [0]); a.raw(0x54 | 0 << 8 | 1 << 12, fFb); a.inv(0x71, n_r, [0]); a.L('cr'); a.raw(0x000e)
    virt.append(('close', '()V', 0x1, (2, 1, 1, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fFi); a.inv(0x6e, g.M(PNGc, 'h', '(Lprs;)V'), [0, 2]); a.raw(0x000e)
    virt.append(('h', '(Lprs;)V', 0x1, (3, 2, 2, a.done())))
    a = A(); a.t21(0x22, 0, tQ); a.raw(0x54 | 1 << 8 | 2 << 12, fFb); a.inv(0x70, qinit, [0, 1])
    a.inv(0x71, g.M('Ljava/util/Collections;', 'singletonList', '(' + OBJ + ')' + LST), [0]); a.mro(0); a.raw(0x11)
    virt.append(('g', '()' + LST, 0x1, (3, 1, 2, a.done())))
    g.cls(RCL, OBJ, 0x1, [('<init>', '(' + PNGc + BB + ')V', 0x10001, c_fi)], virt, ['Lprw;'], [('i', PNGc), ('b', BB), ('k', 'I')])
    # X96K: Lprw view over a front frame, reported as 4080x3064 (c() = width, b() = height, as in Lpng); crop rect
    #   0,0-4080,3064; no HardwareBuffer so GCam reads the X96L plane; timestamp / close / metadata delegate
    CCL = 'LX96K;'; fCi = g.Fd(CCL, 'i', PRW); RECT = 'Landroid/graphics/Rect;'
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fCi); a.raw(0x000e); c_ci2 = (2, 2, 1, a.done())
    virt = []
    for nm, ret in (('a', 'I'), ('i', 'Z')):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x72, g.M(PRW, nm, '()' + ret), [0]); a.mr(0); a.raw(0x0f)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    for nm, v in (('b', 3064), ('c', 4080)):
        a = A(); a.c16(0, v); a.raw(0x0f); virt.append((nm, '()I', 0x1, (2, 1, 0, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 2 << 12, fCi); a.inv(0x72, g.M(PRW, 'd', '()J'), [0]); a.mrw(0); a.raw(0x10)
    virt.append(('d', '()J', 0x1, (3, 1, 1, a.done())))
    a = A(); a.t21(0x22, 0, g.T(RECT)); a.c4(1, 0); a.c4(2, 0); a.c16(3, 4080); a.c16(4, 3064)
    a.inv(0x70, g.M(RECT, '<init>', '(IIII)V'), [0, 1, 2, 3, 4]); a.raw(0x11)
    virt.append(('e', '()' + RECT, 0x1, (6, 1, 5, a.done())))
    a = A(); a.c4(0, 0); a.raw(0x11); virt.append(('f', '()Landroid/hardware/HardwareBuffer;', 0x1, (2, 1, 0, a.done())))
    for nm, ret in (('j', 'Lpic;'),):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x72, g.M(PRW, nm, '()' + ret), [0]); a.mro(0); a.raw(0x11)
        virt.append((nm, '()' + ret, 0x1, (2, 1, 1, a.done())))
    # X96K.g(): the frame's single RAW plane as an X96L starting 1 pixel in (2 bytes, RAW16)
    LCL = 'LX96L;'; PRVi = 'Lprv;'
    a = A(); a.raw(0x54 | 0 << 8 | 4 << 12, fCi); a.inv(0x72, g.M(PRW, 'g', '()' + LST), [0]); a.mro(0)
    a.c4(1, 0); a.inv(0x72, g.M(LST, 'get', '(I)' + OBJ), [0, 1]); a.mro(0); a.t21(0x1f, 0, g.T(PRVi))
    a.c4(1, 2)
    a.t21(0x22, 3, g.T(LCL)); a.inv(0x70, g.M(LCL, '<init>', '(' + PRVi + 'I)V'), [3, 0, 1])
    a.inv(0x71, g.M('Ljava/util/Collections;', 'singletonList', '(' + OBJ + ')' + LST), [3]); a.mro(0); a.raw(0x11)
    virt.append(('g', '()' + LST, 0x1, (5, 1, 3, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x6e, g.M(OBJ, 'toString', '()' + STR), [0]); a.mro(0); a.raw(0x11)
    virt.append(('toString', '()' + STR, 0x1, (2, 1, 1, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x72, g.M(PRW, 'h', '(Lprs;)V'), [0, 2]); a.raw(0x000e)
    virt.append(('h', '(Lprs;)V', 0x1, (3, 2, 2, a.done())))
    a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fCi); a.inv(0x72, g.M(PRW, 'close', '()V'), [0]); a.raw(0x000e)
    virt.append(('close', '()V', 0x1, (2, 1, 1, a.done())))
    g.cls(CCL, OBJ, 0x1, [('<init>', '(' + PRW + ')V', 0x10001, c_ci2)], virt, ['Lprw;'], [('i', PRW)])
    # X96L: Lprv plane = the front frame's plane from byte offset o (duplicate + position + slice, native byte order)
    fLp = g.Fd(LCL, 'p', PRVi); fLo = g.Fd(LCL, 'o', 'I'); BBc = 'Ljava/nio/ByteBuffer;'
    a = A(); a.inv(0x70, oinit, [0]); a.raw(0x5b | 1 << 8 | 0 << 12, fLp); a.raw(0x59 | 2 << 8 | 0 << 12, fLo); a.raw(0x000e)
    c_li = (3, 3, 1, a.done())
    a = A(); a.raw(0x54 | 0 << 8 | 2 << 12, fLp); a.inv(0x72, g.M(PRVi, 'getBuffer', '()' + BBc), [0]); a.mro(0)
    a.inv(0x6e, g.M(BBc, 'duplicate', '()' + BBc), [0]); a.mro(0)
    a.raw(0x52 | 1 << 8 | 2 << 12, fLo); a.inv(0x6e, g.M('Ljava/nio/Buffer;', 'position', '(I)Ljava/nio/Buffer;'), [0, 1])
    a.inv(0x6e, g.M(BBc, 'slice', '()' + BBc), [0]); a.mro(0)
    a.inv(0x71, g.M('Ljava/nio/ByteOrder;', 'nativeOrder', '()Ljava/nio/ByteOrder;'), []); a.mro(1)
    a.inv(0x6e, g.M(BBc, 'order', '(Ljava/nio/ByteOrder;)' + BBc), [0, 1]); a.mro(0); a.raw(0x11)
    c_lb = (3, 1, 2, a.done())
    lv = [('getBuffer', '()' + BBc, 0x1, c_lb)]
    for nm in ('getRowStride', 'getPixelStride'):
        a = A(); a.raw(0x54 | 0 << 8 | 1 << 12, fLp); a.inv(0x72, g.M(PRVi, nm, '()I'), [0]); a.mr(0); a.raw(0x0f)
        lv.append((nm, '()I', 0x1, (2, 1, 1, a.done())))
    g.cls(LCL, OBJ, 0x1, [('<init>', '(' + PRVi + 'I)V', 0x10001, c_li)], lv, [PRVi], [('p', PRVi), ('o', 'I')])
    return g.build()

if __name__ == '__main__':
    b = build(); open(sys.argv[1], 'wb').write(b); print(len(b))
