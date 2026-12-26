# 静止画面の比べ：同じ絵のタイルに、海外カラー版と違う色番号がついていないか
import sys,os,glob,collections;sys.path.insert(0,'/home/claude/donkeykongland-dx-jp/tools');os.chdir('/home/claude/donkeykongland-dx-jp/work')
from lib import *
from multiprocessing import Pool
def cells(g):
    io=g.peek(0xff40,12);v=[g.vpeek(k,0x8000,0x1800) for k in(0,1)];out={}
    M=0x9c00 if io[0]&8 else 0x9800;t=g.vpeek(0,M,1024);a=g.vpeek(1,M,1024);sx,sy=io[3]//8,io[2]//8
    pal=g.pals();bg=pal[3:131]
    for y in range(18):
        for x in range(20):
            i=((y+sy)&31)*32+((x+sx)&31);n=t[i];n=n if io[0]&16 or n>127 else n+256
            d=bytes(v[a[i]>>3&1][n*16:n*16+16]);fl=a[i]&0x60
            out[y,x]=(d,fl,bg[(a[i]&7)*16:(a[i]&7)*16+16])
    return out
def load(r,st):
    g=GR(r,state=st,model='cgb');g.wait(20);c=cells(g);g.close();return c
def job(p):
    a,b,n=p
    J=load('jpc.gbc',a);U=load('usc.gbc',b);I=collections.defaultdict(set)
    for k,(d,f,c) in U.items(): I[d].add(c)
    bad=[k for k,(d,f,c) in J.items() if len(set(d))>2 and d in I and c not in I[d]]
    unk=sum(1 for k,(d,f,c) in J.items() if len(set(d))>2 and d not in I);tot=sum(1 for k,(d,f,c) in J.items() if len(set(d))>2)
    return n,bad,unk,tot
if __name__=='__main__':
    P=[]
    for f in sorted(glob.glob('/tmp/mb_jpc_*.st')):
        u=f.replace('jpc','usc')
        if os.path.exists(u): P.append((f,u,f[12:-3]))
    for k in('sel','w','map'): P.append(('/tmp/jpc_%s.st'%k,'/tmp/usc_%s.st'%k,k))
    for l in range(0x2e): P.append(('/tmp/lv_jpc_%02x.st'%l,'/tmp/lv_usc_%02x.st'%l,'lv%02x'%l))
    with Pool(3) as p:
        for n,bad,unk,tot in p.imap(job,P):
            if bad or unk>tot//2: print(n,'色ちがい',len(bad),bad[:6],'海外版にない絵',unk,'/',tot)
    print(len(P),'画面')
