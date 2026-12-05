# X96_207 — 206 + dark ZSL gets its exposure from the shutter time, not from ISO the sensor can't deliver

Owner 20:51: "It was wrong also with 204, and main is also bad, something broke in ZSL." The x96.txt shows dark kitchen
shots with main GR/ER/SR at 20:48–20:49 and tele at 20:45–20:46.
- **GCam's ZSL plan is rejected in the dark.** 186 rejects it with `reason=long_et` (plan ET 66 ms > 50 ms) on the
  main, or `invalid_plan` on the tele. The 174 viewfinder policy then runs: ET capped at 50 ms, ISO = viewfinder ISO
  capped at 3200.
- **The main 50 MP sensor gives at most ISO 1600.** Requested 3200 came back as `SENSOR_SENSITIVITY=1600`. The rest
  only appears as `postRawSensitivityBoost=200`, which does not apply to RAW (GCam gains `[32.0, 1.0]`).
- **Result: the RAW frames got half the exposure the policy asked for.** That is about 1.5 EV below the viewfinder
  frames GCam metered (60 ms ISO 3674).
- **Not a recent regression.** The 186 log from 07:13 this morning shows the same thing (50 ms ISO 2321 -> 1600).
  It is the ZSL low-light limit of the 174 policy.
- **Tele:** ISO above ~500 is digital gain, so it adds noise and clipping without any real light.

207 (`patch207.py`) changes only the ZSL 174 policy, after its 50 ms / 3200 caps:
- If ISO > 1600: ET = ET × ISO / 1600, up to 100 ms, and ISO = ET × ISO / newET.
- The total exposure stays the same, but it now comes from real light.
- Example: 50 ms ISO 3200 becomes 100 ms ISO 1600.
- Bright scenes and HDR+E are unchanged.
- `Download/x96_dark_zsl207_off.txt` turns it off.
- Log: `X96_207 DARK_ZSL ET=… ISO=… -> ET=… ISO=…`.

Trade-off: in the dark a ZSL burst takes up to 2× longer, and 100 ms frames can blur handheld or with motion.
GCam's own plan asked for 66 ms.

Also seen in the log, not changed here:
- The tele lens moved during the burst (focus 0.25 -> 0.55): the 160 still-AF uses continuous-video AF.
- The main stayed at infinity focus (6.7e-4) in the dark.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_207_UNSIGNED.apk` (293,532,449 B) | `a04536613fa2a762bdba2b9ba29c7ea4f14de248b98a877e4eda7a7e89bd5e24` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_207.dex` | `daef5f4d2fbb76e9f6b2e27d7bccfcd55f7cea0f3290848a8f29b3595361ad07` |
| `helper_gen.py` (206 + `patch207.py`) | `4a84aaf057980306a319b4195984eb51bf968f12e7180a3a6137f2e5b79c4a79` |

Tests:
- `test_207.py`: 7 checks.
- Earlier tests pass.
- `tyck.py`: 177 methods, 0 problems.

Credit: Ed (RawR).
