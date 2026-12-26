import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
r=sys.argv[1]
for l in sys.argv[2].split(','):
  for fol in (0,1):
    for pc in sys.argv[3].split(','):
        g=GR(r,state='/tmp/lv_%s_%s.st'%(r.split('.')[0],l),model=MD(r))
        if fol: g.poke(0xdcd0,1);g.poke(0xffad,1)
        g.wait(20);g.down('RB');g.cmd('lyat %s 300'%pc);print(l,'follow',fol,pc,g.line());g.close()
