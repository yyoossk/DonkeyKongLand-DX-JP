#!/usr/bin/env python3
"""相棒を連れたまま、でたらめ操作＋交代（SELECT）の連打をして、勝手なリセットや暴走がないか確かめる：swapmash.py [ROM]（work/ で実行）"""
import sys,random,multiprocessing as mp;sys.path.insert(0,'../tools')
from lib import *
rom=sys.argv[1] if len(sys.argv)>1 else 'jpc.gbc'
def go(a):
    l,seed=a;g=GR(rom,state='/tmp/lv_jpc_%s.st'%l,model='cgb');k3=seed%3==0;g.poke(0xffad,3 if k3 else 1);g.poke(0xdcd1,int(k3));random.seed(seed);p=int(l,16);sw=0;kp=None;bad=''
    for t in range(260):
        r=random.random()
        if r<.35: g.press('s',3,random.choice((1,2,5,20)))
        elif r<.5: g.wait(12)
        else: g.press(random.choice(('R','R','RB','L','RA','A','U','D')),random.randrange(4,30),random.randrange(1,20))
        lv=g.peek(0xffa6)[0];pc=g.pc()
        if (lv!=p and lv not in(0xc0,3)) or 'pc=0038' in pc: bad='%d手目 面%02x→%02x %s'%(t,p,lv,pc);break
        if lv!=p: break
        k=(g.peek(0xdf00)[0],g.peek(0xdccf)[0]);sw+=k!=kp;kp=k;g.poke(0xffaa,5)
        if g.peek(0xffad)[0]==0 and g.peek(0xdf13)[0]&127!=0x14: g.poke(0xffad,1)
    g.close();return l,seed,t,sw,bad
if __name__=='__main__':
    L=[('%02x'%l,s) for l in range(0x2d) if not 0x27<=l<=0x2b for s in(1,2,3)];S=n=0
    with mp.Pool(2) as P:
        for l,s,t,sw,b in P.imap(go,L):
            S+=sw;n+=1
            if b: print('異常',l,s,b,flush=True)
    print(n,'回、交代',S,'回')
