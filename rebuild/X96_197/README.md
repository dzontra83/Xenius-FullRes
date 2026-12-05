# X96_197 — forced Bento (GR ZSL) with GCam's own ultrashort; /16 frame and pink fix dropped

Owner 14:27 / 14:28, same mall scene, forced Bento (196):
- 14:27 with our regular/16 frame (0.5 ms ISO 70 vs 8 ms ISO 70): bulbs pink (fix ran, still pink).
- 14:28 with `x96_bento16_off.txt` = GCam's own planned ultrashort (3.0 ms ISO 50 vs 8 ms ISO 77, ~3.4x): clean.
13:36-14:06 restaurant shots (16x, ISO 240-290): ultra merge factor 0.02 → GCam effectively discarded it while Bento
rendered as if it had short-frame data → pink; 195/196's neutralisation left grey patches.

197 = 194 (force + physical TCR in GR ZSL only, no pink fix) + `u191` regular/16 now opt-in:
marker `Download/x96_bento16_on197.txt` brings it back. Default ultra frame = GCam's planned ultrashort (190 path).
Other markers unchanged: `x96_bento_force_off193.txt`, `x96_tcr_legacy182.txt`.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_197_BENTOFORCE_GCAMSHORT_UNSIGNED.apk` (293,534,344 B) | `b86279b84217b1a84e60a189343f572f1fb0baced16a88004e35681e32ed94f3` |
| `classes5_197.dex` | `6540d44f275f9b152cd99b5c60493cba08da1bd5462236769231438b3893587b` |
| `classes_192.dex` (unchanged) | `c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e` |
| `helper_gen.py` (194 + `patch197.py`) | `f450b05ca6d3650da08fe5bb97bfb33dc9561451857dd71c129d4b66420c4d3c` |

## Rebuild
```
python3 patch_dex192.py
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_197.dex     # already patched
python3 sysz_run.py build_x96_197.py XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_197_BENTOFORCE_GCAMSHORT_UNSIGNED.apk
```
Tests: `test_197.py` (15), `test_bento191.py` (31, default/marker inverted), `test_zsl186.py` (41), `test_meter187.py` (20),
`test_retry185.py`; `tyck.py` 169 methods, 0 problems. Credit: Ed (RawR).
