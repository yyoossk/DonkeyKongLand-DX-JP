import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
fs=[];lb=[]
for w in range(0,8):
    mk('/tmp/t.sav',worlds=w,boss=0x81);g=GR('jpc.gbc',sav='/tmp/t.sav');g.wait(750);g.press('S',4,150);g.press('S',4,250);f='/tmp/w%d.png'%w;g.shot(f);fs.append(f);lb.append('w%d ae/af %s'%(w,g.peek(0xffae,2)));g.close()
sheet([fs],'s/wl.png',[lb])
