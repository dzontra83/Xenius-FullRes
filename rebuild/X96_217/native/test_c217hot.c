/* Host test for X96_217: stuck pairs in quad frames (seeded / learned over 3 shots), lights kept, SR defect repair. */
#include <stdio.h>
#include <stdlib.h>
int hotq210(unsigned char *base, int w, int h, int rs);
int x217_srfix(unsigned char *base, int w, int h, int rs);
void x217_newshot(void);
int x217_defects(void);
static unsigned short *b; static size_t S;
static void bg(int w, int h) { srand(7); for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) b[y * S + x] = 64 + rand() % 12; }
int main(void) {
    int w = 8160, h = 6128, rs = 16384; S = rs / 2; b = malloc((size_t)rs * h);
    /* shot 1: seeded pair (3307, 4370/4371) as in the owner's dump (142 / 143 on ~66), a new pair at (1001, 2000/2001),
       a 2-photosite light at (4001, 3000/3001) whose neighbouring cells are lit too, a single hot photosite */
    int fixedSeed = 0, newPairShots = -1;
    for (int shot = 1; shot <= 4; shot++) {
        bg(w, h);
        b[4370 * S + 3307] = 142; b[4371 * S + 3307] = 143;
        b[2000 * S + 1001] = 300; b[2001 * S + 1001] = 310;
        if (shot == 1) { for (int y = 2999; y <= 3002; y++) for (int x = 3999; x <= 4002; x++) b[y * S + x] = 200; b[3000 * S + 4001] = 600; b[3001 * S + 4001] = 610; }
        b[500 * S + 700] = 400;
        int n = hotq210((unsigned char *)b, w, h, rs);
        if (b[4370 * S + 3307] > 90 || b[4371 * S + 3307] > 90) { printf("shot %d: seeded pair not fixed\n", shot); return 1; }
        fixedSeed = 1;
        if (b[500 * S + 700] > 90) { puts("single not fixed"); return 2; }
        if (shot == 1 && (b[3000 * S + 4001] != 600 || b[3001 * S + 4001] != 610)) { puts("light touched"); return 3; }
        if (newPairShots < 0 && b[2000 * S + 1001] < 90) newPairShots = shot;
        printf("shot %d: fixed %d, new pair %s, known defects %d\n", shot, n, b[2000 * S + 1001] < 90 ? "fixed" : "kept", x217_defects());
        x217_newshot();
    }
    if (newPairShots != 3) { printf("new pair fixed at shot %d, expected 3\n", newPairShots); return 4; }
    /* SR: the seeded defect spread over a Bayer neighbourhood by a remosaic; real detail elsewhere untouched */
    bg(w, h);
    int sx[6] = {3305, 3307, 3307, 3309, 3307, 3306}, sy[6] = {4370, 4369, 4371, 4371, 4373, 4372}, sv[6] = {120, 160, 249, 140, 118, 100};
    for (int i = 0; i < 6; i++) b[sy[i] * S + sx[i]] = sv[i];
    for (int y = 100; y < 140; y++) for (int x = 100; x < 140; x++) b[y * S + x] = (x + y) & 4 ? 400 : 80;   /* texture, no defect */
    int n = x217_srfix((unsigned char *)b, w, h, rs);
    for (int i = 0; i < 6; i++) if (b[sy[i] * S + sx[i]] > 90) { printf("SR blob photosite %d not fixed (%d)\n", i, b[sy[i] * S + sx[i]]); return 5; }
    printf("SR fix: %d photosites\n", n);
    (void)fixedSeed;
    puts("c217 hot host test PASS");
    return 0;
}
