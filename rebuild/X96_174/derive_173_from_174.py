#!/usr/bin/env python3
# Recreate the exact X96_173 APK from the exact X96_174 APK (174 changed only classes5.dex).
# Needs classes5_173.dex generated from ../X96_173. python3 sysz_run.py derive_173_from_174.py 174.apk 173.apk
import sys, zipfile, struct, hashlib, zlib, copy
from pathlib import Path
from dex import Dex,FMT,LEN
base,out=map(Path,sys.argv[1:3]); d=Path(__file__).resolve().parent
new={'classes5.dex':(d.parent/'X96_173'/'classes5_173.dex').read_bytes()}
assert hashlib.file_digest(base.open('rb'),'sha256').hexdigest()=='6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e', 'Expected exact X96_174 APK'
for k,b in new.items():
 if not k.endswith('.dex'): continue
 assert hashlib.sha1(b[32:]).digest()==b[12:32],k
 assert struct.unpack_from('<I',b,8)[0]==zlib.adler32(b[12:])&0xffffffff,k
# Check invoke argument words against each method's code_item outs_size.
dex=Dex(str(d.parent/'X96_173'/'classes5_173.dex')); nmethods=0
for mi,off in dex.code.items():
 regs,ins,outs,tries,_,n=struct.unpack_from('<HHHHII',dex.b,off); w=struct.unpack_from('<%dH'%n,dex.b,off+16); i=0; nmethods+=1
 while i<n:
  op=w[i]&255
  cnt=w[i]>>12 if op in range(0x6e,0x73) or op==0x24 else w[i]>>8 if op in range(0x74,0x79) or op==0x25 else 0
  assert cnt<=outs,(dex.mname(mi),i,cnt,outs)
  i+=LEN[FMT[op]]
print('DEX outs_size scan:',nmethods,'methods PASS')
with zipfile.ZipFile(base) as a,zipfile.ZipFile(out,'w',allowZip64=False,compresslevel=6) as z:
 assert 'lib/arm64-v8a/libx96lift.so' not in a.namelist()
 for entry in a.infolist():
  info=copy.copy(entry); info._compresslevel=6
  # Remove old generated padding only; otherwise repeated rebuilds grow extra fields.
  extra=info.extra; off=0; kept=bytearray()
  while off<len(extra):
   assert off+4<=len(extra),entry.filename
   tag,n=struct.unpack_from("<HH",extra,off); end=off+4+n; assert end<=len(extra),entry.filename
   if tag!=0xd935: kept.extend(extra[off:end])
   off=end
  info.extra=bytes(kept)
  if info.compress_type==zipfile.ZIP_STORED:
   # Valid extra field for 4-byte alignment of uncompressed APK entries.
   start=z.fp.tell()+30+len(info._encodeFilenameFlags()[0])+len(info.extra)
   alignment=16384 if info.filename=='lib/arm64-v8a/libx96shadow154.so' else 4
   if start%alignment:
    pad=(-start-4)%alignment; info.extra+=struct.pack('<HH',0xd935,pad)+b'\0'*pad
  z.writestr(info,new.get(entry.filename) if entry.filename in new else a.read(entry))
with zipfile.ZipFile(base) as a,zipfile.ZipFile(out) as z, out.open('rb') as raw:
 assert z.testzip() is None
 assert z.namelist()==a.namelist()
 changed=[k for k in a.namelist() if (a.getinfo(k).CRC,a.getinfo(k).file_size)!=(z.getinfo(k).CRC,z.getinfo(k).file_size)]
 assert sorted(changed)==sorted(new),changed
 for entry in z.infolist():
  assert z.read(entry)==(new[entry.filename] if entry.filename in new else a.read(entry.filename)),entry.filename
  if entry.compress_type==zipfile.ZIP_STORED:
   raw.seek(entry.header_offset+26); fn,ex=struct.unpack('<HH',raw.read(4)); assert (entry.header_offset+30+fn+ex)%(16384 if entry.filename=='lib/arm64-v8a/libx96shadow154.so' else 4)==0,entry.filename
 print('APK entries verified:',len(z.namelist()),'changed:',changed)
print('APK size:',out.stat().st_size,'sha256:',hashlib.file_digest(out.open('rb'),'sha256').hexdigest())
h=hashlib.file_digest(out.open('rb'),'sha256').hexdigest(); assert h=='05be6a6302016d396cf1e19e7808b5be1be3601aeba2fda3ca1a8500b395851c',h; print('exact X96_173 PASS')
