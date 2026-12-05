# X96_192 — 191 + opt-in GCam Bento force (ZSL) + 182 physical TCR port + 184 sharpness fallback fix

Not device-tested. Fallbacks: 191 (device-tested), 190 (device-confirmed), signed 187, 174.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_192_BENTOFORCE_TCR_UNSIGNED.apk` (293,534,366 B) | `d0890e2e8680e1bc6a7dd8c59c2881f165f8131d5efe3facde28df50b5d0a051` |
| `classes5_192.dex` | `fc1f4cebf3a03780a97cab8b080c97ff1dc124f2e236c472a391d1f701894d35` |
| `classes_192.dex` (187 + `patch_dex192.py`) | `c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e` |
| `helper_gen.py` (191 + `patch192.py`) | `75d9c9e255d4eaf4f862dfb9c952ce00141d174dbf14bfd38c254853cd0d62f9` |
| `libx96cfa187.so` | unchanged from 187 |

## Changes
1. **Bento force (default OFF, ZSL only)** — `patch192.py`, `bento192`.
   MSL makes GCam plan/apply Bento through ShotParams `bento_enabled` / `bento_force_apply`. LMC sets both in Lila.M
   from the Bento menu (`OptionsButton.BentoState`). The X96_088 hook already passes the finished ShotParams to the
   helper (`apply(v6, v6)` → `zs`); `bento192` runs just before `zs`: with marker
   `Download/x96_bento_force192_on.txt` and ZSL, it sets both to true through GcamModuleJNI.
   Log `X96_192 BENTO_FORCE ZSL ShotParams bento_enabled=1 bento_force_apply=1`.
   **Unknown:** whether force_apply makes GCam *plan* an ultrashort in single-group scenes (AE predicts 0 % clipping)
   or only forces applying one that exists. Check the makernote: `Bento applied`, ultrashort present in the burst plan
   (`X96_189` / `X96_191 BENTO16` log lines appear only when the plan has an ultrashort).
2. **182 NATIVE_TCR port (default ON in ZSL)** — `tcr192()` = ZSL and no `Download/x96_tcr_legacy182.txt`.
   - The 153 joined frame's `j()` returns a `Lpic` around the physical 50 MP TotalCaptureResult
     (log `X96_192 NATIVE_TCR physicalTS=… originalTS=…`).
   - `a(key)`: `SENSOR_DYNAMIC_BLACK_LEVEL`, `SENSOR_DYNAMIC_WHITE_LEVEL`, `SENSOR_NOISE_PROFILE` from the actual
     result too.
   184 gated this on the 177 slot replay (not in the 174 chain); here it is ZSL-only. HDR+E unchanged.
3. **184 sharpness fallback** — `patch_dex192.py` on `classes_187.dex`: `Limw.onRescore` keeps GCam's native score
   when the sharpness cache has no entry for a frame (was -10 → "unknown sharpness score" in the makernote).

Not included: the 147 SENSOR_RESULT pairing log and the EXIF ultrashort ET (cosmetic); the own-ultra fallback for
single-group plans (waits for the result of 1).

## Test plan
- Default (no markers): ZSL shots as 191; makernote should no longer show "unknown sharpness score" on late frames;
  logcat `X96_192 NATIVE_TCR`. Compare shadows/black level/noise with 191 in the same scene.
- `x96_tcr_legacy182.txt`: 191 metadata behaviour (A/B for item 2).
- `x96_bento_force192_on.txt`: single-group bright scene (191 had no ultrashort): does an ultrashort appear,
  `Bento applied: true`, fewer clipped pixels?

## Rebuild
```
python3 patch_dex192.py                                                    # needs classes_187.dex (rebuild/X96_187)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_192.dex     # already patched
python3 sysz_run.py build_x96_192.py XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_192_BENTOFORCE_TCR_UNSIGNED.apk
```
Tests: `test_192.py` (10), `test_bento191.py` (31), `test_zsl186.py` (41), `test_meter187.py` (20), `test_retry185.py`;
`tyck.py` 169 methods, 0 problems. Credit: Ed (RawR).
