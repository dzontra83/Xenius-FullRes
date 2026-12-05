# X96_217 image test on Mesa llvmpipe (GCam blocks from extract_gcam_glsl.py in X217_GCAM)
from glh import *
from rewrite import rewrite
W,H=256,256
hdr="#version 320 es\n"+blk('kExtensionTextureGather')+blk('kDefAndroid')+blk('kDefQuadBayer')+blk('kDefBayerRggb')+blk('kDefCopy16BitExtractedBayerTex')+blk('kTypePrecision')+blk('kUniformTexSize')
ext=program(hdr+blk('kExtractBayerUniforms')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kExtractBayerFunctions')+blk('kExtractBayerEntryPoint'))
gmain='''
void main() {
  vec2 tc_mirror = MirrorUVs(tex_coord);
  float green_0_values[9]; float green_1_values[9];
  for (int y = -1; y <= 1; y += 1) {
    vec4 rggb_values[3];
    GetThreeBayerQuadFromExtractedBayer(tc_mirror + vec2(0.0, tex_size.w * float(y)), rggb_values);
    for (int x = -1; x <= 1; x += 1) {
      vec4 rggb = rggb_values[x+1];
      green_0_values[(y + 1) * 3 + x + 1] = rggb.y;
      green_1_values[(y + 1) * 3 + x + 1] = rggb.z;
    }
  }
  o_frag_color = RotateStructureTensor(ComputeStructureTensorFromGreen(green_0_values, green_1_values));
}
'''
gsrc=hdr+blk('kGuideImageUniforms')+blk('kGuideImageDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kGuideImageFunctions')+gmain
nat=program(gsrc); rs,n=rewrite(gsrc); assert n==2; cor=program(rs)
yy,xx=np.mgrid[0:H,0:W].astype(np.float64)
U_={'tex_size':(W//2,H//2,2/W,2/H),'black_levels_times_gains':(0,0,0,0),'gains':(1,1,1,1),'frame_border_padded':(0,0,1,1)}
for ang in (0,20,45,70,90,110,135,160):
    th=np.radians(ang); nx,ny=np.cos(th),np.sin(th)
    d=(xx+0.5-W/2)*nx+(yy+0.5-H/2)*ny
    g=0.2+0.6/(1+np.exp(-d/0.8)); raw=np.round(g*1000).astype(np.uint16)
    e,=render(ext,W//2,H//2,{'bayer_texture':tex_u16(raw)},{'tex_size':(W,H,1/W,1/H),'crop_offset':(0,0)})
    et=tex_f32(e); cyy,cxx=np.mgrid[0:H//2,0:W//2]
    dc=((2*cxx+0.0)-W/2)*nx+((2*cyy+0.0)-H/2)*ny
    sel=(np.abs(dc)<2.5)&(cxx>4)&(cxx<W//2-4)&(cyy>4)&(cyy<H//2-4)
    for name,p in (('native',nat),('x217',cor)):
        o,=render(p,W//2,H//2,{'bayer_texture':et},U_)
        sxx,syy,sxy=o[...,0],o[...,1],o[...,2]
        a=0.5*np.degrees(np.arctan2(2*sxy,sxx-syy))   # dominant gradient orientation
        err=((a+ang+90)%180)-90
        tr=sxx+syy; coh=np.sqrt((sxx-syy)**2+4*sxy**2)/np.maximum(tr,1e-9)
        print(f'edge {ang:3d}deg {name:6s} orient err mean|.| {np.mean(np.abs(err[sel])):5.1f} deg  coherence {np.mean(coh[sel]):.2f}')
rng=np.random.default_rng(0); sig=10.0
raw=np.round(500+rng.normal(0,sig,(H,W))).astype(np.uint16)
e,=render(ext,W//2,H//2,{'bayer_texture':tex_u16(raw)},{'tex_size':(W,H,1/W,1/H),'crop_offset':(0,0)})
et=tex_f32(e)
for name,p in (('native',nat),('x217',cor)):
    o,=render(p,W//2,H//2,{'bayer_texture':et},U_)
    s=o[8:-8,8:-8]
    print(name,'flat noise: mean trace/2 =',np.mean((s[...,0]+s[...,1])/2), ' w*sigma^2 =',np.mean(s[...,3])*sig*sig)
