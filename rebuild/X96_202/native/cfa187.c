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
