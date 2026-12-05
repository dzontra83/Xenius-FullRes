/* X96_195/196: Bento pink/magenta highlight fix for GR ZSL (forced Bento). Original code.
 * GCam's Bento path keeps highlights where the long frames clipped; there the green channel (largest raw signal,
 * clips first) is capped while R/B are not, so after white balance those areas come out pink / magenta.
 * m(): while the 50 MP quad RAW16 frames of a forced GR ZSL shot arrive, mark 16x16 blocks where >= 4 raw values reach
 *      the clip threshold (OR over the first 6 frames) -> 512x384 mask.
 * p(): on GCam's final 8-bit RGB (same 8192x6144 geometry, no zoom), inside the mask dilated by 2 blocks (outer ring
 *      half strength), pixels whose green is the lowest channel (pink / magenta cast) are pulled toward their own luma.
 *      Warm whites (G > B) and everything outside clipped areas are untouched.
 * c(): clear. Freestanding: no libc, no allocation.
 */
typedef unsigned char u8; typedef unsigned short u16; typedef unsigned long long u64;
#define MW 512
#define MH 384
#define RAD 4      /* X96_196: dilation in 16 px blocks (195: 2) */
#define MINCLIP 2  /* X96_196: clipped raw values per block (195: 4) */
static u8 mk[MH * MW], md[MH * MW];
static int srcw, srch, nscan, nblk;
void pk_clear(void) { for (int i = 0; i < MH * MW; i++) mk[i] = 0; srcw = srch = nscan = nblk = 0; }
int pk_mask(const u8 *base, int w, int h, int rs, int thr) {
    if (!base) return -1;
    if (w <= 0 || h <= 0 || w % MW || h % MH || rs < 2 * w) return -2;
    if (srcw && (srcw != w || srch != h)) return -3;
    if (nscan >= 6) return -4;                      /* enough frames: the long frames clip in the same places */
    srcw = w; srch = h; nscan++;
    int bw = w / MW, bh = h / MH;
    for (int by = 0; by < MH; by++)
        for (int bx = 0; bx < MW; bx++) {
            if (mk[by * MW + bx]) continue;
            int n = 0;
            for (int y = by * bh; y < by * bh + bh && n < MINCLIP; y++) {
                const u16 *r = (const u16 *)(base + (u64)y * (u64)rs) + bx * bw;
                for (int x = 0; x < bw; x++) n += r[x] >= thr;
            }
            if (n >= MINCLIP) { mk[by * MW + bx] = 1; nblk++; }
        }
    return nblk;
}
int pk_apply(u8 *d, int w, int h, int xs, int ys, int cs, int ch, int str) {
    if (!d) return -1;
    if (!srcw || !nblk) return 0;
    if (w != srcw || h != srch) return -3;          /* zoom crop / other size: geometry unknown, leave it */
    if (ch < 3 || cs <= 0 || xs < 3 * cs || ys < w * xs) return -2;
    for (int by = 0; by < MH; by++)
        for (int bx = 0; bx < MW; bx++) {
            int v = 0;
            for (int dy = -RAD; dy <= RAD; dy++)
                for (int dx = -RAD; dx <= RAD; dx++) {
                    int y = by + dy, x = bx + dx;
                    if (y < 0 || y >= MH || x < 0 || x >= MW || !mk[y * MW + x]) continue;
                    int r = (dy < 0 ? -dy : dy) > (dx < 0 ? -dx : dx) ? (dy < 0 ? -dy : dy) : (dx < 0 ? -dx : dx);
                    int s = r <= RAD - 1 ? 256 : 128;   /* X96_196: full up to 3 blocks (48 px), half at 4 */
                    if (s > v) v = s;
                }
            md[by * MW + bx] = (u8)(v >> 1);       /* 128 = full, 64 = half */
        }
    int bw = w / MW, bh = h / MH, n = 0;
    if (str < 0) str = 0; if (str > 256) str = 256;
    for (int y = 0; y < h; y++) {
        const u8 *mrow = md + (y / bh) * MW;
        u8 *row = d + (u64)y * (u64)ys;
        for (int x = 0; x < w; x++) {
            int m = mrow[x / bw];
            if (!m) continue;
            u8 *p = row + (u64)x * (u64)xs;
            int R = p[0], G = p[cs], B = p[2 * cs];
            int mn = R < B ? R : B;
            if (G >= mn) continue;                  /* green not the lowest: not pink / magenta */
            int gdef = ((R + B) >> 1) - G;
            if (gdef <= 2) continue;
            int s = (gdef - 2) * 256 / 12; if (s > 256) s = 256;   /* X96_196: full from gdef 14 (195: 24) */
            s = s * m >> 7; s = s * str >> 8;
            int Y = (77 * R + 150 * G + 29 * B) >> 8;
            p[0] = (u8)(R + ((Y - R) * s >> 8)); p[cs] = (u8)(G + ((Y - G) * s >> 8)); p[2 * cs] = (u8)(B + ((Y - B) * s >> 8));
            n++;
        }
    }
    return n;
}
#define EXPORT __attribute__((visibility("default")))
EXPORT int Java_X96Pink194_m(void *e, void *c, long long a, int w, int h, int rs, int thr) { (void)e; (void)c; return pk_mask((const u8 *)(__UINTPTR_TYPE__)a, w, h, rs, thr); }
EXPORT int Java_X96Pink194_p(void *e, void *c, long long a, int w, int h, int xs, int ys, int cs, int ch, int str) { (void)e; (void)c; return pk_apply((u8 *)(__UINTPTR_TYPE__)a, w, h, xs, ys, cs, ch, str); }
EXPORT void Java_X96Pink194_c(void *e, void *c) { (void)e; (void)c; pk_clear(); }
