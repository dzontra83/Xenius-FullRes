# Raw deflate via the system's reference libz (Python here links zlib-ng, whose output differs).
import ctypes, ctypes.util
_z = ctypes.CDLL('/usr/lib/x86_64-linux-gnu/libz.so.1')
class ZS(ctypes.Structure):
    _fields_=[('next_in',ctypes.c_void_p),('avail_in',ctypes.c_uint),('total_in',ctypes.c_ulong),
              ('next_out',ctypes.c_void_p),('avail_out',ctypes.c_uint),('total_out',ctypes.c_ulong),
              ('msg',ctypes.c_char_p),('state',ctypes.c_void_p),('zalloc',ctypes.c_void_p),('zfree',ctypes.c_void_p),
              ('opaque',ctypes.c_void_p),('data_type',ctypes.c_int),('adler',ctypes.c_ulong),('reserved',ctypes.c_ulong)]
_z.zlibVersion.restype=ctypes.c_char_p
def version(): return _z.zlibVersion().decode()
def deflate_raw(data, level=6):
    s=ZS(); ver=_z.zlibVersion()
    assert _z.deflateInit2_(ctypes.byref(s),level,8,-15,8,0,ver,ctypes.sizeof(ZS))==0
    inb=ctypes.create_string_buffer(data,len(data)); n=_z.deflateBound(ctypes.byref(s),len(data))+64
    out=ctypes.create_string_buffer(n)
    s.next_in=ctypes.addressof(inb); s.avail_in=len(data); s.next_out=ctypes.addressof(out); s.avail_out=n
    assert _z.deflate(ctypes.byref(s),4)==1  # Z_FINISH -> Z_STREAM_END
    r=out.raw[:s.total_out]; _z.deflateEnd(ctypes.byref(s)); return r
