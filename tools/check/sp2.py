import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
rows=[];lab=[]
for r in ('jpc.gbc','usc.gbc'):
    fs=[];lb=[]
    def s(n): 
        f='/tmp/sp_%s_%s.png'%(r[:3],n);g.shot(f);fs.append(f);lb.append(n)
    mk('/tmp/k.sav',worlds=6,boss=0x81,coins=0x40);g=GR(r,sav='/tmp/k.sav',model='cgb');g.wait(750);g.press('S',4,150);g.press('S',4,250);s('map6')
    g.press('A',4,300);s('klubba%x'%g.peek(0xffa6)[0]);g.press('A',4,200);s('kA');g.press('s',10,200);s('sel');g.press('D',10,120);s('selR');[g.press('D',10,60) for _ in range(17)];s('s19');[g.press('D',10,60) for _ in range(12)];s('s31');[g.press('U',10,60) for _ in range(40)];s('back');g.press('B',6,120);s('B');g.press('B',6,240);s('B2')
    g.close()
    # ゲームオーバー
    g=GR(r,state='/tmp/%s_map.st'%r.split('.')[0]);enter(g,3,200);g.poke(0xffaa,0);[ (g.poke(0xdf07,1),g.poke(0xdf08,250),g.poke(0xde82,1),g.poke(0xde83,64),g.wait(1)) for _ in range(6)];g.wait(150);s('over1');g.wait(200);s('over2');g.wait(300);s('over3');g.wait(300);s('over4');g.press('S',4,300);s('over5');g.close()
    rows.append(fs);lab.append(lb)
sheet(rows,'s/sp.png',lab)
