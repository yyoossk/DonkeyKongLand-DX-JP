import sys;sys.path.insert(0,'../tools')
from lib import *
import collections
# 物を置く場所を全部うめて、しばらくして空ける：出現するはずの物が後から出るか
for r in ('base.gbc','jpc.gbc'):
    g=GR(r,state='/tmp/lv_jpc_%s.st'%sys.argv[1]);g.wait(5)
    def objs(): return [(g.peek(0xc100+i*32)[0],hex(g.peek(0xc11e+i*32)[0]),(g.peek(0xc109+i*32,2))) for i in range(8) if g.peek(0xc100+i*32)[0]!=255]
    def fly(n):
        x=g.peek(0xdf05,2);x=x[0]*256+x[1];y=g.peek(0xdf07,2)
        for i in range(n):
            x+=3;g.poke(0xdf05,x>>8);g.poke(0xdf06,x&255);g.poke(0xdf07,y[0]);g.poke(0xdf08,y[1]);g.wait(1)
    print(r,objs());
    # VRAM枠を全部使用中に
    sv=g.peek(0xc2e0,12)
    
    for i in range(12): g.poke(0xc2e0+i,sv[i] or 1)
    fly(150);print('full',objs(),'cnt',g.peek(0xdce1)[0]);
    for i in range(12):
        if not sv[i]: g.poke(0xc2e0+i,0)
    g.wait(60);print('free',objs(),'cnt',g.peek(0xdce1)[0]);g.shot('/tmp/spt_%s.png'%r[:3]);g.close()
