/* Host test: random standard RGGB frame; after cfa187, every quad 2x2 cell holds one colour, equals the 4 block
 * pixels of that colour (as a multiset), inverse restores bytes, row padding untouched. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int cfa187(unsigned char *base, int w, int h, int rs, int inv);
int main(void) {
    int w = 4080, h = 3064, rs = 8192; unsigned char *b = malloc((size_t)rs * h), *o = malloc((size_t)rs * h);
    srand(7); for (size_t i = 0; i < (size_t)rs * h; i++) b[i] = rand();
    memcpy(o, b, (size_t)rs * h);
    if (cfa187(b, w, h, rs, 0) != 1) return 1;
    long bad = 0;
    for (int by = 0; by < h; by += 4) for (int bx = 0; bx < w; bx += 4)
        for (int py = 0; py < 2; py++) for (int px = 0; px < 2; px++) {   /* colour phase */
            unsigned s1 = 0, s2 = 0, x1 = 0, x2 = 0;
            for (int sy = 0; sy < 2; sy++) for (int sx = 0; sx < 2; sx++) {
                unsigned short v = ((unsigned short *)(o + (size_t)(by + 2 * sy + py) * rs))[bx + 2 * sx + px];  /* standard */
                unsigned short q = ((unsigned short *)(b + (size_t)(by + 2 * py + sy) * rs))[bx + 2 * px + sx];  /* quad cell */
                s1 += v; s2 += q; x1 ^= v * 2654435761u; x2 ^= q * 2654435761u;
                if (q != v) bad++;
            }
            if (s1 != s2 || x1 != x2) { printf("colour cell mismatch %d %d\n", by, bx); return 2; }
        }
    for (int y = 0; y < h; y++) if (memcmp(b + (size_t)y * rs + 2 * w, o + (size_t)y * rs + 2 * w, rs - 2 * w)) return 3;
    if (cfa187(b, w, h, rs, 1) != 1 || memcmp(b, o, (size_t)rs * h)) { puts("inverse mismatch"); return 4; }
    if (cfa187(b, 4082, h, rs, 0) != -2 || cfa187(b, w, h, 8000, 0) != -3 || cfa187(0, w, h, rs, 0) != -1) return 5;
    printf("cfa187 host test PASS (%dx%d rs=%d, exact position check: %ld mismatches)\n", w, h, rs, bad);
    return 0;
}
