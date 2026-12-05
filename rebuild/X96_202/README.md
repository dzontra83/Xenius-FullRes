# X96_202 — 201 + opt-in lower exposure for ER / SR ZSL (MSL "highlight exposure" idea)

ER/SR can't take the forced Bento (193 white/black with the /16 frame; 201 washed out with GCam's own ultrashort).
MSL 2.36 (`MslHighlightExposure`, Cocco-san) lowers exposure ~0.7 EV in bright scenes so HDR+ keeps highlights and
lifts the rest in its tone map. Ray's rm3 handles blown areas with aligned donor frames - not usable here (GCam merges).

202: with `Download/x96_ersr_ev202.txt`, ER / SR ZSL regular frames are captured at GCam's plan ET x0.6 (-0.74 EV),
ISO unchanged (zsl186, after the Bento ultra). GR and HDR+E unchanged. GCam gets the real ET in the frame metadata.
Log `X96_202 ER/SR ZSL exposure x0.6 (-0.74 EV, ISO kept)`; `X96_186 ZSL_PLAN ET=` shows the lowered ET.
Unknown until the device test: whether GCam brings mid-tones back up (expected: it normalises by actual TET) or the
picture is simply darker.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_202_UNSIGNED.apk` (293,533,999 B) | `8b4bb20195abc8264896ddd026e8c01de301f90b7e71a306b108dead94559258` |
| `classes5_202.dex` | `d4c40baa32f3ac1ff43e7282ad81699c7c97b28c038524d6aa97b46f1b8366ef` |
| `helper_gen.py` (201 + `patch202.py`) | `2724f55b44303d6039d162c1caa5d6c400d12c3a08e8a3a86c2cb70afefe1ff6` |

Rebuild as X96_201 with `patch202.py` / `classes5_202.dex` / `build_x96_202.py`. Tests: `test_zsl186.py` (44, incl. 3
for 202), `test_201.py` (21), `test_200.py` (12), `test_bento191.py` (31), `test_meter187.py` (20), `test_retry185.py`;
`tyck.py` 171 methods, 0 problems. Credit: Ed (RawR); highlight-exposure idea: MSL (Cocco-san).
