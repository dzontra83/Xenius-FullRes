# X96_187 — GR metering fix (+ 186 ZSL plan + 185 retry)

Not device-tested. Fallbacks: signed 186, 174.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` (293,507,074 B) | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_187_GR_METER_UNSIGNED.apk` (293,535,896 B) | `8297088f454d67163bed57757d18497f06e618b922147b01dae11c13a94544b3` |
| `classes5_187.dex` (helper) | `9592af9add5214f727c91bebd2327dfcd76b4e5ecd5f23813b7a25e88a063c7f` |
| `classes_187.dex` (Lila.B hook) | `85b8da7e780c60e4a945823a1704c569eedcf2226cc7cdf9bc7a853bc7255b81` |
| `libx96cfa187.so` | `d03e1208a104e845c3736cafb95eb5fbace6c74519e60bd959e5b3bdfb60804b` |
| `helper_gen.py` (186 + `patch187.py`) | `a9e382366d7f4efe65ddc33e4af1fb2d540d710f1039b3e0e53a28b7fab1b13e` |

## Problem (owner log 2026-12-04 07:05, makernotes)
GCam judges the scene twice: from the 12 MP viewfinder frame when it plans the burst (`BuildPayloadBurstSpec`, "Computing AE from raw frame") and again from the 50 MP base frame. In ER they agree (93 vs 80 lux). In GR the planning estimate was ~2.9x too bright on all 4 shots (239/235/16.4/16.7 vs 84/79/5.6/5.7 lux), so GR shots were planned ~1.5 EV short and then got "Further global digital gain" 1.41/1.55 (room) and 2.55/2.87 (kitchen) vs ER 0.89 = extra noise.

Cause: GR sets the camera's GCam StaticMetadata CFA to quad (Ltbt.x, `acquire.hashCode()` = 5) because the 50 MP payload is quad. The 12 MP metering frame is standard Bayer but is read with that quad CFA. Google's own design avoids this: `Likd.a` (Gcam#provide) adds a separate `kRearRegularMaxRes` StaticMetadata (StandardToQuad CFA, max-res size) next to the standard 12 MP one; our port has one entry per camera. Host model on the ER photo: reading a standard mosaic as quad leaves R/G at 0.91/0.77 but B at 3.28x.

## Fix
- `classes.dex`: `Lila.B` (the BuildPayloadBurstSpec caller) now calls `acquire.apply("ISO", meteringFrame)` right before `Lila.d` converts the frame (22 words, same reflection pattern Lila.d already uses; only `Lila.B` changed).
- helper `meter187`: in **GR + 50 MP + rear camera**, for a RAW_SENSOR frame ≤ 4096 wide with one plane, pixel stride 2 and a direct writable buffer, it rearranges the pixels in place from standard to quad order with `libx96cfa187.so` (pure 4x4-block permutation, no value changes), so GCam's quad reading sees the right colours. Host model after the permutation: R/G/B ratios 1.000. A frame already permuted (same timestamp, e.g. two shots metering the same ZSL frame) is never permuted twice.
- Only the planning metering frame: not AddViewfinderFrame, not the AF spec, not payload frames. ER, SR, 12 MP and front unchanged.
- Log: `X96_187 GR_METER standard->quad ts=… 4080x3064 rs=… rc=1 ns=…` (native time). Skips are logged.
- Rollback: `Download/x96_grmeter187_off.txt` (force-stop, reopen). 186 and 185 markers still work.

Expected effect in GR: GCam's metering lux ≈ base-frame lux (makernote), plans ~1.5 EV longer/brighter than 186, "Further global digital gain" near 1.0 like ER, less noise. Final brightness should stay about the same (GCam's target). Highlights should stay protected: the plan then matches what GCam's base-frame AE asks for (as ER, which is already correct).

## Verification (host only, no ART/device)
- `native/test_cfa187.c`: 4080x3064 random frame, every quad cell holds exactly its block's same-colour pixels, padding untouched, inverse restores bytes, bad args rejected. `.so` has no imports, 16 KiB pages, reproducible.
- `test_meter187.py` executes the generated `meter187` bytecode: GR main/UW/tele permuted with (addr, 4080, 3064, rowStride, 0); ER, SR, 12 MP, front, no camera, marker, RAW10, 50 MP 8192/8160 frames, two planes, pixel stride 1, short/read-only/heap buffer, non-frame argument: not touched; same frame twice: once.
- `test_zsl186.py` (39) and `test_retry185.py` still pass on the 187 helper. `tyck.py` 163 methods 0 problems; symbolic diff vs 186: +`meter187`, +`X96Cfa187.<clinit>`, `apply` changed (the one branch). `patch_dex187.py` asserts only `Lila.B` changed in classes.dex.
- APK: 2,563 entries; only classes.dex and classes5.dex changed; lib added stored and 16 KiB aligned after libx96shadow154.so.

## Rebuild
```sh
clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden \
  -Wl,-soname,libx96cfa187.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s -o libx96cfa187.so native/cfa187.c
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_187.dex       # already patched
python3 tyck.py classes5_187.dex && python3 test_meter187.py && python3 test_zsl186.py classes5_187.dex
python3 patch_dex187.py /path/to/XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk       # -> classes_187.dex
python3 sysz_run.py build_x96_187.py /path/to/XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_187_GR_METER_UNSIGNED.apk
```

## Device test (owner)
GR, the same two scenes (room with lamp, dim kitchen), ZSL and HDR+E each; then one GR ZSL with `x96_grmeter187_off.txt` (= 186). Return JPEGs + `x96.txt`.
- Log: `X96_187 GR_METER standard->quad … rc=1 ns=…` once per shot.
- Makernote (I'll decode): metering `log_scene_brightness` ≈ base-frame value; `Further global digital gain` ≈ 1.
- Look at: noise in the kitchen, lamp/wall highlights (must stay as good as 186), shutter feel (the permutation should take a few ms).
- If anything looks wrong (colour cast, odd exposure, crash on shot): create the marker and tell me.
