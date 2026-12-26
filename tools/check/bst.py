import sys;sys.path.insert(0,'../tools')
from lib import *
r=sys.argv[1];t=r[:-4]
g=GR(r);g.wait(750);g.press('S',4,150);g.press('S',4,200);g.press('S',4,250);g.save_state('/tmp/%s_map.st'%t);g.close()
for l in (0x27,0x29,0x2a):
    g=boot(r);enter(g,l,180);g.save_state('/tmp/lv_%s_%02x.st'%(t,l));g.close()
