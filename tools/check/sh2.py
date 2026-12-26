import sys,glob,re;sys.path.insert(0,'../tools')
from lib import *
k=[re.match(r'/tmp/me_jpc_(\d+)_(\d+)',f).groups() for f in glob.glob('/tmp/me_jpc_*.png')];k=[t for t in k if int(t[0])>2];k.sort(key=lambda t:(int(t[0]),int(t[1])))
rows=[];lab=[]
for i in range(0,len(k),10):
    for t in('jpc','usc'):
        rows.append(['/tmp/me_%s_%s_%s.png'%(t,a,b) if glob.glob('/tmp/me_%s_%s_%s.png'%(t,a,b)) else '/tmp/z.png' for a,b in k[i:i+10]]);lab.append(['%s %s-%s'%(t,a,b) for a,b in k[i:i+10]])
sheet(rows,'s/me.png',lab);print(len(k))
