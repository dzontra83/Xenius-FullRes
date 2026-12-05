/* X96_187: GR metering frame, standard Bayer -> quad-Bayer pixel order, in place. Original code.
 * In GR the camera's GCam StaticMetadata CFA is quad (needed for the 50 MP payload), but the 12 MP viewfinder
 * frame GCam meters for BuildPayloadBurstSpec is standard Bayer, so its AE read the wrong colours (~2.9x too bright).
 * Within each aligned 4x4 block, standard pixel (y,x) with colour phase (y&1,x&1) and sub-position (y>>1,x>>1)
 * moves to quad position (2*(y&1)+(y>>1), 2*(x&1)+(x>>1)): every 2x2 quad cell then holds the four same-colour
 * pixels of the block. Pure permutation: no value changes, no interpolation. Inverse = same call with inv=1.
 * Freestanding: no libc, no allocation. JNI: Java_X96Cfa187_q(env, cls, J addr, I w, I h, I rowStrideBytes, I inv).
 */
typedef unsigned short u16;
typedef unsigned long long u64;
#define MAXW 8192
static u16 tmp[4 * MAXW];
static int map4(int i) { return 2 * (i & 1) + (i >> 1); }          /* standard index -> quad index (0,2,1,3) */
int cfa187(unsigned char *base, int w, int h, int rs, int inv) {
    if (!base) return -1;
    if (w <= 0 || h <= 0 || (w & 3) || (h & 3) || w > MAXW) return -2;
    if (rs < 2 * w || (rs & 1)) return -3;
    for (int y0 = 0; y0 < h; y0 += 4) {
        for (int r = 0; r < 4; r++) {
            volatile u16 *src = (u16 *)(base + (u64)(y0 + r) * (u64)rs);
            u16 *t = tmp + r * MAXW;
            for (int x = 0; x < w; x++) t[x] = src[x];
        }
        for (int r = 0; r < 4; r++) {
            int qr = map4(r);
            for (int x = 0; x < w; x++) {
                int qx = (x & ~3) | map4(x & 3);
                if (!inv) ((u16 *)(base + (u64)(y0 + qr) * (u64)rs))[qx] = tmp[r * MAXW + x];
                else      ((u16 *)(base + (u64)(y0 + r) * (u64)rs))[x] = tmp[qr * MAXW + qx];
            }
        }
    }
    return 1;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_q(void *env, void *cls, long long addr, int w, int h, int rs, int inv) {
    (void)env; (void)cls; return cfa187((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, rs, inv);
}

/* X96_209: isolated hot pixels on a standard-Bayer RAW16 frame, in place. Original code.
 * A pixel is replaced when it is brighter than 2x the brightest of its 8 same-colour neighbours (distance 2) plus 32
 * (10-bit codes): a single stuck/hot photosite that every frame of a burst repeats, which GCam's merge cannot remove.
 * Replacement = mean of the 4 orthogonal same-colour neighbours. Real point lights cover more than one photosite
 * after the lens, so their neighbours are bright too and stay untouched. 2-pixel border untouched.
 * JNI: Java_X96Cfa187_h(env, cls, J addr, I w, I h, I rowStrideBytes) -> pixels fixed (>= 0) or < 0 on bad args. */
int hot209(unsigned char *base, int w, int h, int rs) {
    if (!base) return -1;
    if (w < 8 || h < 8 || w > 16384) return -2;
    if (rs < 2 * w || (rs & 1)) return -3;
    int n = 0;
    for (int y = 2; y < h - 2; y++) {
        u16 *r0 = (u16 *)(base + (u64)y * (u64)rs);
        u16 *rm = (u16 *)(base + (u64)(y - 2) * (u64)rs);
        u16 *rp = (u16 *)(base + (u64)(y + 2) * (u64)rs);
        for (int x = 2; x < w - 2; x++) {
            unsigned v = r0[x], l = r0[x - 2];
            if (v <= 2 * l + 32) continue;                        /* fast reject: most pixels stop here */
            unsigned m = l, t;
            t = r0[x + 2]; if (t > m) m = t;
            t = rm[x];     if (t > m) m = t;
            t = rp[x];     if (t > m) m = t;
            t = rm[x - 2]; if (t > m) m = t;
            t = rm[x + 2]; if (t > m) m = t;
            t = rp[x - 2]; if (t > m) m = t;
            t = rp[x + 2]; if (t > m) m = t;
            if (v > 2 * m + 32) { r0[x] = (u16)((r0[x - 2] + r0[x + 2] + rm[x] + rp[x] + 2) >> 2); n++; }
        }
    }
    return n;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_h(void *env, void *cls, long long addr, int w, int h, int rs) {
    (void)env; (void)cls; return hot209((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, rs);
}

/* X96_210: hot photosites on a quad-Bayer RAW16 frame (before Ed's ER remosaic), in place. Original code.
 * Quad Bayer: each aligned 2x2 cell holds one colour; the same cell position repeats every 4 pixels.
 * A photosite is replaced by the mean of its 3 cell-mates when it is brighter than 2x the brightest cell-mate + 32
 * AND than 2x the brightest of the same position in the 4 same-colour cells at +-4 (rejects real edges crossing a cell).
 * 4-pixel border untouched. JNI: Java_X96Cfa187_g(env, cls, J addr, I w, I h, I rowStrideBytes) -> fixed count. */
int hotq210(unsigned char *base, int w, int h, int rs) {
    if (!base) return -1;
    if (w < 16 || h < 16 || w > 16384 || (w & 1) || (h & 1)) return -2;
    if (rs < 2 * w || (rs & 1)) return -3;
    int n = 0;
    for (int y = 4; y < h - 4; y++) {
        u16 *r0 = (u16 *)(base + (u64)y * (u64)rs);
        u16 *rv = (u16 *)(base + (u64)(y ^ 1) * (u64)rs);          /* other row of the same cell */
        u16 *ru = (u16 *)(base + (u64)(y - 4) * (u64)rs), *rd = (u16 *)(base + (u64)(y + 4) * (u64)rs);
        for (int x = 4; x < w - 4; x++) {
            unsigned v = r0[x], a = r0[x ^ 1];
            if (v <= 2 * a + 32) continue;                            /* fast reject vs horizontal cell-mate */
            unsigned b = rv[x], c = rv[x ^ 1], m = a;
            if (b > m) m = b;
            if (c > m) m = c;
            if (v <= 2 * m + 32) continue;
            unsigned o = r0[x - 4], t;
            t = r0[x + 4]; if (t > o) o = t;
            t = ru[x];     if (t > o) o = t;
            t = rd[x];     if (t > o) o = t;
            if (v <= 2 * o + 32) continue;
            r0[x] = (u16)((a + b + c + 1) / 3); n++;
        }
    }
    return n;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_g(void *env, void *cls, long long addr, int w, int h, int rs) {
    (void)env; (void)cls; return hotq210((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, rs);
}
