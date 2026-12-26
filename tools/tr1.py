import sys;sys.path.insert(0,'../tools')
from trace import *
ent=[(0x20,0x7008),(0x22,0x4070),(0x22,0x40f3),(0x21,0x4001),(0x37,0x4001),(0x22,0x4001),(0x22,0x407d),(0x45,0x4001),(0x3a,0x4001),(0x31,0x4001),(0x27,0x4001),(0x28,0x4001),(0x26,0x4001),(0x20,0x4001),(0x20,0x4700),(0x2d,0x4001),(0x32,0x4001),(0x2f,0x4001),(0x38,0x4001),(0x36,0x4001),(0x39,0x4001),(0x47,0x4001),(0x3d,0x4001)]
for i in range(256):
    v=o[0x28*0x4000+0xb00+i]
    if v!=255 and 0x40<=v<0x80: ent.append((0x28,v<<8))
    v=o[0x32*0x4000+0x1100+i]
    if v!=255 and 0x40<=v<0x80: ent.append((0x32,v<<8))
ent+=[(0x21,0x7d07),(0x21,0x7e05),(0x32,0x7285)]
ent+=[(0x3e,0x4004),(0x40,0x4004),(0x3e,0x4001),(0x40,0x4001),(0x3e,0x4007),(0x40,0x4007)]
for e in ent: add(*e,'hook')
run()
bk={}
for (b,pc),v in sorted(seen.items()): bk.setdefault(b,[]).append((pc,v[0]))
for b,L in bk.items():
    rs=[];s=e=None
    for pc,n in L:
        if e is not None and pc<=e: e=max(e,pc+n)
        else:
            if s is not None: rs.append('%04x-%04x'%(s,e))
            s,e=pc,pc+n
    rs.append('%04x-%04x'%(s,e));print('%02x'%b,' '.join(rs))
for n in notes: print(n)
print('ROM0 targets',sorted(hex(a) for (b,a) in xref if a<0x4000))
print('orig banks', [k for k in xref if k[0]<0x20 and k[0]])
import collections
D=collections.Counter()
for (b,pc),(n,t,r) in seen.items():
    if r and r[0] in 'di' and 0x100<=r[1]<0x8000 and not t.startswith(('ld ($2','ld ($3')): D[(b,t)]+=1
for k,v in sorted(D.items()): print('%02x %s x%d'%(k[0],k[1],v),end='; ')

import os
if len(sys.argv)>1:
    with open(sys.argv[1],'w') as f:
        last=None
        for (b,pc),(n,t,r) in sorted(seen.items()):
            if last!=(b,pc):
                f.write('\n')
            x=xref.get((b,pc))
            f.write('%02x:%04x %s%s\n'%(b,pc,t,'   ; <- '+' '.join('hook' if s=='hook' else '%02x:%04x'%s for s in x[:3]) if x else ''));last=(b,pc+n)
