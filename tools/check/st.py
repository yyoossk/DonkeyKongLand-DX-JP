import sys;sys.path.insert(0,'../tools')
from lib import *
P=lambda a:(lambda v:v[0]*256+v[1])(g.peek(a,2))
g=GR('jp.gb',state='/tmp/lv_jp_0f.st',model='dmg')
for i in range(6):
    g.poke(0xdf05,0);g.poke(0xdf06,238);g.poke(0xdf07,3);g.poke(0xdf08,142);g.wait(1);print(hex(g.peek(0xdf13)[0]),P(0xdf05),P(0xdf07),[ (g.peek(0xc11e+k*32)[0],P(0xc109+k*32),P(0xc10b+k*32)) for k in range(8) if g.peek(0xc100+k*32)[0]!=255])
for i in range(12): g.wait(1);print(hex(g.peek(0xdf13)[0]),P(0xdf05),P(0xdf07),end=' ')
