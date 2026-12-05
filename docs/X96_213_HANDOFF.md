# X96_213 hand-off: night quality (2026-12-04, 23:25)

Read this before continuing the 9.6 track. The build log is in [X96_REVIEW_2026-12-04](X96_REVIEW_2026-12-04.md).

## State

- **Branch:** `x96-174-baseline-185-retry`, PR #1. The baseline is the owner's X96_174 APK, which the build scripts need byte-exact.
- **Last build: X96_213** ([rebuild](../rebuild/X96_213/README.md)). It is 212 plus:
  - a shadow magenta drift fix on the final RGB;
  - a read-only RAW probe.
- **212** ([rebuild](../rebuild/X96_212/README.md)), the Ray-style night pipeline:
  - hard analog ISO 800 on main and tele, with ET caps 100 / 66.7 / 200 ms;
  - final-RGB chroma NR;
  - a clipped-highlight pink fix;
  - shadow curve skipped at night;
  - hot-pixel tests measured above black 64;
  - opt-in main AF lock.
- **211**: stock ZSL noise model when ISO ≥ 800. **210**: UW GR pacing plus a quad hot-pixel pass.
- **Owner verdict on 212/213:** pink on the marble, ZSL weak, "GR horrible", and the main hot (blue) dot remains. Owner: "we are fishing in the dark". The approach changes from here on.

## What the 213 log proved (owner x96.txt, 23:23)

1. **Tele night frames are starved of light.**
   - Tele GR ZSL: the viewfinder needed ISO 12800 (80 ms). The 50 MP frames got 66.7 ms at ISO 800, about 1/19 of the needed exposure.
   - GCam's digital gain hit its cap: `X96_157 EXIF_INPUT computedGains=[16.0, 1.0]`. The output is dark and noisy, and every small error is multiplied by 16.
   - Tele HDR+E: 200 ms at ISO 800 against a plan of 333 ms at ISO 5100 (`FM_MATCH ratio=0.39`).
   - The 212 hard ISO 800 cap made this worse than 211.
2. **The black level is clean.**
   - `X96_213 RAW_PROBE` darkest-2%-block means are 634/636/636/632 and 637/638/638/635 (R/Gr/Gb/B ×10). All channels are about 63.5, within 0.4 of each other.
   - So the pink/mauve shadows are **not** in the RAW. They come from GCam's ×16 gain combined with strong WB (`COLOR_CORRECTION_GAINS` R 1.40, B 2.67–2.79).
   - The 213 shadow tint fix only treats the symptom: TINT dU/dV at luma 32 was about −1.5/+2 levels.
3. **One tele ZSL frame had dark-block means of 49.7** (below black) while its 0.5th percentile was 60. Part of that frame was probably empty or unwritten. This may be the source of the "blue strip"; check it once raw dumps exist.
4. **The main hot (blue) dot** is a fixed defect at about JPEG (3577, 4150) on main ER, also faintly visible in ZSL. It likely covers more than one photosite, so the single-photosite tests (`hot209`/`hotq210`) can't catch it. A fixed defect map needs its RAW position.

## Plan agreed with the owner

Steps 1 and 4 are built as [X96_214](../rebuild/X96_214/README.md). Next: offline analysis of the owner's RAW dumps, then steps 2 and 3.

1. **RAW dump** (opt-in marker). Save 1–2 RAW16 50 MP frames of the next burst to `Download/`, with metadata:
   - ET and ISO;
   - dynamic black/white level;
   - WB gains and CCM;
   - noise profile;
   - the gains and black level GCam was given;
   - mode and camera ID.

   Then do all analysis offline on these frames instead of device round-trips: noise, pink, hot-pixel map and the empty-frame check.
2. **Revert the 212 hard ISO 800 cap** to 211 exposure (`bal209`, or `x96_ray212_off.txt` as the default) until the data says otherwise.
3. **Evidence-based target.** In the same scene and light, shoot each of:
   - ours 50 MP;
   - GCam 12 MP binned;
   - Ray;
   - stock vivo.
4. **Then: automatic 12 MP binned fallback** below a light threshold (vivo/Pixel do this). The owner reports 12 MP is clean at night. 50 MP without binning cannot gather enough light in a dark room, and no processing replaces that.

## Owner rules (unchanged)

- Reply in English.
- Unsigned builds.
- Push to the PR branch.
- Never commit APKs, keys, logs, photos, vivo/J0qZ libs, MSL code, `.so`, or `.dex`.
- Credit Ed (RawR); Ray and MSL (Cocco-san) are credited for ideas only.
- **Don't change tele exposure** unless the owner asks (owner, 23:12).

## Build pipeline (for 214)

- Copy `rebuild/X96_213`.
- Write `patch214.py` against the 213 `helper_gen.py` (sha `6c00e009…`).
- Generate the helper: `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_214.dex`.
- Check it: `python3 tyck.py classes5_214.dex`.
- Run the interpreter tests (`test_213.py` and the earlier ones).
- Build the native lib with the clang line in the 212 README, and run the host tests with `-DX96_HOSTTEST`.
- Package: `python3 sysz_run.py build_x96_214.py X96_174.apk out.apk`.
