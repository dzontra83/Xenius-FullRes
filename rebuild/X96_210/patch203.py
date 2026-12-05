#!/usr/bin/env python3
"""X96_203 = X96_202 with the ER/SR ZSL exposure x0.6 ON by default (owner 17:55-17:56: "they look nice";
clipped share 0.24-0.27 % vs 0.5-0.6 % before; GCam compensates: EXIF ISO 189-190 vs captured 116-134).
Marker Download/x96_ersr_ev_off203.txt -> plan exposure x1.0 (202 default)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_203' in src: sys.exit('already patched for 203')
assert hashlib.sha256(src.encode()).hexdigest() == '2724f55b44303d6039d162c1caa5d6c400d12c3a08e8a3a86c2cb70afefe1ff6', 'expected the exact X96_202 helper_gen.py'
old = "a.cs(1,S('x96_ersr_ev202.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x38,1,'ev202done')"
assert src.count(old) == 1
src = src.replace(old, "a.cs(1,S('x96_ersr_ev_off203.txt')); a.inv(0x71,flag154,[1]); a.mr(1); a.b21(0x39,1,'ev202done')   # X96_203: default ON")
p.write_text(src); print('patched for X96_203; sha256', hashlib.sha256(src.encode()).hexdigest())
