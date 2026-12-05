# X96_208 — 207 + tele burst focus locked at the viewfinder focus

Owner 20:57: tele AF is "horrible". x96.txt (20:45–20:46, tele ER/SR/GR):
- The tele 50 MP burst ran continuous-video AF (`X96_160 STILL_AF picture->video`).
- The lens moved during the burst: `LENS_FOCUS_DISTANCE` 0.248 -> 0.42 -> 0.54 -> 0.25 with `LENS_STATE=1`.
- So GCam merged frames that were focused at different distances.

208 (`patch208.py`) applies to the physical tele (ID5), automatic shots only (not manual shutter):
- The burst uses `CONTROL_AF_MODE=OFF` + `LENS_FOCUS_DISTANCE` = the focus distance the viewfinder reported at the
  shutter (`X96FD`, same physical camera).
- Every frame is at the focus you saw in the viewfinder. GCam's own ZSL frames work the same way.
- The main is unchanged: 076 found a lock on the f/1.85 main came out soft.
- `Download/x96_tele_aflock208_off.txt` goes back to the 160 behaviour.
- Log: `X96_208 TELE_AF_LOCK AF OFF, focus distance …`.

Includes 207 (dark ZSL: ISO above 1600 is moved into ET, up to 100 ms; `x96_dark_zsl207_off.txt` turns it off).

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_208_UNSIGNED.apk` (293,532,335 B) | `8947341d17d12725a911763eea3ba02c7aecc2bddd87b4e8cae2879b8e51ef26` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_208.dex` | `fb6d550f2346e0b461bf326a4a0e0b68dc5782f7bbdc8204cea745ed6c60b403` |
| `helper_gen.py` (207 + `patch208.py`) | `52682e13afbd27597cafbe69e9fa81ba0bd3222c61255a082429187e0d291bb4` |

Tests:
- Earlier tests pass.
- `tyck.py`: 177 methods, 0 problems.
- The tele AF lock was checked in the disassembly; it has no host test.

Credit: Ed (RawR).
