import sys;sys.path.insert(0,'../tools')
from lib import *
T=[0]*0x400
def add(g):
    g.cmd('rdlog off');s=g.line()
    for i,c in enumerate(s): T[i]|=c=='1'
g=GR('jp.gb',model='dmg');g.cmd('rdlog on');g.wait(750);g.press('S',4,150);g.press('S',4,250);g.press('S',4,250);add(g);g.close()
for l in range(0,0x2e,3):
    g=boot('jp.gb');g.cmd('rdlog on');enter(g,l,120);add(g);g.close()
i=0
while i<0x400:
    if not T[i]:
        j=i
        while j<0x400 and not T[j]: j+=1
        if j-i>3: print('free %04x-%04x %d'%(0x3c00+i,0x3c00+j,j-i))
        i=j
    else: i+=1
