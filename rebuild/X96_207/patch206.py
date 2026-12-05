#!/usr/bin/env python3
"""X96_206 = X96_205 with the tele gain cap OFF by default (opt-in Download/x96_tele_gain_on206.txt).
Owner 20:47: tele ZSL (ER/SR/GR) far too dark in 205. Log: ZSL frames ISO 2039 at the 50 ms ZSL cap instead of 3200;
ZSL has no ET headroom, and GCam did not brighten the merge to make up the -0.65 EV. Gyro (205) unchanged."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_206' in src: sys.exit('already patched for 206')
assert hashlib.sha256(src.encode()).hexdigest() == '7040d497d69210668edc454d04a32d08c5462f2a6b10b611e03f9620290cec45', 'expected the exact X96_205 helper_gen.py'
old = "a.cs(2,S('x96_tele_gain_off205.txt')); a.inv(0x71,flag154,[2]); a.mr(2); a.b21(0x39,2,'r')"
assert src.count(old) == 1
src = src.replace(old, "a.cs(2,S('x96_tele_gain_on206.txt')); a.inv(0x71,flag154,[2]); a.mr(2); a.b21(0x38,2,'r')   # X96_206: opt-in")
p.write_text(src); print('patched for X96_206; sha256', hashlib.sha256(src.encode()).hexdigest())
