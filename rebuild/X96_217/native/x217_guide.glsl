// X96_217 (Xenius GR1): quad geometry for Sabre's guide. Each 2x2 group of extracted cells gives 8 greens at their
// true quad positions; a least-squares plane through them gives the local gradient, rotated to the diagonal frame
// the native tensor uses. Noise term = mean (Sxx + Syy) / det of the fits (variance of each diagonal derivative per
// unit green variance). Original code; idea credit MSL.
#if defined(QUAD_BAYER) && !defined(SABRE_RGB)
float X96Pos(int c, int i) { return float(2 * c - 1 + (((c & 1) == 1) ? i : 1 - i)); }
vec4 ComputeStructureTensorFromGreen(in float green_0_values[9], in float green_1_values[9]) {
  ivec2 cc = ivec2(floor(MirrorUVs(tex_coord) * tex_size.xy));
  ivec2 lim = ivec2(tex_size.xy);
  if (any(lessThan(cc, ivec2(2))) || any(greaterThan(cc, lim - 3)))
    return X96NatStructureTensor(green_0_values, green_1_values);
#if defined(BAYER_GRBG) || defined(BAYER_GBRG)
  ivec2 o0 = ivec2(0, 0), o1 = ivec2(1, 1);
#else
  ivec2 o0 = ivec2(1, 0), o1 = ivec2(0, 1);
#endif
  vec4 st = vec4(0.0);
  float nw = 0.0;
  for (int sy = 0; sy < 2; ++sy) {
    for (int sx = 0; sx < 2; ++sx) {
      vec2 P[8];
      float Z[8];
      for (int y = 0; y < 2; ++y) {
        for (int x = 0; x < 2; ++x) {
          int k = (sy + y) * 3 + sx + x;
          ivec2 c = cc + ivec2(sx + x - 1, sy + y - 1);
          int n = (y * 2 + x) * 2;
          P[n] = vec2(X96Pos(c.x, o0.x), X96Pos(c.y, o0.y));
          Z[n] = green_0_values[k];
          P[n + 1] = vec2(X96Pos(c.x, o1.x), X96Pos(c.y, o1.y));
          Z[n + 1] = green_1_values[k];
        }
      }
      vec2 m = vec2(0.0);
      float mz = 0.0;
      for (int i = 0; i < 8; ++i) { m += P[i]; mz += Z[i]; }
      m *= 0.125;
      mz *= 0.125;
      float sxx = 0.0, syy = 0.0, sxy = 0.0, sxz = 0.0, syz = 0.0;
      for (int i = 0; i < 8; ++i) {
        vec2 d = P[i] - m;
        float z = Z[i] - mz;
        sxx += d.x * d.x; syy += d.y * d.y; sxy += d.x * d.y; sxz += d.x * z; syz += d.y * z;
      }
      float det = sxx * syy - sxy * sxy;
      if (det < 0.001) return X96NatStructureTensor(green_0_values, green_1_values);
      vec2 g = vec2(syy * sxz - sxy * syz, sxx * syz - sxy * sxz) / det;
      vec2 dd = vec2(g.x + g.y, g.x - g.y);
      st += vec4(dd.x * dd.x, dd.y * dd.y, dd.x * dd.y, 0.0);
      nw += (sxx + syy) / det;
    }
  }
  st *= 0.25;
  st.w = nw * 0.25;
  return st;
}
#endif
