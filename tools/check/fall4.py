import sys,os;sys.path.insert(0,'../tools')
from lib import *
rom=sys.argv[1];W=lambda g,a:(lambda v:v[0]*256+v[1])(g.peek(a,2));l=int(sys.argv[2],16);dx=int(sys.argv[3])
os.environ['GBWATCHLOG']='/tmp/wf.log'
g=GR(rom,state='/tmp/lv_%s_%02x.st'%(rom.split('.')[0],l),model=MD(rom))
y0=y=W(g,0xdf07);x=W(g,0xdf05);top=max(40,y-1500);n=0
while y>top:
    y-=4;x+= 1 if n<dx else 0;n+=1
    g.poke(0xdf07,y>>8);g.poke(0xdf08,y&255);g.poke(0xdf05,x>>8);g.poke(0xdf06,x&255);g.wait(1)
g.cmd('watch df00 40')
for i in range(int(sys.argv[4])):
    g.cmd("wmark f%d"%i)
    g.wait(1);Y=W(g,0xdf07);C=W(g,0xde82)
    if i%6==0: print(i,Y,C,"d",Y-C,"v",g.peek(0xdf11)[0],g.peek(0xdf0f)[0],"st %x"%g.peek(0xdf13)[0],"lv",g.peek(0xffaa)[0],"lyc" ,end=" | ")
g.cmd('wflush');g.sync();print(open('/tmp/wf.log').read())
