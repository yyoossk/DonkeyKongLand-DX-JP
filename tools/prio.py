import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def draw(o,v,cgb,h):
    sp=[(o[i*4],o[i*4+1],o[i*4+2],o[i*4+3],i) for i in range(40)]
    out={}
    order=sorted(sp,key=lambda s:s[4]) if cgb else sorted(sp,key=lambda s:(s[1],s[4]))
    for y,x,t,a,i in order:
        if not 0<y<144 or not 0<x<168: continue
        bk=a>>3&1 
        for r in range(h):
            yy=h-1-r if a&64 else r; tt=(t&0xfe)+(yy>>3) if h==16 else t
            lo,hi=v[bk][tt*16+(yy&7)*2],v[bk][tt*16+(yy&7)*2+1]
            for c in range(8):
                b=c if a&32 else 7-c
                k=(lo>>b&1)|(hi>>b&1)<<1
                p=(x-8+c,y-16+r)
                if k and p not in out: out[p]=(k,a&7)
    return out
tot=0
for l in sys.argv[2].split(','):
    r=sys.argv[1];g=GR(r,state='/tmp/lv_%s_%s.st'%(r.split('.')[0],l),model=MD(r));g.down('RB');n=0;mx=0
    for f in range(40):
        g.wait(9)
        if f%4==3: g.press('A',12,1);g.down('RB')
        o=g.oam();v=[g.vpeek(0,0x8000,0x1000),g.vpeek(1,0x8000,0x1000)];h=16 if g.peek(0xff40)[0]&4 else 8
        a=draw(o,v,1,h);b=draw(o,v,0,h);d=sum(a[p]!=b[p] for p in a)
        if d: n+=1
        if d>mx: mx=d;g.shot('/tmp/pr_%s.png'%l);pp=[int(x,16) for x in __import__('re').findall('....',g.pals().split('OB:')[1])];im=Image.open('/tmp/pr_%s.png'%l).convert('RGB').copy();[im.putpixel(p,tuple(((lambda w:(w>>(5*q)&31)*255//31)((lambda z:(z&255)<<8|z>>8)(pp[b[p][1]*4+b[p][0]]))) for q in range(3))) for p in b if p in a and a[p]!=b[p] and 0<=p[0]<160 and 0<=p[1]<144];im.save('/tmp/pr2_%s.png'%l);best=(f,[p for p in a if a[p]!=b[p]][:3])
    print(l,'frames with diff',n,'max px',mx,best if mx else '');g.close()
