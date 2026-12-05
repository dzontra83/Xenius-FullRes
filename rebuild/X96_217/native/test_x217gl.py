#!/usr/bin/env python3
"""Host test for X96_217 x217gl.c (built with -DX96_HOSTTEST as /tmp/libx217host.so) on Mesa llvmpipe GLES 3.2:
C rewrite of GCam's own Sabre merge / guide / extraction GLSL compiles, Bayer programs pass unchanged, the C rewrite
equals tools/x217/rewrite.py (used by the image tests), compile failure puts the original back. Needs GCam's blocks
extracted with tools/x217/extract_gcam_glsl.py into X217_GCAM (default /tmp/gcam_glsl).
Usage: clang -O2 -DX96_HOSTTEST -shared -fPIC -o /tmp/libx217host.so x217gl.c && python3 test_x217gl.py"""
import sys, ctypes, os
os.environ.setdefault('X217_GCAM', '/tmp/gcam_glsl')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools', 'x217'))
from glh import *
lib = ctypes.CDLL('/tmp/libx217host.so')
lib.x217_rewrite.restype = ctypes.c_long
lib.x217_rewrite.argtypes = [ctypes.c_char_p, ctypes.c_ulonglong, ctypes.c_char_p, ctypes.c_ulonglong, ctypes.c_int, ctypes.POINTER(ctypes.c_int)]
def crw(src, force=0):
    b = src.encode(); out = ctypes.create_string_buffer(len(b) + 20000); w = ctypes.c_int()
    m = lib.x217_rewrite(b, len(b), out, len(out), force, ctypes.byref(w))
    return (out.raw[:m].decode() if m > 0 else src), w.value
ok = 0; fails = 0
def check(d, c):
    global ok, fails
    print(('PASS ' if c else 'FAIL ') + d); ok += bool(c); fails += (not c)
hq = lambda bayer, quad: "#version 320 es\n" + blk('kExtensionTextureGather') + blk('kDefAndroid') + (blk('kDefQuadBayer') if quad else '') + blk(bayer) + blk('kDefCopy16BitExtractedBayerTex') + blk('kTypePrecision') + blk('kUniformTexSize')
def merge_src(b, q): return hq(b, q) + blk('kMergeUniforms') + blk('kMergeDefines') + blk('kVaryingTexCoord') + blk('kOutputFragColor') + blk('kOutputMergeWeightGb') + blk('kFunctionMirrorUVs') + blk('kFunctionBayerInput') + blk('kMergeFunctions') + blk('kMergeEntryPoint')
def guide_src(b, q): return hq(b, q) + blk('kGuideImageUniforms') + blk('kGuideImageDefines') + blk('kVaryingTexCoord') + blk('kOutputFragColor') + blk('kOutputGaussCov') + blk('kFunctionMirrorUVs') + blk('kFunctionBayerInput') + blk('kGuideImageFunctions') + blk('kGuideImageEntryPoint')
def ext_src(b, q): return hq(b, q) + blk('kExtractBayerUniforms') + blk('kVaryingTexCoord') + blk('kOutputFragColor') + blk('kExtractBayerFunctions') + blk('kExtractBayerEntryPoint')
for b in ('kDefBayerRggb', 'kDefBayerBggr', 'kDefBayerGrbg', 'kDefBayerGbrg'):
    m, w = crw(merge_src(b, True)); program(m); check(f'{b} quad merge rewritten (what={w}) and compiles', w == 1 and 'X96NatSampleNeighborhoodRBF' in m)
    g, w = crw(guide_src(b, True)); program(g); check(f'{b} quad guide (full GCam guide program) rewritten (what={w}) and compiles', w == 2)
    s0 = merge_src(b, False); m, w = crw(s0); check(f'{b} Bayer merge unchanged', w == 0 and m == s0)
    s0 = guide_src(b, False); m, w = crw(s0); check(f'{b} Bayer guide unchanged', w == 0 and m == s0)
    e = ext_src(b, True); m, w = crw(e); check(f'{b} quad extraction unchanged', w == 0 and m == e)
    m, w = crw(ext_src(b, False), force=1); program(m); check(f'{b} forced QUAD_BAYER into extraction compiles', w == 4 and '#define QUAD_BAYER\n' in m)
    m, w = crw(merge_src(b, False), force=1); program(m); check(f'{b} forced QUAD_BAYER + merge rewrite compiles', w == 5)
rgb = merge_src('kDefBayerRggb', True).replace('#define ANDROID', '#define ANDROID\n#define SABRE_RGB', 1)
m, w = crw(rgb); check('SABRE_RGB program unchanged', w == 0)
# same result as the Python reference rewrite used for the image tests
import rewrite as R
for s in (merge_src('kDefBayerRggb', True), guide_src('kDefBayerGbrg', True)):
    nb = lambda t: [l for l in t.split('\n') if l.strip()]
    check('C rewrite == Python reference rewrite (ignoring blank lines)', nb(crw(s)[0]) == nb(R.rewrite(s)[0]))
# hook path with Mesa's real GL entry points; compile failure -> original put back
gl_ = ctypes.CDLL('libGLESv2.so.2')
fp = lambda n: ctypes.cast(getattr(gl_, n), ctypes.c_void_p).value
lib.x217_test_set.argtypes = [ctypes.c_void_p] * 4
lib.x217_test_set(fp('glShaderSource'), fp('glCompileShader'), fp('glGetShaderiv'), fp('glGetShaderInfoLog'))
ctypes.c_int.in_dll(lib, 'x217_on').value = 1
st = (ctypes.c_int * 24).in_dll(lib, 'x217_st')
def hook_compile(src, pieces=3):
    sh = gl_.glCreateShader(0x8B30); parts = [src[i * len(src) // pieces:(i + 1) * len(src) // pieces].encode() for i in range(pieces)]
    arr = (ctypes.c_char_p * pieces)(*parts); lens = (ctypes.c_int * pieces)(*[len(p) for p in parts])
    lib.x217_test_ss(sh, pieces, arr, lens); lib.x217_test_cs(sh)
    okv = ctypes.c_int(); gl_.glGetShaderiv(sh, 0x8B81, ctypes.byref(okv))
    n = ctypes.c_int(); gl_.glGetShaderiv(sh, 0x8B88, ctypes.byref(n)); buf = ctypes.create_string_buffer(n.value + 1); gl_.glGetShaderSource(sh, n.value + 1, None, buf)
    return okv.value, buf.value.decode()
okv, used = hook_compile(merge_src('kDefBayerRggb', True))
check('hook: quad merge (3 pieces) compiled with our function', okv == 1 and 'X96NatSampleNeighborhoodRBF' in used and st[3] == 1 and st[10] == 1)
broken = merge_src('kDefBayerRggb', True).replace('float GetKernelWeight(', 'float GetKernelWeightX(').replace('GetKernelWeight(difference', 'GetKernelWeightX(difference')
okv, used = hook_compile(broken)
check('hook: rewrite that fails to compile -> original put back and compiled', okv == 1 and 'X96Nat' not in used and st[5] == 1)
okv, used = hook_compile(guide_src('kDefBayerRggb', False))
check('hook: Bayer guide passes unchanged', okv == 1 and 'X96Nat' not in used)
print(f'{ok} x217gl checks PASS' if not fails else f'{fails} FAILED'); sys.exit(1 if fails else 0)
