/* X96_217 (Xenius GR1): quad geometry for GCam's Sabre (merge 1) GL merge. Original code; idea credit MSL.
 *
 * GCam's Sabre already has a quad-Bayer path (#define QUAD_BAYER): its extraction shader packs every 2x2 output cell
 * from four neighbouring quads, so virtual pixel v of the merge sits at physical v - {0,2,1,1}[v & 3] (checked by
 * running GCam's own extraction GLSL on Mesa). The guide (structure tensor) and merge (3x3 RBF) shaders then treat
 * that grid as a regular Bayer: wrong positions, wrong edge directions.
 *
 * This file hooks GCam's glShaderSource / glCompileShader imports (libgcastartup.so GOT, BIND_NOW -> RELRO, so
 * mprotect around the write). A shader source that defines QUAD_BAYER (and not SABRE_RGB) and holds Sabre's merge or
 * guide function gets that function renamed and our quad-aware version (x217_merge.glsl / x217_guide.glsl, in
 * x217_glsl.h) inserted before main(); it falls back to the native function at borders. Bayer programs (ER, SR, other
 * lenses) never define QUAD_BAYER and pass unchanged. If a rewritten shader fails to compile, the original source is
 * put back and compiled again (counted, info log kept for the Java log).
 * Optional (marker): force '#define QUAD_BAYER' into Sabre programs that GCam built without it (GR1 only).
 * Freestanding: svc openat / read / close / mmap / munmap / mprotect, no libc. */
typedef unsigned long long u64x;
typedef unsigned int GLuint; typedef int GLint; typedef int GLsizei; typedef unsigned int GLenum; typedef char GLchar;
typedef void (*PFN_SS)(GLuint, GLsizei, const GLchar *const *, const GLint *);
typedef void (*PFN_CS)(GLuint);
typedef void (*PFN_GSIV)(GLuint, GLenum, GLint *);
typedef void (*PFN_GSIL)(GLuint, GLsizei, GLsizei *, GLchar *);

#include "x217_glsl.h"

int x217_st[24];          /* 0 install rc, 1 glShaderSource calls, 2 QUAD_BAYER sources, 3 merge rewritten,
                             4 guide rewritten, 5 compile failures put back, 6 forced QUAD_BAYER, 7 enabled,
                             8 Sabre merge sources seen, 9 Sabre guide sources seen, 10 compiled OK after rewrite,
                             11 table full (not rewritten), 12 force flag */
char x217_log[400];
static PFN_SS x217_ss; static PFN_CS x217_cs; static PFN_GSIV x217_giv; static PFN_GSIL x217_gil;

#ifdef X96_HOSTTEST
#include <stdlib.h>
static void *x217_alloc(u64x n) { return calloc(1, n); }
static void x217_free(void *p, u64x n) { (void)n; free(p); }
#else
static long x217_sc(long nr, long a0, long a1, long a2, long a3, long a4, long a5) {
    register long x8 __asm__("x8") = nr, x0 __asm__("x0") = a0, x1 __asm__("x1") = a1, x2 __asm__("x2") = a2;
    register long x3 __asm__("x3") = a3, x4 __asm__("x4") = a4, x5 __asm__("x5") = a5;
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc");
    return x0;
}
static void *x217_alloc(u64x n) { long r = x217_sc(222, 0, (long)n, 3, 0x22, -1, 0); return (r < 0 && r > -4096) ? 0 : (void *)r; }
static void x217_free(void *p, u64x n) { x217_sc(215, (long)p, (long)n, 0, 0, 0, 0); }
#endif

static u64x x217_len(const char *s) { u64x n = 0; while (s[n]) n++; return n; }
static long x217_find(const char *s, u64x n, const char *pat) {
    u64x m = x217_len(pat);
    if (!m || m > n) return -1;
    for (u64x i = 0; i + m <= n; i++) {
        if (s[i] != pat[0]) continue;
        u64x k = 1; while (k < m && s[i + k] == pat[k]) k++;
        if (k == m) return (long)i;
    }
    return -1;
}
static void x217_cpy(char *d, const char *s, u64x n) { for (u64x i = 0; i < n; i++) d[i] = s[i]; }

/* Rewrites src (n bytes) into out (capacity cap). Returns new length (0 = no rewrite), *what |= 1 merge, 2 guide,
 * 4 forced QUAD_BAYER. Pure function, used by the host test against the Python reference. */
long x217_rewrite(const char *src, u64x n, char *out, u64x cap, int force, int *what) {
    *what = 0;
    int rgb = x217_find(src, n, "#define SABRE_RGB") >= 0;
    long pm = x217_find(src, n, "void SampleNeighborhoodRBF(");
    long pg = x217_find(src, n, "vec4 ComputeStructureTensorFromGreen(");
    int quad = x217_find(src, n, "#define QUAD_BAYER") >= 0;
    int ext = x217_find(src, n, "vec4 GetFourPixelsFromPacked1") >= 0;     /* Sabre extraction (10 / 12 / 16 bit) */
    if (rgb || (pm < 0 && pg < 0 && !ext)) return 0;
    long pv = -1;                                       /* end of the #version line, for a forced define */
    if (!quad) {
        if (!force || x217_find(src, n, "#define BAYER_") < 0) return 0;
        long v = x217_find(src, n, "#version");
        if (v < 0) return 0;
        while ((u64x)v < n && src[v] != '\n') v++;
        if ((u64x)v >= n) return 0;
        pv = v + 1; *what |= 4;
    }
    long pmain = x217_find(src, n, "void main()");
    if (pmain < 0) { if (pm >= 0 || pg >= 0) return 0; pmain = -2; }
    static const char dq[] = "#define QUAD_BAYER\n";
    static const char rm[] = "void X96NatSampleNeighborhoodRBF(", rg[] = "vec4 X96NatStructureTensor(";
    u64x need = n + sizeof(dq) + (pm >= 0 ? sizeof(x217_merge_glsl) + sizeof(rm) : 0) + (pg >= 0 ? sizeof(x217_guide_glsl) + sizeof(rg) : 0) + 8;
    if (need > cap) return -1;
    u64x o = 0;
    const char *kmerge = "void SampleNeighborhoodRBF(", *kguide = "vec4 ComputeStructureTensorFromGreen(";
    u64x lm = x217_len(kmerge), lg = x217_len(kguide);
    for (u64x i = 0; i < n;) {
        if ((long)i == pv) { x217_cpy(out + o, dq, sizeof(dq) - 1); o += sizeof(dq) - 1; }
        if ((long)i == pm) { x217_cpy(out + o, rm, sizeof(rm) - 1); o += sizeof(rm) - 1; i += lm; *what |= 1; continue; }
        if ((long)i == pg) { x217_cpy(out + o, rg, sizeof(rg) - 1); o += sizeof(rg) - 1; i += lg; *what |= 2; continue; }
        if ((long)i == pmain) {
            if (pm >= 0) { x217_cpy(out + o, x217_merge_glsl, sizeof(x217_merge_glsl) - 1); o += sizeof(x217_merge_glsl) - 1; out[o++] = '\n'; }
            if (pg >= 0) { x217_cpy(out + o, x217_guide_glsl, sizeof(x217_guide_glsl) - 1); o += sizeof(x217_guide_glsl) - 1; out[o++] = '\n'; }
            pmain = -2;
        }
        out[o++] = src[i++];
    }
    out[o] = 0;
    return (long)o;
}

/* shader id -> original source, for the compile-failure fallback */
#define X217_NT 32
static GLuint x217_tid[X217_NT]; static char *x217_tsrc[X217_NT]; static u64x x217_tlen[X217_NT], x217_tcap[X217_NT];
static int x217_lock;
static void x217_lk(void) { while (__atomic_exchange_n(&x217_lock, 1, __ATOMIC_ACQUIRE)) { } }
static void x217_ul(void) { __atomic_store_n(&x217_lock, 0, __ATOMIC_RELEASE); }
int x217_on, x217_force;

static void x217_hShaderSource(GLuint sh, GLsizei count, const GLchar *const *str, const GLint *len) {
    x217_st[1]++;
    if (!x217_on || count <= 0 || !str || !x217_ss) { if (x217_ss) x217_ss(sh, count, str, len); return; }
    u64x n = 0;
    for (int i = 0; i < count; i++) n += (len && len[i] >= 0) ? (u64x)len[i] : (str[i] ? x217_len(str[i]) : 0);
    u64x cap0 = n + 1;
    char *src = (char *)x217_alloc(cap0);
    if (!src) { x217_ss(sh, count, str, len); return; }
    u64x o = 0;
    for (int i = 0; i < count; i++) {
        if (!str[i]) continue;
        u64x l = (len && len[i] >= 0) ? (u64x)len[i] : x217_len(str[i]);
        x217_cpy(src + o, str[i], l); o += l;
    }
    src[o] = 0;
    if (x217_find(src, n, "void SampleNeighborhoodRBF(") >= 0) x217_st[8]++;
    if (x217_find(src, n, "vec4 ComputeStructureTensorFromGreen(") >= 0) x217_st[9]++;
    if (x217_find(src, n, "#define QUAD_BAYER") >= 0) x217_st[2]++;
    u64x cap = n + sizeof(x217_merge_glsl) + sizeof(x217_guide_glsl) + 256;
    char *out = (char *)x217_alloc(cap);
    int what = 0; long m = out ? x217_rewrite(src, n, out, cap, x217_force, &what) : 0;
    int slot = -1;
    if (m > 0) {
        x217_lk();
        for (int i = 0; i < X217_NT; i++) if (!x217_tsrc[i] || x217_tid[i] == sh) { slot = i; break; }
        if (slot >= 0) {
            if (x217_tsrc[slot]) x217_free(x217_tsrc[slot], x217_tcap[slot]);
            x217_tid[slot] = sh; x217_tsrc[slot] = src; x217_tlen[slot] = n; x217_tcap[slot] = cap0;
        }
        x217_ul();
        if (slot < 0) { x217_st[11]++; m = 0; }
    }
    if (m > 0) {
        if (what & 1) x217_st[3]++;
        if (what & 2) x217_st[4]++;
        if (what & 4) x217_st[6]++;
        const GLchar *p = out; GLint l = (GLint)m;
        x217_ss(sh, 1, &p, &l);
    } else {
        x217_ss(sh, count, str, len);
        x217_free(src, cap0);
    }
    if (out) x217_free(out, cap);
}

static void x217_hCompileShader(GLuint sh) {
    if (!x217_cs) return;
    x217_cs(sh);
    char *src = 0; u64x n = 0, cap = 0;
    x217_lk();
    for (int i = 0; i < X217_NT; i++) if (x217_tsrc[i] && x217_tid[i] == sh) { src = x217_tsrc[i]; n = x217_tlen[i]; cap = x217_tcap[i]; x217_tsrc[i] = 0; break; }
    x217_ul();
    if (!src) return;
    GLint ok = 1;
    if (x217_giv) x217_giv(sh, 0x8B81 /* GL_COMPILE_STATUS */, &ok);
    if (!ok) {
        x217_st[5]++;
        if (x217_gil) { GLsizei got = 0; x217_gil(sh, (GLsizei)sizeof(x217_log) - 1, &got, x217_log); }
        const GLchar *p = src; GLint l = (GLint)n;
        x217_ss(sh, 1, &p, &l);
        x217_cs(sh);
    } else x217_st[10]++;
    x217_free(src, cap);
}

#ifndef X96_HOSTTEST
/* ---- GOT hook on libgcastartup.so ---- */
typedef struct { unsigned char e_ident[16]; unsigned short e_type, e_machine; unsigned e_version; u64x e_entry, e_phoff, e_shoff;
                 unsigned e_flags; unsigned short e_ehsize, e_phentsize, e_phnum, e_shentsize, e_shnum, e_shstrndx; } X217Ehdr;
typedef struct { unsigned p_type, p_flags; u64x p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align; } X217Phdr;
typedef struct { long long d_tag; u64x d_val; } X217Dyn;
typedef struct { unsigned st_name; unsigned char st_info, st_other; unsigned short st_shndx; u64x st_value, st_size; } X217Sym;
typedef struct { u64x r_offset, r_info; long long r_addend; } X217Rela;

static u64x x217_hex(const char *s, int *i) { u64x v = 0; for (;;) { char c = s[*i]; int d = c >= '0' && c <= '9' ? c - '0' : c >= 'a' && c <= 'f' ? c - 'a' + 10 : -1; if (d < 0) break; v = v * 16 + (u64x)d; (*i)++; } return v; }

/* lowest mapping of a file whose path ends in libgcastartup.so */
static u64x x217_base(void) {
    long fd = x217_sc(56, -100, (long)"/proc/self/maps", 0, 0, 0, 0);
    if (fd < 0) return 0;
    static char buf[8192]; static char line[1024];
    int ll = 0; u64x best = 0;
    for (;;) {
        long r = x217_sc(63, fd, (long)buf, sizeof(buf), 0, 0, 0);
        if (r <= 0) break;
        for (long i = 0; i < r; i++) {
            char c = buf[i];
            if (c != '\n') { if (ll < (int)sizeof(line) - 1) line[ll++] = c; continue; }
            line[ll] = 0;
            if (x217_find(line, (u64x)ll, "libgcastartup.so") >= 0) {
                int k = 0; u64x a = x217_hex(line, &k);
                if (!best || a < best) best = a;
            }
            ll = 0;
        }
    }
    x217_sc(57, fd, 0, 0, 0, 0, 0);
    return best;
}
static int x217_mprot(u64x addr, int prot) {
    u64x pg[2] = {4096, 16384};
    for (int k = 0; k < 2; k++) {
        u64x a = addr & ~(pg[k] - 1), e = (addr + 8 + pg[k] - 1) & ~(pg[k] - 1);
        if (x217_sc(226, (long)a, (long)(e - a), prot, 0, 0, 0) == 0) return 0;
    }
    return -1;
}
static int x217_streq(const char *a, const char *b) { while (*a && *a == *b) { a++; b++; } return *a == *b; }

int x217_install(void) {
    if (x217_st[0] == 1) return 1;
    u64x base = x217_base();
    if (!base) return x217_st[0] = -2;
    X217Ehdr *eh = (X217Ehdr *)base;
    if (eh->e_ident[0] != 0x7f || eh->e_ident[1] != 'E' || eh->e_ident[4] != 2 || eh->e_type != 3) return x217_st[0] = -3;
    X217Phdr *ph = (X217Phdr *)(base + eh->e_phoff);
    X217Dyn *dyn = 0;
    for (int i = 0; i < eh->e_phnum; i++) if (ph[i].p_type == 2) dyn = (X217Dyn *)(base + ph[i].p_vaddr);
    if (!dyn) return x217_st[0] = -4;
    u64x jmprel = 0, pltsz = 0, symtab = 0, strtab = 0;
    for (int i = 0; dyn[i].d_tag; i++) {
        long long t = dyn[i].d_tag; u64x v = dyn[i].d_val;
        if (v && v < base) v += base;
        if (t == 23) jmprel = v; else if (t == 2) pltsz = dyn[i].d_val; else if (t == 6) symtab = v; else if (t == 5) strtab = v;
    }
    if (!jmprel || !pltsz || !symtab || !strtab) return x217_st[0] = -5;
    u64x *gss = 0, *gcs = 0, *giv = 0, *gil = 0;
    X217Rela *r = (X217Rela *)jmprel;
    for (u64x i = 0; i < pltsz / sizeof(X217Rela); i++) {
        if ((r[i].r_info & 0xffffffffu) != 1026) continue;           /* R_AARCH64_JUMP_SLOT */
        X217Sym *s = (X217Sym *)(symtab + (r[i].r_info >> 32) * sizeof(X217Sym));
        const char *nm = (const char *)(strtab + s->st_name);
        u64x *slot = (u64x *)(base + r[i].r_offset);
        if (x217_streq(nm, "glShaderSource")) gss = slot;
        else if (x217_streq(nm, "glCompileShader")) gcs = slot;
        else if (x217_streq(nm, "glGetShaderiv")) giv = slot;
        else if (x217_streq(nm, "glGetShaderInfoLog")) gil = slot;
    }
    if (!gss || !gcs) return x217_st[0] = -6;
    if (*gss == (u64x)(void *)x217_hShaderSource) return x217_st[0] = 1;
    x217_ss = (PFN_SS)(void *)*gss; x217_cs = (PFN_CS)(void *)*gcs;
    x217_giv = giv ? (PFN_GSIV)(void *)*giv : 0; x217_gil = gil ? (PFN_GSIL)(void *)*gil : 0;
    if (!x217_ss || !x217_cs) return x217_st[0] = -7;
    if (x217_mprot((u64x)gss, 3) || x217_mprot((u64x)gcs, 3)) return x217_st[0] = -8;
    __atomic_store_n(gcs, (u64x)(void *)x217_hCompileShader, __ATOMIC_RELEASE);
    __atomic_store_n(gss, (u64x)(void *)x217_hShaderSource, __ATOMIC_RELEASE);
    x217_mprot((u64x)gss, 1); x217_mprot((u64x)gcs, 1);
    return x217_st[0] = 1;
}
#else
int x217_install(void) { return 0; }
void x217_test_set(PFN_SS ss, PFN_CS cs, PFN_GSIV giv, PFN_GSIL gil) { x217_ss = ss; x217_cs = cs; x217_giv = giv; x217_gil = gil; }
void x217_test_ss(GLuint sh, GLsizei count, const GLchar *const *str, const GLint *len) { x217_hShaderSource(sh, count, str, len); }
void x217_test_cs(GLuint sh) { x217_hCompileShader(sh); }
#endif

/* JNI: s(I mode) mode bit 0 = enable, bit 1 = force QUAD_BAYER; installs once when enabled; returns install rc.
 *      u(I i) -> counter i (0..23), 100.. -> chars of the compile-failure log (0 at the end). */
__attribute__((visibility("default"))) int Java_X96Cfa187_s(void *env, void *cls, int mode) {
    (void)env; (void)cls;
    x217_force = (mode & 2) ? 1 : 0; x217_st[12] = x217_force;
    if (!(mode & 1)) { x217_on = 0; x217_st[7] = 0; return x217_st[0]; }
    int rc = x217_install();
    x217_on = rc == 1; x217_st[7] = x217_on;
    return rc;
}
__attribute__((visibility("default"))) int Java_X96Cfa187_u(void *env, void *cls, int i) {
    (void)env; (void)cls;
    if (i >= 0 && i < 24) return x217_st[i];
    if (i >= 100 && i < 100 + (int)sizeof(x217_log)) return (unsigned char)x217_log[i - 100];
    return 0;
}
