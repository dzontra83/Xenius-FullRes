# X96_174 rebuild — 9.6 baseline (GR_ACCEPT_DARK_PLAN)

Baseline chosen in [the 2026-12-04 review](../../docs/X96_REVIEW_2026-12-04.md): 174 is before the 175–184 ZSL replay switch; owner reports 174 works fine. Change vs 173 and test plan: [TEST_NOTES.md](TEST_NOTES.md). Exact owner source ZIP: [XENIUS_X96_174_SOURCE.zip](../../source-archives/XENIUS_X96_174_SOURCE.zip) (files here are byte-identical to it, plus README, LICENSE-RAWR, `derive_173_from_174.py`, `zlibc.py`, `sysz_run.py`).

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_173_FINAL_UNSIGNED.apk` (293,507,178 B) | `05be6a6302016d396cf1e19e7808b5be1be3601aeba2fda3ca1a8500b395851c` |
| Output `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` (293,507,074 B) | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Helper `classes5_174.dex` | `c8ec71b0f987fad034095e30581221b4475a1cf9447e57d38923995ec9a15012` |

Verified 2026-12-04 (Claude) with the owner's 174 APK: the helper regenerates byte-for-byte and equals `classes5.dex` inside the APK; 154 methods pass `tyck.py`; `test_gr174.py` 2400 cases pass.

## The 173 <-> 174 chain is closed
174 differs from 173 only in `classes5.dex`, so either APK reproduces the other exactly. With only the 174 APK:

```sh
cd ../X96_173 && HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_173.dex   # ed256e81...
cd ../X96_174 && python3 sysz_run.py derive_173_from_174.py /path/to/174.apk 173.apk          # asserts 05be6a63...
```

Forward build (from 173):
```sh
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_174.dex
python3 tyck.py classes5_174.dex
python3 sysz_run.py build_x96_174.py /path/to/173.apk XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk   # 6ba7adaf...
```

## Exact APK hashes need reference zlib (`sysz_run.py`)
Many current Python builds link **zlib-ng**, whose deflate output is valid but different, so a plain `python3 build_x96_*.py` produces a working APK with a different SHA-256 (seen here: 296,595,634 B). `sysz_run.py` runs any `build_x96_*.py` with `zipfile` deflating through the system `libz.so.1` (reference zlib 1.3 reproduced the stored streams exactly). If `python3 -c "import zlib;print(zlib.ZLIB_RUNTIME_VERSION)"` prints a plain version (no `zlib-ng`), the wrapper is not needed. Edit the `libz.so.1` path in `zlibc.py` on non-Debian systems.

Output unsigned; owner signs with the existing certificate. No APKs, keys, logs or photos in Git. 174's notes say test with the external `J0qZ96x_BentoOFF.so` selected (not part of the APK); 184 was tested with Bento ON, so state which lib is selected when reporting results.
