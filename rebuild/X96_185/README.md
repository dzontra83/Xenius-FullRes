# X96_185 — X96_174 + 179 same-request retry (plan step 3, first port)

First of the one-at-a-time ports from 175–184 onto the 174 baseline ([review](../../docs/X96_REVIEW_2026-12-04.md)). Not device-tested. Keep the signed 174 APK as fallback.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` (293,507,074 B) | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_185_RETRY_UNSIGNED.apk` (293,506,432 B) | `f36ac1dbbf3a300292996930c3c4c6a2df36a1be6167d9af1d443afc1c80c9eb` |
| Helper `classes5_185.dex` | `ddd5ee36a8694f1ff0ce9baf4bfff2cc0f92dcbbb04582272ceb9e0a406186c6` |
| `helper_gen.py` (patched) | `6fb498595b255a4f0edb8ee9de5edb0b704b8c00fd08e51db2d4ea5db31271f9` |

## Change (only `classes5.dex`)
- `X96C` (the per-shot RAW50 `CaptureCallback`) gains `onCaptureFailed`, `onCaptureBufferLost`, `onCaptureSequenceCompleted`, `onCaptureSequenceAborted` — code verbatim from 184.
- Failure with reason ERROR (0) or a lost buffer → `acquire.retry179` (under the `acquire.class` lock) resubmits the **same immutable CaptureRequest** with the same session/callback/handler. FLUSHED (1) is never retried.
- Gates: callback == current generation's `X96CB148`, session == `X96S`, handler present, rollback marker absent, < 3 retries per shot, one retry per frame number (HashSet: a frame reported both failed and buffer-lost is resubmitted once). `X96RETRY179`/`X96RETRYSEEN179` cleared by `clear150` with the generation.
- Difference from 179/184: there it was gated on the 177 buffer-replay schedule (`X96PACE179`) and the 178 timeout latch (`X96MISS178`); 174 has neither, so 185 covers every 50 MP initial/paced capture (ZSL PSL and HDR+ Enhanced). 12 MP never uses `X96C`.
- Rollback without reinstall: create `Download/x96_retry185_off.txt`, force-stop and reopen (flag cached per process). Logs `X96_185 RETRY disabled by marker` on the next failure.
- Nothing else from 175–184 (no native plan priority, replay, black lock, reverse order, gyro, noise bypass).

## Verification (host only, no ART/device)
- Symbolic disassembly vs 174: 154 → 160 methods; added the 4 callbacks + `retry179`/`retryInner179`; only existing method changed is `clear150` (two extra keys).
- `tyck.py`: 160 methods, 0 problems; build outs_size scan 160 PASS; 2,562 APK entries compared, only `classes5.dex` changed; alignment retained.
- `test_retry185.py`: symbolic walk of every path of `retryInner179` (14 paths, 4 reach `capture`): each reaching path has all six gates and the counter increment first; `onCaptureFailed` retries only for reason 0. Negative control: run against 184's helper it fails (`capture reachable without marker absent`), so the checker does detect a missing gate.
- Helper regenerated twice from scratch (174 `helper_gen.py` + `patch185.py`): identical.

## Rebuild
```sh
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_185.dex   # helper_gen.py here is already patched
python3 tyck.py classes5_185.dex && python3 test_retry185.py
python3 sysz_run.py build_x96_185.py /path/to/XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_185_RETRY_UNSIGNED.apk
```
`sysz_run.py`: see [X96_174 README](../X96_174/README.md#exact-apk-hashes-need-reference-zlib-sysz_runpy). Needs the exact 174 APK, or the exact 173 APK plus `../X96_174`; Git alone is not enough.

## Device test (owner)
Same setup as the 174 test (state Bento lib and XML). Report `x96.txt` (+ logcat if possible).
1. **Regression = 174 behaviour:** 50 MP main GR Enhanced and ZSL (normal + low light), SR and ER, tele, 12 MP. Same final sizes (8192x6144 / 4080x3064), no new failures. 10–20 consecutive 50 MP shots; background during processing and reopen.
2. **New log lines:** every 50 MP shot now logs `X96_179 SEQUENCE_COMPLETED id=… lastFrame=…` (1 burst + paced captures). `X96_179 CAPTURE_FAILED` / `BUFFER_LOST` appear only when the HAL drops a frame; then expect `X96_185 RETRY same immutable request (179 port)` and the shot completing with all RAW50 frames (no 12 MP frame mixed in, no `no 50 MP frame in 3 s`).
3. **Rollback marker:** with `Download/x96_retry185_off.txt` (force-stop, reopen) behaviour is exactly 174.
Pass = 1 and 3 clean; 2 is opportunistic (failures are rare and cannot be forced from the app).

Next ports (one at a time, after 185 passes): 182 physical TotalCaptureResult, then 184 sharpness-fallback fix.
