import sys;sys.path.insert(0,'../tools')
from lib import *
rom=sys.argv[1];l=sys.argv[2];g=GR(rom,state='/tmp/lv_jpc_%s.st'%l);P=lambda a:(lambda v:v[0]*256+v[1])(g.peek(a,2))
def objs(): return [(hex(g.peek(0xc11e+i*32)[0]),P(0xc105+i*32),P(0xc107+i*32)) for i in range(8) if g.peek(0xc100+i*32)[0]!=255]
print(P(0xdf05),P(0xdf07),objs());g.shot('/tmp/bb.png')
for i in range(8):
    if g.peek(0xc100+i*32)[0]!=255:print(bytes(g.peek(0xc100+i*32,32)).hex(' '))
