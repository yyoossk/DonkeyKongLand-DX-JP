import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
r=sys.argv[1];t=r.split('.')[0]
for l in range(0x30):
    g=boot(r);enter(g,l,260);g.shot('/tmp/g_%s_%02x.png'%(t,l));print(r,hex(l),g.pc(),hex(g.peek(0xffa6)[0]),hex(g.peek(0xffa0)[0]),flush=True);g.close()
