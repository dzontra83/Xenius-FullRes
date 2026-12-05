# X96_194 — 193 with Bento force and 182 physical TCR limited to GR

Owner 11:55 (193): ER shot came out completely white, SR shot completely black; GR fine. 192/193 were only tested in GR.
194 runs `bento192` (force) and `tcr192` (physical TCR, dynamic levels, noise profile) only when `quick_save == 2` (GR).
ER / SR are back to 191 behaviour (Bento 16x ultra frame still captured; GCam gave it weight 0 there before).
Cause not yet isolated (force vs physical TCR in the ER remosaic / SR HAL-remosaic path); no makernotes of the two shots.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_194_GRONLY_UNSIGNED.apk` (293,534,349 B) | `e120803ab5c3f26933a5aa3a2b84d35f52510353f7d9e1d56a3b3b1d0dd56880` |
| `classes5_194.dex` | `fbbd78dcc63804d8d6757c15ea45c046b35aef1d938fe85b138faff66b6fcc2f` |
| `classes_192.dex` (unchanged) | `c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e` |
| `helper_gen.py` (193 + `patch194.py`) | `b5664c91fa0223945f6e91fee1e5507502deac82e508d5d42e2feec188e4e930` |

Markers unchanged: `x96_bento_force_off193.txt`, `x96_tcr_legacy182.txt`.

## Rebuild
```
python3 patch_dex192.py
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_194.dex     # already patched
python3 sysz_run.py build_x96_194.py XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_194_GRONLY_UNSIGNED.apk
```
Tests: `test_194.py` (15, incl. ER/SR off), `test_bento191.py` (31), `test_zsl186.py` (41), `test_meter187.py` (20),
`test_retry185.py`; `tyck.py` 169 methods, 0 problems. Credit: Ed (RawR).
