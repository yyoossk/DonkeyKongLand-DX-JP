import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
r=sys.argv[1]
for l in sys.argv[2].split(','):
    g=GR(r,state='/tmp/lv_%s_%s.st'%(r.split('.')[0],l),model=MD(r))
    if len(sys.argv)>3: g.poke(0xdcd0,1);g.poke(0xffad,1)
    g.cmd('vlost 1')
    for i in range(6): g.down('RB');g.wait(50);g.down('A');g.wait(20);g.up('A')
    g.up('RB');g.press('U',10,1);g.press('L',60,1);g.cmd('vlost 0');L=[]
    while 1:
        x=g.line()
        if x=='END':break
        L.append(x)
    v=[x for x in L if x[0]=='V'];ly=[x for x in L if x[0]=='L']
    print(r,l,'lost',sum(int(x.split()[3]) for x in v),'pcs',[x for x in v if x[5] in 'c3'],ly[:12]);g.close()
