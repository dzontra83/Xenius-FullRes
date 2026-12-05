# X96_216 — 215 + edge fill for the main camera (ER, SR, main GR)

What the owner's 215 test showed (08:22, 15 JPEGs plus the log):

- Tele GR is clean. Every GR shot logged `X96_215 EDGE_FILL 32`, and the GR JPEGs have no black strip.
- Every ER and SR JPEG still has a black strip about 31 px tall at the bottom and about 16 px wide down the left side (portrait). Main GR (camera 3) still has the left strip.
- JPEGs going back to 4 Dec show the same, so this was already there before 215.
- Dark ZSL areas, brightened 3–6×, show luma grain and no red/blue blotches. All 15 night passes ran with `flags=15`. There is no `X96_202` line.

## Cause

The main quad sensor delivers 8160 × 6128 real photosites; the owner's main ER dumps are 8160 × 6128. GCam, however, gets an 8192 × 6144 frame. That leaves 32 zero columns at the right and 16 zero rows at the bottom of the landscape frame. In the portrait JPEG they show up as the bottom and left strips.

## Changes

1. Native `e()` now also fills 4..64 all-zero bottom rows, each from the row 4k above, so it keeps its quad/Bayer colour.
   - It returns columns + 512 × rows, plus 65536 when the caller should log.
   - Tested on the owner's real main ER dump padded to 8192 × 6144: 32 columns and 16 rows filled, 0 zero photosites left.
2. `edge215` now also runs in two more places:
   - on the ER output (after Ed's remosaic, before the hot-pixel pass), which is the buffer GCam gets;
   - on SR frames.
   - The log line is now `X96_216 EDGE_FILL <c> columns, <r> rows filled`. `Download/x96_edge215_off.txt` still turns it off.

## Hashes

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_216_UNSIGNED.apk` (293,544,623 B) | `97a8a78151125074f621c9ea721b45c6780b3d4edddc9fbdfa404cb1636023c0` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_216.dex` | `ff4aa660be661b79c8f334e1ed27cb4d0b264dbb79bf4be33791176f6a4536b0` |
| `libx96cfa187.so` | `3e5659ecffc6e6fb1842ba2415b52574eba65443e93ca027a83961c801dddf9a` |
| `helper_gen.py` (215 + `patch216.py`) | `8cf7c0e20396bd106db3e0d965511491a7cfe2ee53113e540c09e71f306fe6e3` |

## Tests

- `test_216.py`: 45 checks. It replaces `test_215.py`; the new checks cover the column/row log and the three call sites.
- All other interpreter tests pass.
- `tyck.py`: 190 methods, 0 problems.
- Native host tests:
  - `test_c216.c` (synthetic frame and the real main dump);
  - `test_c215.c`, `test_c213.c`, `test_c212.c` (link with `-lm`), `test_hot209.c`, `test_hotq210.c` and `test_cfa187.c` all pass.

Credit: Ed (RawR). Idea credit: Ray.
