# X96_185 — build notes (2026-12-04, Claude)
Base exact X96_174 APK 6ba7adaf…5bf5e (owner upload, 2026-12-04). Unsigned, same package; owner signs. Only classes5.dex changed.
Patch = patch185.py on the 174 helper_gen.py (4f951c45…dafc8 -> 6fb49859…271f9): X96_179 same-request retry from 184, gated on
current-generation callback + session instead of 184's replay-only X96PACE179/X96MISS178, rollback marker x96_retry185_off.txt.
Host checks only (no ART verifier, no device). APK f36ac1db…c9eb, helper ddd5ee36…86c6. Details and device test: README.md.
