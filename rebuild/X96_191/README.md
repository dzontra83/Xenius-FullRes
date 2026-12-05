# X96_191 — 190 + Bento ultrashort at regular/16 + opt-in preview pause (MSL-style probe)

Not device-tested. Fallbacks: 190 (device-confirmed), 188, signed 187, 174.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_191_BENTO16_UNSIGNED.apk` (293,534,720 B) | `6aaef3c316179fed935099716adfd115e1d3a847f72065e7207fda16587dfe49` |
| `classes5_191.dex` | `35152e347341007731c9bf51f281da4e28cafb35689f8f7cf7f512a8925c9842` |
| `helper_gen.py` (190 + `patch191.py`) | `aaba489565c368b9441a36f955a8321007b3c3e870b9c164aa6c6ecfa5cdfa6b` |
| `classes.dex`, `libx96cfa187.so` | unchanged from 187 |

## 190 device result (10:05-10:10)
Bento slot correct every shot; `Bento applied: true` in ZSL and HDR+E in the same harder scene (ET ratio ~2.1, TET
ratio 3.2). Single-group plans (AE predicts 0 % clipping) have no ultrashort, so no Bento in either mode.

## Change (`patch191.py`; symbolic diff vs 190: +`u191`, +`vparm191`, +`pause191`; `zsl186`, `fire150`, `clear150`, `X96C.result150`)
1. **Bento 16x (default ON, ZSL only).** MSL captures its ultrashort at normal exposure / factor with the normal
   gain kept (GCam V4 default 8, MSL 32). `u191`: ultra ET = regular ET / 16 (floor 0.1 ms), ISO = regular ISO; used
   only if darker (ET×ISO) than GCam's own planned ultrashort, otherwise GCam's plan is kept. GCam sees the real
   ET/ISO through the 153 metadata join. HDR+E unchanged (GCam's own short frame).
   Marker `Download/x96_bento16_off.txt` → 190 behaviour. Log `X96_191 BENTO16 ultra ET=… ISO=… (regular ET/16 …)`
   or `… kept GCam ultrashort plan`.
2. **Preview pause probe (default OFF).** MSL pauses the preview while the sensor streams full-res RAW. Marker
   `Download/x96_vfpause191_on.txt`: before the initial 50 MP captureBurst `stopRepeating()` and a 1.5 s window; on
   every 50 MP result inside the window GCam's re-sent repeating request is stopped again; the first result after
   the window re-sends the viewfinder (`X96V.ri`). GCam also re-sends at the end of the shot. Logs
   `X96_191 VF_PAUSE armed / preview stopped / VF_RESUME`. Expect a frozen viewfinder for ~1.5 s.
   Measure: time shutter → first RAW50 frame, frame spacing, BUFFER_LOST count, with and without the marker.

## Rebuild
```
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_191.dex   # already patched
python3 sysz_run.py build_x96_191.py XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_191_BENTO16_UNSIGNED.apk
```
Tests: `test_bento191.py classes5_191.dex` (31 incl. 16x, floor, plan-darker, pause window), `test_zsl186.py` (41),
`test_meter187.py` (20), `test_retry185.py`. `classes_187.dex`, `libx96cfa187.so` from rebuild/X96_187.
