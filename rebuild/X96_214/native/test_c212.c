/* Host test for c212 (X96_212 chroma NR + highlight pink fix) on a synthetic 8192x6144 RGB frame. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
int c212_run(unsigned char *p, int w, int h, int xs, int ys, int cs, int strength, int flags);
static int W = 8192, H = 6144;
static float *gU, *gV;                              /* random chroma field on a 24 px grid -> blotches of ~24-48 px */
#define GS 24
static double lerpg(float *g, int gw, double x, double y) {
    int ix = (int)(x / GS), iy = (int)(y / GS); double fx = x / GS - ix, fy = y / GS - iy;
    float *a = g + (size_t)iy * gw + ix;
    return (a[0] * (1 - fx) + a[1] * fx) * (1 - fy) + (a[gw] * (1 - fx) + a[gw + 1] * fx) * fy;
}
static unsigned char cl(double v) { return v < 0 ? 0 : v > 255 ? 255 : (unsigned char)(v + 0.5); }
int main(void) {
    unsigned char *p = malloc((size_t)W * H * 3), *o = malloc((size_t)W * H * 3);
    srand(11);
    int gw = W / GS + 2, gh = H / GS + 2; gU = malloc(sizeof(float) * gw * gh); gV = malloc(sizeof(float) * gw * gh);
    for (int i = 0; i < gw * gh; i++) { gU[i] = (rand() % 2001 - 1000) / 333.0f; gV[i] = (rand() % 2001 - 1000) / 333.0f;   /* +-3: measured night JPEG blotches are ~1-2 */ }
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
        double Y = 30, U = 0, V = 0;
        if (x >= 3000 && x < 4000 && y >= 2000 && y < 3000) { Y = 120; U = -60; V = 70; }      /* orange object */
        if (x >= 5000 && x < 5400 && y >= 1000 && y < 1400) { Y = 236; U = 6; V = 8; }          /* pink highlight */
        if (x >= 5600 && x < 6000 && y >= 1000 && y < 1400) { Y = 196; U = 12; V = 42; }        /* real pastel pink */
        if (x >= 6200 && x < 6600 && y >= 1000 && y < 1400) { Y = 250; U = 0; V = 0; }          /* white */
        int bg = !(Y > 30);
        if (bg && x >= 6800) { U += 25.0 * (x - 6800) / 1392; V -= 20.0 * (y - 3000) / 3144; }       /* real colour gradient */
        else if (bg) { U += lerpg(gU, gw, x, y); V += lerpg(gV, gw, x, y); U += (rand() % 5) - 2; V += (rand() % 5) - 2; }
        Y += (rand() % 3) - 1;
        double R = Y + V, B = Y + U, G = (256 * Y - 77 * R - 29 * B) / 150;
        unsigned char *q = p + ((size_t)y * W + x) * 3; q[0] = cl(R); q[1] = cl(G); q[2] = cl(B);
    }
    for (size_t i = 0; i < (size_t)W * H * 3; i++) o[i] = p[i];
    clock_t c = clock(); int n = c212_run(p, W, H, 3, W * 3, 1, 256, 3); double ms = 1000.0 * (clock() - c) / CLOCKS_PER_SEC;
    if (n <= 0) { printf("c212 failed %d\n", n); return 1; }
    /* background chroma error vs flat: std of U,V over a dark region before / after */
    double s0 = 0, s1 = 0, dYmax = 0; long k = 0;
    for (int y = 4000; y < 5000; y += 3) for (int x = 1000; x < 2500; x += 3) {
        unsigned char *a = o + ((size_t)y * W + x) * 3, *b = p + ((size_t)y * W + x) * 3;
        double ya = (77 * a[0] + 150 * a[1] + 29 * a[2]) / 256.0, yb = (77 * b[0] + 150 * b[1] + 29 * b[2]) / 256.0;
        double ua = a[2] - ya, va = a[0] - ya, ub = b[2] - yb, vb = b[0] - yb;
        s0 += ua * ua + va * va; s1 += ub * ub + vb * vb; k++;
        if (fabs(ya - yb) > dYmax) dYmax = fabs(ya - yb);
    }
    s0 = sqrt(s0 / k); s1 = sqrt(s1 / k);
    printf("dark chroma rms %.2f -> %.2f, max luma change %.2f\n", s0, s1, dYmax);
    if (!(s1 < s0 / 2.0)) { puts("FAIL: chroma noise not reduced 2x"); return 2; }
    if (dYmax > 1.6) { puts("FAIL: luma changed"); return 3; }
    /* real gradient region: colour must stay */
    { double e = 0; long m = 0;
      for (int y = 3500; y < 6000; y += 9) for (int x = 6900; x < 8100; x += 9) {
        unsigned char *a = o + ((size_t)y * W + x) * 3, *b = p + ((size_t)y * W + x) * 3;
        e += (b[0] - a[0]) * (b[0] - a[0]) + (b[2] - a[2]) * (b[2] - a[2]); m++; }
      e = sqrt(e / m); printf("gradient colour rms change %.2f\n", e); if (e > 1.5) { puts("FAIL: gradient changed"); return 10; } }
    /* orange object interior (away from edges) keeps its colour; edge pixels just inside keep colour too */
    double du = 0, dv = 0; k = 0;
    for (int y = 2010; y < 2990; y += 7) for (int x = 3004; x < 3996; x += 7) {
        unsigned char *a = o + ((size_t)y * W + x) * 3, *b = p + ((size_t)y * W + x) * 3;
        du += (b[2] - a[2]); dv += (b[0] - a[0]); k++;
    }
    du /= k; dv /= k; printf("object colour shift B %.2f R %.2f\n", du, dv);
    if (fabs(du) > 2 || fabs(dv) > 2) { puts("FAIL: object colour moved"); return 4; }
    unsigned char *e = p + ((size_t)2500 * W + 3002) * 3, *eo = o + ((size_t)2500 * W + 3002) * 3;
    printf("edge px (2 px inside) before %d,%d,%d after %d,%d,%d\n", eo[0], eo[1], eo[2], e[0], e[1], e[2]);
    if (abs(e[0] - eo[0]) > 8 || abs(e[2] - eo[2]) > 8) { puts("FAIL: colour edge bled"); return 5; }
    /* halo: mean V (R - Y) in strips 1-3 and 4-8 px outside the object's left edge, before / after */
    for (int band = 0; band < 2; band++) {
        int x0 = band ? 2992 : 2997, x1 = band ? 2996 : 3000; double vb = 0, va = 0; long m = 0;
        for (int y = 2100; y < 2900; y++) for (int x = x0; x < x1; x++) {
            unsigned char *a = o + ((size_t)y * W + x) * 3, *b = p + ((size_t)y * W + x) * 3;
            vb += a[0] - (77 * a[0] + 150 * a[1] + 29 * a[2]) / 256.0; va += b[0] - (77 * b[0] + 150 * b[1] + 29 * b[2]) / 256.0; m++; }
        printf("halo band %d: V %.2f -> %.2f\n", band, vb / m, va / m);
        if (fabs(va / m) > fabs(vb / m) + 3) { puts("FAIL: colour halo"); return 11; }
    }
    unsigned char *hp = p + ((size_t)1200 * W + 5200) * 3, *ho = o + ((size_t)1200 * W + 5200) * 3;
    unsigned char *pp = p + ((size_t)1200 * W + 5800) * 3, *po = o + ((size_t)1200 * W + 5800) * 3;
    printf("pink highlight %d,%d,%d -> %d,%d,%d; pastel pink %d,%d,%d -> %d,%d,%d\n", ho[0], ho[1], ho[2], hp[0], hp[1], hp[2], po[0], po[1], po[2], pp[0], pp[1], pp[2]);
    if (!(hp[1] >= (hp[0] < hp[2] ? hp[0] : hp[2]) - 2)) { puts("FAIL: pink highlight not neutralized"); return 6; }
    if (pp[1] != po[1]) { puts("FAIL: pastel pink touched"); return 7; }
    /* flags 0 / strength 0: no change; bad args */
    if (c212_run(p, W, H, 3, W * 3, 1, 0, 1) != 0 || c212_run(p, W, H, 3, W * 3, 1, 256, 0) != 0) return 8;
    if (c212_run(0, W, H, 3, W * 3, 1, 256, 3) != -1 || c212_run(p, 10, H, 3, W * 3, 1, 256, 3) != -2 || c212_run(p, W, H, 2, W * 3, 1, 256, 3) != -3) return 9;
    printf("c212 host test PASS (changed %d px, %.0f ms on host)\n", n, ms);
    return 0;
}
