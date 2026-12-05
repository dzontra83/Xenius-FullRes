# X96_174 — main GR Enhanced dark-plan acceptance
Base exact X96_173_FINAL_UNSIGNED.apk SHA256 05be6a6302016d396cf1e19e7808b5be1be3601aeba2fda3ca1a8500b395851c. Same package, unsigned. Owner signs with existing certificate. Keep 173 as fallback. Keep external J0qZ96x_BentoOFF.so selected; not included in APK or source.

## Evidence
Last six 173 log shots are main ID3 Enhanced: ER 13.862619 ms ISO128; SR 15.864890 ms ISO120; GR planned 9.924960 ms ISO100 but actual 40 ms ISO254; SR 24.303876 ms ISO129; GR planned 14.907500 ms ISO100 but actual 59.999986 ms ISO329; ER 23.766364 ms ISO144. Both GR rejected `single_below_min`. All 120 payload matches, 148 callbacks. GR excess ET*ISO +3.356/+3.727 EV respectively (not final JPEG exposure).

## Patch
Only acquire.bracket149 changed. For fresh auto 50 MP Enhanced plans with valid VF, ET/ISO and group ordering, bypass 5*plan < VF rejection only if X96ID=3 and quick_save=2 and rollback marker absent. Both single_below_min and long_below_min covered. Existing upper ratio guard retained, including legacy optional dual ratio; manual, ZSL, stale/malformed/third-group/invalid-meter requests keep previous behavior. Other lenses, SR/ER unchanged. No global EV compensation, face detection, tone, noise, AF or native processing changes. Lower-bound acceptance may expose a genuinely erroneous dark plan; device-test normal and low light. Rollback create Download/x96_gr_exp173.txt and force-stop/reopen (flag cached). Delete marker and restart to restore 174.

## Verification
Original 173 generated DEX reproduced byte-for-byte (ed256e8108088fdc89266d2f2a2141cb7c8802a222a7b13843e10327e6b2bf7a). 154 methods passed approximate register type-flow and outs_size checks. Symbolic disassembly comparison only bracket149 changed. All 2562 APK entries CRC/integrity and byte-for-byte compared, only classes5.dex changed. No ART/device test. Host model exercises 2400 combinations of lower guard, camera, mode and rollback. Native libraries unchanged.

## Test
50 MP GR Enhanced main: same two scenes, same XML/BentoOFF lib, no tap, then tap-to-expose. Confirm X96_174 GR_ACCEPT_DARK_PLAN single_below_min (or long_below_min), X96_151 SINGLE_GROUP / X96_149 BRACKET, delivered CBACK and FM_MATCH ratio near 1, final RGB 8192x6144. If no lower-limit rejection would have occurred, new marker will not appear. Compare JPEG clipping and midtone quality. Normal outdoor, low light, SR/ER and GR ZSL regression. No GitHub push.

APK SHA256: 6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e
Helper SHA256: c8ec71b0f987fad034095e30581221b4475a1cf9447e57d38923995ec9a15012
