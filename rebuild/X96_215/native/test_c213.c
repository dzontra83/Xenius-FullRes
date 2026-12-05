/* Host test for X96_213: shadow magenta drift fix (c212 flag 4) and the RAW probe (c213_probe). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int c212_run(unsigned char *p, int w, int h, int xs, int ys, int cs, int strength, int flags);
int c213_probe(unsigned char *base, int w, int h, int rs, int quad);
int Java_X96Cfa187_d(void *env, void *cls, int i);
static unsigned char cl(double v) { return v < 0 ? 0 : v > 255 ? 255 : (unsigned char)(v + 0.5); }
int main(void) {
    int W = 4096, H = 3072; unsigned char *p = malloc((size_t)W * H * 3), *o = malloc((size_t)W * H * 3);
    /* warm wall, luma ramp 10..200 left to right; below luma 96 an extra magenta pedestal (R +4, B +6, G -2, faded) */
    srand(2);
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
        double Y = 10 + 190.0 * x / W, R = Y * 1.13, G = Y * 0.98, B = Y * 0.80;
        double f = Y < 96 ? (96 - Y) / 86 : 0; if (f > 1) f = 1;
        R += 4 * f; B += 6 * f; G -= 2 * f;
        unsigned char *q = p + ((size_t)y * W + x) * 3; q[0] = cl(R + rand() % 3 - 1); q[1] = cl(G + rand() % 3 - 1); q[2] = cl(B + rand() % 3 - 1);
        if (y > 2800 && x < 300) { q[0] = 200; q[1] = 40; q[2] = 40; }          /* a saturated red object: not neutral */
    }
    for (size_t i = 0; i < (size_t)W * H * 3; i++) o[i] = p[i];
    c212_run(p, W, H, 3, W * 3, 1, 0, 4);
    printf("tint log: dU32 %.1f dV32 %.1f dU64 %.1f dV64 %.1f n %d ref %d on %d\n", Java_X96Cfa187_d(0, 0, 30) / 16.0, Java_X96Cfa187_d(0, 0, 31) / 16.0,
           Java_X96Cfa187_d(0, 0, 32) / 16.0, Java_X96Cfa187_d(0, 0, 33) / 16.0, Java_X96Cfa187_d(0, 0, 34), Java_X96Cfa187_d(0, 0, 35), Java_X96Cfa187_d(0, 0, 36));
    /* hue at luma ~30 vs the reference hue at luma ~150, before / after: (B-G)/Y and (R-G)/Y */
    double e0 = 0, e1 = 0, dy = 0; int k = 0;
    for (int x = (int)((30 - 10) * W / 190.0) - 20; x < (int)((30 - 10) * W / 190.0) + 20; x++) for (int y = 100; y < 2700; y += 7) {
        unsigned char *a = o + ((size_t)y * W + x) * 3, *b = p + ((size_t)y * W + x) * 3;
        double ya = (77 * a[0] + 150 * a[1] + 29 * a[2]) / 256.0, yb = (77 * b[0] + 150 * b[1] + 29 * b[2]) / 256.0;
        double ref_bg = (0.80 - 0.98), ref_rg = (1.13 - 0.98);
        e0 += fabs((a[2] - a[1]) / ya - ref_bg) + fabs((a[0] - a[1]) / ya - ref_rg); e1 += fabs((b[2] - b[1]) / yb - ref_bg) + fabs((b[0] - b[1]) / yb - ref_rg);
        dy += fabs(ya - yb); k++;
    }
    printf("hue error at luma 30: %.3f -> %.3f, mean luma change %.2f\n", e0 / k, e1 / k, dy / k);
    if (!(e1 < e0 / 2)) { puts("FAIL: drift not removed"); return 1; }
    if (dy / k > 0.6) { puts("FAIL: luma changed"); return 2; }
    unsigned char *b = p + ((size_t)200 * W + 3800) * 3, *a = o + ((size_t)200 * W + 3800) * 3;
    if (b[0] != a[0] || b[1] != a[1] || b[2] != a[2]) { puts("FAIL: bright pixel touched"); return 3; }
    /* no drift image: nothing applied */
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { double Y = 10 + 190.0 * x / W; unsigned char *q = p + ((size_t)y * W + x) * 3; q[0] = cl(Y * 1.13); q[1] = cl(Y * 0.98); q[2] = cl(Y * 0.80); }
    for (size_t i = 0; i < (size_t)W * H * 3; i++) o[i] = p[i];
    c212_run(p, W, H, 3, W * 3, 1, 0, 4);
    size_t ch = 0; for (size_t i = 0; i < (size_t)W * H * 3; i++) ch += p[i] != o[i];
    printf("no-drift image: applied %d, bytes changed %zu\n", Java_X96Cfa187_d(0, 0, 36), ch);
    if (ch > (size_t)W * H / 100) { puts("FAIL: no-drift image changed"); return 4; }
    /* RAW probe: quad 8160x6128, black R 64, Gr 63, Gb 63, B 66 in a dark half; a hot 2x2 blue cell cluster */
    int w = 8160, h = 6128, rs = 16384; unsigned short *r = malloc((size_t)rs * h); size_t S = rs / 2;
    int bl[4] = {64, 63, 63, 66};
    for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) {
        int ph = (((y >> 1) & 1) << 1) | ((x >> 1) & 1); int v = bl[ph] + rand() % 5 - 2 + (x > 4000 ? 300 : 0);
        r[y * S + x] = (unsigned short)v;
    }
    r[2001 * S + 1003] = 400; r[2001 * S + 1002] = 380;                 /* blue cell (y>>1 odd, x>>1 odd): 2 hot photosites */
    int rc = c213_probe((unsigned char *)r, w, h, rs, 1);
    printf("probe rc %d dark x10: %d %d %d %d p0.5: %d %d %d %d blocks %d top: (%d,%d,%d,%d)\n", rc, Java_X96Cfa187_d(0, 0, 2), Java_X96Cfa187_d(0, 0, 3), Java_X96Cfa187_d(0, 0, 4), Java_X96Cfa187_d(0, 0, 5),
           Java_X96Cfa187_d(0, 0, 6), Java_X96Cfa187_d(0, 0, 7), Java_X96Cfa187_d(0, 0, 8), Java_X96Cfa187_d(0, 0, 9), Java_X96Cfa187_d(0, 0, 10),
           Java_X96Cfa187_d(0, 0, 11), Java_X96Cfa187_d(0, 0, 12), Java_X96Cfa187_d(0, 0, 13), Java_X96Cfa187_d(0, 0, 14));
    if (rc != 1 || abs(Java_X96Cfa187_d(0, 0, 2) - 640) > 3 || abs(Java_X96Cfa187_d(0, 0, 3) - 630) > 3 || abs(Java_X96Cfa187_d(0, 0, 5) - 660) > 3) { puts("FAIL: dark levels"); return 5; }
    if (Java_X96Cfa187_d(0, 0, 11) != 1003 || Java_X96Cfa187_d(0, 0, 12) != 2001) { puts("FAIL: outlier position"); return 6; }
    if (c213_probe(0, w, h, rs, 1) != -1 || c213_probe((unsigned char *)r, w, h, 100, 1) != -3) return 7;
    puts("c213 host test PASS");
    return 0;
}
