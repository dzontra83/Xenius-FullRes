/* Host test for hot209: flat noisy dark frame + planted hot pixels + a 3x3 bright blob (real light) + an edge. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
int hot209(unsigned char *base, int w, int h, int rs);
int main(void) {
    int w = 8192, h = 6144, rs = 16384; unsigned short *b = malloc((size_t)rs * h);
    srand(3);
    for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) b[(size_t)y * (rs / 2) + x] = 64 + rand() % 24;   /* dark, noisy */
    for (int y = 0; y < h; y++) for (int x = 4000; x < w; x++) if (y > 3000) b[(size_t)y * (rs / 2) + x] = 700 + rand() % 40; /* bright area/edge */
    int hx[4] = {1770, 500, 6000, 2400}, hy[4] = {3300, 200, 1000, 1200};
    for (int i = 0; i < 4; i++) b[(size_t)hy[i] * (rs / 2) + hx[i]] = i < 3 ? 900 : 150;                   /* hot pixels; #3 dim warm (X96_212) */
    for (int y = 5000; y < 5006; y++) for (int x = 2000; x < 2006; x++) b[(size_t)y * (rs / 2) + x] = 1000; /* real light blob */
    clock_t c = clock(); int n = hot209((unsigned char *)b, w, h, rs); double ms = 1000.0 * (clock() - c) / CLOCKS_PER_SEC;
    for (int i = 0; i < 4; i++) if (b[(size_t)hy[i] * (rs / 2) + hx[i]] > 100) { printf("hot pixel %d not fixed\n", i); return 1; }
    for (int y = 5000; y < 5006; y++) for (int x = 2000; x < 2006; x++) if (b[(size_t)y * (rs / 2) + x] != 1000) { puts("blob touched"); return 2; }
    if (n != 4) { printf("fixed %d, expected 4 (false positives on noise/edge)\n", n); return 3; }
    if (hot209(0, w, h, rs) != -1 || hot209((unsigned char *)b, w, h, 1000) != -3) return 4;
    printf("hot209 host test PASS (8192x6144, fixed=%d, %.0f ms on host)\n", n, ms);
    return 0;
}
