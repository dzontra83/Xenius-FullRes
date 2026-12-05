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
 * A pixel is replaced when it is brighter than 2x the brightest of its 8 same-colour neighbours (distance 2) plus 24
 * (10-bit codes above black 64, X96_212): a single stuck/hot photosite that every frame of a burst repeats, which GCam's merge cannot remove.
 * Replacement = mean of the 4 orthogonal same-colour neighbours. Real point lights cover more than one photosite
 * after the lens, so their neighbours are bright too and stay untouched. 2-pixel border untouched.
 * JNI: Java_X96Cfa187_h(env, cls, J addr, I w, I h, I rowStrideBytes) -> pixels fixed (>= 0) or < 0 on bad args. */
/* X96_212: both hot-pixel tests count above the 10-bit black level 64 (P27 DNG: BlackLevel 64, WhiteLevel 1023):
 * v - 64 > 2 * (m - 64) + 24. The 209/210 test (v > 2m + 32 on raw codes) needed a hot photosite > ~170 in the dark,
 * so the dim warm pixel of short night frames went through (211 log: HOT_QUAD fixed only once). */
#define HBL 64u
static inline unsigned hb(unsigned v) { return v > HBL ? v - HBL : 0; }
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
            if (r0[x] >= 1000) continue;                          /* X96_215: clipped = real highlight, keep */
            unsigned v = hb(r0[x]), l = r0[x - 2];
            if (v <= 2 * hb(l) + 24) continue;                    /* fast reject: most pixels stop here */
            unsigned m = l, t;
            t = r0[x + 2]; if (t > m) m = t;
            t = rm[x];     if (t > m) m = t;
            t = rp[x];     if (t > m) m = t;
            t = rm[x - 2]; if (t > m) m = t;
            t = rm[x + 2]; if (t > m) m = t;
            t = rp[x - 2]; if (t > m) m = t;
            t = rp[x + 2]; if (t > m) m = t;
            if (v > 2 * hb(m) + 24) { r0[x] = (u16)((r0[x - 2] + r0[x + 2] + rm[x] + rp[x] + 2) >> 2); n++; }
        }
    }
    return n;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_h(void *env, void *cls, long long addr, int w, int h, int rs) {
    (void)env; (void)cls; return hot209((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, rs);
}

/* X96_210: hot photosites on a quad-Bayer RAW16 frame (before Ed's ER remosaic, and on GR frames since X96_217), in
 * place. Original code.
 * Quad Bayer: each aligned 2x2 cell holds one colour; the same cell position repeats every 4 pixels.
 * Single: a photosite is replaced by the mean of its 3 cell-mates when it is brighter than 2x the brightest cell-mate + 24
 * AND than 2x the brightest of the same position in the 4 same-colour cells at +-4 (rejects real edges crossing a cell);
 * both above black 64 (X96_212).
 * X96_217 pair: this sensor also has stuck PAIRS - both photosites of one column of a cell (the 216 dump of the main
 * camera: (1999,1294/1295), (5677,2336/2337), (6176,3288/3289), (3307,4370/4371); the last one is the blue dot the
 * owner sees in ER / SR). A pair defeats the single test (the other half is a bright cell-mate). A pair candidate =
 * both photosites of the column hot against the +-4 cells, the other column of the cell not. A small real light
 * can look the same in one frame, so a pair is only replaced at a known defect: seeded from the dump, or seen in 3
 * separate shots (a defect sits at the same photosite in every shot; a light does not). Replacement = the other
 * column's two photosites (same colour, same cell).
 * 4-pixel border untouched. JNI: Java_X96Cfa187_g(env, cls, J addr, I w, I h, I rowStrideBytes) -> fixed count. */
#define X217_MAXD 512
static int x217_dx[X217_MAXD], x217_dy[X217_MAXD], x217_ds[X217_MAXD], x217_dlast[X217_MAXD], x217_nd;
static int x217_shot = 1; static long long x217_tlast;
static const int x217_seed[4][2] = {{1998, 1294}, {5676, 2336}, {6176, 3288}, {3306, 4370}};
static void x217_seedinit(void) {
    if (x217_nd) return;
    for (int i = 0; i < 4; i++) { x217_dx[i] = x217_seed[i][0]; x217_dy[i] = x217_seed[i][1]; x217_ds[i] = 99; x217_dlast[i] = 0; }
    x217_nd = 4;
}
/* cell (cx, cy) = top-left of the quad cell; returns the distinct-shot count after noting this shot */
static int x217_note(int cx, int cy) {
    for (int i = 0; i < x217_nd; i++) if (x217_dx[i] == cx && x217_dy[i] == cy) {
        if (x217_dlast[i] != x217_shot) { x217_dlast[i] = x217_shot; if (x217_ds[i] < 99) x217_ds[i]++; }
        return x217_ds[i];
    }
    if (x217_nd < X217_MAXD) { int i = x217_nd++; x217_dx[i] = cx; x217_dy[i] = cy; x217_ds[i] = 1; x217_dlast[i] = x217_shot; return 1; }
    return 0;
}
#ifdef X96_HOSTTEST
void x217_newshot(void) { x217_shot++; }
#endif
int x217_defects(void) { int n = 0; for (int i = 0; i < x217_nd; i++) if (x217_ds[i] >= 3) n++; return n; }
static long long c213_now(void);
int hotq210(unsigned char *base, int w, int h, int rs) {
    if (!base) return -1;
    if (w < 16 || h < 16 || w > 16384 || (w & 1) || (h & 1)) return -2;
    if (rs < 2 * w || (rs & 1)) return -3;
    x217_seedinit();
    long long now = c213_now(); if (x217_tlast && now - x217_tlast > 2500000000LL) x217_shot++; x217_tlast = now;   /* new shot */
    int n = 0;
    for (int y = 4; y < h - 4; y++) {
        u16 *r0 = (u16 *)(base + (u64)y * (u64)rs);
        u16 *rv = (u16 *)(base + (u64)(y ^ 1) * (u64)rs);          /* other row of the same cell */
        u16 *ru = (u16 *)(base + (u64)(y - 4) * (u64)rs), *rd = (u16 *)(base + (u64)(y + 4) * (u64)rs);
        for (int x = 4; x < w - 4; x++) {
            if (r0[x] >= 1000) continue;                              /* X96_215: clipped = real highlight, keep */
            unsigned v = hb(r0[x]);
            if (v <= 2 * hb(r0[x - 4]) + 24) continue;                /* fast reject: same position, cell to the left */
            unsigned o = r0[x - 4], t;
            t = r0[x + 4]; if (t > o) o = t;
            t = ru[x];     if (t > o) o = t;
            t = rd[x];     if (t > o) o = t;
            unsigned lim = 2 * hb(o) + 24;
            if (v <= lim) continue;
            unsigned a = r0[x ^ 1], b = rv[x], c = rv[x ^ 1];
            if (hb(a) <= lim && hb(c) <= lim && v > 2 * hb(a) + 24 && v > 2 * hb(b) + 24 && v > 2 * hb(c) + 24) {
                r0[x] = (u16)((a + b + c + 1) / 3); n++;              /* single */
                continue;
            }
            if (hb(b) > lim && rv[x] < 1000 && hb(a) <= lim && hb(c) <= lim && !(y & 1)) {   /* pair, seen from its top row */
                unsigned ob, t2;                                      /* the pair's own +-4 test for the bottom photosite */
                u16 *rv4u = (u16 *)(base + (u64)((y ^ 1) - 4) * (u64)rs), *rv4d = (u16 *)(base + (u64)((y ^ 1) + 4) * (u64)rs);
                ob = rv[x - 4]; t2 = rv[x + 4]; if (t2 > ob) ob = t2; t2 = rv4u[x]; if (t2 > ob) ob = t2; t2 = rv4d[x]; if (t2 > ob) ob = t2;
                if (hb(b) <= 2 * hb(ob) + 24) continue;
                if (x217_note(x & ~1, y) < 3) continue;               /* not (yet) a known defect */
                r0[x] = (u16)a; rv[x] = (u16)c; n += 2;
            }
        }
    }
    return n;
}
/* X96_217: known defect pairs on frames that are not quad (SR: vivo's remosaic spreads the pair over its Bayer
 * neighbourhood). Window 8x8 around each known defect cell; a photosite is replaced by its same-colour ring (+-4 in x, y
 * and diagonals, mean of the middle 4 of 8) when brighter than 2x the ring + 16 above black. Other cameras / scenes:
 * nothing anomalous there -> untouched. Original code. JNI: Java_X96Cfa187_k(J addr, I w, I h, I rs) -> fixed count. */
int x217_srfix(unsigned char *base, int w, int h, int rs) {
    if (!base) return -1;
    if (w < 64 || h < 64 || w > 16384 || rs < 2 * w || (rs & 1)) return -2;
    x217_seedinit();
    int n = 0;
    for (int i = 0; i < x217_nd; i++) {
        if (x217_ds[i] < 3) continue;
        int cx = x217_dx[i], cy = x217_dy[i];
        if (cx < 12 || cy < 12 || cx > w - 12 || cy > h - 12) continue;
        for (int y = cy - 3; y <= cy + 4; y++) for (int x = cx - 3; x <= cx + 4; x++) {
            u16 *r = (u16 *)(base + (u64)y * (u64)rs);
            if (r[x] >= 1000) continue;
            unsigned q[8]; int k = 0;
            for (int dy = -4; dy <= 4; dy += 4) for (int dx = -4; dx <= 4; dx += 4) {
                if (!dx && !dy) continue;
                q[k++] = ((u16 *)(base + (u64)(y + dy) * (u64)rs))[x + dx];
            }
            for (int a = 1; a < 8; a++) { unsigned t = q[a]; int b = a - 1; while (b >= 0 && q[b] > t) { q[b + 1] = q[b]; b--; } q[b + 1] = t; }
            unsigned ref = (q[2] + q[3] + q[4] + q[5] + 2) >> 2;
            if (hb(r[x]) > 2 * hb(ref) + 16) { r[x] = (u16)ref; n++; }
        }
    }
    return n;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_k(void *env, void *cls, long long addr, int w, int h, int rs) {
    (void)env; (void)cls; return x217_srfix((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, rs);
}
__attribute__((visibility("default"))) int Java_X96Cfa187_g(void *env, void *cls, long long addr, int w, int h, int rs) {
    (void)env; (void)cls; return hotq210((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, rs);
}

/* X96_212: night chroma NR + highlight pink fix on GCam's final 8-bit RGB (InterleavedImageU8), in place. Original code.
 * Ray-style: colour noise is removed, luma is never touched.
 * 1 Y = (77R + 150G + 29B) / 256, U = B - Y, V = R - Y; 4x4 block means at 1/4 resolution (x4 fixed point).
 * 2 low-res U, V smoothed by 5 a-trous passes (3x3 [1 2 1], step 1 / 2 / 4 / 8 / 16 = up to ~124 full-res px), each tap
 *   weighted down by its luma and chroma difference to the centre (edges and real colour borders keep their colour).
 * 3 full resolution, per pixel: u = up(U_denoised) + core(u - up(U_block)), same for v; luma kept exactly (x256 math).
 *   up() = bilinear; core(d) = d * d^2 / (d^2 + T^2), T = 8 * s: the per-pixel colour speckle below T is removed,
 *   fine colour edges above ~3T stay. The result is blended with the input by s = strength / 256.
 * 4 flags & 2: pale magenta highlight (G is the lowest, G >= 200, min(R, B) - G <= 64, |R - B| < 16) -> G pulled up
 *   to min(R, B), full at G >= 232 and |R - B| <= 4: a clipped highlight where R and B both hit the clip and G was
 *   rendered lower (seen on the device: specular tile highlights at 239/232/239). Pinks with G < 200 or R != B untouched.
 * Scratch: mmap / munmap (no libc). JNI: Java_X96Cfa187_c(env, cls, J addr, I w, I h, I xs, I ys, I cs, I strength, I flags)
 * -> pixels changed (>= 0), < 0 on bad args / busy. */
#ifdef X96_HOSTTEST
#include <stdlib.h>
static void *c212_alloc(u64 n) { return calloc(1, n); }
static void c212_free(void *p, u64 n) { (void)n; free(p); }
#else
static long c212_sc6(long nr, long a0, long a1, long a2, long a3, long a4, long a5) {
    register long x8 __asm__("x8") = nr; register long x0 __asm__("x0") = a0; register long x1 __asm__("x1") = a1;
    register long x2 __asm__("x2") = a2; register long x3 __asm__("x3") = a3; register long x4 __asm__("x4") = a4; register long x5 __asm__("x5") = a5;
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc");
    return x0;
}
static void *c212_alloc(u64 n) { long r = c212_sc6(222, 0, (long)n, 3, 0x22, -1, 0); return (r < 0 && r > -4096) ? 0 : (void *)r; }
static void c212_free(void *p, u64 n) { c212_sc6(215, (long)p, (long)n, 0, 0, 0, 0); }
#endif
static int c212_busy;
typedef short s16;
static inline int c212_abs(int v) { return v < 0 ? -v : v; }
static inline int c212_cl(int v) { return v < 0 ? 0 : v > 255 ? 255 : v; }

/* X96_213: shadow magenta drift fix on GCam's final 8-bit RGB, in place. Original code.
 * Owner 23:06: pink/mauve cast on the white marble in every night shot. Near-neutral pixels (saturation < 0.45) in the
 * owner's JPEGs keep the lamp's warm hue when bright but drift to magenta/purple (R and B up against G) as they get
 * darker: the signature of a small additive offset (black level) amplified by GCam's gain. Per image:
 * 1 sample every 3rd pixel; per 8-level luma bin: mean U = B - Y, V = R - Y of near-neutral pixels (x256, exact Y).
 * 2 reference hue from the bright near-neutral pixels (Y 80..191, else 48..191): U/Y, V/Y.
 * 3 drift(bin) = mean - reference * Y for bins below Y 96 with >= 300 samples; kept only in the magenta direction
 *   (dU + dV > 0), each component clamped to -4..+12 levels and to Y/3.
 * 4 table per luma value (linear between bins, fading to 0 at black and at Y 128); every pixel loses drift(Y): U, V
 *   corrected, Y kept exactly. Nothing happens when the image shows no magenta drift.
 * Stats for the log in c213_vals[30..36]: dU@32, dV@32, dU@64, dV@64 (x16 levels), neutral samples, reference samples, on. */
static int c213_vals[48];
static void c213_tint(unsigned char *p, int w, int h, int xs, int ys, int cs) {
    long long su[32], sv[32], sy[32]; int n[32];
    for (int i = 0; i < 32; i++) { su[i] = sv[i] = sy[i] = 0; n[i] = 0; }
    int tot = 0;
    for (int y = 1; y < h; y += 3) {
        unsigned char *r = p + (u64)y * ys + xs;
        for (int x = 1; x < w; x += 3, r += 3 * xs) {
            int R = r[0], G = r[cs], B = r[2 * cs], Y256 = 77 * R + 150 * G + 29 * B, yv = Y256 >> 8;
            if (yv < 6 || yv > 235) continue;
            int mx = R > G ? R : G; if (B > mx) mx = B;
            int mn = R < G ? R : G; if (B < mn) mn = B;
            if ((mx - mn) * 100 >= 45 * yv) continue;
            int b = yv >> 3; su[b] += 256 * B - Y256; sv[b] += 256 * R - Y256; sy[b] += Y256; n[b]++; tot++;
        }
    }
    for (int i = 30; i < 37; i++) c213_vals[i] = 0;
    c213_vals[34] = tot;
    long long ru = 0, rv = 0, ry = 0; int rn = 0;
    for (int b = 10; b < 24; b++) { ru += su[b]; rv += sv[b]; ry += sy[b]; rn += n[b]; }
    if (rn < 400) { ru = rv = ry = 0; rn = 0; for (int b = 6; b < 24; b++) { ru += su[b]; rv += sv[b]; ry += sy[b]; rn += n[b]; } }
    c213_vals[35] = rn;
    if (rn < 400 || ry <= 0) return;
    /* drift per bin, x256 levels; bin centre luma in x256 */
    int du[12], dv[12], ok[12], any = 0;
    for (int b = 0; b < 12; b++) {
        ok[b] = 0; du[b] = dv[b] = 0;
        if (n[b] < 300) continue;
        long long my = sy[b] / n[b];                                   /* x256 */
        long long eu = su[b] / n[b] - ru * my / ry, ev = sv[b] / n[b] - rv * my / ry;
        if (eu + ev <= 0) { ok[b] = 1; continue; }                     /* no magenta drift here */
        long long cap = my / 3;
        if (eu > 12 * 256) eu = 12 * 256;
        if (eu < -4 * 256) eu = -4 * 256;
        if (ev > 12 * 256) ev = 12 * 256;
        if (ev < -4 * 256) ev = -4 * 256;
        if (eu > cap) eu = cap;
        if (eu < -cap) eu = -cap;
        if (ev > cap) ev = cap;
        if (ev < -cap) ev = -cap;
        du[b] = (int)eu; dv[b] = (int)ev; ok[b] = 1; any = 1;
    }
    if (!any) return;
    /* table: value at bin centre c_b = 8b + 4; linear between valid centres; 0 at luma 0; fade to 0 at 128 */
    int tu[256], tv[256], cx[14], cu[14], cvv[14], m = 0;
    cx[m] = 0; cu[m] = 0; cvv[m] = 0; m++;
    for (int b = 0; b < 12; b++) if (ok[b]) { cx[m] = 8 * b + 4; cu[m] = du[b]; cvv[m] = dv[b]; m++; }
    cx[m] = 128; cu[m] = 0; cvv[m] = 0; m++;
    for (int v = 0; v < 256; v++) {
        tu[v] = tv[v] = 0;
        if (v >= 128) continue;
        int k = 0; while (k + 1 < m && cx[k + 1] < v) k++;
        if (k + 1 >= m) continue;
        int x0 = cx[k], x1 = cx[k + 1], span = x1 - x0 > 0 ? x1 - x0 : 1, f = v - x0;
        tu[v] = (cu[k] * (span - f) + cu[k + 1] * f) / span; tv[v] = (cvv[k] * (span - f) + cvv[k + 1] * f) / span;
    }
    c213_vals[30] = tu[32] / 16; c213_vals[31] = tv[32] / 16; c213_vals[32] = tu[64] / 16; c213_vals[33] = tv[64] / 16; c213_vals[36] = 1;
    for (int y = 0; y < h; y++) {
        unsigned char *r = p + (u64)y * ys;
        for (int x = 0; x < w; x++, r += xs) {
            int R = r[0], G = r[cs], B = r[2 * cs], yv = (77 * R + 150 * G + 29 * B) >> 8;
            int cu2 = tu[yv], cv2 = tv[yv];
            if (!(cu2 | cv2)) continue;
            int R2 = 256 * R - cv2, B2 = 256 * B - cu2, G2 = 256 * G + (77 * cv2 + 29 * cu2) / 150;
            r[0] = (unsigned char)c212_cl((R2 + 128) >> 8); r[cs] = (unsigned char)c212_cl((G2 + 128) >> 8); r[2 * cs] = (unsigned char)c212_cl((B2 + 128) >> 8);
        }
    }
}
int c212_run(unsigned char *p, int w, int h, int xs, int ys, int cs, int strength, int flags) {
    if (!p) return -1;
    if (w < 64 || h < 64 || w > 16384 || h > 16384) return -2;
    if (cs < 1 || xs < 3 * cs || ys < w * xs) return -3;
    if (strength < 0) strength = 0;
    if (strength > 256) strength = 256;
    int shadow = flags & 8;                                              /* X96_215 */
    int do_nr = (flags & 1) && (strength > 0 || shadow), do_hl = flags & 2;
    if (flags & 4) c213_tint(p, w, h, xs, ys, cs);                       /* X96_213: before chroma NR */
    if (!do_nr && !do_hl) return 0;
    int lw = w / 4, lh = h / 4; u64 ln = (u64)lw * lh;
    u64 bytes = do_nr ? ln * 2 * 7 + (u64)lw * 4 * 4 + 1024 * 2 : 0;
    s16 *Y = 0, *U = 0, *V = 0, *U2 = 0, *V2 = 0, *OU = 0, *OV = 0, *lut = 0; int *rU = 0, *rV = 0, *rOU = 0, *rOV = 0; void *mem0 = 0;
    if (do_nr) {
        if (__atomic_exchange_n(&c212_busy, 1, __ATOMIC_ACQUIRE)) return -9;
        s16 *mem = (s16 *)c212_alloc(bytes); mem0 = mem;
        if (!mem) { __atomic_store_n(&c212_busy, 0, __ATOMIC_RELEASE); return -8; }
        Y = mem; U = Y + ln; V = U + ln; U2 = V + ln; V2 = U2 + ln; OU = V2 + ln; OV = OU + ln;
        rU = (int *)(OV + ln); rV = rU + lw; rOU = rV + lw; rOV = rOU + lw; lut = (s16 *)(rOV + lw);
        /* 1: 4x4 means, x4 fixed point */
        for (int ly = 0; ly < lh; ly++) for (int lx = 0; lx < lw; lx++) {
            int sy = 0, su = 0, sv = 0;
            for (int j = 0; j < 4; j++) {
                unsigned char *r = p + (u64)(4 * ly + j) * ys + (u64)(4 * lx) * xs;
                for (int i = 0; i < 4; i++, r += xs) {
                    int R = r[0], G = r[cs], B = r[2 * cs], y = (77 * R + 150 * G + 29 * B + 128) >> 8;
                    sy += y; su += B - y; sv += R - y;
                }
            }
            u64 o = (u64)ly * lw + lx; Y[o] = (s16)(sy >> 2); U[o] = (s16)(su >> 2); V[o] = (s16)(sv >> 2);
        }
        for (u64 i = 0; i < ln; i++) { OU[i] = U[i]; OV[i] = V[i]; }
        /* noise floor of the low-res planes: median |difference| of horizontal neighbours (robust to edges) */
        int sigY = 0, sigC = 0;
        {
            unsigned hy[256], hc[256]; u64 cnt = 0;
            for (int i = 0; i < 256; i++) { hy[i] = 0; hc[i] = 0; }
            for (int ly = 0; ly < lh; ly += 2) for (int lx = 0; lx + 1 < lw; lx += 2) {
                u64 o = (u64)ly * lw + lx; int d = c212_abs(Y[o + 1] - Y[o]), e = c212_abs(U[o + 1] - U[o]) + c212_abs(V[o + 1] - V[o]);
                hy[d > 255 ? 255 : d]++; hc[e > 255 ? 255 : e]++; cnt++;
            }
            u64 acc = 0; for (int i = 0; i < 256; i++) { acc += hy[i]; if (2 * acc >= cnt) { sigY = i; break; } }
            acc = 0; for (int i = 0; i < 256; i++) { acc += hc[i]; if (2 * acc >= cnt) { sigC = i; break; } }
        }
        /* 2: five a-trous edge-aware passes (3x3 [1 2 1], step 1 / 2 / 4 / 8 / 16 low-res px, ~124 full-res px reach),
         * ping-pong U,V <-> U2,V2; the result ends in U2,V2 and is swapped into U,V.
         * A tap counts less the more its luma / chroma differs from the centre, zero at sY / sC (x4 units):
         * sY = max(3 * noise, 6 + Y/8) <= 64: relative to the local brightness, so dark scenes keep their low-contrast
         * object borders; sC = max(4 * noise, 24 + (|U| + |V|) / 2) in 32..160: blotches are smoothed, colour borders kept. */
        static const int bk[3] = {1, 2, 1};
        int nY = 3 * sigY, nC = 4 * sigC;
        s16 *srcU = U, *srcV = V, *dstU = U2, *dstV = V2;
        for (int pass = 0, step = 1; pass < 5; pass++, step *= 2) {
            for (int ly = 0; ly < lh; ly++) {
                int yy[3]; for (int j = 0; j < 3; j++) { int t = ly + (j - 1) * step; yy[j] = t < 0 ? 0 : t >= lh ? lh - 1 : t; }
                for (int lx = 0; lx < lw; lx++) {
                    u64 o = (u64)ly * lw + lx; int y0 = Y[o], u0 = srcU[o], v0 = srcV[o];
                    int sY = 6 + (y0 > 0 ? y0 : 0) / 8; if (sY < nY) sY = nY; if (sY > 64) sY = 64;
                    int sC = 24 + (c212_abs(u0) + c212_abs(v0)) / 2; if (sC < nC) sC = nC; if (sC < 32) sC = 32; if (sC > 160) sC = 160;
                    int xx[3]; for (int i = 0; i < 3; i++) { int t = lx + (i - 1) * step; xx[i] = t < 0 ? 0 : t >= lw ? lw - 1 : t; }
                    int ws = 0, au = 0, av = 0;
                    for (int j = 0; j < 3; j++) {
                        u64 rowq = (u64)yy[j] * lw;
                        for (int i = 0; i < 3; i++) {
                            u64 q = rowq + xx[i];
                            int dy = c212_abs(Y[q] - y0), dc = c212_abs(srcU[q] - u0) + c212_abs(srcV[q] - v0);
                            if (dy >= sY || dc >= sC) continue;
                            int wt = (bk[j] * bk[i] * (sY - dy) * (sC - dc)) >> 4;
                            ws += wt; au += wt * srcU[q]; av += wt * srcV[q];
                        }
                    }
                    dstU[o] = (s16)(ws ? (au + (au >= 0 ? ws / 2 : -ws / 2)) / ws : u0);
                    dstV[o] = (s16)(ws ? (av + (av >= 0 ? ws / 2 : -ws / 2)) / ws : v0);
                }
            }
            s16 *t = srcU; srcU = dstU; dstU = t; t = srcV; srcV = dstV; dstV = t;
        }
        U = srcU; V = srcV;
        /* coring gain LUT, Q8: k^2 / (k^2 + T^2) for |detail| = k (8-bit), T = 8 * s */
        { int T = shadow ? 8 : 8 * strength / 256; for (int k = 0; k < 1024; k++) lut[k] = (s16)(T ? (256 * k * k) / (k * k + T * T) : 256); }
    }
    /* 3 + 4: full resolution, exact luma: all colour math in x256 (Y256 = 77R + 150G + 29B is kept bit for bit,
     * G' = G - (77 dR + 29 dB) / 150). Per row the low-res planes are interpolated in y once (x8), per pixel in x. */
    int n = 0;
    for (int y = 0; y < h; y++) {
        unsigned char *r = p + (u64)y * ys;
        if (do_nr) {
            int ty = 2 * y - 3, iy = ty >> 3, fy = ty & 7;             /* low-res centre of cell k at full y = 4k + 1.5 */
            if (iy < 0) { iy = 0; fy = 0; }
            if (iy >= lh - 1) { iy = lh - 2; fy = 8; }
            u64 o0 = (u64)iy * lw, o1 = o0 + lw;
            for (int lx = 0; lx < lw; lx++) {
                rU[lx] = U[o0 + lx] * (8 - fy) + U[o1 + lx] * fy;  rV[lx] = V[o0 + lx] * (8 - fy) + V[o1 + lx] * fy;
                rOU[lx] = OU[o0 + lx] * (8 - fy) + OU[o1 + lx] * fy; rOV[lx] = OV[o0 + lx] * (8 - fy) + OV[o1 + lx] * fy;
            }
        }
        for (int x = 0; x < w; x++, r += xs) {
            int R = r[0], G = r[cs], B = r[2 * cs], R0 = R, G0 = G, B0 = B;
            if (do_nr) {
                int tx = 2 * x - 3, ix = tx >> 3, fx = tx & 7;
                if (ix < 0) { ix = 0; fx = 0; }
                if (ix >= lw - 1) { ix = lw - 2; fx = 8; }
                int gx = 8 - fx;
                int du = rU[ix] * gx + rU[ix + 1] * fx, dv = rV[ix] * gx + rV[ix + 1] * fx;        /* x4 * 64 = x256 */
                int bu = rOU[ix] * gx + rOU[ix + 1] * fx, bv = rOV[ix] * gx + rOV[ix + 1] * fx;
                int Y256 = 77 * R + 150 * G + 29 * B, u = 256 * B - Y256, v = 256 * R - Y256;   /* x256 */
                int eu = u - bu, ev = v - bv, ku = c212_abs(eu) >> 8, kv = c212_abs(ev) >> 8;
                int nu = du + ((eu * lut[ku > 1023 ? 1023 : ku]) >> 8), nv = dv + ((ev * lut[kv > 1023 ? 1023 : kv]) >> 8);
                int sp = strength;
                if (shadow) {          /* X96_215: deep shadows get full chroma NR whatever the scene ISO; near-black loses colour */
                    int ds = Y256 <= 24 * 256 ? 256 : Y256 >= 64 * 256 ? 0 : (64 * 256 - Y256) / 40;
                    if (ds > sp) sp = ds;
                    if (Y256 < 12 * 256) { nu = nu * Y256 / (12 * 256); nv = nv * Y256 / (12 * 256); }
                }
                int dU = ((nu - u) * sp) >> 8, dV = ((nv - v) * sp) >> 8;            /* x256 */
                if (dU | dV) {
                    int R2 = 256 * R + dV, B2 = 256 * B + dU, G2 = 256 * G - (77 * dV + 29 * dU) / 150;
                    R = c212_cl((R2 + 128) >> 8); G = c212_cl((G2 + 128) >> 8); B = c212_cl((B2 + 128) >> 8);
                }
            }
            if (do_hl && G >= 200 && G < R && G < B) {
                int m = R < B ? R : B, t = m - G, rb = c212_abs(R - B);
                if (t <= 64 && rb < 16) {
                    int wgt = G >= 232 ? 256 : (G - 200) * 256 / 32;          /* brightness ramp */
                    if (rb > 4) wgt = wgt * (16 - rb) / 12;                    /* R ~ B: both channels clipped */
                    G += (t * wgt + 128) >> 8;
                }
            }
            if (R != R0 || G != G0 || B != B0) { r[0] = (unsigned char)R; r[cs] = (unsigned char)G; r[2 * cs] = (unsigned char)B; n++; }
        }
    }
    if (do_nr) { c212_free(mem0, bytes); __atomic_store_n(&c212_busy, 0, __ATOMIC_RELEASE); }
    return n;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_c(void *env, void *cls, long long addr, int w, int h, int xs, int ys, int cs, int strength, int flags) {
    (void)env; (void)cls; return c212_run((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, xs, ys, cs, strength, flags);
}

/* X96_213: RAW probe for the night colour cast and the main blue dot (diagnostic, read-only). Original code.
 * On a RAW16 10-bit frame (quad = 1: quad Bayer, colour from ((y>>1)&1, (x>>1)&1); 0: Bayer, (y&1, x&1)):
 * vals[2..5]  per colour phase (0 R, 1 Gr, 2 Gb, 3 B by position) mean x10 over the darkest 2 % of 64x64 blocks
 *             (by their G mean): in a truly dark block every channel should sit at the same black level (64);
 * vals[6..9]  per phase 0.5th percentile of all pixels;  vals[10] dark blocks used;
 * vals[11..22] top 3 isolated outliers: x, y, value, brightest same-colour neighbour at +-4 (quad) / +-2 (Bayer).
 * Rate-limited to one probe per 1.5 s (CLOCK_MONOTONIC). Java_X96Cfa187_p(J addr, I w, I h, I rs, I quad) -> 1 done,
 * 0 skipped (rate), < 0 bad args. Java_X96Cfa187_d(I i) -> vals[i]. */
#ifdef X96_HOSTTEST
static long long c213_now(void) { static long long t; t += 2000000000LL; return t; }
#else
static long long c213_now(void) {
    long ts[2] = {0, 0}; c212_sc6(113, 1, (long)ts, 0, 0, 0, 0); return (long long)ts[0] * 1000000000LL + ts[1];
}
#endif
static long long c213_last;
static unsigned c213_hist[4][1024];
int c213_probe(unsigned char *base, int w, int h, int rs, int quad) {
    if (!base) return -1;
    if (w < 256 || h < 256 || w > 16384 || h > 16384 || (w & 3) || (h & 3)) return -2;
    if (rs < 2 * w || (rs & 1)) return -3;
    long long now = c213_now();
    if (c213_last && now - c213_last < 1500000000LL) return 0;
    c213_last = now;
    for (int i = 0; i < 30; i++) c213_vals[i] = 0;
    c213_vals[0] = 1; c213_vals[1] = quad;
    for (int c = 0; c < 4; c++) for (int v = 0; v < 1024; v++) c213_hist[c][v] = 0;
    /* block means: 64x64 blocks, sums per phase */
    int bw = w / 64, bh = h / 64, nb = bw * bh;
    /* pass 1: G mean per block -> threshold at the 2nd percentile (histogram of block G means, 0..1023) */
    unsigned bhist[1024]; for (int i = 0; i < 1024; i++) bhist[i] = 0;
    for (int by = 0; by < bh; by++) for (int bx = 0; bx < bw; bx++) {
        unsigned sg = 0, cnt = 0;
        for (int y = by * 64; y < by * 64 + 64; y += 2) {
            u16 *r = (u16 *)(base + (u64)y * rs);
            for (int x = bx * 64; x < bx * 64 + 64; x += 2) {
                int ph = quad ? (((y >> 1) & 1) << 1 | ((x >> 1) & 1)) : ((y & 1) << 1 | (x & 1));
                unsigned v = r[x] > 1023 ? 1023 : r[x];
                if (ph == 1 || ph == 2) { sg += v; cnt++; }
            }
        }
        unsigned m = cnt ? sg / cnt : 0; bhist[m > 1023 ? 1023 : m]++;
    }
    int lim = 0; { unsigned acc = 0, want = (unsigned)nb / 50 + 1; for (int i = 0; i < 1024; i++) { acc += bhist[i]; if (acc >= want) { lim = i; break; } } }
    unsigned long long ssum[4] = {0, 0, 0, 0}, scnt[4] = {0, 0, 0, 0}; int used = 0;
    for (int by = 0; by < bh; by++) for (int bx = 0; bx < bw; bx++) {
        unsigned long long bs[4] = {0, 0, 0, 0}, bc[4] = {0, 0, 0, 0};
        for (int y = by * 64; y < by * 64 + 64; y++) {
            u16 *r = (u16 *)(base + (u64)y * rs);
            for (int x = bx * 64; x < bx * 64 + 64; x++) {
                int ph = quad ? (((y >> 1) & 1) << 1 | ((x >> 1) & 1)) : ((y & 1) << 1 | (x & 1));
                unsigned v = r[x] > 1023 ? 1023 : r[x]; bs[ph] += v; bc[ph]++;
            }
        }
        unsigned g = (unsigned)((bs[1] + bs[2]) / (bc[1] + bc[2]));
        if ((int)g <= lim) { for (int c = 0; c < 4; c++) { ssum[c] += bs[c]; scnt[c] += bc[c]; } used++; }
    }
    for (int c = 0; c < 4; c++) c213_vals[2 + c] = scnt[c] ? (int)(ssum[c] * 10 / scnt[c]) : 0;
    c213_vals[10] = used;
    /* percentiles + outliers */
    int d = quad ? 4 : 2, top[3][4]; long long tsc[3] = {0, 0, 0};
    for (int i = 0; i < 3; i++) top[i][0] = top[i][1] = top[i][2] = top[i][3] = 0;
    for (int y = 0; y < h; y++) {
        u16 *r0 = (u16 *)(base + (u64)y * rs);
        u16 *ru = y >= d ? (u16 *)(base + (u64)(y - d) * rs) : 0, *rd = y + d < h ? (u16 *)(base + (u64)(y + d) * rs) : 0;
        for (int x = 0; x < w; x++) {
            int ph = quad ? (((y >> 1) & 1) << 1 | ((x >> 1) & 1)) : ((y & 1) << 1 | (x & 1));
            unsigned v = r0[x] > 1023 ? 1023 : r0[x]; c213_hist[ph][v]++;
            if (!ru || !rd || x < d || x + d >= w || v < 96) continue;
            unsigned o = r0[x - d], t = r0[x + d]; if (t > o) o = t; t = ru[x]; if (t > o) o = t; t = rd[x]; if (t > o) o = t;
            if (o > 400 || v <= o + 24) continue;
            long long sc = (long long)v - o;
            if (sc > tsc[2]) {
                int k = 2; while (k > 0 && sc > tsc[k - 1]) { tsc[k] = tsc[k - 1]; for (int j = 0; j < 4; j++) top[k][j] = top[k - 1][j]; k--; }
                tsc[k] = sc; top[k][0] = x; top[k][1] = y; top[k][2] = (int)v; top[k][3] = (int)o;
            }
        }
    }
    for (int c = 0; c < 4; c++) {
        unsigned long long tot = 0, acc = 0; for (int v = 0; v < 1024; v++) tot += c213_hist[c][v];
        for (int v = 0; v < 1024; v++) { acc += c213_hist[c][v]; if (acc * 200 >= tot) { c213_vals[6 + c] = v; break; } }
    }
    for (int i = 0; i < 3; i++) for (int j = 0; j < 4; j++) c213_vals[11 + 4 * i + j] = top[i][j];
    return 1;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_p(void *env, void *cls, long long addr, int w, int h, int rs, int quad) {
    (void)env; (void)cls; return c213_probe((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, rs, quad);
}
__attribute__((visibility("default"))) int Java_X96Cfa187_d(void *env, void *cls, int i) {
    (void)env; (void)cls; return (i >= 0 && i < 48) ? c213_vals[i] : 0;
}

/* X96_215: zero columns at the right edge of a RAW16 frame (tele: 8160 real columns in an 8192-wide buffer -> a black strip
 * in every tele GR JPEG). Detects the first column from which 64 sampled rows are all 0 (4..256 columns, multiple of 4)
 * and fills it with the column 4k to the left (same quad / Bayer colour). Original code.
 * X96_216: also zero rows at the bottom (main: 8160 x 6128 real in 8192 x 6144 -> black strips on ER / SR / main GR):
 * 4..64 all-zero rows, multiple of 4, filled with the row 4k above.
 * Java_X96Cfa187_e(J addr, I w, I h, I rs) -> columns + 512 x rows filled (0 = nothing), + 65536 when the caller should
 * log (once / 2 s). */
static long long c215_last;
int c215_edge(unsigned char *base, int w, int h, int rs) {
    if (!base || w < 256 || h < 256 || w > 16384 || h > 16384 || rs < 2 * w) return -1;
    int vw = w;
    for (int x = w - 1; x >= w - 256; x--) {
        int zero = 1;
        for (int k = 0; k < 64 && zero; k++) { u16 *r = (u16 *)(base + (u64)(k * (h / 64)) * rs); if (r[x]) zero = 0; }
        if (!zero) break;
        vw = x;
    }
    int n = w - vw;
    if (n < 4 || (vw & 3)) n = 0;
    if (n) for (int y = 0; y < h; y++) {
        u16 *r = (u16 *)(base + (u64)y * rs);
        for (int x = vw; x < w; x++) r[x] = r[vw - 4 + ((x - vw) & 3)];
    }
    int vh = h;                                                                   /* X96_216: zero bottom rows */
    for (int y = h - 1; y >= h - 64; y--) {
        u16 *r = (u16 *)(base + (u64)y * rs); int zero = 1;
        for (int x = 0; x < w && zero; x++) if (r[x]) zero = 0;
        if (!zero) break;
        vh = y;
    }
    int m = h - vh;
    if (m < 4 || (vh & 3)) m = 0;
    if (m) for (int y = vh; y < h; y++) {
        u16 *d = (u16 *)(base + (u64)y * rs), *s = (u16 *)(base + (u64)(vh - 4 + ((y - vh) & 3)) * rs);
        for (int x = 0; x < w; x++) d[x] = s[x];
    }
    if (!n && !m) return 0;
    long long now = c213_now(); int lg = (!c215_last || now - c215_last > 2000000000LL); if (lg) c215_last = now;
    return n + 512 * m + (lg ? 65536 : 0);
}
__attribute__((visibility("default"))) int Java_X96Cfa187_e(void *env, void *cls, long long addr, int w, int h, int rs) {
    (void)env; (void)cls; return c215_edge((unsigned char *)(__UINTPTR_TYPE__)addr, w, h, rs);
}
