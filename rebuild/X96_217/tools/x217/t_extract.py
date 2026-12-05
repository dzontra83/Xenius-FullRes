# X96_217 image test on Mesa llvmpipe (GCam blocks from extract_gcam_glsl.py in X217_GCAM)
from glh import *
W,H=64,64
src="#version 320 es\n"+blk('kExtensionTextureGather')+blk('kDefAndroid')+blk('kDefQuadBayer')+blk('kDefBayerRggb')+blk('kDefCopy16BitExtractedBayerTex')+blk('kTypePrecision')+blk('kUniformTexSize')+blk('kExtractBayerUniforms')+blk('kVaryingTexCoord')+blk('kOutputFragColor')+blk('kExtractBayerFunctions')+blk('kExtractBayerEntryPoint')
p=program(src)
ys,xs=np.mgrid[0:H,0:W]; img=(xs*64+ys).astype(np.uint16)
t=tex_u16(img)
o,=render(p,W//2,H//2,{'bayer_texture':t},{'tex_size':(W,H,1/W,1/H),'crop_offset':(0,0)})
o=np.floor(o+0.5).astype(int)
# virtual pixel v -> physical
V=np.zeros((H,W,2),int)
for cy in range(H//2):
  for cx in range(W//2):
    for k,(i,j) in enumerate([(0,0),(1,0),(0,1),(1,1)]):
      val=o[cy,cx,k]; V[2*cy+j,2*cx+i]=(val//64, val%64)
for vx in range(0,12): print(vx, 'phys x', V[10,vx,0], 'pred', vx-[0,2,1,1][vx&3])
for vy in range(0,12): print(vy, 'phys y', V[vy,10,1])
ok=all(V[y,x,0]==x-[0,2,1,1][x&3] and V[y,x,1]==y-[0,2,1,1][y&3] for y in range(2,H) for x in range(2,W))
print('mapping phys = v - [0,2,1,1][v&3] (v>=2):', ok)
