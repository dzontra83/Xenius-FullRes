#!/usr/bin/env python3
"""X96_193 = X96_192 with the GCam Bento force ON by default in ZSL (owner 11:46: "much better").
Marker Download/x96_bento_force_off193.txt -> 192 default (GCam's own Bento setting)."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1] if len(sys.argv) > 1 else 'helper_gen.py'); src = p.read_text()
if 'X96_193' in src: sys.exit('already patched for 193')
assert hashlib.sha256(src.encode()).hexdigest() == '75d9c9e255d4eaf4f862dfb9c952ce00141d174dbf14bfd38c254853cd0d62f9', 'expected the exact X96_192 helper_gen.py'
old = "a=A(); a.L('t0'); a.cs(0,S('x96_bento_force192_on.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x38,0,'r')"
new = "a=A(); a.L('t0'); a.cs(0,S('x96_bento_force_off193.txt')); a.inv(0x71,flag154,[0]); a.mr(0); a.b21(0x39,0,'r')   # X96_193: default ON"
assert src.count(old) == 1; src = src.replace(old, new)
p.write_text(src); print('patched for X96_193; sha256', hashlib.sha256(src.encode()).hexdigest())
