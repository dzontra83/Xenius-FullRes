# Hand-off — Xenius-FullRes (9.6 updated 2026-12-04; 8.3 P387 preserved)

> **Active 9.6 track — start here:** [X96_213 hand-off](docs/X96_213_HANDOFF.md). 213 log: tele night frames get ~1/19 of the needed exposure under 212's ISO 800 cap and GCam's gain hits 16x; black level is clean, so the pink shadows come from gain plus WB. Current build X96_217 = 216 + GR1 mode (quad RAW16, Sabre merge 1, GCam's Sabre quad shaders hooked and corrected to true quad photosite positions, native/x217gl.c) + stuck-pair hot-pixel repair (seeded main defects incl. the blue dot at 3307,4370/4371; SR repair) + GR renamed GR3 + panel mode list ([rebuild](rebuild/X96_217/)). Owner 216 test: strips gone, blue dot on ER/SR. 216 = 215 + edge fill for the main camera: 8160 x 6128 real photosites in an 8192 x 6144 frame, so zero right columns and bottom rows are filled on ER output, SR and GR ([rebuild](rebuild/X96_216/)). Owner's 215 test: tele GR strip gone, no dark-ZSL blotches. 215 = 214 + deep-shadow chroma NR, X96_202 ZSL -0.74 EV made opt-in, tele GR edge fill (8160 columns in an 8192 buffer), hot-pixel clipped guard ([rebuild](rebuild/X96_215/)). Owner after 214: HDR+E fine, not as dark, ZSL weak only in the darkest places. 214 = 213 + opt-in RAW dump (`x96_rawdump214_on.txt`) + 211 exposure restored (212 cap opt-in via `x96_ray212_on.txt`) ([rebuild](rebuild/X96_214/)). Next: analyse the owner's RAW dumps offline (`tools/x96raw_read.py`), take the 50 MP / 12 MP / Ray / vivo comparison, then a 12 MP binned fallback in the dark. Then read [the 2026-12-04 review](docs/X96_REVIEW_2026-12-04.md). Baseline is X96_174 ([rebuild](rebuild/X96_174/), exact), current build X96_213 = 212 + shadow magenta drift fix on the final RGB + read-only RAW probe (per-channel dark level, isolated outliers), no exposure changes ([rebuild](rebuild/X96_213/)); 212 = 211 + Ray-style night (idea: Ray): hard analog ISO 800 on main and tele (ET caps 100 / 66.7 / 200 ms, darker when capped), luma-guided chroma NR + clipped-highlight pink fix on the final RGB (native c212), shadow curve skipped at night, hot-pixel tests above black 64, opt-in main focus lock ([rebuild](rebuild/X96_212/)); 211 = 210 + stock noise model for dark ZSL (ISO >= 800) ([rebuild](rebuild/X96_211/)); 210 = 209 + UW GR ZSL pacing fix (199 regression) + quad hot-pixel pass before ER ([rebuild](rebuild/X96_210/)); 209 = 208 + analog ISO ceilings tele 800 / main 1600 (ZSL + HDR+E, excess into ET) + main ER/SR hot-pixel fix ([rebuild](rebuild/X96_209/)); 208 = 207 + tele burst focus locked at the viewfinder focus; 207 = 206 + dark ZSL: ISO above 1600 moved into ET (<= 100 ms); 206 = 205 with the tele gain cap opt-in; 205 = 204 + real gyro for GCam's motion estimate + tele gain cap at ISO 2040 (device: tele ZSL too dark); 204 = 203 + manual ISO in manual-SS shots (device-OK); 203 = 202 with ER/SR ZSL exposure x0.6 by default; 200 = 199 + shadow curve on capture-time mode; 201 = 200 + opt-in Bento force for ER/SR ZSL (bad, keep off); 202 = 201 + opt-in ER/SR ZSL exposure x0.6 (test); 199 = 197 + ZSL paced captures only for lost frames ([rebuild](rebuild/X96_199/), device-OK; fallback 197); 198 = 197 + blown-in-every-frame rule ([rebuild](rebuild/X96_198/), no effect without alignment, dropped); 197 = 194 + forced Bento with GCam's own ultrashort, /16 opt-in, no pink fix (device-OK); 196 = 195B with a wider/stronger pink fix (still pink, dropped); 195B = 194 + pink/magenta highlight fix after forced Bento (device: rim left); 194 = 193 with force + physical TCR limited to GR (device-OK in ER/SR/GR); 193 = 192 with GCam Bento force ON by default in ZSL (ER white / SR black); 192 = 191 + opt-in Bento force (owner: much better) + 182 physical TCR port + 184 sharpness fallback fix; 191 = 190 + Bento 16x + opt-in preview pause (device-tested); 190 = 189 with the Bento slot timing fixed (device-confirmed); 189 = 188 + real Bento ultrashort frame in 50 MP ZSL (device: slot missed); 188 = 187 + ZSL plan up to 2x viewfinder (device-OK); 187 GR metering fix device-confirmed; 186 = 174 + 179 retry + ZSL at GCam's plan (owner-tested, ZSL highlights fixed). [X96_184 handoff](docs/X96_184_HANDOFF.md) is history/port source. The P387/8.3 track below is preserved separately.

Read this first when continuing in a new chat. This file is the **current state only**; the full per-build log
(P148 … P382C, every bug and log finding) is in [`history/CHANGELOG.md`](history/CHANGELOG.md).

## The project
GCam port **Xenius** (LMC 8.3, package `com.meitu.xenius135a01`) patched for the **vivo X300 Ultra** to shoot
**50 MP and 25 MP through HDR+** (native quad sensor mode, own ER remosaic, GCam merges or our own pre-merge).
Patching is done **without apktool/smali**: Python edits the dex bytecode in place and generates an extra
`classes3.dex` (helper `TemporalBinning` + small classes) and a native `lib/arm64-v8a/libtbin.so`.

## Workflow rules (agreed with the owner)
- Always answer in **English**.
- Builds are **unsigned**; the owner signs with his **K13** key. Names `XENIUS_P<nnn>_UNSIGNED.apk`; log build
  `XENIUS_P<nnn>L_UNSIGNED.apk` (`TBLOG=1`, writes `merge.txt`, which the owner sends back).
- **Push to GitHub `main` only when the owner says "Push".**
- **Never commit vivo / SCAMERA model files or code.** No J0qZ files, no APKs, no third-party (e.g. MSL) code in the repo.
- Credits: **Ed (RawR)** — ER Detail remosaic (GPL-3.0 port, with permission) and the NTRL tone; ideas (ring, night
  key, focus lock, noise). **Ray** — only the handheld 1/50 s idea. No other third-party code.
- Never skip or disable the merge (no memory guard); fewer frames rather than no merge.
- The owner tests on the phone (12 GB X300 Ultra) and sends `merge.txt`, photo zips, screenshots.

## Build (current: rebuild/P387)
Base **`XENIUS_P174B_UNSIGNED.apk`** is not in the repo — ask the owner to upload it.
```bash
cd rebuild/P387
export PYTHONPATH=../../tools/dex
BRM=1 OISB=off SETTLE=200 SETTLEN=500 python3 build_p387.py XENIUS_P174B_UNSIGNED.apk XENIUS_P387_UNSIGNED.apk
BRM=1 OISB=off SETTLE=200 SETTLEN=500 TBLOG=1 python3 build_p387.py XENIUS_P174B_UNSIGNED.apk XENIUS_P387L_UNSIGNED.apk
```
- libtbin.so must be built with `-DBRM=1 -DPM_COPYONLY=0` (rebuild/P387/BUILD_SO.txt); the APK env `BRM=1`.
- P384..P384E: auto QSC, 25 MP crash fixes (no pre-merge from arrival ER, deferred burst begin, no pre-arm while the
  merge runs), 25 MP anti-ringing, hue-preserving highlight knee. P385: burst remosaic (50 MP dropped: GCam must get
  different frames). P386 = burst remosaic for 25 MP ER only. P387 = + calibrated noise model. Dump build: env TBDUMP=1 + libtbin_dump.so (-DTBDUMPQ).
- New build: copy `rebuild/P387` to `rebuild/P<next>`, rename the script (sed the version), change, build.
- P383 = P382C byte for byte (cleanup only). Older build folders were pruned 2026-11-29; they are in git history.
- `libtbin.so` is prebuilt from `tbin.c` (freestanding: no libc/libm, no malloc on the phone); clang line in
  `rebuild/P387/BUILD_SO.txt`. Host tests: `test_quad.c`, `tp288.c`, `test_merge/`, `tools/analysis/{bandsT,ghost}.py`.

## Tooling
- `tools/dex/tyck.py` (register type-flow checker for generated / patched dex code: run it on classes5 before sending a
  build; 0 problems on the device-proven X96_135 helper), `tools/dex/dex.py` (reader / disassembler), `dexpatch.py` (code-item editor, relocation), `xasm.py` (shared:
  `DexGen`/`A` generator for classes3, `S` in-place assembler, `mid`/`sid`/`fix_hdr`, `fix_outs`, `iter_insns`,
  `find`, `rebuild_apk`), `probe_scan.py`. `tools/hdrp_decode.py IMG.jpg [--full]` decodes GCam's HDR+ makernote.
- **const/4 holds only −8..7.** Both assemblers assert it at build time now (it broke P381 PACE 12 and P382B shift 8).
  Use `c16` for anything larger.
- No new strings can be added to classes.dex; reuse existing ones (props keys like `'TBHEQ'` live in classes3).
- Registers are hand-allocated; there is no verifier here. A VerifyError disables the whole helper (app behaves like
  plain GCam, log has only `noise model scaled` lines) or, for the `getWidth` class loaded at UI start, crashes at launch.
- Cross-dex calls: `Class.forName("getWidth").newInstance()` is a Comparator; `compare(arg, null)` dispatches by
  argument type (Integer codes, SimpleDateFormat, Float = night key, `Lljm` = gain lever, String, Image, Class objects
  for package-private callers — never `instance-of` a package-private class: IllegalAccessError).

## Pipeline (what P387 does)
- **Modes**: RES button 12 / 50 / 25 MP (profile per mode in `/LMC8.3/XML/auto/`), remosaic button ER / SR.
- **50 MP request**: key40 (`VivoCameraManager.getInstance().setValue(40,1)`, set **before** openCamera) + vendor keys
  on every request (ai_highresolution 1, ultra_highresolution 0, is_ProRaw_on 2, echo.mode 2, scenery.subfunction 5,
  session.uiSwitch_state 2). RAW16 only (RAW10 quad frames are empty).
- **Pacing**: single full-size requests, one sent per arrival, **12 in flight** (`PACE`, P381B); warm-up ramp sends
  the burst at once. Full-size reader runs on its own HandlerThread (P372), not the main looper.
- **ZSL (50 MP)**: pre-arm at shutter touch-down (`ShutterButton.performShutterButtonDown`, click ignored if `'TBPRE'`
  < 2 s), abortCaptures, our 50 MP burst, **ER at arrival** on the `TBER` thread (map `'TBERM'` Image -> state; payload
  gets the pool buffer), settle 200 ms / night 500 ms, then GCam (Sabre) merges our frames (P373).
  Exposure: viewfinder + ISO cap / night key; **zslEC** (P382C) cuts only the part above GCam's target
  (`'TBSEC'` = 256 x 2^off, target = request TET x k/256).
- **25 MP ER**: no arrival ER; the payload's first frame runs our pre-merge as a **burst remosaic** (real quad samples
  of all frames gathered onto the reference grid after LK + affine alignment, sigma 0.3, ER(ref) prior 0.3), then
  demosaic -> Lanczos-3 (anti-ringing) -> remosaic. 25 MP SR: copy mode. HDR+E at 25 MP does not work.
- **Auto QSC**: main / tele quad sub-pixel gains estimated on the first 3 frames per process, reused.
- **Noise model** (P387, calibrated ISO 50-6400, tools/analysis/noise): vivo's SENSOR_NOISE_PROFILE is ~3x the real
  50 MP raw noise. GCam-merge path (50 MP ZSL / HDR+E) S x0.30, O x0.10 (NZS50 / NZO50); own merge (25 MP) S x0.07,
  O x0.065 (NZS / NZO), times the night scale as before.
- **HDR+E (50 MP)**: plan read at `Llej.f` (GCam captureBurst), held on `LTBHq` until our burst is ready (`'TBHEQ'` =
  pending). Frames at GCam's planned exposure within our caps; **P375 gain lever** in `compare(Lljm)` tells GCam
  gain x k/256 so it brightens to its plan (only when k < 250). Viewfinder poke when the HAL holds the last frame
  (after the first arrival, max 4).
- **12 MP HDR+E**: stock GCam; `Llej.f` sets `pref_hdrnet_key` = request count (K13 payload loop in `Ldvm.p` stops
  after that many frames, default 5).
- **Other**: GCam's ProcessReaper off; video AF + centre region; face-detection switch; file tag (`_ER_J83`);
  shutter ring; XML loader on LMC's Aperture slot; watchdog; 10 ms exposure steps.

## vivo HAL facts (do not re-test)
- **No repeating full-size request**: the pipeline stalls and the viewfinder freezes until a lens switch (P376).
  So no true 50 MP ZSL, and MSL-style acquisition (repeating RAW stream + 25-frame burst) cannot work here.
- The HAL holds the last full-size request until another request arrives -> viewfinder poke.
- 6 in flight with arrival-only pacing left the sensor idle every 6 frames; 10 sent at once as `captureBurst` fails.
- Viewfinder surfaces on still requests -> every frame fails (mixed sensor pixel modes).
- GCam renormalises brightness from frame metadata: only the per-frame reported gain moves the final brightness.

## Tone (owner's LMC config, not in the build)
RawR NTRL curve as Manual curve, all five curves:
0, .015, .047, .1048, .1737, .2581, .3477, .4307, .5055, .5744, .635, .690, .740, .785, .825, .860, .890

## 9.6 track — X96_152 (2026-12-02)
- **X96_152 = owner-confirmed AF/preview baseline; X96_151 = last tested six-mode still-capture baseline.**
- Read the detailed [X96_152 handoff](docs/X96_152_HANDOFF.md) first for 9.6 work. Exact source and rebuild files: [rebuild/X96_152](rebuild/X96_152/), [source ZIP](source-archives/XENIUS_X96_152_SOURCE.zip).
- 150 fixed cross-shot RAW50 contamination and exact metadata admission; 151 fixed validated single-group Enhanced exposure. 152 uses main-camera continuous-video AF for eligible idle preview; user confirms hunting substantially improved. Preserve capture code. Test stills/tap AF before qualifying 152 fully.
- Pending: ZSL reference mapping, EXIF, shadow rendering/residual ghosts, full 152 capture regression. Original 136 notes below are historical, not current instructions.

## 9.6 track (older notes)
`rebuild/X96_090` on `LMC9_6_Release_1_Fix2_Snapcam.apk` (not in the repo); needs `rebuild/P352`, `P149A`, `P149B`,
`P163`, `tools/dex`. Notes: [`rebuild/HANDOFF.md`](rebuild/HANDOFF.md). The owner's 9.6 XMLs are in `rebuild/`.

## 2026-11-30 findings (P388 / P389 / X96_091, all tests; P387 stays current)
- 50 MP colour speckle (green / magenta dots on plaster, 3-6x 9.6) is made in GCam 8.3 after the merge:
  - merged DNGs have Gr/Gb 0.999 and a quad residual < 1 %;
  - SR (vivo HW remosaic) shows it too;
  - per-frame auto QSC (P389) changed nothing.
- Fix = XML chroma NR `lib_ChromaDenoise` 0.75: speckle at 9.6's level, detail kept.
  - Encoding: `MOVZ x8` double, 0.75 = `08FDE7D2`.
- P388 (BRM chroma pass): rejected by the owner (softer).
- X96_091 (9.6): ZSL at the PSL plan (x1.0) and P387 noise model in 50 MP ZSL (ghosting).
  - Raw exposure now matches 8.3; 9.6 JPEGs are darker by its tone mapping only.
- X200 Ultra port: see [`X200U_HANDOFF.md`](X200U_HANDOFF.md).

## Historical X96_136 — dark-scene AF / AE hold (2026-12-01)
- Cause (owner video): viewfinder exposure pumps every 1-2 s at night with a bright light in frame; each jump changes the AF
  contrast and continuous-picture AF rescans (focus blurs / sharpens in step).
- Hooks (classes2): `Lplm.n` before `Lpic.p()` (every request built: preview builder -> originals + overrides), `Lpmw.h`
  (setRepeatingRequest: remember session / builder / callback to re-send), `Lpmv.onCaptureCompleted` (every frame -> log +
  state machine). All through acquire.apply -> class X96V (props 'X96V'), reset at every camera open.
- States (rear only, intent PREVIEW / ZSL; video and front untouched): dark = viewfinder >= 30 ms and ISO >= 1600
  (exit < 16 ms or ISO < 640) -> continuous-VIDEO AF + centre 30 % AF / AE regions (only where GCam's are weight 0);
  dark + AF focused + AE not searching for 8 frames -> hold = AF_MODE AUTO without trigger (lens stays; no
  LENS_FOCUS_DISTANCE round trip, cf. X96_076) + AE_LOCK 4 s; hold ends after 10 s (re-engages when focused). Tap focus
  releases everything (GCam's own tap AF). Only GCam's continuous AF modes are overridden.
- Log lines to look for: `X96_136 vf af=.. ae=.. fd=.. et=..us iso=.. afm=.. it=.. m=..`, `| dark on`, `| hold`,
  `| AE lock released`, `| hold expired`, `X96_136 viewfinder repeating request #n`, `... re-sent`, `re-send failed`,
  `override missing ... re-sent` (GCam re-sent its own request concurrently; max 1 / s).
- If no `X96_136` lines at all in a dark scene: the intent filter / hooks missed (check for `EX` lines from apply).
- Ask the owner for: same night scene as video 50759 (+ x96.txt): does the pumping / refocus stop? Tap focus still works?
  Shots right after the AE lock correctly exposed? If the hold misbehaves: X96_136D (HOLD=0) gives the pure diagnosis.
- Tunables (build env): AELMS (4000), HOLDMS (10000); thresholds in vf_gen.py (sm()).

## Open items
- Shooting again while the 25 MP pre-merge runs (GCam ignores the shutter until it ends).
- Occasional "Failed to load metadata for Camera 5" right after a RES switch (app recovers).
- If ZSL ghosts: noise model x0.5 for ZSL (known fix from 9.6, not built).
