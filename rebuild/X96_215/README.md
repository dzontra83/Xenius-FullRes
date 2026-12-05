# X96_215 — 214 + fixes for dark ZSL areas, tele GR edge fill and a hot-pixel guard

Owner (07:57): HDR+E is fine; ZSL still has problems in the darkest places; no hot dot for now. Owner then said "build away" (08:01).

## What the 214 raw dumps and JPEGs showed

Main ER ZSL shot `075444187`:

- In the RAW, the kitchen island is dark green.
- In the JPEG, the island came out near-black with red/blue blotches (mean 6/4/9).
- Cause 1: ER/SR ZSL ran 0.74 EV under on purpose (`X96_202`, 1/36 s ISO 668 against a 1/20 s ISO 1212 viewfinder).
- Cause 2: the 212 chroma NR ran at only s = 43 (viewfinder ISO 1212).

## Changes

1. **Deep-shadow chroma NR** (native `c212` flag 8, `crg212`):
   - Shadows at luma ≤ 24 get full chroma NR, fading out by luma 64, whatever the scene ISO.
   - Near-black pixels (luma < 12) lose their colour.
   - Result on the owner's JPEG: the blotches on the island are gone. The oranges, the bowl and the teal island side keep their colour.
   - `Download/x96_shadowcnr215_off.txt` turns it off.
2. **The X96_202 ZSL −0.74 EV is now opt-in**, giving about 1.7× more light in ER/SR ZSL.
   - `Download/x96_ersr_ev_on215.txt` brings it back.
   - `x96_ersr_ev_off203.txt` no longer exists.
3. **Tele GR edge fill.** The tele RAW is 8160 columns wide in an 8192-wide buffer. The 32 zero columns made a black strip at the bottom of every tele GR JPEG.
   - Native `e()` fills the zero right-edge columns from 4k columns to the left, so each filled pixel keeps its colour.
   - On the owner's tele dump: 32 columns filled, no zeros left.
   - It runs on GR frames before the probe and the hot-pixel pass.
   - Log: `X96_215 EDGE_FILL 32 …` (at most once per 2 s). `x96_edge215_off.txt` turns it off.
4. **Hot-pixel passes skip clipped photosites (≥ 1000).**
   - The 214 HDR+E log fixed 40–80 "hot pixels" per frame. The probe showed outliers at 1023, mostly clipped reflections in the chrome lamps.
   - Dim hot photosites are still fixed.

## Hashes

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_215_UNSIGNED.apk` (293,544,212 B) | `2cbfc6e002553536cb0188b464ff96d0722ef36c5d6c54cf647cf88428178000` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_215.dex` | `a45f4268f5095b73f05b71fb1659aa885c0f12145a32072161ccf6629b1de41f` |
| `libx96cfa187.so` | `116c424dcd653187c0971828fbdce311555d23ddff3022bf2f5da9a1359c3247` |
| `helper_gen.py` (214 + `patch215.py`) | `ed7b0f72870a6733429bf8dbbe672d2a5166b81176cf6fa9e00769c2af5b8fde` |

## Tests

- `test_215.py`: 42 checks. It replaces `test_214.py` and adds the flag-8 cases and the `edge215` gates and log.
- `test_zsl186.py`: 202 is now opt-in.
- All other interpreter tests pass.
- `tyck.py`: 190 methods, 0 problems.
- Native host tests:
  - `test_c215.c`: edge fill, clipped-highlight guard, near-black chroma 14.0M → 0.6M;
  - `test_c213.c`, `test_c212.c`, `test_hot209.c`, `test_hotq210.c` and `test_cfa187.c` all pass.
- The aarch64 lib has no imports, no relocations and no calls out.

Credit: Ed (RawR). Idea credit: Ray.
