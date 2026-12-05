# X96_203 — ER/SR ZSL exposure x0.6 ON by default

202 test (17:55-17:56, owner: "they look nice"): ER ZSL and SR ZSL with `x96_ersr_ev202.txt` captured at plan ET x0.6
(9.2 / 9.4 ms); GCam brought the picture back up (EXIF ISO 189-190 vs captured 116-134); clipped share 0.24-0.27 %
vs 0.5-0.6 % in the 17:50 ER ZSL shots without it.

203 = 202 with the x0.6 default ON for ER / SR ZSL. Off: `Download/x96_ersr_ev_off203.txt`. GR (forced Bento) and
HDR+E unchanged. 201's ER/SR forced-Bento marker stays available but should stay off.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_203_UNSIGNED.apk` (293,533,997 B) | `f70297a7b098ab3ec968291edb651ceb6dc595b80802455eb3514cebf089cf71` |
| `classes5_203.dex` | `91d73c6eebf4127c3241f08d687579367f8f25b4fb976c69adb0f7a9b5115467` |
| `helper_gen.py` (202 + `patch203.py`) | `631a91c0ad0b6f54a159cc89547cfb4ed6b9e70bdb922a16aae5ac44777d8c3e` |

Rebuild as X96_202 with `patch203.py` / `classes5_203.dex` / `build_x96_203.py`. Tests: `test_zsl186.py` (44),
`test_201.py` (21), `test_200.py` (12), `test_bento191.py` (31), `test_meter187.py` (20), `test_retry185.py`; `tyck.py`
171 methods, 0 problems. Credit: Ed (RawR); highlight-exposure idea: MSL (Cocco-san).
