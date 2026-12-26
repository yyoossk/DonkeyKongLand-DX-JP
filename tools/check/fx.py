import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
mk('/tmp/k.sav',worlds=6,boss=0x81);g=GR('jpc.gbc',sav='/tmp/k.sav',model='cgb');g.wait(750);g.press('S',4,150);g.press('S',4,250);g.down('A');g.wait(4);g.up('A');g.wait(60)
for k in range(3):
    until(g,0x5365)
    n=g.peek(0xffe7)[0];q=bytes(g.peek(0xc300,0xc0));print('e7',n,'e8',g.peek(0xffe8)[0],'count',q[0])
    for i in range(q[0]+1): print(i,q[1+i*6:7+i*6].hex(' '),end=' | ')
    print();print('before',bytes(g.peek(0xc3c0,14)).hex(' '))
    until(g,0x34ed);print('after ',bytes(g.peek(0xc3c0,14)).hex(' '))
