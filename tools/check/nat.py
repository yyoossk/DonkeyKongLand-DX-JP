import sys,json;sys.path.insert(0,'../tools')
from lib import *
from mksav import mk
P={(1,7):(1,'ARDLRURU'),(2,12):(2,'AULLULDLLUUU'),(3,9):(3,None),(4,7):(4,None),(5,8):(5,None),(7,3):(7,None)}
import glob
for r in ('jpc.gbc','usc.gbc'):
    N={}
    try: N={tuple(k):v[2] for k,v in json.load(open('/tmp/nodes_%s.json'%r[:3]))}
    except Exception as e: print(e)
    for (w,n) in P:
        p=N.get((w,n));
        if p is None: print(r,w,n,'no path');continue
        for st in range(1,8):
            mk('/tmp/n.sav',worlds=st,boss=0x81,coins=0x40);g=GR(r,sav='/tmp/n.sav');g.wait(750);g.press('S',4,150);g.press('S',4,250)
            for d in p: g.press(d,6 if d!='A' else 4,110 if d!='A' else 220)
            if (g.peek(0xffae)[0],g.peek(0xffaf)[0])==(w,n): break
            g.close()
        else: continue
        g.press('A',4,300);t='/tmp/nb_%s_%d.st'%(r[:3],w);g.save_state(t)
        print(r,w,n,'lv',hex(g.peek(0xffa6)[0]),bytes(g.peek(0xd240,24)).hex(' '),'ch0 ptr',[('%02x%02x'%tuple(g.peek(0xdb21+c*256,2)[::-1])) for c in range(4)]);g.close()
