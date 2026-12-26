# 状態をつくる: save states at select/map/world
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sameboy-harness/python'))
from gr import GR
for r,m in (('jp.gb','dmg'),('us.gb','dmg'),('jpc.gbc','cgb'),('usc.gbc','cgb')):
    g=GR(r,model=m);t=r.split('.')[0]
    g.wait(750);g.press('S',4,150);g.save_state('/tmp/%s_sel.st'%t);g.press('S',4,200);g.save_state('/tmp/%s_w.st'%t);g.press('S',4,250);g.save_state('/tmp/%s_map.st'%t);g.press('A',4,250);g.save_state('/tmp/%s_lv.st'%t);g.shot('/tmp/%s_lv.png'%t);g.close()
