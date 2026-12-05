# MSL GCam 2.36 (Cocco-san R170 Experimental) — how it does 50 MP ZSL and HDR+E (trace 2026-12-04, Claude)

Static read of classes12.dex (`Lmod/custom/msl/*`, ~5.6k methods; base classes are the same LMC 9.x Java). Strings/method names only + a few disassemblies; nothing executed. No MSL code copied into this repo.

## FULL ZSL (`MslFullZsl`, `burst/FullZslFramePipeline`, `X7RamRawQueue`, `X9ZslShortBurst`)
- "viewfinderless_full_zsl": after the tap the preview is paused, the sensor runs its stock full-res Quad mode (Qualcomm SensorModeTable, `outputPixelMode=MAXIMUM_RESOLUTION(1)`), RAW10 frames stream into a private RAM ring ("Buffering n/N · preview paused").
- Then it dispatches GCam's **own** ZSL shot command ("dispatch existing Photo ZSL branch"); GCam's original ZSL filter selects from that ring ("Original GCam ZSL filter: input=… selected=…"). Log semantics: "RAW sequence captured after button tap, before internal GCam ZSL dispatch". So it is also post-tap, but GCam sees genuine buffered frames with their own metadata — no pixel replacement, no timestamp joins.
- Normal frame exposure: the session's live AE (repeating request), optionally held for short bursts; optional "highlight auto EV" −0.7 EV preview offset in bright scenes (`MslHighlightExposure`).
- Highlights: a **real Bento ultrashort** frame is captured for GCam's native Bento fusion (`ShotParams_bento_enabled/force_apply`, `kUltraShortExp`, "V4 default factor 8", "MSL factor 32").
- CFA: measured per frame (standard vs quad residual RMS); strict mode requires unremosaiced 4x4 quad input. In ZSL every frame incl. the metering frame is full-res quad, so no CFA mismatch.

## FULL HDR+E (`MslNativeAcquisition`, `burst/FullresBurstRequests`)
- Captures GCam's original payload plan frame by frame at full res, exact exposure/ISO/order/count ("Request does not match the GCam manual exposure plan" is an error), preview paused and restored afterwards; GCam processes and saves.
- Same principle as our 149/151/174 bracket path (GCam's plan); difference: sensor mode switch + preview pause vs our extra RAW16 stream beside the 12 MP preview.

## Metering
- Native GCam flag **`ShotParams.use_binned_metering_frame`** exists; MSL sets it `!zsl` in its module-free path and false in sensor-crop shots. Semantics not verified; candidate native alternative to our 187 pixel permutation (187 is device-confirmed, keep it).

## Isolated engine (`MslBurstCapture`, "HDR_FULL_")
- Experimental: own `Gcam_Create` with its own StaticMetadataVector (8192x6144, measured CFA), `BuildPayloadBurstSpec` on an 8192x6144 metering RAW, own StartShotCapture/JPEG save.

## Implications for X96
1. Bento: since 186 our ZSL burst puts a regular-exposure frame into GCam's ultrashort PSL slot -> native Bento highlight fusion never gets an ultrashort. Next candidate: capture that slot at GCam's planned ultrashort exposure (it is in the plan, e.g. 5.23 ms ISO50) and map it to the ultrashort role (177-style role matching, only that one slot).
2. Native ZSL frames vs our post-shutter pixel replacement explain our native warnings (unknown sharpness score, timestamp-gap warnings). A viewfinderless pre-dispatch buffer like MSL's needs the vivo HAL to stream full-res RAW at a usable rate with preview paused — not yet tested on the X300 Ultra (8.3 notes: repeating full-res stalled the viewfinder when the preview kept running).
3. Try `use_binned_metering_frame` only as an A/B against 187.
