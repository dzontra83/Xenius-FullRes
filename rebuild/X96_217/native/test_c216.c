/* Host test for X96_216: zero right-edge columns and zero bottom rows are filled (main 8160 x 6128 in 8192 x 6144). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int c215_edge(unsigned char *base, int w, int h, int rs);
int main(int argc, char **argv) {
    int w = 8192, h = 6144, rs = 16384; size_t S = rs / 2; unsigned short *b = calloc((size_t)rs * h, 1);
    if (argc > 1) {                                   /* real main ER dump, 8160 x 6128 rows of 16384 bytes */
        FILE *f = fopen(argv[1], "rb"); if (!f) return 9;
        size_t n = fread(b, 1, (size_t)rs * 6128, f); fclose(f); if (n != (size_t)rs * 6128) return 9;
        for (int y = 0; y < 6128; y++) for (int x = 8160; x < 8192; x++) b[y * S + x] = 0;
    } else for (int y = 0; y < 6128; y++) for (int x = 0; x < 8160; x++) b[y * S + x] = (unsigned short)(64 + ((x >> 1) & 1) * 10 + ((y >> 1) & 1) * 20 + (x & 1) + (y & 1) * 3);
    int r = c215_edge((unsigned char *)b, w, h, rs);
    printf("edge fill rc %d: columns %d rows %d log %d\n", r, (r & 0xffff) % 512, (r & 0xffff) / 512, !!(r & 65536));
    if ((r & 0xffff) != 32 + 512 * 16 || !(r & 65536)) return 1;
    long zeros = 0; for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) zeros += !b[y * S + x];
    printf("zero photosites left %ld\n", zeros);
    if (argc == 1) {
        if (zeros) return 2;
        for (int y = 6128; y < h; y++) for (int x = 0; x < w; x++) if (b[y * S + x] != b[(6124 + ((y - 6128) & 3)) * S + x]) { printf("bad row %d\n", y); return 3; }
        for (int y = 0; y < h; y += 53) for (int x = 8160; x < w; x++) if (b[y * S + x] != b[y * S + 8156 + ((x - 8160) & 3)]) { printf("bad col %d\n", x); return 4; }
    } else if (zeros > 1000) return 2;
    if (c215_edge((unsigned char *)b, w, h, rs) != 0) return 5;
    /* tele-like: only columns */
    memset(b, 0, (size_t)rs * h);
    for (int y = 0; y < h; y++) for (int x = 0; x < 8160; x++) b[y * S + x] = 70;
    r = c215_edge((unsigned char *)b, w, h, rs); printf("tele rc %d\n", r & 0xffff); if ((r & 0xffff) != 32) return 6;
    /* full frame: nothing */
    if (c215_edge((unsigned char *)b, w, h, rs) != 0) return 7;
    puts("c216 host test PASS"); return 0;
}
