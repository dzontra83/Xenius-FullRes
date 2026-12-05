/* X96_198: "blown in every frame" rule for forced Bento (GR ZSL). Original code; the rule is an idea from Ray's rm3
 * (where every frame is clipped the colour is unknown: cap at neutral instead of inventing a tint). No Ray code.
 * m(): for each 50 MP quad RAW16 frame of the shot (all of them, incl. GCam's own Bento short frame), a 16x16 block is
 *      "clipped in this frame" if >= 2 raw values reach the clip threshold. The mask is the INTERSECTION over frames:
 *      the first frame sets it, every later frame can only clear blocks (only still-set blocks are re-read).
 * p(): needs >= 2 frames. On GCam's final 8-bit RGB (same 8192x6144 geometry), inside the mask dilated by 1 block,
 *      pixels whose green is the lowest channel (pink / magenta cast) are pulled toward their own luma.
 *      Where any frame (normally the short one) still had data, GCam's rendering is left alone.
 * c(): clear. Freestanding: no libc, no allocation. Built as libx96pink194.so (class X96Pink194).
 */
typedef unsigned char u8; typedef unsigned short u16; typedef unsigned long long u64;
#define MW 512
#define MH 384
#define RAD 1
#define MINCLIP 2
static u8 mk[MH * MW], md[MH * MW];
static int srcw, srch, nscan, nblk;
void pk_clear(void) { for (int i = 0; i < MH * MW; i++) mk[i] = 0; srcw = srch = nscan = nblk = 0; }
static int clipped(const u8 *base, int rs, int bx, int by, int bw, int bh, int thr) {
    int n = 0;
    for (int y = by * bh; y < by * bh + bh; y++) {
        const u16 *r = (const u16 *)(base + (u64)y * (u64)rs) + bx * bw;
        for (int x = 0; x < bw; x++) if (r[x] >= thr && ++n >= MINCLIP) return 1;
    }
    return 0;
}
int pk_mask(const u8 *base, int w, int h, int rs, int thr) {
    if (!base) return -1;
    if (w <= 0 || h <= 0 || w % MW || h % MH || rs < 2 * w) return -2;
    if (srcw && (srcw != w || srch != h)) return -3;
    int bw = w / MW, bh = h / MH, first = nscan == 0;
    srcw = w; srch = h; nscan++; nblk = 0;
    for (int i = 0; i < MH * MW; i++) {
        if (!first && !mk[i]) continue;
        mk[i] = (u8)clipped(base, rs, i % MW, i / MW, bw, bh, thr);
        nblk += mk[i];
    }
    return nblk;
}
int pk_apply(u8 *d, int w, int h, int xs, int ys, int cs, int ch, int str) {
    if (!d) return -1;
    if (nscan < 2 || !nblk) return 0;
    if (w != srcw || h != srch) return -3;
    if (ch < 3 || cs <= 0 || xs < 3 * cs || ys < w * xs) return -2;
    for (int by = 0; by < MH; by++)
        for (int bx = 0; bx < MW; bx++) {
            int v = 0;
            for (int dy = -RAD; dy <= RAD && !v; dy++)
                for (int dx = -RAD; dx <= RAD; dx++) {
                    int y = by + dy, x = bx + dx;
                    if (y >= 0 && y < MH && x >= 0 && x < MW && mk[y * MW + x]) { v = 1; break; }
                }
            md[by * MW + bx] = (u8)v;
        }
    int bw = w / MW, bh = h / MH, n = 0;
    if (str < 0) str = 0; if (str > 256) str = 256;
    for (int y = 0; y < h; y++) {
        const u8 *mrow = md + (y / bh) * MW;
        u8 *row = d + (u64)y * (u64)ys;
        for (int x = 0; x < w; x++) {
            if (!mrow[x / bw]) continue;
            u8 *p = row + (u64)x * (u64)xs;
            int R = p[0], G = p[cs], B = p[2 * cs];
            int mn = R < B ? R : B;
            if (G >= mn) continue;
            int gdef = ((R + B) >> 1) - G;
            if (gdef <= 2) continue;
            int s = (gdef - 2) * 256 / 12; if (s > 256) s = 256;
            s = s * str >> 8;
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
