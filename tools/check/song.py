import sys;sys.path.insert(0,'../tools')
from lib import *
for r,s in (('usc.gbc','/tmp/lv_usc_2a.st'),('jpc.gbc','/tmp/lv_jpc_2a.st')):
    g=GR(r,state=s);print(r)
    for ch in range(4): 
        m=g.peek(0xdb00+ch*256,0x60);print(ch,'ptr %02x%02x'%(m[0x22],m[0x21]),bytes(m[0x1c:0x40]).hex(' '))
    print(bytes(g.peek(0xdaf0,16)).hex(' '),hex(g.peek(0xdcd7)[0]));g.close()
