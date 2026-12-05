# X96_196 — 195B with a wider/stronger pink fix (native only)

Owner 13:54 (195B): the fix ran (`PINK_MASK` 4494→6441 blocks over 6 frames, `PINK_FIX pixels=384549`) and the lamp
interiors are white, but a pink rim remained at the edge of the globe. Measured on the JPEG: remaining pink pixels sit a
median 11-23 px outside the neutralised area, i.e. in 195's half-strength ring (block distance 2), with green deficit
16-67.

Changes in `native/pink194.c` only (helper, classes5 = 195B):
- dilation 4 blocks (64 px): full strength up to 3 blocks, half at 4 (195: full 1, half 2);
- a block counts as clipped from 2 raw values >= 990 (195: 4);
- full correction from green deficit 14 (195: 24).
Simulated on the 13:54 JPEG (mask approximated from 195's neutralised area): rim gone, bright-pink pixel count
59,924 → 30,061 (the rest are outside clipped areas: lights, ornaments - untouched by design).

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_196_PINKFIX_UNSIGNED.apk` (293,563,305 B) | `7cf200949faf74a4b6f67c4840963bb9f7a231d30874732a2f5ce94fc11184a1` |
| `libx96pink194.so` | `e6faea055f1ff9ba4a20949489f7e0e8bc122258339a31b363ba9bb703840e73` |
| `classes5_195.dex` (= 195B) | `ca11bee17806f1e3d49f6c9b2f17e902b5e87aae7f65d6c9d862a8973c96952a` |

Rebuild as rebuild/X96_195 (clang line there), with `build_x96_196.py`. Tests: `test_pink196.py` (11), `test_195.py` (26).
Credit: Ed (RawR).
