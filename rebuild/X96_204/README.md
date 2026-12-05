# X96_204 — 203 + manual-shutter shots use GCam's manual ISO

Owner 19:21 / 19:22: manual shutter works, but any manual ISO below 250 comes out as ISO 250 (JPEG EXIF ISO 250 at
0.5 s and 1 s). Log: GCam's plan carried the chosen ISO (`PLAN_FRAME` 0.5 s ISO 200, 1 s ISO 50), but
`X96_147 MANUAL SS request` used the viewfinder ISO (250) - ChatGPT-era X96_144/147 path.

204 (`patch204.py`, fire150): the manual-SS request takes the ISO of GCam's plan frame (`X96PISO`) when present, else
the viewfinder ISO as before. Log `X96_147 MANUAL SS request ns=… ISO=` now shows the manual ISO. Everything else = 203.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_204_UNSIGNED.apk` (293,533,976 B) | `d9360220c3166f638e8cdd240ee8fc12c87c81467f9647d90abe42fc431a2dcf` |
| `classes5_204.dex` | `11c19b59cd99164f7e177a7d0c7f2ddb01ee5615441427bbfc4c8cd9ba5027d9` |
| `helper_gen.py` (203 + `patch204.py`) | `54c256f9fc3362f48f03c03419f39e1375085198259526e4b8a38c167f223ffb` |

Rebuild as X96_203 with `patch204.py` / `classes5_204.dex` / `build_x96_204.py`. Tests as 203 (no executable test of the
manual path; checked in the disassembly); `tyck.py` 171 methods, 0 problems. Credit: Ed (RawR).
