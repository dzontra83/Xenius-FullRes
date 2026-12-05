/* Host test for hotq210: dark noisy quad frame, planted hot photosites, an edge through cells, a 4x4 light. */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
int hotq210(unsigned char *base, int w, int h, int rs);
int main(void) {
    int w = 8160, h = 6128, rs = 16384; unsigned short *b = malloc((size_t)rs * h); size_t S = rs / 2;
    srand(5);
    for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) b[y * S + x] = 64 + rand() % 24;
    for (int y = 0; y < h; y++) for (int x = 5001; x < w; x++) if (y > 3001) b[y * S + x] = 700 + rand() % 40;  /* edge at odd x/y: cuts cells */
    int hx[4] = {1771, 501, 6001, 2402}, hy[4] = {3301, 200, 1000, 1203};
    for (int i = 0; i < 4; i++) b[hy[i] * S + hx[i]] = i < 3 ? 900 : 150;   /* #3 dim warm photosite (X96_212) */
    for (int y = 4000; y < 4004; y++) for (int x = 2000; x < 2004; x++) b[y * S + x] = 1000;            /* real light */
    clock_t c = clock(); int n = hotq210((unsigned char *)b, w, h, rs); double ms = 1000.0 * (clock() - c) / CLOCKS_PER_SEC;
    for (int i = 0; i < 4; i++) if (b[hy[i] * S + hx[i]] > 100) { printf("hot %d not fixed\n", i); return 1; }
    for (int y = 4000; y < 4004; y++) for (int x = 2000; x < 2004; x++) if (b[y * S + x] != 1000) { puts("light touched"); return 2; }
    if (n != 4) { printf("fixed %d, expected 4\n", n); return 3; }
    if (hotq210(0, w, h, rs) != -1 || hotq210((unsigned char *)b, w, h, 100) != -3) return 4;
    printf("hotq210 host test PASS (8160x6128, fixed=%d, %.0f ms on host)\n", n, ms);
    return 0;
}
