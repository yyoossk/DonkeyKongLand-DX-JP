import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
r=sys.argv[1];t=r.split('.')[0]
for l in range(0x2e):
    g=boot(r);enter(g,l,180);g.save_state('/tmp/lv_%s_%02x.st'%(t,l));g.close()
