#!/usr/bin/env python3
"""X96_197 = X96_194 (forced Bento in GR ZSL, no pink fix) with GCam's OWN ultrashort by default (191 regular/16 off).
Owner 14:27/14:28, same mall scene, forced Bento: with our regular/16 frame the bulbs came out pink (also at ISO 70),
with GCam's planned ultrashort (x96_bento16_off.txt: 3.0 ms ISO 50 vs 8 ms ISO 77) clean. 195/196 pink fix dropped.
Marker Download/x96_bento16_on197.txt brings the /16 frame back."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_197' in src: sys.exit('already patched for 197')
assert hashlib.sha256(src.encode()).hexdigest() == 'b5664c91fa0223945f6e91fee1e5507502deac82e508d5d42e2feec188e4e930', 'expected the exact X96_194 helper_gen.py'
old = "a=A(); a.L('t0'); a.cs(1,S('x96_bento16_off.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'off')"
new = "a=A(); a.L('t0'); a.cs(1,S('x96_bento16_on197.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'off')   # X96_197: /16 opt-in"
assert src.count(old) == 1; src = src.replace(old, new)
p.write_text(src); print('patched for X96_197; sha256', hashlib.sha256(src.encode()).hexdigest())
