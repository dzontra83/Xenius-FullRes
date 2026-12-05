# Minimal GLES3 harness on Mesa llvmpipe (surfaceless) for compiling / running GCam Sabre shader blocks.
import ctypes, os, re, numpy as np
os.environ.setdefault('EGL_PLATFORM','surfaceless')
egl=ctypes.CDLL('libEGL.so.1'); gl=ctypes.CDLL('libGLESv2.so.2')
egl.eglGetProcAddress.restype=ctypes.c_void_p
_pd=ctypes.CFUNCTYPE(ctypes.c_void_p,ctypes.c_uint,ctypes.c_void_p,ctypes.c_void_p)(egl.eglGetProcAddress(b'eglGetPlatformDisplayEXT'))
dpy=_pd(0x31DD,None,None)
egl.eglInitialize.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p]; egl.eglInitialize(dpy,None,None); egl.eglBindAPI(0x30A0)
cfg=ctypes.c_void_p(); n=ctypes.c_int(); attrs=(ctypes.c_int*5)(0x3040,0x0040,0x3038,0,0)
egl.eglChooseConfig.argtypes=[ctypes.c_void_p]*5; egl.eglChooseConfig(dpy,attrs,ctypes.byref(cfg),1,ctypes.byref(n))
egl.eglCreateContext.restype=ctypes.c_void_p; egl.eglCreateContext.argtypes=[ctypes.c_void_p]*4
ctx=egl.eglCreateContext(dpy,cfg,None,(ctypes.c_int*5)(0x3098,3,0x30FB,2,0x3038))
egl.eglMakeCurrent.argtypes=[ctypes.c_void_p]*4; egl.eglMakeCurrent(dpy,None,None,ctx)
U=ctypes.c_uint; I=ctypes.c_int
B={}
def blk(name):
    if name not in B:
        t=open(os.path.join(os.environ.get('X217_GCAM', os.path.dirname(os.path.abspath(__file__))),name+'.glsl')).read().split('/*----*/')[0]
        B[name]=t
    return B[name]
def compile_shader(src, typ=0x8B30):
    s=gl.glCreateShader(typ); cs=ctypes.c_char_p(src.encode()); gl.glShaderSource(s,1,ctypes.byref(cs),None); gl.glCompileShader(s)
    ok=I(); gl.glGetShaderiv(s,0x8B81,ctypes.byref(ok))
    if not ok.value:
        buf=ctypes.create_string_buffer(20000); gl.glGetShaderInfoLog(s,20000,None,buf); raise RuntimeError(buf.value.decode()[:3000])
    return s
VS="""#version 320 es
out highp vec2 tex_coord;
void main(){ vec2 p=vec2(float((gl_VertexID<<1)&2), float(gl_VertexID&2)); tex_coord=p; gl_Position=vec4(p*2.0-1.0,0.0,1.0);} """
def program(fs):
    p=gl.glCreateProgram(); gl.glAttachShader(p,compile_shader(VS,0x8B31)); gl.glAttachShader(p,compile_shader(fs)); gl.glLinkProgram(p)
    ok=I(); gl.glGetProgramiv(p,0x8B82,ctypes.byref(ok))
    if not ok.value:
        buf=ctypes.create_string_buffer(20000); gl.glGetProgramInfoLog(p,20000,None,buf); raise RuntimeError(buf.value.decode())
    return p
def tex_u16(a):
    t=U(); gl.glGenTextures(1,ctypes.byref(t)); gl.glBindTexture(0x0DE1,t)
    for pn,v in ((0x2801,0x2600),(0x2800,0x2600),(0x2802,0x812F),(0x2803,0x812F)): gl.glTexParameteri(0x0DE1,pn,v)
    a=np.ascontiguousarray(a,dtype=np.uint16); h,w=a.shape
    gl.glTexImage2D(0x0DE1,0,0x8234,w,h,0,0x8D94,0x1403,a.ctypes.data_as(ctypes.c_void_p))  # R16UI, RED_INTEGER, USHORT
    return t.value
def tex_f32(a, nearest=True):
    t=U(); gl.glGenTextures(1,ctypes.byref(t)); gl.glBindTexture(0x0DE1,t)
    f=0x2600 if nearest else 0x2601
    for pn,v in ((0x2801,f),(0x2800,f),(0x2802,0x812F),(0x2803,0x812F)): gl.glTexParameteri(0x0DE1,pn,v)
    a=np.ascontiguousarray(a,dtype=np.float32); h,w=a.shape[:2]; c=a.shape[2] if a.ndim==3 else 1
    ifmt={1:0x822E,2:0x8230,4:0x8814}[c]; fmt={1:0x1903,2:0x8227,4:0x1908}[c]
    gl.glTexImage2D(0x0DE1,0,ifmt,w,h,0,fmt,0x1406,a.ctypes.data_as(ctypes.c_void_p))
    return t.value
def render(prog, w, h, textures, uniforms, nout=1):
    fbo=U(); gl.glGenFramebuffers(1,ctypes.byref(fbo)); gl.glBindFramebuffer(0x8D40,fbo)
    outs=[]
    for k in range(nout):
        t=U(); gl.glGenTextures(1,ctypes.byref(t)); gl.glBindTexture(0x0DE1,t)
        gl.glTexImage2D(0x0DE1,0,0x8814,w,h,0,0x1908,0x1406,None)
        gl.glFramebufferTexture2D(0x8D40,0x8CE0+k,0x0DE1,t,0); outs.append(t.value)
    bufs=(U*nout)(*[0x8CE0+k for k in range(nout)]); gl.glDrawBuffers(nout,bufs)
    gl.glViewport(0,0,w,h); gl.glUseProgram(prog)
    for i,(name,t) in enumerate(textures.items()):
        gl.glActiveTexture(0x84C0+i); gl.glBindTexture(0x0DE1,t); gl.glUniform1i(gl.glGetUniformLocation(prog,name.encode()),i)
    for name,v in uniforms.items():
        loc=gl.glGetUniformLocation(prog,name.encode())
        if loc<0: continue
        v=list(v) if hasattr(v,'__len__') else [v]
        if isinstance(v[0],int) and name in ('crop_offset',): gl.glUniform2i(loc,*v)
        else:
            fv=(ctypes.c_float*len(v))(*v); {1:gl.glUniform1fv,2:gl.glUniform2fv,3:gl.glUniform3fv,4:gl.glUniform4fv}[len(v)](loc,1,fv)
    va=U(); gl.glGenVertexArrays(1,ctypes.byref(va)); gl.glBindVertexArray(va); gl.glDrawArrays(4,0,3)
    res=[]
    for k in range(nout):
        gl.glReadBuffer(0x8CE0+k); o=np.zeros((h,w,4),np.float32); gl.glReadPixels(0,0,w,h,0x1908,0x1406,o.ctypes.data_as(ctypes.c_void_p)); res.append(o)
    e=gl.glGetError()
    if e: raise RuntimeError('gl error %x'%e)
    return res
