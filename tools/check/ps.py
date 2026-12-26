import sys;sys.path.insert(0,'../tools')
from lib import *
fs=[];lb=[]
for l in ('03','05','0c','12'):
  for r in ('usc.gbc','jpc.gbc','jp.gb'):
    g=GR(r,state='/tmp/lv_%s_%s.st'%(r.split('.')[0],l),model=MD(r));g.wait(60);g.press('S',4,60);f='/tmp/ps%d.png'%len(fs);g.shot(f);fs.append(f);lb.append(r+l);g.close()
sheet([fs[:6],fs[6:]],'s/ps.png',[lb[:6],lb[6:]])
