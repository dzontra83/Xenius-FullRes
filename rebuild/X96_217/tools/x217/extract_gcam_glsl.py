#!/usr/bin/env python3
"""Extracts GCam's own GLSL blocks (// RELOAD_BEGIN kName ... // RELOAD_END) from libgcastartup.so into OUTDIR/kName.glsl
for the X96_217 shader tests. The blocks are Google's code: extract locally from the owner's APK, never commit them.
Usage: python3 extract_gcam_glsl.py libgcastartup.so OUTDIR"""
import re, sys
from pathlib import Path
d = open(sys.argv[1], 'rb').read(); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
for m in re.finditer(rb'// RELOAD_BEGIN (k\w+)', d):
    s = m.start(); e = d.find(b'// RELOAD_END', s); z = d.find(b'\0', s)
    end = e + 13 if 0 < e < z else z
    with open(out / (m.group(1).decode() + '.glsl'), 'ab') as f: f.write(d[s:end] + b'\n/*----*/\n')
print('blocks written to', out)
