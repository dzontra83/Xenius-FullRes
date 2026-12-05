# X96_186 — ZSL 50 MP burst at GCam's own plan (review plan step 2) + 185 retry

Owner (2026-12-04): ZSL still blows highlights on 174, and ZSL looks no different from HDR+E, sometimes brighter. Not device-tested. Fallbacks: signed 174, 185.

| | SHA-256 |
|---|---|
| Input `XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk` (293,507,074 B) | `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e` |
| Output `XENIUS_X96_186_ZSL_PLAN_UNSIGNED.apk` (293,506,002 B) | `68730763f12b4f64b9af2d84dd0fd87cc41bbb80e6029486d0006832888a907e` |
| Helper `classes5_186.dex` | `2ab1d150c2dcfdf3dd5822161bbd21e816fae6354fec5c97e05d2e0f922e40ed` |
| `helper_gen.py` (185 + `patch186.py`) | `e913c3ff01670583a0f32c0e28e2c5e8ce955f6ea75d3f3891725c277a22738b` |

## Why both complaints have one cause
In 174 the two modes get their 50 MP exposure from different places:
- **HDR+E**: GCam's own plan (149/151/157, 174 accepts GCam's dark GR plans).
- **ZSL**: the vivo **viewfinder** exposure (143/144/147 policy: VF ET capped 50 ms, VF ISO; 154 removed the 0.85).
  GCam expects ZSL frames at its short TET (native `viewfinder_short_tet=0.000`); vivo's viewfinder is a normally exposed preview.
  181 probe, lamp scene: ZSL refs 20 ms ISO239 (TET ~47.8) peak 1023, ~1450 clipped samples/frame; GCam's own regular PSL 9.56 ms ISO107 (TET ~10.2) peak 966, none clipped. ~2.2 EV over GCam's plan.

So ZSL is captured brighter than HDR+E and clips; GCam cannot restore clipped RAW (182–184 confirmed nothing after capture helps).

## Change (only `classes5.dex`, on top of 185)
- `bracket149`'s non-Enhanced exit (was `X96_157 BRACKET fallback reason=not_enhanced`, baseline kept) now calls `zsl186`.
- With a fresh valid GCam PSL plan, the whole ZSL burst (initial + paced, one immutable request) uses the plan group with the **larger** ET×ISO (GCam's regular PSL frame, not its extra short frame), x1.0, same AE_OFF/vendor/AF keys. `X96ZET/X96ZISO/X96RISO` = plan; real ET/ISO still from sensor results (153/163). Log `X96_186 ZSL_PLAN ET=… ISO=… planTET=… vfTET=…`.
- If the vector has >= 2 frames, waits up to ~30 ms for GCam to record the second group (frame-by-frame `Lldp.d`).
- Otherwise the 174 viewfinder request is kept and `X96_186 ZSL_PLAN not used reason=…` is logged: `disabled`, `manual`, `third_group`, `missing_time`, `stale` (>1.5 s), `future_time`, `missing_size`, `invalid_plan`, `invalid_second`, `long_et` (>50 ms, the 174 ZSL cap), `invalid_vf`, `above_vf` (plan > viewfinder TET, 092 rule), `dark` (viewfinder TET >10 ms@ISO100 and plan <1/16 of it: the 076 night case at 0.011–0.022; 174's accepted GR Enhanced plans were 0.075–0.098).
- Enhanced, manual shutter, 12 MP unchanged. Applies to every rear 50 MP ZSL (GR/SR/ER, all lenses).
- Rollback: `Download/x96_zslplan186_off.txt` (ZSL back to 174) and `Download/x96_retry185_off.txt` (no retry); force-stop and reopen after creating/deleting.
- Unchanged on purpose: noise model (154 ZSL S×0.38/O×0.22), tone, EV, XML, merge.

## Verification (host only, no ART/device)
- Symbolic disassembly vs 185: +1 method (`zsl186`), only `bracket149` changed (the one branch). `tyck.py` 161 methods 0 problems; build outs_size 161 PASS; 2,562 entries, only `classes5.dex` changed.
- `test_zsl186.py` executes the generated `bracket149` → `zsl186` bytecode (with the real `valid149`/`vf158`/`teleExp158`) in a small Dalvik interpreter: 39 checks — lamp scene picks 9.56 ms ISO107 in either vector order; every fallback reason returns the untouched baseline and logs it; bright VF has no lower bound; 174's 0.075 ratio accepted, 1/20 in dim light rejected; Enhanced not routed.
- `test_retry185.py` still passes on the 186 DEX.

## Rebuild
```sh
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_186.dex   # already patched
python3 tyck.py classes5_186.dex && python3 test_zsl186.py && python3 test_retry185.py classes5_186.dex
python3 sysz_run.py build_x96_186.py /path/to/XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk XENIUS_X96_186_ZSL_PLAN_UNSIGNED.apk
```

## Device test (owner)
Same XML/lib as before; say which Bento lib is selected. Return original JPEGs + `x96.txt`.
1. **The lamp/wall scene** (same framing as 181–184): 50 MP ZSL, then HDR+E, then ZSL with `x96_zslplan186_off.txt` (= 174 behaviour). Expect `X96_186 ZSL_PLAN ET=…` and a much smaller blown wall area than the marker shot. ZSL should now look darker in capture, closer to HDR+E.
2. Normal daylight, indoor dim and one low-light scene in ZSL: note any `reason=` lines; look for noise/ghosting vs 174.
3. Regression as 185 (SR/ER, tele, 12 MP, consecutive shots).

Expected difference ZSL vs HDR+E after this: in good light they should look close; HDR+E should pull ahead in low light (more frames, its own long-group plan).
