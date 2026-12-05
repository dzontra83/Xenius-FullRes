# X96_201 — 200 + opt-in forced Bento for ER / SR ZSL

17:31-17:33 (200), same room: GR ZSL (forced Bento) keeps the wall lamp; ER HDR+E, SR HDR+E and SR ZSL clip it
(p99.9 of the final RGB 246-255). No regression: ER/SR/HDR+E have run without forced Bento since 194 - the difference is
only visible now that GR handles highlights better. 193's ER-white / SR-black failure used our regular/16 frame;
since 197 the short frame is GCam's own ultrashort, so ER/SR ZSL might work with the force now.

201: `bento192` also forces Bento in ER / SR ZSL when `Download/x96_bento_ersr201_on.txt` exists (opt-in for the test).
Physical TCR stays GR-only; HDR+E unchanged (GCam's own HDR+E bracket).

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_201_UNSIGNED.apk` (293,534,059 B) | `3fcfbd1e8bb68d5bf11050d37db659733f7b0ad9e40cced807464e32b052acdb` |
| `classes5_201.dex` | `cc4fe90625d4a9278f94727730d3d3a06a7f78606b6b78eb3191cbd943300f79` |
| `helper_gen.py` (200 + `patch201.py`) | `a22c4225f8fc01cc1fbf763930bf99f20a1d9f0eefe7ccd3b50a26db46b5a1a8` |
| `classes_192.dex` (unchanged) | `c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e` |

Rebuild as X96_200 with `patch201.py` / `classes5_201.dex` / `build_x96_201.py`. Tests: `test_201.py` (21), `test_200.py`
(12), `test_bento191.py` (31), `test_zsl186.py` (41), `test_meter187.py` (20), `test_retry185.py`; `tyck.py` 171
methods, 0 problems. Credit: Ed (RawR).
