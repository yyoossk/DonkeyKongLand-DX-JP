import sys;sys.path.insert(0,'../tools')
from lib import *
fs=[]
for r in ('usc.gbc','jpc.gbc'):
    g=GR(r);g.wait(290);g.shot('/tmp/mn0%s.png'%r[:3]);fs.append('/tmp/mn0%s.png'%r[:3])
    g.wait(530);g.press('S',4,150);g.press('S',4,250);g.press('s',10,150);g.shot('/tmp/mn1%s.png'%r[:3]);fs.append('/tmp/mn1%s.png'%r[:3])
    print(g.pc(),'map',bytes(g.vpeek(0,0x9c00,32)).hex(),bytes(g.vpeek(0,0x9c60,32)).hex()); g.save_state('/tmp/%s_menu.st'%r[:3])
    g.press('D',4,30);g.press('A',4,30);g.shot('/tmp/mn2%s.png'%r[:3]);fs.append('/tmp/mn2%s.png'%r[:3])
    g.press('B',4,120);g.shot('/tmp/mn3%s.png'%r[:3]);fs.append('/tmp/mn3%s.png'%r[:3]);g.close()
sheet([fs[:4],fs[4:]],'s/menu.png')
im=Image.open('s/menu.png');im.resize((im.width*2,im.height*2),0).save('s/menu.png')
