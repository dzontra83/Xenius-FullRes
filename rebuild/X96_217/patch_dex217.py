#!/usr/bin/env python3
"""X96_217: classes4 Lmod/custom/OptionsButton.onClick, panel tag 10 (the X96 mode button, X96_106-108): instead of
cycling quick_save 0 -> 1 -> 2, show the X96 mode list. In place (same 29 code units, pc 47..75):
  iget-object v0, v10, OptionsButton.c; invoke-direct getActivityFromContext(v10, v0); move-result-object v0
  invoke-virtual dismissPopupMenu(v10); Class.forName('acquire').newInstance().equals(v0)   -> acquire.mode217(Activity)
  return-void; nop x6
Only existing method / field / string ids of classes4 are used (the same reflection call LMC's merge_method_set uses).
Usage: python3 patch_dex217.py classes4_in.dex classes4_217.dex"""
import sys, struct, hashlib, zlib
from dex import Dex
src, dst = sys.argv[1], sys.argv[2]
d = Dex(src); b = bytearray(d.b)
OB = 'Lmod/custom/OptionsButton;'
mi = d.find(OB, 'onClick')[0]; co = d.code[mi]
(regs, ins, outs, tries), w = d.insns(mi)
assert (regs, ins) == (12, 2) and len(w) == 330, (regs, ins, len(w))
# expected original pc 47..75 (X96_108 cycle)
q = d.strings.index('quick_save')
assert w[47] == (0x1a | 0 << 8) and w[48] == q and (w[53] & 0xff) == 0xd8 and w[75] == 0x0e, [hex(x) for x in w[45:77]]
mmm = d.find('Lmod/add;', 'merge_method_set')[0]; _, wm = d.insns(mmm)
assert (wm[2] & 0xff) == 0x71 and (wm[6] & 0xff) == 0x6e and (wm[10] & 0xff) == 0x6e
forName, newInst, oequals = wm[3], wm[7], wm[11]
assert d.mname(forName).startswith('Ljava/lang/Class;->forName') and d.mname(newInst).startswith('Ljava/lang/Class;->newInstance') and d.mname(oequals).startswith('Ljava/lang/Object;->equals')
sq = d.find(OB, 'showQuickParamDialogDynamic')[0]; _, ws = d.insns(sq)
assert (ws[0] & 0xff) == 0x54 and (ws[2] & 0xff) == 0x70
fC, getAct = ws[1], ws[3]
assert d.fname(fC) == 'Lmod/custom/OptionsButton;->c:Landroid/content/Context;' and 'getActivityFromContext' in d.mname(getAct)
dismiss = w[73]; assert (w[72] & 0xff) == 0x6e and 'dismissPopupMenu' in d.mname(dismiss)
acq = d.strings.index('acquire')
new = [0x54 | 0 << 8 | 10 << 12, fC,                       # iget-object v0, v10, c
       0x70 | 2 << 12, getAct, 0x0a | 0,                   # invoke-direct {v10, v0}  (regs packed below)
       0x0c | 0 << 8,                                      # move-result-object v0
       0x6e | 1 << 12, dismiss, 10,                        # invoke-virtual {v10}, dismissPopupMenu
       0x1a | 1 << 8, acq,                                 # const-string v1, 'acquire'
       0x71 | 1 << 12, forName, 1,                         # invoke-static {v1}, Class.forName
       0x0c | 1 << 8,                                      # move-result-object v1
       0x6e | 1 << 12, newInst, 1,                         # invoke-virtual {v1}, newInstance
       0x0c | 1 << 8,                                      # move-result-object v1
       0x6e | 2 << 12, oequals, 1 | 0 << 4,                # invoke-virtual {v1, v0}, Object.equals
       0x0e]                                               # return-void
new[4] = 10 | 0 << 4                                       # {v10, v0}
new += [0x0000] * (29 - len(new))
assert len(new) == 29
for i, x in enumerate(new): struct.pack_into('<H', b, co + 16 + 2 * (47 + i), x)
b[12:32] = hashlib.sha1(bytes(b[32:])).digest()
struct.pack_into('<I', b, 8, zlib.adler32(bytes(b[12:])) & 0xffffffff)
open(dst, 'wb').write(bytes(b))
d2 = Dex(dst); print('\n'.join(d2.dis(d2.find(OB, 'onClick')[0]).split('\n')[10:32]))
print('written', dst, hashlib.sha256(bytes(b)).hexdigest())
