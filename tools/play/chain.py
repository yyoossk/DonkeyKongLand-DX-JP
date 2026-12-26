#!/usr/bin/env python3
"""play を短い時間ずつつなげて、ゴールまでの操作を探す：chain.py 面 表のフォルダ 出力 最大分 [ROM]"""
import sys,os,subprocess as sp,random,re,time,shutil
l,F,out,mins=sys.argv[1:5];rom=sys.argv[5] if len(sys.argv)>5 else 'jpc.gbc';H=os.path.dirname(os.path.abspath(__file__));random.seed(l+str(time.time()))
pool=[(1e9,None)];stall=0;top=1e9;t0=time.time();n=0;B=out+'.best'
if os.path.exists(B): q=open(B,'rb').read();pool.append((float(q.split(b'\n',1)[0]),q.split(b'\n',1)[1]))
tmp=out+'.t'
while time.time()-t0<float(mins)*60:
    n+=1;pool.sort(key=lambda a:a[0]);k=0 if random.random()<.6 else random.randrange(min(6,len(pool)))
    d,b=pool[k];env=dict(os.environ,NOV=str(random.choice((0,30,60))));cut=0
    if random.random()<.45: env['TB']='1'
    fl=0
    if stall>=2 and b: # しばらく進めないときだけ、少し飛びこえる（報告に回数を出す）
        fl=1;stall=0
    if b:
        if fl: b=b+bytes([0xf0|random.randrange(2,16)])
        open(tmp+'.pre','wb').write(b);cut=0 if fl else random.choice((4,10,20,40,80,150));env.update(PRE=tmp+'.pre',CUT=str(cut))
    r=sp.run([H+'/play',rom,l,'%s/%s.txt'%(F,l),tmp,str(random.randrange(1,1<<20)),str(random.choice((15,25,40)))],capture_output=True,text=True,env=env).stdout.strip().split('\n')[-1]
    if 'ゴール' in r:
        shutil.move(tmp,out);print(l,'ゴール',os.path.getsize(out)*4,'画面 %d回 %d秒 飛びこえ%d'%(n,time.time()-t0,sum(1 for q in open(out,'rb').read() if q>=0xf0)),flush=True);break
    if 'ミス' in r:
        stall+=1
        if cut<=4 and not fl and len(pool)>1: pool.pop(k) # やられる寸前の記録は捨てる
    m=re.search(r'残り (-?\d+) \((-?\d+),(-?\d+)\)',r)
    if m:
        nd=int(m[1]);stall=0 if nd<top-60 else stall+1;top=min(top,nd);nb=open(tmp+'.part','rb').read()
        if all(nb!=x[1] for x in pool): pool.append((nd+random.random(),nb));pool.sort(key=lambda a:a[0]);pool=pool[:12];open(B,'wb').write(b'%f\n'%pool[0][0]+(pool[0][1] or b''))
        open(out+'.log','a').write('%d 元%.0f cut%d TB%s NOV%s -> %d %s,%s 長さ%d\n'%(n,d,cut,'TB' in env,env['NOV'],nd,m[2],m[3],len(nb)))
else: print(l,'届かず',pool[0][0],flush=True)
for e in('','.pre','.part','.ppm'):
    if e!='.ppm' and os.path.exists(tmp+e): os.remove(tmp+e)
