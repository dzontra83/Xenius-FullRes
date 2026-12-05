# X96_214 — 213 + RAW dump + 211 exposure restored

This build does steps 1 and 4 of the [X96_213 hand-off](../../docs/X96_213_HANDOFF.md) plan (owner, 23:28).

## 1. RAW dump (opt-in)

- `Download/x96_rawdump214_on.txt` turns it on; force stop after adding the marker. It is off by default.
- For each shot, the first processed 50 MP frame is written to Download as a raw file, at most one per 8 s. The frame is saved as it arrives, before the hot-pixel pass. The file is named `X96RAW_<sensorTS>_id<cam>_<w>x<h>_rs<rowstride>_q<quad>_m<mode>.raw16`.
  - Format: 16-bit little endian with 10-bit samples, black level 64.
  - `q1` = quad Bayer (ER, GR); `q0` = Bayer (SR).
  - Mode: `m0` = ER, `m1` = SR, `m2` = GR.
  - Size is about 100 MB.
- Logs:
  - `X96_214 RAW_DUMP saved …`: name, bytes, ms.
  - `X96_214 RAW_DUMP meta`: requested ET and ISO, viewfinder ET and ISO, frozen viewfinder ISO, and the HDR+E flag.
  - The `X96_153 JOIN`, `X96_148 FM_MATCH` and `X96_157 EXIF_INPUT` lines with the same sensor timestamp give the WB gains and GCam's gain.
- `tools/x96raw_read.py FILE.raw16 [preview.png]` prints per-CFA-channel statistics and writes a half-size preview image.

## 4. 211 exposure restored

The 213 log showed what the 212 hard ISO 800 cap did to tele GR ZSL at night. The frames got 66.7 ms at ISO 800 while the viewfinder metered ISO 12800, and GCam's gain hit its 16× cap.

214 goes back to `bal209`:

- the tele 800 and main 1600 ceilings move exposure into ET, up to the ET caps;
- when the ET cap is reached, ISO goes above the ceiling again (tele ZSL: 66.7 ms, ISO about 2400);
- the X96_154 shadow curve runs at night again.

`Download/x96_ray212_on.txt` brings back the 212 cap and the night shadow-curve skip. The marker `x96_lift212_on.txt` no longer exists.

## Unchanged from 213

- Chroma NR (`x96_ray212_off.txt` still turns it off).
- Pink highlight fix.
- Shadow tint fix.
- RAW probe.
- Hot-pixel passes.
- Tele AF lock.

## Hashes

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_214_UNSIGNED.apk` (293,543,531 B) | `7907022d4c798a4fec94663c8a1f8ca813fe5739f649e3b514d49c59438e210d` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_214.dex` | `6ea683fbfc96b9584fcec9cae58ae32c80d855fc826cb4317bc4a85486575479` |
| `libx96cfa187.so` (unchanged from 213) | `cbf6e85fd451ddf98d2be6cd1f7dc424484b674b5f4918a8ae9c1e5412726aa4` |
| `helper_gen.py` (213 + `patch214.py`) | `500088a85973561893ae3b28e523cd03f2e849d4f7203825e87fcdd53236d286` |

## Tests

- `test_214.py` replaces `test_213.py`. It has 37 checks:
  - `bal212` is now opt-in, and the default falls back to `bal209` (main 1600 at 100 ms, tele 66.7 ms at ISO 2399);
  - `dump214` checks the file name, a chunked full-frame write with close, the 8 s limit, the marker, the UW packed width, and a buffer that is too small.
- All earlier interpreter tests pass.
- `tyck.py`: 189 methods, 0 problems.

Credit: Ed (RawR). Idea credit: Ray.
