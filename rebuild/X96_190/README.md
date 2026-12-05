# X96_190 — 189 with the Bento slot timing fixed

Not device-tested. Fallbacks: 188 (device-OK), signed 187, 186, 174.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_190_BENTO_UNSIGNED.apk` (293,535,197 B) | `3201da6dfbfb44d55dd9ee54ee6b5b0353813023f7c8725f39f425f7eaf9cd0a` |
| `classes5_190.dex` | `7336686a886364a096212650926d156b3e56d9d72a7959ba355851f97c92e724` |
| `helper_gen.py` (189 + `patch190.py`) | `ea9a6579cd7a26b25e251ff786c51063789b23fa5567bc7f74dcc4c5b9286bec` |
| `classes.dex`, `libx96cfa187.so` | unchanged from 187 |

## 188 / 189 device result (2026-12-04 09:36–09:57, GR, indoor)
- 188: ZSL at GCam's plan in both ZSL shots (plan 0.48x and 0.34x VF, so the new 2x bound was not needed);
  makernote digital gain 1.04 / 0.94. HDR+E unchanged (0.95–1.09).
- 189: `BENTO_ULTRA plan ET=8000000 ISO=122` and `BENTO_ULTRA result ts=…` OK (ultra frame captured at the plan), but
  - the first ZSL frame (a reference frame) was taken for the Bento slot: the "shutter" timestamp came from Lila.d,
    which was older than GCam's newest ZSL ring frame. takeInner waited 1.5 s there, then
    `frame not there after 1.5 s; regular frame used` — the shot was ~1.3 s slower than 188;
  - the ultra request was last in the burst (and in ZSL it was the 21st frame: the UREQ line sat before label `cl`,
    which the ZSL path jumps to) and arrived 2.4 s after the shutter, behind lost buffers;
  - GCam's real Bento slot (its own post-shutter capture, origET 8 ms ISO122) came at 2.6 s and got a regular frame.
  - Makernote: merged ET ratio 1.0, `Bento applied: false`. (HDR+E with a real 2.5x ultrashort also says
    `Bento applied: false` in these scenes — little clipping, 0.5–1 % — so a visible gain needs a harder scene.)

## Change (`patch190.py`; symbolic diff vs 189: `apply`, `zsl186`, `fire150`, `ultra189`)
- `fire150`: ultra request FIRST in the ZSL initial burst, then N−1 regular (total = 20 again).
- `ultra189`: the first ultra result sets `X96FIRETS189` = the ultra frame's SENSOR_TIMESTAMP. All ZSL ring frames
  are older; GCam's own post-shutter capture is queued behind our burst and is newer. No ultra result yet → every
  slot is regular (188 behaviour), so no waiting on ring frames.
- Lila.d timestamp store (`X96MTS189`) and the zsl186 snapshot removed.
- Marker unchanged: `Download/x96_bento189_off.txt` (190 = 188).

## Rebuild
```
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_190.dex   # already patched
python3 sysz_run.py build_x96_190.py XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_190_BENTO_UNSIGNED.apk
```
`classes_187.dex`, `libx96cfa187.so` from rebuild/X96_187. Tests take the dex path:
`python3 test_bento190.py classes5_190.dex` (23 checks incl. the 189 device timestamps), `test_zsl186.py` (41),
`test_meter187.py` (20), `test_retry185.py`.

## Test
GR ZSL, scene with a bright lamp/window in frame (real clipping), 3 shots + 1 with the marker. Expect:
`BENTO_ULTRA plan`, `result ts=` within ~0.6 s of the shutter, then `slot originalTS=…` (no 1.5 s wait), shot time
like 188. Makernote: merged exposure ratio > 1, check `Bento applied`.
