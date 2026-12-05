# X96_200 — 199 + shadow curve gated on the capture-time mode

17:16 log audit (ChatGPT-era features): everything logged as expected except one ZSL shot (ISO 600-1200) without
`X96_154 SHADOW_CURVE`: the owner switched to HDR+E before that photo finished, and the curve's HDR+E check (`he()`) ran
when GCam's final RGB arrived. 200: `begin150` stores `X96HE200` = he() at the burst start; `rg` uses `he200()`
(stored value; live he() if none).

EXIF ExposureTime: no change needed. X96_163 already writes the physical reference ET/ISO into the saved JPEG
(13:36, 13:54, 14:06 JPEGs: 32.7 / 39.7 / 35.3 ms); X96_162's `exifET` log value is GCam's own before that rewrite.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_200_UNSIGNED.apk` (293,534,081 B) | `401c492de051afd8632adcb133c60fbccb06fbbc6c430538851206e69855da76` |
| `classes5_200.dex` | `402b425920f54480379c50a4720e00c90a39e7f7911a0d75649e2f06dc377554` |
| `helper_gen.py` (199 + `patch200.py`) | `cb23b1f192a624ac633ca7a912e91b69159951dc27c4c85cdc6ae8ed88f4e0ae` |
| `classes_192.dex` (unchanged) | `c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e` |

Rebuild: `python3 patch_dex192.py`; `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_200.dex`;
`python3 sysz_run.py build_x96_200.py <174 apk> <out>`. Tests: `test_200.py` (12), `test_197.py` (15),
`test_bento191.py` (31), `test_zsl186.py` (41), `test_meter187.py` (20), `test_retry185.py`; `tyck.py` 171 methods,
0 problems. Credit: Ed (RawR).
