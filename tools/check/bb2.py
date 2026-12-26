import sys;sys.path.insert(0,'../tools')
from lib import *
rom,l,gap=sys.argv[1],sys.argv[2],int(sys.argv[3]);g=GR(rom,state='/tmp/lv_jpc_%s.st'%l);P=lambda a:(lambda v:v[0]*256+v[1])(g.peek(a,2))
def objs(): return [(g.peek(0xc11e+i*32)[0],P(0xc109+i*32),P(0xc10b+i*32)) for i in range(8) if g.peek(0xc100+i*32)[0]!=255]
o=[x for x in objs() if x[0] in(9,0xb)]
print('objs',objs())
if not o: sys.exit()
x,y=o[0][1:]
for i in range(6):
    g.poke(0xdf05,x>>8);g.poke(0xdf06,x&255);g.poke(0xdf07,y>>8);g.poke(0xdf08,y&255);g.wait(1)
last=None;inb=0
for f in range(1400):
    s=g.peek(0xdf13)[0]&127
    if s!=last: print(f,'st %x'%s,P(0xdf05),P(0xdf07),'cam',P(0xde80),P(0xde82),objs() if s in(6,0x17) else '')
    last=s
    if s==0x17:
        inb+=1
        if inb>gap: g.down('A');g.wait(1);g.up('A');g.wait(1);inb=0;continue
    if P(0xdf67)>>8: print('DEAD',f);break
    if g.peek(0xffa6)[0]!=int(l,16): print('exit');break
    g.wait(1)
