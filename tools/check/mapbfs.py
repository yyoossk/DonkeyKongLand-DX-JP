import sys;sys.path.insert(0,'../tools')
from lib import *;from mksav import mk
import hashlib
r=sys.argv[1]
mk('/tmp/m%s%s.sav'%(r[:3],sys.argv[2]),worlds=int(sys.argv[2]),boss=0x81,coins=0x40)
g=GR(r,sav='/tmp/m%s%s.sav'%(r[:3],sys.argv[2]),model='cgb');g.wait(750);g.press('S',4,150);g.press('S',4,250)
nodes={};Q=[];n=0
def key(): return (g.peek(0xffae)[0],g.peek(0xffaf)[0],bytes(g.vpeek(0,0x9c00,20)).hex())
def visit(path):
    global n
    k=key()[:2]
    if k in nodes: return
    f='/tmp/mb_%s_%02d.st'%(r[:3],n+100*int(sys.argv[2]));g.save_state(f);p='/tmp/mb_%s_%02d.png'%(r[:3],n+100*int(sys.argv[2]));g.shot(p);nodes[k]=(n,p,path);Q.append((f,path));n+=1
visit('')
while Q and n<70:
    f,p=Q.pop(0)
    for d in 'RLUD':
        g.load_state(f);g.wait(2);g.press(d,6,110);visit(p+d)
    if len(p)<40:
        g.load_state(f);g.wait(2);ae=g.peek(0xffae)[0];g.press('A',4,220)
        if g.peek(0xffae)[0]!=ae: visit(p+'A')
        elif ae: 
            q='/tmp/me_%s_%d_%d.png'%(r[:3],ae,g.peek(0xffaf)[0]);g.shot(q)
import json;json.dump([[list(k),v] for k,v in nodes.items()],open('/tmp/nodes_%s.json'%r[:3],'w'));print(sys.argv[1:],len(nodes),[(k,v[2]) for k,v in nodes.items()])
