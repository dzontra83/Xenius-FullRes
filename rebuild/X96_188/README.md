# X96_188 — 187 + ZSL plan allowed up to 2x the viewfinder exposure

Not device-tested. Fallbacks: signed 187, 186, 174.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_188_ZSL2X_UNSIGNED.apk` (293,535,892 B) | `9e5f4072f52ee65e803b5f202210f166c53f3bb9163954fa28ccdff55b8ddb38` |
| `classes5_188.dex` | `4145d3802fca1e39fbfdd50594fe604745434eeb80a585bd9ff4e8ad56fec50f` |
| `helper_gen.py` (187 + `patch188.py`) | `cd5bbf93bd9ee30d0d61963b6341c5fc598adbceadb7354c40fc9cdc5b48c2ce` |
| `classes.dex`, `libx96cfa187.so` | unchanged from 187 |

## 187 device result (2026-12-04 07:42, two GR shots, overcast outdoor)
- `X96_187 GR_METER standard->quad … rc=1` on both shots, 13 / 21 ms.
- Makernotes: metering vs base-frame scene brightness now agree — ZSL 602 / 622 lux, HDR+E 641 / 611 lux (186: 239 / 84). HDR+E at GCam's plan: `Further global digital gain 0.988x` (186 GR: 1.4–2.9x). No near-white pixels in either JPEG.
- ZSL fell back: GCam's plan 9.22 ms ISO233 = 1.39x the viewfinder TET (10 ms ISO155) -> `X96_186 ZSL_PLAN not used reason=above_vf` -> captured at TET 31 vs GCam's 39 -> digital gain 1.267x.

## Change
`zsl186` upper bound: plan ET×ISO ≤ 2× viewfinder (was 1×), same cap as the 157 HDR+E long group. Still rejects the X96_092 case (47x while tele AE converged). Only `zsl186` changed (symbolic diff vs 187). `test_zsl186.py` 41 checks incl. the 187 device case (1.39x accepted) and 2.5x rejected; 187/185 tests pass. Rebuild as 187 (README there) with `classes5_188.dex` and `build_x96_188.py`.

## Test
GR ZSL in the same kinds of scenes (lamp room, dim kitchen, outdoor): expect `X96_186 ZSL_PLAN ET=…` instead of `reason=above_vf`; makernote digital gain ≈ 1; highlights as 187.
