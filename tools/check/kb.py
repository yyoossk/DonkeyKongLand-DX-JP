import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
rows=[];lab=[]
for r in ('v0.gbc','jpc.gbc'):
    mk('/tmp/k.sav',worlds=6,boss=0x81);g=GR(r,sav='/tmp/k.sav',model=MD(r));g.wait(750);g.press('S',4,150);g.press('S',4,250);g.press('A',4,300);fs=[]
    for i in range(18): g.wait(7);f='/tmp/kb%d_%s.png'%(i,r[:2]+'x');g.shot(f);fs.append(f)
    rows.append(fs);lab.append([r]*18);g.close()
sheet(rows,'s/kb.png',lab)
