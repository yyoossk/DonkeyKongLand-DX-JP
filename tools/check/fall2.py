import sys,os;sys.path.insert(0,'../tools')
from lib import *
rom=sys.argv[1];W=lambda g,a:(lambda v:v[0]*256+v[1])(g.peek(a,2))
for l in [int(x,16) for x in sys.argv[2].split(',')]:
  for dx in (0,40,80,160):
    g=GR(rom,state='/tmp/lv_%s_%02x.st'%(rom.split('.')[0],l),model=MD(rom))
    y0=y=W(g,0xdf07);x=W(g,0xdf05);top=max(40,y-1500)
    n=0
    while y>top:
        y-=4;x+= 1 if n<dx else 0;n+=1
        g.poke(0xdf07,y>>8);g.poke(0xdf08,y&255);g.poke(0xdf05,x>>8);g.poke(0xdf06,x&255);g.wait(1)
        if g.peek(0xffaa)[0]!=5 : break
    g.poke(0xdf0e,0);mx=-999;pv=None;sp=0;r='';ys=[]
    for i in range(500):
        g.wait(1);Y=W(g,0xdf07);d=Y-W(g,0xde82)
        if pv is not None: sp=max(sp,Y-pv)
        pv=Y;mx=max(mx,d);ys.append(Y)
        s=g.peek(0xdf13)[0]&127
        if g.peek(0xffaa)[0]!=5: r='DEAD at y=%d'%Y;break
        if i>3 and len(ys)>12 and ys[-10]==Y: r='LAND y=%d st %x'%(Y,s);break
    print(rom,hex(l),dx,'start',y0,'top',top,'maxspeed',sp,'max y-cam',mx,r,flush=True);g.close()
