# X96_210 — 209 + UW GR ZSL works again + hot photosites removed before the ER remosaic

Owner 21:29: "UW doesn't work with GR on ZSL", plus remaining artifacts.

1. **UW GR ZSL (a 199 regression).**
   - The UW (camera 4) uses the legacy 155 pacing: 12 initial frames + 16 paced.
   - The X96_199 gate skipped every paced capture ("no lost frame to replace"), so GCam's remaining payload frames
     never arrived: 3× `X96_150 NO_MATCH` (3 s each), and the shot did not finish.
   - 199 assumed a 20-frame initial burst. `init210` now records the initial burst size (`X96INIT210`), and the
     199 gate only skips paces when initial ≥ 20.
   - Main and tele (20 initial) behave as in 199.
2. **Blue dot still in the 21:26 main ER HDR+E shot.**
   - 209's Bayer test after Ed's remosaic did fix 1 pixel per frame, but the remosaic had already spread the hot
     photosite into its neighbours.
   - Main ER now also runs `hotq210` (native `X96Cfa187.g`) on the quad frame before the remosaic. A photosite is
     replaced by the mean of its 3 cell-mates when it is brighter than:
     - 2× its 3 cell-mates + 32, and
     - 2× the same position in the 4 same-colour cells at ±4 + 32 (this keeps real edges that cross a cell).
   - `x96_hotpix209_off.txt` turns off both hot-pixel passes. Log: `X96_210 HOT_QUAD fixed=N`.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_210_UNSIGNED.apk` (293,532,725 B) | `67706fec1aa6c91ef38d78b182dcb4a2916737d9e7e3f7d51ea72987e4b7c65c` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_210.dex` | `9c18e91518a2c00f7916aa6d62690f469f2b0a531b819d174031c88c9ffc7c99` |
| `libx96cfa187.so` (`native/cfa187.c`) | `e0a9a7d86517827eae5f15577acae0fec05e1e656833593d5c037e4200166d89` |
| `helper_gen.py` (209 + `patch210.py`) | `15f13333852cdc42c82954d658d6e6e04a2049ad664b35e469b71fc57317d0b0` |

Tests:
- `test_pace199.py`: 11 checks. New ones: initial 12 or 16 still paces, initial 20 keeps the 199 gate, and
  `init210` stores the size.
- `native/test_hotq210.c`:
  - 3 planted hot photosites fixed;
  - no false positives on an edge cutting through cells;
  - a 4×4 light left alone;
  - about 39 ms on the host.
- Earlier tests pass.
- `tyck.py`: 182 methods, 0 problems.

Credit: Ed (RawR).
