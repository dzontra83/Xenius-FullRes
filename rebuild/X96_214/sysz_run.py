#!/usr/bin/env python3
"""Run a build_x96_*.py with zipfile deflating through the system's reference zlib.
Some Pythons (e.g. python.org/uv builds) link zlib-ng, which produces different (valid) deflate
streams, so APK SHA-256 would not match. Usage: python3 sysz_run.py build_x96_NNN.py in.apk out.apk"""
import sys, zipfile, runpy, os, ctypes, ctypes.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zlibc
class _C:
    def __init__(self, level): self.level=6 if level is None else level; self.buf=[]
    def compress(self, b): self.buf.append(bytes(b)); return b''
    def flush(self): return zlibc.deflate_raw(b''.join(self.buf), self.level)
_orig=zipfile._get_compressor
def _gc(ct, level=None):
    return _C(level) if ct==zipfile.ZIP_DEFLATED else _orig(ct, level)
zipfile._get_compressor=_gc
print('deflate via system zlib', zlibc.version())
script=sys.argv[1]; sys.argv=sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
runpy.run_path(script, run_name='__main__')
