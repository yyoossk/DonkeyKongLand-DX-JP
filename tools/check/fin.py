import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
fs=[];lb=[]
# 起動→タイトル→地図→メニューで両方ON→学校→面（ついてくる相棒・ディンキー）
mk('/tmp/f.sav',worlds=1,boss=0x81);g=GR('jpc.gbc',sav='/tmp/f.sav')
def s(n): f='/tmp/fin%d.png'%len(fs);g.shot(f);fs.append(f);lb.append(n)
g.wait(750);s('title');g.press('S',4,150);s('select');g.press('S',4,250);g.press('s',10,150);g.press('D',4,30);g.press('A',4,30);s('menu');g.press('B',4,120);g.press('S',4,60);g.press('A',4,250);s('w1');g.press('A',4,250);s('lv')
g.down('RB');g.wait(100);g.poke(0xffad,3);g.poke(0xdccf,1);g.wait(100);s('kiddy');g.wait(60);s('kiddy2');g.up('RB');g.press('S',4,40);s('pause');g.press('S',4,60);s('unpause')
sheet([fs],'s/fin.png',[lb])
