import os
D=os.environ.get('X217_GLSL', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'native'))
# GLSL_DIR (GCam blocks) for glh.blk(): env X217_GCAM, default this folder
MERGE=open(os.path.join(D,'x217_merge.glsl')).read(); GUIDE=open(os.path.join(D,'x217_guide.glsl')).read()
def rewrite(src):
    if '#define QUAD_BAYER' not in src or '#define SABRE_RGB' in src: return src, 0
    n=0
    if 'void SampleNeighborhoodRBF(' in src:
        src=src.replace('void SampleNeighborhoodRBF(','void X96NatSampleNeighborhoodRBF(',1); n|=1
        i=src.index('void main()'); src=src[:i]+MERGE+'\n'+src[i:]
    if 'vec4 ComputeStructureTensorFromGreen(' in src:
        src=src.replace('vec4 ComputeStructureTensorFromGreen(','vec4 X96NatStructureTensor(',1); n|=2
        i=src.index('void main()'); src=src[:i]+GUIDE+'\n'+src[i:]
    return src, n
