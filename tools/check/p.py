import sys;sys.path.insert(0,'../tools')
from lib import *
g=GR('us.gb',state='/tmp/us_lv.st',model='dmg')
def d(): print(bytes(g.peek(0xdf00,32)).hex(' '),'|',bytes(g.peek(0xde80,8)).hex(' '),'|',bytes(g.peek(0xc5f0,16)).hex(' '))
d();g.down('R');g.wait(20);d();g.wait(40);d();g.press('A',10,5);d();g.wait(60);d();g.up('R')
