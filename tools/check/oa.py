import sys;sys.path.insert(0,'../tools')
from lib import *
for r in ('base.gbc','jpc.gbc'):
    g=GR(r,state='/tmp/lv_jpc_03.st');g.wait(60);g.press('S',4,60);print(r,g.oam()[:48].hex(' '),'|',bytes(g.peek(0xc000,24)).hex(' '),hex(g.peek(0xff40)[0]),g.pc());g.close()
