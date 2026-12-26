import sys;sys.path.insert(0,'../tools')
from lib import *
M={}
for r in ('usc.gbc','jpc.gbc','jp.gb','us.gb'):
    g=GR(r,state='/tmp/lv_%s_2a.st'%r.split('.')[0],model=MD(r));M[r]=bytes(g.peek(0xd000,0x800));g.close()
for a,b in (('usc.gbc','jpc.gbc'),('us.gb','jp.gb'),('usc.gbc','us.gb')):
    d=[i for i in range(0x800) if M[a][i]!=M[b][i]];print(a,b,len(d),[hex(0xd000+i) for i in d[:20]])
for r in M: print(r,M[r][0x240:0x270].hex(' '), M[r][0x2f0:0x300].hex(' '))
us=open('us.gb','rb').read();jp=open('jp.gb','rb').read()
for n,d in(('us',us),('jp',jp)):
    print(n,'tbl19',d[0x4d97+0x19*8:0x4d97+0x19*8+8].hex(' '),'tbl23',d[0x4d97+0x23*8:0x4d97+0x23*8+8].hex(' '))
