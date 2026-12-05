# X96_206 — 205 with the tele gain cap OFF by default

Owner 20:47 ("something seriously wrong with tele ZSL"): all three tele ZSL shots (ER, SR, GR) came out far too dark.
x96.txt: `X96_205 TELE gain cap ISO 3200 -> 2040`. ZSL frames were taken at ISO 2039 / 50 ms. 50 ms is the ZSL ET
cap, so the ET could not make up for the lower ISO. GCam did not brighten the merge to cover the −0.65 EV either, so
205's assumption was wrong. (GCam's own plan was 66 ms / ISO 5100, and the viewfinder ran at ISO 12800 / 80 ms.)

206 (`patch206.py`): the tele cap is opt-in, using `Download/x96_tele_gain_on206.txt`. Without the marker, tele ISO is
the same as 204 (up to 3200). The gyro from 205 is unchanged: x96.txt shows `GYRO client started (camera clock REALTIME)`
and the client being handed to GCam.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_206_UNSIGNED.apk` (293,532,706 B) | `f9f1491ae6badbbe413af12ef82fa24d8dbedab28583b320b080d342fb3988b0` |
| `classes_205.dex` (unchanged, `patch_dex205.py`) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_206.dex` | `950430cb49757559ccbb7e36a3ac5f667069a0ad90a930cbfc13e68a04c560dd` |
| `helper_gen.py` (205 + `patch206.py`) | `c624ca5366c62be834433c9af004bf529aaf9e0d551b4b5ac9fbd555c86cb2af` |

Rebuild as 205, with `patch206.py`, `classes5_206.dex` and `build_x96_206.py`.
- `test_206.py`: 11 checks, including that the cap is off by default.
- Earlier tests pass.
- `tyck.py`: 175 methods, 0 problems.

Credit: Ed (RawR).
