"""X96_035 per-ISO sharpening table: for every LMC 'Main Sharpness Coefficient' option (fmov s<d>, #imm), the patch words
for 4 ISO bands: < 800 x1.0, 800-1599 x0.85, 1600-3199 x0.7, >= 3200 x0.55 (nearest fmov immediate, same register)."""
import struct
FACT = (1.0, 0.85, 0.7, 0.55)
def all_imm():
    out = {}
    for i in range(256):
        # VFPExpandImm (single precision)
        a = i >> 7; b = (i >> 6) & 1; cdefgh = i & 0x3f
        bits = a << 31 | ((1 - b) << 30) | ((0x1f if b else 0) << 25) | cdefgh << 19
        v = struct.unpack('<f', struct.pack('<I', bits))[0]
        if v > 0: out[i] = v
    return out
IMM = all_imm()
def entry(hexle):
    w = int.from_bytes(bytes.fromhex(hexle), 'little')
    if (w & 0xFF201FE0) != 0x1E201000: return None
    i = (w >> 13) & 0xff; v = IMM.get(i)
    if v is None: return None
    outs = []
    for f in FACT:
        t = v * f; j = min(IMM, key=lambda k: (abs(IMM[k] - t), -IMM[k]))
        outs.append(((w & ~(0xff << 13)) | j << 13).to_bytes(4, 'little').hex().upper())
    return outs
def table(opts):
    s = ''
    for _, h in opts:
        e = entry(h) if len(h) == 8 else None
        if e: s += ';' + h + ':' + ','.join(e) + ','
    return s + ';'
if __name__ == '__main__':
    assert abs(IMM[0x70] - 1.0) < 1e-9 and abs(IMM[0x72] - 1.125) < 1e-9, (IMM[0x70], IMM[0x72])
    print(entry('00502E1E'), entry('00102E1E'), entry('00902E1E'))
