#!/usr/bin/env python3
"""ゴールまでの近さの表を面ごとに作る（play.c 用）。field.py 出力フォルダ"""
import sys,os,heapq,json;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..'))
from lib import *
jp=open('jp.gb','rb').read();J=json.load(open(sys.argv[2] if len(sys.argv)>2 else '/tmp/objs.json'));out=sys.argv[1]
OV={0x21:(2382,140)} # ゴールが2つ置いてある面は、出口の方
TOP={0,2,7,0xe,0xf,0x20,0x21,0x25} # 足場をはさんで下から近づくと届かないので、的の上を目ざす面
for l in range(0x27):
    g=GR('jp.gb',state='/tmp/lv_jp_%02x.st'%l,model='dmg');w,h=g.peek(0xc5f5,2);b,ph,pl=g.peek(0xdf77,3);T=b*0x4000+(ph<<8|pl)-0x4000
    A=[]
    for i in range(h):
        hi,lo=g.peek(0xc600+2*i,2);A.append([(jp[T+(t&127)*4+2*s],jp[T+(t&127)*4+1+2*s]) for t in g.peek(hi<<8|lo,w) for s in(0,1)])
    g.close();W=w*2
    E=lambda y,x:not(0<=y<h) or A[y][x][0]==0 or bool(A[y][x][1]&0x1c)
    # 空き=1、地面の表面=3、岩や壁の中=60
    cost=[[1.0 if E(y,x) else 3.0 if E(y-1,x) or (A[y][x][1]&2 and E(y+1,x)) else 60.0 for x in range(W)] for y in range(h)]
    D=[[1e9]*W for _ in A];Q=[]
    for x,y in [OV.get(l,J[str(l)]['goal'][0])]:
        x=min(W-1,x//16);y=min(h-1,max(0,y//32-(2 if l in TOP else 0)));D[y][x]=0;Q.append((0,y,x))
    while Q:
        d,y,x=heapq.heappop(Q)
        if d>D[y][x]:continue
        for dy,dx,c in((0,1,16),(0,-1,16),(1,0,40),(-1,0,28)): # 逆向き：(1,0)は下から上がって来る
            yy,xx=y+dy,x+dx
            if 0<=yy<h and 0<=xx<W:
                n=d+c*cost[yy][xx]
                if n<D[yy][xx]:D[yy][xx]=n;heapq.heappush(Q,(n,yy,xx))
    with open('%s/%02x.txt'%(out,l),'w') as f:
        print(W,h,*OV.get(l,J[str(l)]['goal'][0]),file=f)
        for r in D:print(*[int(v) for v in r],file=f)
print('ok')
