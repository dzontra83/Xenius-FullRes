# X96_209 — per-lens analog ISO ceilings (tele 800, main 1600) in ZSL and HDR+E + main hot-pixel fix

Owner 21:14–21:16: the maximum analog ISO is 800 on the tele and 1600 on the main. Above that, ISO is digital gain:
no extra light, only noise and earlier clipping. Applied to ZSL and HDR+E, in all three streams (ER/SR/GR).

1. **`bal209(ET, ISO, mode)`**
   - Rule: if ISO is above the ceiling (tele 800, main 1600), ET = ET × ISO / ceiling, up to the ET cap.
     Then ISO = ET × ISO / newET.
   - ET caps:

     | | Main | Tele |
     |---|---|---|
     | ZSL | 100 ms | 66.7 ms (GCam's own tele plan) |
     | HDR+E | 200 ms (existing cap) | 200 ms (existing cap) |

   - ET × ISO is unchanged, so a frame never gets less light than before. ISO stays above the ceiling only when the
     ET cap is reached.
   - Applied to three places:
     - the ZSL 174 viewfinder policy (replaces 207's single 1600 / 100 ms rule);
     - ZSL at GCam's plan (the 186 path, after 202's ×0.6);
     - HDR+E, after its 200 ms cap.
   - `Download/x96_iso_cap209_off.txt` turns it off. Log: `X96_209 ISO_CAP main<=1600|tele<=800 ZSL|HDR+E ET=… ISO=… -> ET=… ISO=…`.
   - Examples:
     - main ZSL 50 ms ISO 3200 -> 100 ms ISO 1600;
     - tele ZSL 50 ms ISO 3200 -> 66.7 ms ISO 2399 (ET cap reached);
     - tele HDR+E 40 ms ISO 2400 -> 120 ms ISO 800;
     - tele HDR+E already at 200 ms ISO 3200 -> unchanged.
2. **`hot209`** (main only, ER and SR 50 MP RAW16 frames, before GCam)
   - Native `X96Cfa187.h` in `libx96cfa187.so`.
   - A photosite brighter than 2× all 8 of its same-colour neighbours + 32 is replaced by the mean of its 4 orthogonal
     same-colour neighbours.
   - This removes the fixed blue dot at x≈1770, y≈3300 seen in every dark main ER/SR JPEG (174 included): one hot
     photosite repeated in every frame. GR already loses it inside GCam.
   - `Download/x96_hotpix209_off.txt` turns it off. Log: `X96_209 HOT_PIXEL fixed=N` (only when N > 0).

Unchanged from 208: tele burst focus lock, gyro.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_209_UNSIGNED.apk` (293,532,476 B) | `21a12a4de8238ea5ceb14daab5d2b66ff9cbf37a677e8846afd0fe0750582ff1` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_209.dex` | `9fc6abfe26f693f524cddf0b39437a82a17c7237c5f5c53aa787e97c09c21d4f` |
| `libx96cfa187.so` (`native/cfa187.c`, build line in X96_187 README) | `96c145c5774bbf99e8930852eb70a183f338ad4a0363e216f61201d2cbc2ae62` |
| `helper_gen.py` (208 + `patch209.py`) | `9e378657f8c5d3a7e606412ffee261154c66f65c8be48351430f6b3afc468d74` |

Tests:
- `test_209.py`: 12 checks.
- `native/test_hot209.c`, on a synthetic 8192×6144 frame:
  - 3 hot pixels fixed, 0 false positives on noise or an edge;
  - a 6×6 light left alone;
  - about 42 ms on the host.
- `native/test_cfa187.c` still passes.
- `test_zsl186.py` and `test_bento191.py` got an `Integer.valueOf` mock and pass. The other earlier tests pass too.
- `tyck.py`: 180 methods, 0 problems.

Credit: Ed (RawR).
