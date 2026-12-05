# Xenius-FullRes

GCam port **Xenius** (LMC 8.3, package `com.meitu.xenius135a01`) patched for the **vivo X300 Ultra**: 50 MP and 25 MP
photos from the native quad sensor mode through GCam's HDR+.

> **Continuing in a new chat?** Read [`HANDOFF.md`](HANDOFF.md) first (current state). Per-build history:
> [`history/CHANGELOG.md`](history/CHANGELOG.md).

## Active 9.6 track: X96_174 baseline -> X96_185 (2026-12-04)

Per the [2026-12-04 review](docs/X96_REVIEW_2026-12-04.md) the baseline is **X96_174** (owner: works fine), not 184; the 175–184 ZSL replay direction is dropped and its proven pieces are ported one at a time. [rebuild/X96_174](rebuild/X96_174/) reproduces the owner's 174 APK exactly (and 173 from it). [rebuild/X96_185](rebuild/X96_185/) = 174 + 179 same-request retry; [rebuild/X96_186](rebuild/X96_186/) = 185 + ZSL burst at GCam's own plan (owner: ZSL highlights fixed); [rebuild/X96_187](rebuild/X96_187/) = 186 + GR metering-frame CFA fix (device-confirmed); [rebuild/X96_188](rebuild/X96_188/) = 187 + ZSL plan up to 2x viewfinder; [rebuild/X96_189](rebuild/X96_189/) = 188 + real Bento ultrashort frame in 50 MP ZSL (device: slot timing wrong); [rebuild/X96_190](rebuild/X96_190/) = 189 with the Bento slot fixed (device-confirmed); [rebuild/X96_191](rebuild/X96_191/) = 190 + Bento 16x + opt-in preview pause (device-tested); [rebuild/X96_192](rebuild/X96_192/) = 191 + opt-in GCam Bento force + 182 physical TCR + 184 sharpness fix (force device-confirmed); [rebuild/X96_193](rebuild/X96_193/) = 192 with the force ON by default in ZSL (broke ER/SR); [rebuild/X96_194](rebuild/X96_194/) = 193 with force + physical TCR in GR only (device-OK); [rebuild/X96_195](rebuild/X96_195/) = 194 + pink highlight fix after forced Bento (195B device: rim left); [rebuild/X96_196](rebuild/X96_196/) = wider/stronger pink fix (device: still pink, dropped); [rebuild/X96_197](rebuild/X96_197/) = 194 with GCam's own ultrashort under forced Bento (16x opt-in), device-OK; [rebuild/X96_198](rebuild/X96_198/) = 197 + blown-in-every-frame rule (no effect: 0 px, dropped); [rebuild/X96_199](rebuild/X96_199/) = 197 + ZSL burst without wasted captures, device-OK; [rebuild/X96_200](rebuild/X96_200/) = 199 + shadow curve on capture-time mode, current; [rebuild/X96_201](rebuild/X96_201/) = 200 + opt-in Bento force for ER/SR ZSL (test: bad, keep off); [rebuild/X96_202](rebuild/X96_202/) = 201 + opt-in ER/SR ZSL exposure x0.6 (device: nice); [rebuild/X96_203](rebuild/X96_203/) = x0.6 on by default; [rebuild/X96_204](rebuild/X96_204/) = 203 + manual ISO in manual-SS shots (device-OK); [rebuild/X96_205](rebuild/X96_205/) = 204 + real gyro for GCam motion + tele gain cap (device: tele ZSL too dark); [rebuild/X96_206](rebuild/X96_206/) = 205 with the tele cap opt-in; [rebuild/X96_207](rebuild/X96_207/) = 206 + dark ZSL ET instead of unreachable ISO; [rebuild/X96_208](rebuild/X96_208/) = 207 + tele burst focus locked at the viewfinder focus; [rebuild/X96_209](rebuild/X96_209/) = 208 + per-lens analog ISO ceilings (tele 800 / main 1600) in ZSL and HDR+E + main hot-pixel fix; [rebuild/X96_210](rebuild/X96_210/) = 209 + UW GR ZSL pacing fix + quad hot-pixel pass before ER; [rebuild/X96_211](rebuild/X96_211/) = 210 + stock noise model for dark ZSL; [rebuild/X96_212](rebuild/X96_212/) = 211 + Ray-style night: hard ISO 800 main/tele, final-RGB chroma NR, clipped-highlight pink fix, hot pixels above black; [rebuild/X96_213](rebuild/X96_213/) = 212 + shadow magenta drift fix + RAW black-level/defect probe; [rebuild/X96_214](rebuild/X96_214/) = 213 + opt-in RAW dump + 211 exposure restored; [rebuild/X96_215](rebuild/X96_215/) = 214 + dark-ZSL fixes + tele GR edge fill; [rebuild/X96_216](rebuild/X96_216/) = 215 + main-camera edge fill (ER/SR/GR strips); [rebuild/X96_217](rebuild/X96_217/) = 216 + GR1 quad-corrected Sabre + stuck-pair repair + GR3 + mode list, current. 188 device-OK. Requires the exact owner-supplied 174 APK; no APKs committed. Historical: [X96_184 handoff](docs/X96_184_HANDOFF.md), [X96_173 handoff](docs/X96_173_HANDOFF.md).

## Current build: P387 (Xenius 8.3)

`rebuild/P387/build_p387.py` on top of `XENIUS_P174B_UNSIGNED.apk` (not in the repo). Output is unsigned.

```bash
cd rebuild/P387
export PYTHONPATH=../../tools/dex
BRM=1 OISB=off SETTLE=200 SETTLEN=500 python3 build_p387.py XENIUS_P174B_UNSIGNED.apk XENIUS_P387_UNSIGNED.apk
```
Add `TBLOG=1` for the log build (`merge.txt`). File list: [`rebuild/P387/README.md`](rebuild/P387/README.md).

| What | |
|---|---|
| RES button | **12 / 50 / 25 MP**; 25 MP ER = burst remosaic of the 50 MP frames, demosaic + Lanczos-3 + remosaic |
| Remosaic button | **ER** (Ed's RawR Detail) <-> **SR** (vivo's own remosaic); tag in the file name (`IMG_<date>_ER_J83.jpg`) |
| ZSL 50 MP | starts at shutter touch-down, frames remosaiced as they arrive, GCam merges them; exposure matched to GCam's target |
| HDR+ enhanced 50 MP | frames at GCam's planned exposure, reported gain lifts the merge to GCam's plan; 12 in flight, no gaps |
| HDR+ enhanced 12 MP | stock, all requested frames (10 / 15 / 20) |
| Background | GCam's background process reaper is off, so a shot finishes when the app is left |
| Focus | continuous **video** AF, fixed centre AF region |
| Settings | Advanced > **Disable face detection**; one settings profile per mode in `/LMC8.3/XML/auto/` |
| XML loader | top-bar folder button (LMC's Aperture slot): lists `/LMC8.3/XML` newest first, one tap loads + restarts |
| Shutter | GCam's progress ring sweeps during the 50 / 25 MP burst |

`tools/hdrp_decode.py IMG.jpg [--full]` decodes the HDR+ makernote. Shared dex tooling: `tools/dex/`.

## Historical track: X96_090 on LMC 9.6

`rebuild/X96_090/build_x96_090.py` on top of `LMC9_6_Release_1_Fix2_Snapcam.apk` (not in the repo; uses `rebuild/P352`,
`P149A`, `P149B`, `P163`, `tools/dex`). Notes: [`rebuild/HANDOFF.md`](rebuild/HANDOFF.md).

## Repository layout

| Path | |
|---|---|
| `rebuild/P387` | current 8.3 build (libtbin: `-DBRM=1 -DPM_COPYONLY=0`) |
| `rebuild/P386` | P387 without the calibrated noise model |
| `rebuild/P385` | burst remosaic experiment (50 MP variants) |
| `rebuild/P384` | P384E (before the burst remosaic) |
| `rebuild/P383` | cleanup baseline (= P382C) |
| `rebuild/X96_187` | 9.6: 186 + GR metering fix (current, not device-tested) |
| `rebuild/X96_186` | 9.6: 185 + ZSL at GCam's plan (owner-tested) |
| `rebuild/X96_185` | 9.6: 174 + 179 retry |
| `rebuild/X96_174` | 9.6 baseline (owner-tested), exact 173 <-> 174 chain |
| `rebuild/X96_184` | 9.6 diagnostic build (175–184 direction, dropped; source for ports) |
| `rebuild/X96_173` | historical 9.6 checkpoint (172 device-tested fallback) |
| `rebuild/X96_090` | historical 9.6 build |
| `rebuild/P149A`, `P149B`, `P163`, `P352` | modules imported by X96_090 |
| `rebuild/P151K13` | verified K2 -> K13 rebuild (see below) |
| `tools/` | dex tooling, makernote decoder, analysis scripts |
| `history/` | changelog, older build notes, checkpoint through P151K13 |

All older `rebuild/` folders (P148 … P382, X96_001 … X96_089) were removed on 2026-11-29; they remain in git history.

## Credits

- **Ed (RawR)** — with his permission:
  - the **ER Detail remosaic**: a C port of RawR's `CfaRemosaic` (`rebuild/P387/quad.c`), GPL-3.0
    (`rebuild/P387/LICENSE-RAWR`); because of it `libtbin` is GPL-3.0;
  - the **tone**: the RAWR NTRL tone curve values used for the LMC Manual curve;
  - ideas: the shutter progress ring, darker exposure in dim scenes (night key), burst focus lock and noise handling.
- **Ray** — the idea of capping handheld frames at 1/50 s while ISO stays low (implementation written here).
- **Google** — HDR+ (Hasinoff et al. 2016): the published ideas of tile alignment and frequency-domain robust merging,
  implemented from scratch here.
- **Written for this project** — everything else: the burst pre-merge, noise measurement, 25 MP downscale, UW quad
  correction, own AE meter, XML loader, exposure / AF / face-detection controls, and all the dex patching.
- **Google GCam** and **LMC 8.3** (Xenius port) — the app this all runs in.

## Previous checkpoint: P151K13 (2026-11-19)

See [development checkpoint](history/through-P151K13/CHECKPOINT.md), [historical test notes](history/through-P151K13/notes/), and [the complete source bundle index](history/through-P151K13/SOURCE_BUNDLE_INDEX.md).

Earlier P25–P31 source archives and GitHub Actions workflows remain as originally committed.

**Source backup:** All 184 source ZIPs after P31 through P151K13 are archived byte-for-byte in `source-archives/through-P151K13/`. The signed 84.95 MB P151K13 APK is not in GitHub; its SHA-256 is documented.

## Rebuild P151K13 from P151K2

See [the verified K2-to-K13 DEX patch and rebuild script](rebuild/P151K13/README.md). The script's reconstructed APK ZIP contents match K13, but the rebuilt APK must be signed separately.
