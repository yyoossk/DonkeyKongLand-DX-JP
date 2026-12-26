#!/usr/bin/env python3
"""面に置いてある物の一覧（種類・場所）を ROM のデータから出す：objs.py 面番号(16進) [種類]"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
jp=open('jp.gb','rb').read()
def objs(l):
    g=GR('jp.gb',state='/tmp/lv_jp_%02x.st'%l,model='dmg')
    w,h=g.peek(0xc5f5,2);rows=[(lambda a:a[0]*256+a[1])(g.peek(0xc600+2*i,2)) for i in range(h)]
    st=g.peek(0xdb80,64);b,ph,pl=g.peek(0xdf71,3);T=b*0x4000+ph*256+pl-0x4000
    g.poke(0,10);S=g.peek(0xa400,0x700);D=0x10*0x4000;base=D+jp[D+9]*256+jp[D+10]-0x4000;S=S;g.close()
    R=[]
    hi=[r>>8 for r in rows];H=sorted(set(range(rows[0]>>8,((rows[-1]+w-1)>>8)+1)))
    for q in H:
        if q-0xc6>=64: continue
        i=st[q-0xc6];nx=[v for v in st[q-0xc6+1:] if v>=i and v];e=nx[0] if nx and nx[0]>i or (q-0xc6<len(H) and st[q-0xc6+1]) else i+70
        if q!=0xc6 and i==0 and any(st[:q-0xc6]): break
        pl_=-1
        for k in range(i,max(e,i)):
            if 3*k+2>=len(S):break
            lo,_,ix=S[3*k:3*k+3];a=q<<8|lo
            if lo<=pl_: break
            pl_=lo
            y=[n for n,r in enumerate(rows) if r<=a<r+w]
            if not y: continue
            y=y[0];x=a-rows[y];p=T+3*S[3*k+1];bb,aa=jp[p+1],jp[p+2];q3=base+bb*3;o=jp[q3]*0x4000+jp[q3+1]*256+jp[q3+2]-0x4000+aa*8;ix=S[3*k+1]
            if o+8>len(jp): continue
            R.append((jp[o],x*32,y*32,ix,bb,aa))
    return w,h,R
if __name__=='__main__':
    w,h,R=objs(int(sys.argv[1],16));print(w,h,len(R))
    for r in R:
        if len(sys.argv)<3 or r[0]==int(sys.argv[2],16): print('%02x@%d,%d ix%02x %02x%02x'%r,end=' ')
    print()
