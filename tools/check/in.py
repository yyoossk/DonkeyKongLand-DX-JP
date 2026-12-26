import sys;sys.path.insert(0,'../tools')
from lib import *;import collections
g=GR('jpc.gbc');g.wait(290);g.shot('/tmp/in.png')
t=g.vpeek(0,0x9800,0x400);a=g.vpeek(1,0x9800,0x400);print(hex(g.peek(0xff40)[0]),g.peek(0xff42,2))
for r in range(0,18): print(r,' '.join('%02x/%x'%(t[r*32+q],a[r*32+q]) for q in range(20)))
o=open('jpc.gbc','rb').read()
def find(bk,ad):
    d=bytes(g.vpeek(bk,ad,16));return [hex(i) for i in range(0,len(o),1) if o[i:i+16]==d][:3] if any(d) else 'zero'
for q in (8,9,10,11,3,4): 
    n=t[15*32+q];b=a[15*32+q]>>3&1;ad=0x9000+n*16 if n<128 else 0x8000+n*16;print(hex(n),hex(ad),b,find(b,ad))
g2=GR('jpc.gbc',state='/tmp/jpc_map.st')
for bkst in('/tmp/jpc_map.st','/tmp/jpc_w.st'):
    g2.load_state(bkst);g2.wait(5);at=g2.vpeek(1,0x9800,0x800);print('bank1 bg cells',sum(x>>3&1 for x in at[:0x400]),sum(x>>3&1 for x in at[0x400:]),'obj attr',[hex(x) for x in g2.oam()[3::4]][:12]);d=g2.vpeek(1,0x8000,0x1800);print('nonzero tiles bank1',sum(any(d[i*16:i*16+16]) for i in range(384)))
