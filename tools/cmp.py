import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gbdis import dis
us=open('us.gb','rb').read();jp=open('jp.gb','rb').read()
import collections
RAM=collections.Counter()
for b in [0,1,2,3,4,5,6,0x10]:
    M=[int(x) for x in open('maps/map%d.txt'%b)]
    base=b<<14;C=collections.Counter();bad=0
    for p,q,n,t,r in dis(us,base+(0x150 if b==0 else 0),base+0x3ff0,0x4000 if b else 0x150):
        i=p-base;j=M[i]
        if j<0 or us[p]!=jp[base+j]: bad+=1;continue
        if r and n==3:
            w=jp[base+j+1]|jp[base+j+2]<<8;a=r[1]
            if w!=a:
                if a>=0x8000: RAM[(b,hex(a),hex(w),t)]+=1
                elif a<0x4000:
                    m=[int(x) for x in open('maps/map0.txt')] if 'm0' not in globals() else m0
                    m0=m
                    if m[a]!=w: C[(t,hex(w),hex(m[a]),hex(p))]+=1
                elif b and M[a-0x4000]+0x4000!=w: C[(t,hex(w),hex(p))]+=1
    print('%02x'%b,'bad',bad,len(C),list(C.items())[:25] if b==0 else '')
for k,v in sorted(RAM.items()): print(k,v)
