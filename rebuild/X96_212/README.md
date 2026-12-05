# X96_212 — 211 + Ray-style night pipeline

Owner 22:00, with Ray's UI screenshots: Ray's 50 MP night shots use ISO 800 on main (1/10 s) and on tele (1/15 s).
Owner's words: "let's do it like Ray". Ray's approach (idea credit: Ray; all code here is original):

- hard ISO 800 and longer ET;
- strong chroma NR, no luma NR;
- dark night rendering.

## Changes

1. **Hard analog ISO 800 on main (`3`) and tele (`5`)** (`bal212`). Applies at all three exposure sites:
   - the ZSL 174 policy;
   - HDR+E;
   - the 186 ZSL plan.

   How the exposure is set:
   - ET = ET × ISO / 800;
   - ET is capped at 100 ms for ZSL main, 66.7 ms for ZSL tele, and 200 ms for HDR+E;
   - ET is never shorter than requested;
   - ISO stays 800 even when the cap leaves the frame darker. This is Ray's dark night look. A night tele ZSL frame
     gets about one third of the 211 exposure.

   UW keeps `bal209`. Log: `X96_212 RAY_ISO main ZSL ET=… ISO=… -> ET=… ISO=800 exposure kept=NN%`.
2. **Viewfinder ISO frozen at the shutter** (`freeze212`, `X96VISO` → `X96SVISO212`). It is frozen at:
   - x143save;
   - the 186 plan;
   - the 149 bracket.
3. **Night pass on GCam's final RGB** (`crg212`, native `X96Cfa187.c` in `libx96cfa187.so`). It runs after libtbin's
   `N.y` on rear cameras.
   - **Chroma NR.** Strength s = (viewfinder ISO − 800) × 256 / 2400 (0 at ISO 800, full at ISO 3200).
     - U and V are taken at 1/4 resolution and get 5 à-trous passes, reaching about 124 px.
     - Each tap is weighted by its luma and chroma difference. Thresholds are relative to the local brightness and to
       the measured noise floor, so the borders of dark, low-contrast objects keep their colour.
     - Per-pixel colour speckle below 8 levels is cored.
     - Luma is kept exactly, using ×256 math.
   - **Pink highlight fix.** It targets clipped highlights where R ≈ B > G, such as the white tile at 239/232/239 in
     `IMG_20261204_175150736`. G is raised to min(R, B): fully at G ≥ 232 with |R − B| ≤ 4, fading out by G 200 or
     |R − B| 16.
     - Pinks with G < 200 or with R ≠ B are not touched.
     - This is a different case from the 195/196 forced-Bento lamp pink.
   - Log: `X96_212 NIGHT_RGB s=… flags=… viewfinderISO=… changed=… ms=…`. Flags: 1 = chroma NR, 2 = pink fix.
4. **The X96_154 shadow curve is skipped at night** (s ≥ 128, i.e. viewfinder ISO ≥ 2000). Brighter shots keep it.
   Log: `X96_212 SHADOW_CURVE skipped`.
5. **Hot pixels are now measured above black level 64** (10-bit). The test is v − 64 > 2·(m − 64) + 24, in both
   `hot209` (SR, Bayer) and `hotq210` (ER, quad).
   - With the 209/210 test (v > 2m + 32), a dim warm photosite in the dark went through. In the 211 log, `HOT_QUAD`
     fixed a pixel only once.
   - A hot pixel at 150 (86 above black) is now fixed.
   - Gaussian noise frames give 0 false fixes at levels 64/120/400.
6. **Opt-in main focus lock** (`Download/x96_main_aflock212_on.txt`). It works like 208 on tele: AF OFF and
   LENS_FOCUS_DISTANCE = the viewfinder focus. Log: `X96_212 MAIN_AF_LOCK`.
   - The 211 log shows AF state 1 (passive scan) inside main bursts.
   - It stays opt-in because the same lock in X96_076 gave soft main frames.

## Markers (`Download/`)

Force stop after adding a marker; the markers are cached.

| Marker | Effect |
|---|---|
| `x96_ray212_off.txt` | 211 behaviour: `bal209`, no chroma NR, shadow curve as before (the pink fix stays) |
| `x96_cnr212_off.txt` | no chroma NR |
| `x96_hlpink212_off.txt` | no pink highlight fix |
| `x96_lift212_on.txt` | keep the shadow curve at night |
| `x96_main_aflock212_on.txt` | main burst focus pinned at the viewfinder focus |

## Checked on the owner's JPEGs (host, the same C code)

| Test | Result |
|---|---|
| Dark ER kitchen `212517053`, chroma std | U 1.27 → 0.51, V 0.70 → 0.11 |
| Dark ER kitchen `212517053`, luma std and colour means | unchanged |
| Oranges | colours and edges kept |
| Dark GR `212341984` | board/wall colours kept (mean U −6.9/−6.7, V 8.0/8.0) |
| GR tile `175150736` | pale-magenta pixels with G ≥ 230: 7,298 → 0 (67 ms) |
| Processing time | about 1 s per 50 MP frame on the host, single thread |

## Hashes

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_212_UNSIGNED.apk` (293,538,218 B) | `138600aaa1709ee012cbef7bad0eef49c9e62c5191d8e9072faa1f94a051b8b4` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_212.dex` | `7f1e74b4e8430d6071e42d8af988d1dcbb0c298f6c1f54df6415664465d709dd` |
| `libx96cfa187.so` | `4ddcc4c562e0ee1832598292f14673de4282669ef6286008a3d0ce63ccf707f8` |
| `helper_gen.py` (211 + `patch212.py`) | `517ad3a620ecf33e7f3d556a3d82ee48651b189263e3837d349bb616b512707c` |

## Build

```
python3 patch212.py helper_gen.py                       # from the 211 helper_gen.py
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_212.dex
clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld \
  -fvisibility=hidden -Wl,-soname,libx96cfa187.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s \
  -o libx96cfa187.so native/cfa187.c
python3 sysz_run.py build_x96_212.py X96_174.apk XENIUS_X96_212_UNSIGNED.apk
```

## Tests

- `test_212.py`: 23 checks, covering `bal212` caps and fallbacks, `freeze212`, and `crg212` gates and flags.
- All earlier interpreter tests pass. `test_zsl186.py` and `test_bento191.py` gained `or-int/2addr`.
- `tyck.py`: 186 methods, 0 problems.
- Native host tests, built with `-DX96_HOSTTEST`, all pass:
  - `test_c212.c`: chroma NR, gradient, edge and halo, pink and pastel;
  - `test_hot209.c`, `test_hotq210.c`: dim hot pixel added;
  - `test_cfa187.c`.
- The aarch64 lib has no imports, no relocations and no calls out. It uses mmap/munmap through `svc`.

Credit: Ed (RawR). Idea credit: Ray (ISO 800 / chroma NR / dark rendering).
