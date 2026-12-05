#!/usr/bin/env python3
# Repackage owner-supplied X96_174 APK into X96_195 (+ libx96pink194.so): classes.dex (Lila.B hook + 184 onRescore fix), classes5.dex (helper 195)
# and the stored, 16 KiB-aligned lib/arm64-v8a/libx96cfa187.so. Unsigned; owner signs.
# python3 sysz_run.py build_x96_195.py /path/to/174.apk output.apk   (after patch_dex192.py and helper_gen.py)
import sys, zipfile, struct, hashlib, zlib, copy
from pathlib import Path
from dex import Dex,FMT,LEN
base,out=map(Path,sys.argv[1:3]); d=Path(__file__).resolve().parent
new={'classes.dex':(d/'classes_192.dex').read_bytes(),'classes5.dex':(d/'classes5_195.dex').read_bytes()}
LIB='lib/arm64-v8a/libx96cfa187.so'; AFTER='lib/arm64-v8a/libx96shadow154.so'; libb=(d/'libx96cfa187.so').read_bytes()
LIB2='lib/arm64-v8a/libx96pink194.so'; libb2=(d/'libx96pink194.so').read_bytes()   # X96_195
ADDED={LIB:libb,LIB2:libb2}
ALIGN16K={AFTER,LIB,LIB2}
assert hashlib.file_digest(base.open('rb'),'sha256').hexdigest()=='6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e', 'Expected exact X96_174 APK'
for k,b in new.items():
 assert hashlib.sha1(b[32:]).digest()==b[12:32],k
 assert struct.unpack_from('<I',b,8)[0]==zlib.adler32(b[12:])&0xffffffff,k
dex=Dex(str(d/'classes5_195.dex')); nmethods=0
for mi,off in dex.code.items():
 regs,ins,outs,tries,_,n=struct.unpack_from('<HHHHII',dex.b,off); w=struct.unpack_from('<%dH'%n,dex.b,off+16); i=0; nmethods+=1
 while i<n:
  op=w[i]&255
  cnt=w[i]>>12 if op in range(0x6e,0x73) or op==0x24 else w[i]>>8 if op in range(0x74,0x79) or op==0x25 else 0
  assert cnt<=outs,(dex.mname(mi),i,cnt,outs)
  i+=LEN[FMT[op]]
print('DEX outs_size scan:',nmethods,'methods PASS')
def put(z,info,data):
 extra=info.extra; off=0; kept=bytearray()
 while off<len(extra):
  tag,n=struct.unpack_from("<HH",extra,off); end=off+4+n
  if tag!=0xd935: kept.extend(extra[off:end])
  off=end
 info.extra=bytes(kept)
 if info.compress_type==zipfile.ZIP_STORED:
  start=z.fp.tell()+30+len(info._encodeFilenameFlags()[0])+len(info.extra)
  alignment=16384 if info.filename in ALIGN16K else 4
  if start%alignment:
   pad=(-start-4)%alignment; info.extra+=struct.pack('<HH',0xd935,pad)+b'\0'*pad
 z.writestr(info,data)
with zipfile.ZipFile(base) as a,zipfile.ZipFile(out,'w',allowZip64=False,compresslevel=6) as z:
 assert LIB not in a.namelist() and LIB2 not in a.namelist() and AFTER in a.namelist()
 for entry in a.infolist():
  info=copy.copy(entry); info._compresslevel=6
  put(z,info,new[entry.filename] if entry.filename in new else a.read(entry))
  if entry.filename==AFTER:
   for L_,B_ in ((LIB,libb),(LIB2,libb2)):
    li=copy.copy(entry); li.filename=L_; li.orig_filename=L_; li.compress_type=zipfile.ZIP_STORED; li.file_size=len(B_); li.extra=b''
    put(z,li,B_)
with zipfile.ZipFile(base) as a,zipfile.ZipFile(out) as z, out.open('rb') as raw:
 assert z.testzip() is None
 names=a.namelist(); i=names.index(AFTER); assert z.namelist()==names[:i+1]+[LIB,LIB2]+names[i+1:]
 changed=[k for k in names if (a.getinfo(k).CRC,a.getinfo(k).file_size)!=(z.getinfo(k).CRC,z.getinfo(k).file_size)]
 assert sorted(changed)==sorted(new),changed
 for entry in z.infolist():
  exp=ADDED[entry.filename] if entry.filename in ADDED else new[entry.filename] if entry.filename in new else a.read(entry.filename)
  assert z.read(entry)==exp,entry.filename
  if entry.compress_type==zipfile.ZIP_STORED:
   raw.seek(entry.header_offset+26); fn,ex=struct.unpack('<HH',raw.read(4)); assert (entry.header_offset+30+fn+ex)%(16384 if entry.filename in ALIGN16K else 4)==0,entry.filename
 assert z.getinfo(LIB).compress_type==zipfile.ZIP_STORED and z.getinfo(LIB2).compress_type==zipfile.ZIP_STORED
 print('APK entries verified:',len(z.namelist()),'changed:',changed,'added:',[LIB,LIB2])
print('APK size:',out.stat().st_size,'sha256:',hashlib.file_digest(out.open('rb'),'sha256').hexdigest())
