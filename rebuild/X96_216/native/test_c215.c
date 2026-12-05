/* Host test for X96_215: edge fill, clipped-highlight guard in the hot-pixel passes, shadow chroma flag. */
#include <stdio.h>
#include <stdlib.h>
int c215_edge(unsigned char *base, int w, int h, int rs);
int hotq210(unsigned char *base, int w, int h, int rs);
int c212_run(unsigned char *p, int w, int h, int xs, int ys, int cs, int strength, int flags);
int main(void) {
    int w = 8192, h = 6144, rs = 16384; size_t S = rs / 2; unsigned short *b = malloc((size_t)rs * h);
    for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) b[y * S + x] = x < 8160 ? (unsigned short)(64 + ((x >> 1) & 1) * 10 + ((y >> 1) & 1) * 20 + (x & 1)) : 0;
    int r = c215_edge((unsigned char *)b, w, h, rs);
    printf("edge fill rc %d\n", r);
    if ((r & 0xffff) != 32 || !(r & 65536)) return 1;
    for (int y = 0; y < h; y += 97) for (int x = 8160; x < 8192; x++) if (b[y * S + x] != b[y * S + x - 32 + ((x - 8160) & 3) - ((x - 8160) & 3) + ((x - 8160) & 3)] && b[y * S + x] != b[y * S + 8156 + ((x - 8160) & 3)]) { printf("bad fill %d %d\n", x, y); return 2; }
    if (c215_edge((unsigned char *)b, w, h, rs) != 0) return 3;                  /* nothing left to fill */
    /* clipped highlight in a dark quad frame is kept, a dim hot photosite is fixed */
    for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) b[y * S + x] = 64 + (x * 7 + y * 3) % 5;
    b[1001 * S + 1001] = 1023; b[2001 * S + 2001] = 200;
    int n = hotq210((unsigned char *)b, w, h, rs);
    printf("hotq210 fixed %d, clipped kept %d, hot now %d\n", n, b[1001 * S + 1001], b[2001 * S + 2001]);
    if (n != 1 || b[1001 * S + 1001] != 1023 || b[2001 * S + 2001] > 100) return 4;
    /* shadow flag: blotchy near-black RGB gets its colour noise removed even at strength 0 */
    int W = 2048, H = 1536; unsigned char *p = malloc((size_t)W * H * 3); srand(3);
    for (int i = 0; i < W * H; i++) { int g = 6 + rand() % 3; p[3 * i] = (unsigned char)(g + rand() % 9 - 4); p[3 * i + 1] = (unsigned char)g; p[3 * i + 2] = (unsigned char)(g + rand() % 9 - 4); }
    long e0 = 0; for (int i = 0; i < W * H; i++) e0 += abs(p[3 * i] - p[3 * i + 1]) + abs(p[3 * i + 2] - p[3 * i + 1]);
    if (c212_run(p, W, H, 3, W * 3, 1, 0, 1) != 0) return 5;                        /* without flag 8: strength 0 = nothing */
    c212_run(p, W, H, 3, W * 3, 1, 0, 1 | 8);
    long e1 = 0; for (int i = 0; i < W * H; i++) e1 += abs(p[3 * i] - p[3 * i + 1]) + abs(p[3 * i + 2] - p[3 * i + 1]);
    printf("near-black chroma |R-G|+|B-G| %ld -> %ld\n", e0, e1);
    if (!(e1 < e0 / 3)) return 6;
    puts("c215 host test PASS");
    return 0;
}
