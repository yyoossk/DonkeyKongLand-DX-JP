import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
import numpy as np
def run(r,sel):
    mk('/tmp/k.sav',worlds=6,boss=0x81);g=GR(r,sav='/tmp/k.sav',model='cgb');g.wait(750);g.press('S',4,150);g.press('S',4,250);g.press('A',4,300)
    n=[]
    for i in range(420):
        g.wait(1);g.shot('/tmp/mg.ppm');a=np.asarray(Image.open('/tmp/mg.ppm')).astype(int)
        m=((a[:,:,0]>150)&(a[:,:,2]>150)&(a[:,:,1]<100)).sum()
        if m>200:n.append((i,int(m)))
    g.close();return n
for r in ('usc.gbc','jpc.gbc'): print(r,run(r,0))
