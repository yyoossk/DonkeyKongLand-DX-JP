import sys,os;sys.path.insert(0,'../tools')
os.environ['GBWATCHLOG']='/tmp/w_%s.log'%sys.argv[1]
from lib import *
l=int(sys.argv[1],16);rom=sys.argv[2] if len(sys.argv)>2 else 'jp.gb'
g=GR(rom,state='/tmp/lv_%s_%02x.st'%(rom.split('.')[0],l),model=MD(rom))
g.cmd('watch df13 1')
W=lambda a:(lambda v:v[0]*256+v[1])(g.peek(a,2))
print('start',W(0xdf05),W(0xdf07),W(0xde80),W(0xde82))
# 上へ持ち上げてから手をはなす
y=W(0xdf07);x=W(0xdf05)
top=int(sys.argv[3]) if len(sys.argv)>3 else 40
while y>top:
    y-=3;g.poke(0xdf07,y>>8);g.poke(0xdf08,y&255);g.poke(0xdf05,x>>8);g.poke(0xdf06,x&255);g.wait(1)
g.wait(1);print('top',W(0xdf07),W(0xde82))
for i in range(300):
    g.wait(1)
    a=(i,W(0xdf07),W(0xdf07)-W(0xde82),hex(g.peek(0xdf13)[0]),g.peek(0xffad)[0],hex(W(0xdf11)))
    if i%8==0: print(a)
    if g.peek(0xffaa)[0]!=5: print('DEAD',a);break
