import sys;sys.path.insert(0,'../tools')
from lib import *
from mksav import mk
for w,p,n in ((1,'ARDLRURU',7),(2,'AULLULDLLUUU',12)):
    mk('/tmp/n.sav',worlds=w,boss=0x81);g=GR('jpc.gbc',sav='/tmp/n.sav');g.wait(750);g.press('S',4,150);g.press('S',4,250)
    for d in p: g.press(d,6 if d!='A' else 4,110 if d!='A' else 220)
    print(w,g.peek(0xffae,2));g.press('A',4,300);g.save_state('/tmp/nb_jpc_%d.st'%w);print(hex(g.peek(0xffa6)[0]));g.close()
