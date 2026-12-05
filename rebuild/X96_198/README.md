# X96_198 — 197 + "blown in every frame" rule (GR ZSL, forced Bento)

Idea from Ray 1.5.0's new merge rm3 ("blown and unexplained": where every frame is clipped the colour is unknown, so it
is capped instead of tinted). Idea only, no Ray code. Not device-tested; fallback 197 (device-OK).

Why it differs from the dropped 195/196: those masked where the LONG frames clipped (union) and so also greyed areas
where the short frame still had real data. 198 masks only where EVERY frame of the shot is clipped - including GCam's own
Bento short frame (197) - i.e. where nothing can know the colour. Elsewhere GCam's rendering is untouched.

- `mk195` (GR frame before the RAW10 pack, all frames, `native/blown198.c`): a 16x16 block is clipped in a frame with
  >= 2 raw values >= 990; mask = intersection over frames (first frame sets, later frames only clear; only still-set
  blocks are re-read). Log `X96_198 BLOWN_MASK blocks clipped in every frame so far=N`.
- `pk195` (start of GCam's final-RGB hook): needs >= 2 frames and 8192x6144 (1x); inside the mask + 1 block, pixels
  whose green is the lowest channel (pink / magenta) go to their own luma. Log `X96_198 BLOWN_FIX pixels=N`.
- Same shot-overlap guard as 195 (a newer shot before the photo finished → fix skipped). Off: `x96_blownfix_off198.txt`.
  ER / SR / HDR+E / zoom: unchanged.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_198_BLOWNRULE_UNSIGNED.apk` (293,563,168 B) | `8b35aa315602cbecf258602548ee34c4cad831349e9af3dfe3a18a1edd1d48aa` |
| `classes5_198.dex` | `bee0d560110a6bad3132afd1be4c15c50ee5bb4d02bb28da63a354e7bf63fa1d` |
| `libx96pink194.so` (from `native/blown198.c`) | `34e7e9bc0a59b183eca6dacadcae04b53b99fba872bb0b394766ad55c39d2171` |
| `helper_gen.py` (197 + `patch198.py`) | `426a228ba81e138389d701c2caf1431d2fe5fc3b9904ab49ef27296dedfe3e0c` |

Rebuild: clang line as rebuild/X96_195 but `native/blown198.c`; `python3 patch_dex192.py`;
`HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_198.dex`; `python3 sysz_run.py build_x96_198.py <174 apk> <out>`.
Tests: `test_blown198.py` (11, host C), `test_198.py` (26), `test_bento191.py` (31), `test_zsl186.py` (41),
`test_meter187.py` (20), `test_retry185.py`; `tyck.py` 172 methods, 0 problems. Credit: Ed (RawR); highlight-rule idea: Ray.
