# X96_193 — 192 with GCam Bento force ON by default in ZSL

Owner test of 192 with `x96_bento_force192_on.txt` (11:46, 5 ZSL shots): "much better".

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_193_BENTOFORCE_UNSIGNED.apk` (293,534,367 B) | `30548c5eda1509639f79597403cb2f80b206eeeb2e06e3a34fcb4130cb04307f` |
| `classes5_193.dex` | `6f83aeb7861060cca065224f0028eddb51cd603b9bcbce791a8daf52a5e6d4a3` |
| `classes_192.dex` (unchanged) | `c480c62760ef9bd6c8bc03e1ac946940c1a6fdbcd17477f9aee7ed9d1e2c9f2e` |
| `helper_gen.py` (192 + `patch193.py`) | `6133347ef15ce95d3398433f26b4a8818d4317c1da42e71d6e9611ce2272f6c7` |

## What the 192 force test showed
- Every forced shot had a two-group plan with an ultrashort, including the bright scene where AE predicted 0 % clipping
  (11:46:28; the same kind of scene was single-group without force at 11:38:29 / 11:39:21).
- The 16x frame now gets maximum merge weight 1.00 (was 0.00); makernote "Bento is boosting the merged image used for
  noise map computation by the underexposure of: 16". The "Bento applied" flag still reads false.

## Change (`patch193.py`)
`bento192` runs by default in ZSL; marker `Download/x96_bento_force_off193.txt` turns it off (192 default).
`x96_bento_force192_on.txt` is no longer read. Everything else as 192 (182 physical TCR on in ZSL,
`x96_tcr_legacy182.txt` off; 184 onRescore fix).

## Rebuild
```
python3 patch_dex192.py                                                    # classes_187.dex from rebuild/X96_187
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_193.dex     # already patched
python3 sysz_run.py build_x96_193.py XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_193_BENTOFORCE_UNSIGNED.apk
```
Tests: `test_193.py` (11), `test_bento191.py` (31), `test_zsl186.py` (41), `test_meter187.py` (20), `test_retry185.py`;
`tyck.py` 169 methods, 0 problems. Credit: Ed (RawR).
