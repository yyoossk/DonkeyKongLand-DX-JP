import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
rows=[];lab=[]
for r in ('base.gbc','jpc.gbc'):
  for nm,kw in (('ok',{}),('main corrupt',dict(corrupt=(0x30,))),('dixie boss',dict(boss=0x81,kong=1)),('diddy boss',dict(boss=1))):
    mk('/tmp/t.sav',**kw);g=GR(r,sav='/tmp/t.sav',model='cgb')
    fs=[]
    g.wait(750)
    m=[bytes((lambda:(g.poke(0,10),g.peek(0xa000+k*256,0x50),g.poke(0,0))[1])()) for k in range(3)]
    g.press('S',4,150);f='/tmp/sv%d.png'%len(rows);g.shot(f);fs.append(f)
    g.press('S',4,250);f='/tmp/sw%d.png'%len(rows);g.shot(f);fs.append(f)
    print(r,nm,'main==bak',m[0]==m[1],m[1]==m[2],'coins',g.peek(0xffb3),'world',g.peek(0xffae,2),'lives',g.peek(0xffaa))
    g.press('S',4,250);f='/tmp/sx%d.png'%len(rows);g.shot(f);fs.append(f)
    rows.append(fs);lab.append([r+' '+nm]*3);g.close()
sheet(rows,'s/sv.png',lab)
