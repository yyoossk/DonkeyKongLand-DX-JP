import sys;sys.path.insert(0,'/tmp')
from cmpt import *
import rle
from multiprocessing import Pool
T={h:rle.dec(h)[0] for h in(0x5300,0x5600,0x5780,0x5880,0x5680,0x6f40,0x7100,0x7140,0x71b0,0x71f0,0x7750,0x7b50,0x7a50)}
def tab(g):
    a=g.vpeek(1,0x9800,512);return [hex(h) for h,d in T.items() if sum(x==y for y0 in range(16) for x,y in zip(a[y0*32:y0*32+20],d[y0*32:y0*32+20]))>=310]
def diff(gj,gu):
    J=cells(gj);U=cells(gu);I=collections.defaultdict(set)
    for k,(d,f,c) in U.items(): I[d].add(c)
    S={k for k,(d,f,c) in J.items() if len(set(d))>1}
    return [k for k in S if J[k][0] in I and J[k][2] not in I[J[k][0]]],sum(J[k][0] not in I for k in S),len(S)
def line(n,a,b):
    bad,unk,tot=diff(a,b);f='/tmp/cs_%s'%n;a.shot(f+'_j.png');b.shot(f+'_u.png');return '%s 表%s 色ちがい%d 別の絵%d/%d'%(n,tab(a),len(bad),unk,tot)
def node(n):
    G=[GR(r+'.gbc',state='/tmp/mb_%s_%s.st'%(r,n),model='cgb') for r in('jpc','usc')]
    for g in G: g.wait(4);g.press('A',4,260)
    o=[line('n'+n,*G)]
    for g in G: g.press('A',4,200)
    o.append(line('n'+n+'A',*G));[g.close() for g in G];return o
def boot(_):
    G=[GR(r+'.gbc',model='cgb') for r in('jpc','usc')];o=[]
    for i in range(8):
        for g in G: g.wait(100)
        o.append(line('boot%d'%i,*G))
    [g.close() for g in G];return o
def over(_):
    G=[];o=[]
    for r in('jpc','usc'):
        g=GR(r+'.gbc',state='/tmp/%s_map.st'%r);enter(g,3,200);g.poke(0xffaa,0)
        for _ in range(6): g.poke(0xdf07,1),g.poke(0xdf08,250),g.poke(0xde82,1),g.poke(0xde83,64),g.wait(1)
        G.append(g)
    for i in range(10):
        for g in G: g.wait(70)
        o.append(line('over%d'%i,*G))
    [g.close() for g in G];return o
def J(a): return globals()[a[0]](a[1])
if __name__=='__main__':
    L=[('boot',0),('over',0)]+[('node',f[12:-3]) for f in sorted(glob.glob('/tmp/mb_jpc_*.st')) if os.path.exists(f.replace('jpc','usc'))]
    with Pool(3) as p:
        seen=set()
        for o in p.imap(J,L):
            for l in o:
                t=l.split(' ',1)[1]
                if '表[]' in l and '色ちがい0' in l or t in seen: continue
                seen.add(t);print(l)
