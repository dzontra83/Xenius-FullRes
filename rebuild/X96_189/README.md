# X96_189 — 188 + a real Bento (ultrashort) frame in 50 MP ZSL

Not device-tested. Fallbacks: 188, signed 187, 186, 174.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_189_BENTO_UNSIGNED.apk` (293,535,153 B) | `b2684907d4ac4f09f1aa53b3a56a01b100fc6ff4feaf694c763c35f5d9f6396c` |
| `classes5_189.dex` | `33778243ce7447124018f2c050fbede8595f6a6550b55fe6013ab4dbb634652c` |
| `helper_gen.py` (188 + `patch189.py`) | `b97079abfefbadc5ada8b0366ae249cf4a8288034e04b5519c2e982e9dd1d299` |
| `classes.dex`, `libx96cfa187.so` | unchanged from 187 |

## Why
GCam's ZSL plan has two groups: a short "Bento" highlight frame and the regular frames. Up to 188 we filled every
GCam slot from one 50 MP FIFO, so the Bento slot got a regular-exposure frame and GCam's highlight recovery had
nothing to work with. MSL 2.36 captures a real ultrashort frame for that slot (see `docs/MSL_2.36_TRACE.md`).

## Change (`patch189.py`, symbolic diff vs 188: +`ultra189`; `zsl186`, `fire150`, `clear150`, `takeInner150`, `result150`, `apply` changed)
- `apply("ISO", …)` (187 Lila.B hook) also stores the newest GCam frame timestamp (`X96MTS189`).
- `zsl186`: when the plan is used and its first group is the smaller one (the ultra group), build one extra request at
  that group's ET/ISO (`X96UREQ189`), remember the timestamp of the shutter moment (`X96FIRETS189`). Log
  `X96_189 BENTO_ULTRA plan ET=… ISO=…`.
- `fire150`: initial captureBurst = N−1 regular requests + the ultra request last (frame count unchanged).
- `X96C.result150` → `ultra189`: the result whose request is the ultra request records its SENSOR_TIMESTAMP.
- `takeInner150` (slot-aware): GCam's first original frame newer than `X96FIRETS189` is the Bento slot and gets
  the ultra 50 MP frame (`BENTO_ULTRA slot`). If it hasn't arrived within 1.5 s the slot gets a regular frame
  (`fallback`). All other slots take the oldest non-ultra frame. Any exception → old behaviour (null = keep GCam's).
- `clear150` clears all 189 state per shot.

Rollback marker: `Download/x96_bento189_off.txt` (189 = 188 exactly).

## Rebuild (as 187/188)
```
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_189.dex   # already patched
python3 sysz_run.py build_x96_189.py XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_189_BENTO_UNSIGNED.apk
```
`classes_187.dex` and `libx96cfa187.so` come from the 187 steps (rebuild/X96_187/README.md). Tests
(`test_bento189.py` 17 checks, `test_zsl186.py` 41, `test_meter187.py` 20, `test_retry185.py`) read the
generated `classes5_*.dex` from this directory. Output unsigned.

## Test
GR ZSL, lamp/bright-window scene, 3 shots; one shot with the marker for comparison. Expect in x96.txt:
`X96_189 BENTO_ULTRA plan`, `… result ts=…`, `… slot originalTS=…` (not `… frame not there after 1.5 s`). Makernote: Bento/ultrashort frame used,
lamp and window highlights better than 188. HDR+E unaffected.
