import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
import collections
for r in('jpc.gbc','usc.gbc'):
    mk('/tmp/k.sav',worlds=6,boss=0x81);g=GR(r,sav='/tmp/k.sav',model='cgb');g.wait(750);g.press('S',4,150);g.press('S',4,250);g.press('A',4,300);last=None
    for i in range(420):
        g.wait(1);a=tuple(sorted(collections.Counter(x&15 for x in g.oam()[3::4]).items()));t=bytes(g.vpeek(0,0x9c00,20)).hex()
        if (a,t)!=last: print(r[:3],i,a,t,g.pc(),'c003',[hex(x) for x in g.peek(0xc000,40)[3::4]][:6])
        last=(a,t)
    g.close()
