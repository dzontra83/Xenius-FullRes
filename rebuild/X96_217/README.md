# X96_217 — 216 + GR1 (quad-corrected Sabre), stuck-pair hot pixels, mode list

Owner (08:44), after testing 216 on SR, GR and ER: hot pixels remain on SR and GR. Build 217 with both steps of the
MSL-style Sabre plan, rename GR to GR3, add a new GR1, and use a drop-down list instead of the toggle.

## What the 216 test showed

- All three shots logged `X96_216 EDGE_FILL 32 columns, 16 rows`. The black strips are gone.
- The "hot pixel" is a blue dot in ER and SR at sensor position (3307, 4370/4371), on the main camera:
  - It is a stuck **pair**: two adjacent photosites in one column of a quad cell, both bright.
  - The owner's main ER dump (from 07:57) has three more pairs at the same kind of position: (1999, 1294/1295), (5677, 2336/2337) and (6176, 3288/3289).
  - `hotq210` only repaired single photosites. For each pixel of a pair, the other one counts as a bright cell-mate, so the pair was never repaired.
  - SR comes out of vivo's remosaic as Bayer, which spreads the pair into a small blob.
  - GR had no hot-pixel pass at all.

## Changes

1. **Stuck pairs** (native `hotq210`, plus a new native `k()`):
   - **Quad frames (ER before Ed's remosaic, and now GR too):** a pair candidate is a column whose two photosites are both hot against the same-colour cells 4 px away, while the cell's other column is not. It is repaired only at a known defect:
     - the four pairs from the dump are seeded;
     - any other location is learned once it shows up in 3 separate shots. A defect sits at the same photosite in every shot, a small light does not.
     - The fix copies the other column's photosites (same colour, same cell).
   - On the owner's three main RAW dumps the seeded pair is repaired: 142/143 → 64/65.
   - **SR:** `srdef217` → `k()` repairs the known defects on vivo's Bayer frame. In an 8×8 window around each defect, a photosite more than 2× above its same-colour ring + 16 is set to the ring level. Log: `X96_217 SR_DEFECT fixed=N`.
   - Main camera only. `x96_hotpix209_off.txt` still turns the hot-pixel passes off.
2. **GR1** (mode 3) sends quad RAW16 to GCam with the quad CFA, like GR, but merges with LMC's own merge setting (Sabre, merge 1, as ER/SR use).
   - GCam's Sabre already has a quad path (`#define QUAD_BAYER`). Its extraction shader builds each 2×2 cell from four neighbouring quads, so virtual pixel v sits at physical v − {0,2,1,1}[v & 3]. This mapping was confirmed by running GCam's own extraction GLSL on Mesa. The guide and merge shaders then treat that grid as a regular Bayer, which is where the maze comes from.
   - Native `s()` (`native/x217gl.c`) hooks GCam's `glShaderSource` / `glCompileShader` imports: it patches libgcastartup.so's GOT, which is RELRO, using `mprotect`.
   - When a Sabre merge or guide shader defines `QUAD_BAYER`, its function is renamed and our quad-aware version is inserted before `main()`:
     - **merge** (`x217_merge.glsl`): RBF over the physical 3×3, each photosite at its true position;
     - **guide** (`x217_guide.glsl`): least-squares plane through each group of 8 greens at their true positions, with a calibrated noise term.
   - Bayer programs (ER, SR, other lenses, GR3) never define `QUAD_BAYER` and pass through unchanged.
   - If a rewritten shader fails to compile, the original source is put back and compiled again; the failure and its compile log are recorded.
   - Markers:
     - `x96_sabrequad217_off.txt` turns the hook off;
     - `x96_sabreforcequad217_on.txt` forces `#define QUAD_BAYER` into Sabre programs if GCam built them without it.
   - Log at camera open: `X96_217 SABRE_QUAD hook rc=` (1 = installed).
   - Log after each GR1 shot: `X96_217 SABRE_QUAD … sabreMerge= quadBayer= mergeQuadFixed= guideQuadFixed= compiledOK= compileFailedPutBack=`.
   - Idea credit: MSL (Bunsaku 2.55). The code is our own; nothing was taken from MSL's libraries.
3. **GR → GR3** (label and file suffix `_9.6-GR3`); GR1 uses `_9.6-GR1`.
   - GR-only paths also run for GR1: pace, meter, TCR, dark-plan accept, and skipping the 202 exposure change.
   - Merge-3-only paths stay GR3-only: `equals` (merge 3 + Sabre MTK fix off), `m3` (RAW10 pack), and the Bento force.
4. **Panel button:** a list (ER / SR / GR3 / GR1) replaces the cycling toggle.
   - classes4 `OptionsButton.onClick` tag 10 is patched in place (`patch_dex217.py`, existing ids only): it calls `acquire.equals(Activity)`, which shows the `mode217` dialog.
   - The choice is saved with commit, the camera restarts, and `X96_217 50 MP mode -> N` is logged.

## Shader tests (Mesa llvmpipe, GCam's own GLSL)

GCam's blocks are extracted locally with `tools/x217/extract_gcam_glsl.py`; they are not committed.

| Test | Native quad Sabre | X96_217 |
|---|---|---|
| 10-frame merge, random sub-pixel shifts: green RMSE, fine lines | 0.134 | 0.089 |
| zone plate | 0.162 | 0.102 |
| text-like blocks | 0.197 | 0.155 |
| guide: edge direction error at 20°, 70°, 110°, 160° | 3.6–4.0° | 1.3° |
| guide: edge coherence | 0.70–0.91 | 1.00 |
| flat noise: tensor trace vs. noise term | matches (75 / 75) | matches (20 / 20) |

- The C rewrite compiles for RGGB, BGGR, GRBG and GBRG, and for the forced-QUAD variants.
- Bayer and SABRE_RGB programs pass unchanged.
- A compile failure puts the original back: `native/test_x217gl.py`, 34 checks.

## Hashes

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_217_UNSIGNED.apk` (293,561,017 B) | `f9d3278ebc8d473db5bea287acf0612dc240299573ac4b4c1e3e1539e4174dff` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes4_217.dex` (`patch_dex217.py` on the 174 classes4) | `d34a34eb14bbf6d34ef31f18344227ff4be0f0670c5969e6cd14e77a6d4b5dd5` |
| `classes5_217.dex` | `0d8a42bb680be56dd9e01c33999b41f681183ae7ac07a0078f6e3a5a75d2106e` |
| `libx96cfa187.so` (`cfa187.c` + `x217gl.c`) | `1f972f94214465dce0a767fc40b4ba2bfc599e8190fb6ba5ef3051dda798dd8e` |
| `helper_gen.py` (216 + `patch217.py`) | `d8b968aba9b6153c9c9a9e66e3b738886b220fc1a2ba9933a9b5cd7603bf9f72` |

To build the lib, run `python3 native/gen_x217_glsl.py`, then the usual clang command with `cfa187.c x217gl.c` (still no imports, no relocations).

## Tests

- `test_217.py`: 80 checks (it replaces `test_216.py`). It covers:
  - mode labels, CFA, `m3` and `equals` for modes 0–3;
  - the mode list dialog and choice;
  - `sq217` / `sqlog217`;
  - `srdef217`.
- All other interpreter tests pass.
- `tyck.py`: 195 methods, 0 problems.
- Native host tests:
  - `test_c217hot.c`: the seeded pair is repaired, a new pair is learned at shot 3, a light is kept, the SR blob is repaired;
  - all earlier host tests pass.

Credit: Ed (RawR). Idea credit: Ray, MSL.
