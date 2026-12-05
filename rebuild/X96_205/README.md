# X96_205 — 204 + gyro for GCam's motion estimate + tele gain cap

From the 204 logcat (3 tele/dark shots):
- 55× libgcam `EstimateCameraMotionBlur: gyro data missing`. GCam's per-frame gyro vector (`Lila.L`) was always empty:
  its gyro client (`Lila.w`) is absent on this port.
- 20× `Payload frame N had too much gain (160.00) already applied … maximum (102.00) allowed in Tuning` on a dark tele
  HDR+E shot. The X96_147 policy requested ISO 3200 at 200 ms; tele gain = ISO / 20, so ISO 3200 = 160×.
- `TetModel::model[0]::overall_gain (0.3) must be >= 1`: comes from native tuning. Its waypoints aren't in
  `libgcastartup.so` and no Java setter was found, so it can't be fixed here. It's a warning only.

## Changes
1. **Gyro** (default ON; `Download/x96_gyro_off205.txt` turns it off, then force stop):
   - `patch_dex205.py`: `classes.dex`, `Lila.L` only, +34 words, no new ids.
     - The absent-client branch now calls `acquire.apply("ISO", emptyVector)`.
     - If a `Lppd` client comes back, GCam runs its own query: ts−5 ms .. ts+ET+readout+5 ms, and `Liif` fills the vector.
     - Otherwise nothing changes. The present-client path is unchanged.
   - `patch205.py` (helper):
     - `startGyro205` runs on camera open and on CameraActivity resume. It uses Google's SensorManager ring (`Lppj` → `Lppd`, as in 184) and skips if the camera clock is not REALTIME.
     - `stopGyro205` runs on CameraActivity stop.
     - `gyro205` hands the client to GCam.
     - Real samples only, nothing synthetic.
   - Log: `X96_205 GYRO client started`, then `X96_205 GYRO client given to GCam Lila.L, call N` for the first 20 calls.
2. **Tele gain cap** (`tele205`, `Download/x96_tele_gain_off205.txt` turns it off):
   - On the tele (`X96ID` "5"), the auto HDR+E / ZSL ISO is capped at 2040 (102 × 20).
   - Sensor gain above the analog max is digital: it adds no SNR, only earlier clipping.
   - HDR+E's existing ET formula lengthens ET within its 200 ms cap. Manual ISO is untouched.
   - Log: `X96_205 TELE gain cap ISO … -> 2040`.

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_205_UNSIGNED.apk` (293,532,709 B) | `3748b9eed4574af3c27d84d9c2629a8a186a0e93de2f2811d4519f84d87068ba` |
| `classes_205.dex` (192 + `patch_dex205.py`) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes5_205.dex` | `4382166eb513125c8e4bec88acf883e557a9674e744661cd7c81a204a306b107` |
| `helper_gen.py` (204 + `patch205.py`) | `7040d497d69210668edc454d04a32d08c5462f2a6b10b611e03f9620290cec45` |

Rebuild:
1. Run `patch_dex205.py` (needs `classes_192.dex`).
2. Run `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_205.dex`.
3. Run `python3 sysz_run.py build_x96_205.py <174.apk> <out.apk>`.

Tests:
- `test_205.py`: 11 checks, covering the tele cap, the client hand-off and log limit, and stop.
- All earlier tests pass.
- `tyck.py`: 175 methods, 0 problems.
- `Lila.L` was checked in the disassembly.

What to check on the device:
- Whether `gyro data missing` disappears from the libgcam logcat.
- Whether the `too much gain` warnings stop on tele night shots, and how bright those shots come out.

Credit: Ed (RawR).
