# X96_213 — 212 + shadow magenta drift fix + RAW probe (no exposure changes)

Owner 23:06 circled the white marble in 9 night shots as pink/mauve.

## What the owner's JPEGs show

Near-neutral pixels keep the lamp's warm hue when they are bright. The darker they get, the more R and B rise against G:

| Shot | Bright neutral (R−G, B−G per 100 luma) | Neutral at luma 8–20 |
|---|---|---|
| 211 tele `212517053` | +15 / −15 | +28 / +22 (purple) |

This drift was already in 211. In 212 the frames are darker, so the marble sits right in the drifting range. A small additive offset that GCam's gain amplifies fits this pattern, so the black level is the main suspect.

## Changes

1. **Shadow tint fix** on the final RGB: native `c212` flag 4, called from `crg212` before the chroma NR. It runs on every rear-camera shot, at any brightness.
   - Per image, the hue of near-neutral pixels below luma 96 is compared with the hue of the bright near-neutral pixels.
   - Only drift toward magenta is removed (U + V > 0). Each component is capped at −4…+12 levels and at Y/3.
   - The correction fades to 0 at black and at luma 128. Luma is kept exactly.
   - On `212517053` at luma 20–40, R−G / B−G per 100 luma went from +30 / −1 to +15 / −17. The bright reference is +13 / −15.
   - Images without drift are not changed (host test: 0 bytes).
   - Log: `X96_213 TINT dU32 dV32 dU64 dV64 (x1/16 level) neutral ref applied: …`.
2. **RAW probe** (native `p`/`d`, read-only, at most once per 1.5 s). It runs on SR (Bayer), GR (quad) and ER (quad) frames, before the hot-pixel pass.
   - Per colour phase R, Gr, Gb, B: the mean ×10 of the darkest 2 % of 64×64 blocks, then the 0.5th percentile.
   - The number of blocks used.
   - The 3 strongest isolated outliers: x, y, value, and the brightest same-colour neighbour at ±4 (quad) or ±2 (Bayer).
   - Expected: equal dark means near 640 (black 64). A spread shows the black-level error. The outliers give the sensor position of the main blue dot.
   - Log: `X96_213 RAW_PROBE id=… quad=… | …` followed by 21 numbers, in the order above.
3. No exposure changes. 212's ISO 800 / ET caps are kept.

## Markers (`Download/`, force stop after adding)

- `x96_tint213_off.txt`: turns off the shadow tint fix.
- `x96_probe213_off.txt`: turns off the probe.
- All 212 markers are unchanged.

## Hashes

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_213_UNSIGNED.apk` (293,544,174 B) | `68e607acf867e53442be87ae8c15143db8a28736a70fdf166a63001b837f808d` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_213.dex` | `fe42fb39835bbab6c014a2ac6fb6d1726bdb7b039c104b8d92a6d16569796fa0` |
| `libx96cfa187.so` | `cbf6e85fd451ddf98d2be6cd1f7dc424484b674b5f4918a8ae9c1e5412726aa4` |
| `helper_gen.py` (212 + `patch213.py`) | `6c00e009c9bff0ce4c269a266f11f06093ead86f44fb9d08c63a8c8e5ab34a62` |

Build as in X96_212, with `patch213.py` and `build_x96_213.py`.

## Tests

- `test_213.py`: 30 checks, covering 212 `bal212`/`freeze212`/`crg212` with tint flags and log, plus `dlog213` and `probe213` gates. It replaces `test_212.py`.
- All earlier interpreter tests pass.
- `tyck.py`: 188 methods, 0 problems.
- Native host tests: `test_c213.c` (drift removed 0.352 → 0.068, luma kept, no-drift image untouched; probe dark levels and the 2-photosite blue cluster position), plus `test_c212.c`, `test_hot209.c`, `test_hotq210.c` and `test_cfa187.c`.
- The aarch64 lib has no imports, no relocations and no calls out.

Credit: Ed (RawR). Idea credit: Ray.
