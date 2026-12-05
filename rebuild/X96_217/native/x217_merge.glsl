// X96_217 (Xenius GR1): quad geometry for Sabre's merge kernel. GCam's quad extraction builds each 2x2 cell from
// four neighbouring quads, so virtual pixel v sits at physical v - {0,2,1,1}[v & 3] (v >= 2); the native 3x3 RBF
// treats them as a regular Bayer grid. Here the kernel runs over the physical 3x3 around the target, each photosite
// at its true position. Original code; idea credit MSL.
#if defined(QUAD_BAYER) && !defined(SABRE_RGB)
int X96Chan(ivec2 v) {
  int i = ((v.y & 1) << 1) | (v.x & 1);
#if defined(BAYER_BGGR)
  return 3 - i;
#elif defined(BAYER_GRBG)
  return i ^ 1;
#elif defined(BAYER_GBRG)
  return i ^ 2;
#else
  return i;
#endif
}
void SampleNeighborhoodRBF(in vec2 sampl_uv, in vec3 covariance,
                           out vec3 accum_intensities, out vec3 accum_weights) {
  vec2 t = sampl_uv * (tex_size.xy * 2.0) - 1.0;
  ivec2 c = ivec2(floor(t));
  ivec2 lim = ivec2(tex_size.xy) * 2;
  vec3 ac = vec3(0.0), aw = vec3(0.0);
  for (int y = -1; y <= 1; ++y) {
    for (int x = -1; x <= 1; ++x) {
      ivec2 p = c + ivec2(x, y);
      ivec2 v = p + ((p & 3) + 1) / 2;
      if (any(lessThan(v, ivec2(2))) || any(greaterThanEqual(v, lim))) continue;
      vec4 cell = vec4(texelFetch(bayer_texture, v >> 1, 0));
      int ch = X96Chan(v);
      float val = cell[((v.y & 1) << 1) | (v.x & 1)] * gains[ch] + black_levels_times_gains[ch];
      float k = GetKernelWeight(vec2(p) + 0.5 - t, covariance);
      int o = ch == 0 ? 0 : (ch == 3 ? 2 : 1);
      ac[o] += val * k;
      aw[o] += k;
    }
  }
  if (aw.r > 0.0 && aw.g > 0.0 && aw.b > 0.0) {
    accum_intensities = ac;
    accum_weights = aw;
    return;
  }
  X96NatSampleNeighborhoodRBF(sampl_uv, covariance, accum_intensities, accum_weights);
}
#endif
