# X96_199 — 197 + ZSL burst without wasted paced captures (shorter stall after the shutter)

Owner 17:11 screen recording: after each GR ZSL shot the viewfinder updates at ~4 fps for 2.0-2.6 s.
197/198 logs (8 shots): GCam always takes 17 frames (`X96_153 JOIN` = 17), but every ZSL shot captured 20 initial +
8 paced = 28 50 MP frames. Without lost buffers GCam had all its frames after 1.5-2.4 s while the sensor kept
capturing until 2.8-4.3 s; the stall length matches the last RAW frame, not GCam's last frame.

199 (`patch199.py`): in ZSL a paced capture is sent only to replace a lost frame: `lost199()` counts
`X96_179 BUFFER_LOST` per shot (X96LOST199), `accept150` sends a paced capture only while paced < lost (X96PACED199);
otherwise logs `paced capture skipped (X96_199: no lost frame to replace)`. Initial 20 (incl. GCam's Bento short frame),
185 retry (max 3) and HDR+E pacing unchanged. Rollback: `Download/x96_pace199_off.txt`.
Risk: a scene where GCam wants more than ~19 ZSL frames (not seen: always 17) would get fewer → use the rollback.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_199_ZSLPACE_UNSIGNED.apk` (293,534,149 B) | `71d61d717b2d55c65ccd364f9ffcbb3103f2aeae62e32ab9825ca5ac17c9abe2` |
| `classes5_199.dex` | `3fe40992e12a2cabd5a9ab4d5631a941e17b99f3a7041a225040609420ca6d7a` |
| `helper_gen.py` (197 + `patch199.py`) | `1d5fde2fc1dcb36035962657ae467db22ebabc0d86d6cee033fa4a752d31c043` |
| `classes_192.dex` (unchanged) | `c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e` |

Rebuild: `python3 patch_dex192.py`; `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_199.dex`;
`python3 sysz_run.py build_x96_199.py <174 apk> <out>`. Tests: `test_pace199.py` (7, executes accept150/lost199),
`test_197.py` (15), `test_bento191.py` (31), `test_zsl186.py` (41), `test_meter187.py` (20), `test_retry185.py`;
`tyck.py` 170 methods, 0 problems. Credit: Ed (RawR).
