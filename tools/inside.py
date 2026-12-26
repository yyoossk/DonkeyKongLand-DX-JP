import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gbdis import one
import re
src=open('build.py').read()
regs=eval('['+re.search(r'for a,z in \[(.*?)\]:\s*\n    put\(a,z,z-a>1\)',src,re.S)[1]+']')
M=[[int(x) for x in open('maps/map%d.txt'%b)] for b in range(32)]
for nm,rom in(('us',open('us.gb','rb').read()),('jp',open('jp.gb','rb').read())):
    R=[]
    for a,z in regs:
        b=a>>14;s=a if nm=='us' else (b<<14)+M[b][a&0x3fff];R.append((s,s+z-a,a))
    for p in range(0x80000-3):
        b=p>>14;pc=p&0x3fff|(0x4000 if b else 0)
        n,t,r=one(rom[p:p+3],0,pc)
        if not r or r[0] not in 'jcr': continue
        if r[0]=='r' and b not in(0,1,2,3,4,5,0x10): continue
        if b>6 and b!=0x10: continue
        a=r[1];q=a if a<0x4000 else (b<<14)+a-0x4000 if b and a<0x8000 else -1
        for s,e,u in R:
            if s<q<e and not s<=p<e: print(nm,hex(u),'region',hex(s),hex(e),'from',hex(p),t)
