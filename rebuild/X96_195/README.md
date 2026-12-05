# X96_195 (195B) — 194 + pink/magenta highlight fix after forced Bento (GR ZSL only)

Owner 13:36 (194, GR ZSL, restaurant lamps): forced Bento leaves pink/purple lamp interiors. Makernote: 16x ultra frame,
"Bento is boosting … 15.9", ultra merge factor 0.02, channel gains R 1.43 / G 0.90 / B 2.26. Likely cause: in the long
frames green (largest raw signal) clips first while R/B do not; GCam's Bento path keeps those highlights instead of
whitening them, so after white balance they turn pink / magenta (values 130-200, not at 255).

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_195B_PINKFIX_UNSIGNED.apk` (293,563,809 B) | `cbfc3ef26fd585accb3e089b5a5246402c8ba25e3fe91b65b5f62bad513cea50` |
| `classes5_195.dex` | `ca11bee17806f1e3d49f6c9b2f17e902b5e87aae7f65d6c9d862a8973c96952a` |
| `libx96pink194.so` (from `native/pink194.c`) | `a431216c90c58084133c714041fbeaed6f7054cbba8f619c421abac858f362d5` |
| `classes_192.dex` (unchanged) | `c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e` |
| `helper_gen.py` (194 + `patch195.py`) | `be6d72d7daffe0a92adf10380b63d6d034229602827dfb96752d7b6503b01217` |

**195 (first APK, ed540488…) crashed at start:** VerifyError, `mk195`/`pk195` passed their Object argument to
`BufferUtils.a(Buffer)` / `InterleavedImageU8.e(IIU)` without check-cast (tyck does not check argument types).
195B adds the two check-casts; nothing else changed.

## Change (`patch195.py`, `native/pink194.c`)
Only for forced-Bento shots (GR, ZSL, 1x - final 8192x6144). Marker `Download/x96_pinkfix_off195.txt` disables.
1. **Clip mask from the RAW** (`mk195`, GR frame path before the RAW10 pack): 16x16 blocks with >= 4 raw values >= 990
   (white 1023), OR over the first 6 frames → 512x384 mask. Log `X96_195 PINK_MASK clipped blocks=N`.
2. **Fix on GCam's final RGB** (`pk195`, start of the final-RGB hook): inside the mask (dilated 2 blocks, outer ring half
   strength) pixels whose green is the lowest channel (pink/magenta) are pulled toward their own luma (neutral white);
   warm whites (G > B) and everything outside clipped areas untouched. Log `X96_195 PINK_FIX pixels=N`.
3. If a new shot starts before the previous forced photo is finished, that previous photo's fix is skipped (log
   `PINK earlier photo still processing` / `PINK_FIX skipped`) - never a wrong mask. Zoomed output (other size): skipped.

Host preview on the 13:36 JPEG with a hand-drawn mask over the lamps: pink/purple → neutral white; whole-frame worst case
(rule without mask) would touch 2.5 % of pixels (red roses, candles, ornaments) - hence the RAW clip mask.
Unverified on device: that GCam's final RGB has the raw frame's orientation (if not, the log shows PINK_FIX pixels but
the lamps stay pink).

## Rebuild
```
clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden \
  -Wl,-soname,libx96pink194.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s -o libx96pink194.so native/pink194.c
python3 patch_dex192.py
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_195.dex     # already patched
python3 sysz_run.py build_x96_195.py XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_195B_PINKFIX_UNSIGNED.apk
```
(needs `libx96cfa187.so` from rebuild/X96_187 and `libx96pink194.so` next to the script; .so files are not committed.)
Tests: `test_195.py` (26), `test_pink195.py` (10, host C), `test_bento191.py` (31), `test_zsl186.py` (41),
`test_meter187.py` (20), `test_retry185.py`; `tyck.py` 172 methods, 0 problems. Credit: Ed (RawR).
