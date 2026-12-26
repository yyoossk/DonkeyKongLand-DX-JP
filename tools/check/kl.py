import sys;sys.path.insert(0,'../tools')
from lib import *
P=lambda a:(lambda v:v[0]*256+v[1])(g.peek(a,2))
def objs(): return [(g.peek(0xc11e+i*32)[0],P(0xc109+i*32),P(0xc10b+i*32)) for i in range(8) if g.peek(0xc100+i*32)[0]!=255]
seen={}
for l in ('00','01','02'):
    g=GR('jp.gb',state='/tmp/lv_jp_%s.st'%l,model='dmg');x=P(0xdf05);y=P(0xdf07)
    for t in range(260):
        y-=5
        if y<60: break
        xx=x+(int(abs((t*3)%200-100)))
        for k in range(1): g.poke(0xdf05,xx>>8);g.poke(0xdf06,xx&255);g.poke(0xdf07,y>>8);g.poke(0xdf08,y&255);g.poke(0xffad,1);g.wait(2)
        if g.peek(0xffa6)[0]!=int(l,16): break
        for o in objs():
            if o[0] not in seen: seen[o[0]]=(l,o,xx,y);g.shot('/tmp/kl_%02x.png'%o[0])
    g.close()
print({hex(k):v for k,v in seen.items()})
sheet([['/tmp/kl_%02x.png'%k for k in sorted(seen)][:12]],'s/kl.png',[[hex(k)+str(seen[k][1][1:]) for k in sorted(seen)][:12]])
