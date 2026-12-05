# X96_217 image test on Mesa llvmpipe (GCam blocks from extract_gcam_glsl.py in X217_GCAM)
from glh import *
from rewrite import rewrite
W,H=256,256
hdr="#version 320 es\n"+blk('kExtensionTextureGather')+blk('kDefAndroid')+blk('kDefQuadBayer')+blk('kDefBayerRggb')+blk('kDefCopy16BitExtractedBayerTex')+blk('kTypePrecision')+blk('kUniformTexSize')
ext=program(hdr+blk('kExtractBayerUniforms')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kExtractBayerFunctions')+blk('kExtractBayerEntryPoint'))
msrc=hdr+blk('kMergeUniforms')+blk('kMergeDefines')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kOutputMergeWeightGb')+blk('kFunctionMirrorUVs')+blk('kFunctionBayerInput')+blk('kMergeFunctions')+blk('kMergeEntryPoint')
nat=program(msrc); cor=program(rewrite(msrc)[0])
yy,xx=np.mgrid[0:H,0:W].astype(np.float64)
qc=((yy.astype(int)>>1)&1)*2+((xx.astype(int)>>1)&1)
def f(kind,x,y):
    if kind=='lines': g=0.5+0.4*np.sin(2*np.pi*(x*0.9+y*0.35)/5.0)
    elif kind=='zone': g=0.5+0.4*np.cos(((x-W/2)**2+(y-H/2)**2)/150.0)
    elif kind=='text': g=0.2+0.6*((np.floor(x/3)+np.floor(y/7))%2)
    return g
cov=tex_f32(np.tile(np.array([2.0,2.0,0.0,0.0],np.float32),(H//2,W//2,1)))
rej=tex_f32(np.ones((H//2,W//2),np.float32))
U_={'tex_size':(W//2,H//2,2/W,2/H),'frame_info':(0,0,1,0),'flow_scale_offset':(1,1,0,0),'black_levels_times_gains':(0,0,0,0),'gains':(1,1,1,1),
    'frame_border_padded':(0,0,1,1),'cov_range_rg':(0,1,0,1),'cov_range_b':(0,1)}
rng=np.random.default_rng(1)
shifts=[(0,0)]+[tuple(rng.uniform(-2,2,2)) for _ in range(9)]
for kind in ['lines','zone','text']:
    acc={'native':np.zeros((H,W,3)),'x217':np.zeros((H,W,3))}; wac={'native':np.zeros((H,W,3)),'x217':np.zeros((H,W,3))}
    for (dx,dy) in shifts:
        g=f(kind,xx+0.5+dx,yy+0.5+dy); raw=np.round(g*4000).astype(np.uint16)  # grey scene, all channels equal
        e,=render(ext,W//2,H//2,{'bayer_texture':tex_u16(raw)},{'tex_size':(W,H,1/W,1/H),'crop_offset':(0,0)})
        et=tex_f32(e); fl=tex_f32(np.tile(np.array([-dx/W,-dy/H],np.float32),(H//2,W//2,1)))
        for name,p in (('native',nat),('x217',cor)):
            c,wgb=render(p,W,H,{'bayer_texture':et,'flow_texture':fl,'kernel_covariance_texture':cov,'rejection_texture':rej},U_,nout=2)
            acc[name]+=c[...,:3]; wac[name]+=np.stack([c[...,3],wgb[...,0],wgb[...,1]],-1)
    for name in acc:
        o=acc[name]/wac[name]/4000.0
        best=min((np.sqrt(np.mean((o[12:H-12,12:W-12,1]-f(kind,xx[12:H-12,12:W-12]+0.5+sx,yy[12:H-12,12:W-12]+0.5+sy))**2)),sx,sy) for sx in (-1.5,-1,-0.5,0) for sy in (-1.5,-1,-0.5,0))
        print(f'{kind:5s} {name:6s} 10-frame G rmse {best[0]:.4f} (shift {best[1]},{best[2]})')
