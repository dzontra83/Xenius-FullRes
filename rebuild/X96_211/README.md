# X96_211 — 210 + stock noise model for dark ZSL

Owner 21:34: colour blotches and purple/blue mottling in the deep shadows of dark ZSL (and ER/SR). Only GR HDR+E is
fine. Owner 21:37: build option 2.

- **Cause:** `X96_154` tells GCam that ZSL noise is S ×0.38 / O ×0.22 of the vivo profile. GCam therefore
  under-denoises, and at high ISO the low-frequency chroma noise stays in the shadows.
- **211:** when this burst's requested ISO (`X96RISO`, after the 209 caps) is ≥ 800, the ZSL noise profile goes to
  GCam unchanged (stock).
- **Unchanged:**
  - brighter ZSL keeps ×0.38 / ×0.22;
  - HDR+E keeps ×0.5;
  - ER/SR remosaic is not changed (option 1 not built).
- `Download/x96_zslnoise211_off.txt` gives 210 behaviour. Log, once per shot: `X96_211 ZSL noise model stock`.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_211_UNSIGNED.apk` (293,532,624 B) | `98d502dc73e34c8442f9316bf87952c6f0aa8b062979b3d933f1fdd5ddcd56d6` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_211.dex` | `3fe9815103c19fab123baadcb2a86d0c5b9e064d1dc71f743a565bdfb9559a0e` |
| `libx96cfa187.so` (unchanged from 210) | `e0a9a7d86517827eae5f15577acae0fec05e1e656833593d5c037e4200166d89` |
| `helper_gen.py` (210 + `patch211.py`) | `ffc04c0032bcbb6d9e6d7c76bc93e26c8741e64733e08dc861fe8b4365582847` |

Tests:
- Earlier tests pass.
- `tyck.py`: 182 methods, 0 problems.
- The new branch was checked in the disassembly.

Credit: Ed (RawR).
