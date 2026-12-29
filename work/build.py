#!/usr/bin/env python3
"""ドンキーコングランド フルカラー化：DKL2 GBC Edition V1.2 を日本版の番地に合わせて移す"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tools'))
from gbdis import dis,one
us=open('us.gb','rb').read();jp=open('jp.gb','rb').read();dx=open('usc.gbc','rb').read()
M=[[int(x) for x in open('maps/map%d.txt'%b)] for b in range(32)]
rom=bytearray(jp)+bytearray(dx[0x80000:]);log=[]
def reloc(buf,off,end,pc,bank,name):
    for p,q,n,t,r in list(dis(bytes(buf),off,end,pc)):
        if not r or r[0] not in 'jcdi' or n!=3: continue
        a=r[1]
        if a<0x150 or a>=0x8000: continue
        if t in('ld ($2000),a','ld ($3000),a','ld ($1000),a','ld ($4000),a','ld a,($4000)','call $4001'): continue
        if a<0x4000:
            if r[0]=='i' and a<0x1000 : log.append('IMM? %s %04x %s'%(name,q,t)); continue
            b=M[0][a]
        elif not bank or bank>=0x20:
            if not bank: log.append('X %s %04x %s'%(name,q,t))
            continue
        else: b=M[bank][a-0x4000]; b=b+0x4000 if b>=0 else b
        assert b>=0,(name,hex(q),t)
        if a!=b: buf[p+1]=b&255;buf[p+2]=b>>8;log.append('%s %04x %s -> $%04x'%(name,q,t,b))
def put(a,z,code=True):
    b=a>>14;base=b<<14;s=M[b][a-base];d=s-(a-base)
    assert all(M[b][k-base]==k-base+d for k in range(a,z)),('map',hex(a))
    buf=bytearray(dx[a:z])
    if code: 
        reloc(buf,0,len(buf),(a-base)+(0x4000 if b else 0),b,'%02x'%b)
        ub=bytearray(us[a:z]);n=len(log);reloc(ub,0,len(ub),(a-base)+(0x4000 if b else 0),b,'us');del log[n:]
    else: ub=us[a:z]
    j=jp[base+s:base+s+z-a]
    if bytes(ub)!=j: log.append('ORIGDIFF %05x us %s jp %s'%(a,ub.hex(),j.hex()))
    rom[base+s:base+s+len(buf)]=buf
for a,z in [(0x1ea,0x1ee),(0x471,0x472),(0x4a0,0x4a5),(0xd6c,0xd70),(0xded,0xdf0),(0x18a6,0x18a9),(0x1cf8,0x1d32),(0x1dc5,0x1dc8),
 (0x1e0f,0x1e12),(0x21b2,0x21b5),(0x21c5,0x21cd),(0x21db,0x21de),(0x2d90,0x2da7),(0x2dcf,0x2dd2),(0x2e4f,0x2e53),(0x2ec1,0x2ec4),(0x2f1c,0x2f22),
 (0x3321,0x332b),(0x34be,0x34bf),(0x34cc,0x34d3),(0x34da,0x34df),(0x350b,0x350e),(0x353e,0x3540),(0x3545,0x3547),(0x379f,0x37bc),
 (0x382b,0x3833),(0x38de,0x38e1),(0x3972,0x3977),(0x3988,0x39a3),(0x39a8,0x39b5),
 (0x417e,0x4184),(0xb0ef,0xb0f8),(0xd831,0xd838),(0x14420,0x1442a),(0x1511c,0x1511e),(0x1518d,0x1519a),(0x16266,0x1626f),(0x16362,0x16363),(0x16391,0x16394),(0x16519,0x1651e)]:
    put(a,z,z-a>1)
for a,z in [(0x1803d,0x18040),(0x1809a,0x1809d),(0x180d6,0x180fa),(0x18106,0x18118),(0x18121,0x18124),(0x1815d,0x18160),(0x400c1,0x400c2),(0x400d5,0x400d6),(0x4037d,0x4037e),(0x40391,0x40392),(0x403a5,0x403a6),(0x403b9,0x403ba),(0x403cd,0x403ce)]: put(a,z,False)
# 日本版は $337d からを別の処理と共用しているので元のまま残し、開始時の処理(ld a,$45/jp)は $39d0 へ移す
assert rom[0x39cf:0x39d5]==bytes([0,0,0,0,0,0xc9]); rom[0x39cf:0x39d5]=bytes([0xc9,0x3e,0x45,0xc3,0x1f,0x1d])
_p=M[0][0x1ea]; assert rom[_p:_p+3]==bytes([0xcd,0x7c,0x33]); rom[_p+1:_p+3]=bytes([0xd0,0x39])
# ゲームセレクト画面：2行目の文字の場所
_o=0x47*0x4000; assert rom[_o+1:_o+4]==bytes([0x11,0xb5,0x62]); rom[_o+2]=0xb1
# 地図：ステージ名をためておく場所（日本版は $c102 から）
_o=0x2f*0x4000+0x30f; assert rom[_o:_o+3]==bytes([1,0,0xc1]); rom[_o+1]=2
# 追加プログラムの中の、もとの領域への呼び出し
exec(open('newcode.py').read())
rom[0x143]=dx[0x143]; rom[0x147:0x149]=dx[0x147:0x149]
def asm(name):
    import subprocess as sp
    R=os.environ.get('RGBDS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sameboy-harness/deps/rgbds'))+'/'
    if not os.path.exists(R+'rgbasm'): R=''
    open('_b.gbc','wb').write(rom)
    sp.run([R+'rgbasm','-o','_a.o','asm/%s.asm'%name],check=True);sp.run([R+'rgblink','-O','_b.gbc','-n',name+'.sym','-o','_c.gbc','_a.o'],check=True)
    d=open('_c.gbc','rb').read();assert len(d)==len(rom);rom[:]=d
    for f in('_a.o','_b.gbc','_c.gbc'):os.remove(f)
if 'noup' not in sys.argv: asm('upload')
assert rom[0x0e48:0x0e4d]==bytes([0x3e,1,0xea,0x67,0xdf]) and rom[0x15fa8:0x15fb0]==bytes.fromhex('7cea82de7dea83de')
if 'nofix' not in sys.argv: asm('bugfix')
# ポーズの色の表
_L=lambda w:(w&31)*3+(w>>5&31)*6+(w>>10&31)
_b=0x21*0x4000+0x100;assert not any(x not in(0,255) for x in rom[0x21*0x4000+0x2800:0x21*0x4000+0x2b00])
for l in range(0x30):
    P=[[_L(rom[_b+l*64+p*8+i*2]|rom[_b+l*64+p*8+i*2+1]<<8) for i in range(4)] for p in range(6)]
    for p in range(6):
        ix=[0,1,2,3]
        if P[p][0]>P[p][1] or P[p][0]>200: ix[0]=min((1,2,3),key=lambda j:abs(P[0][j]-P[p][0]))
        rom[0x21*0x4000+0x2800+l*6+p]=sum(x<<(2*i) for i,x in enumerate(ix))
if 'nofix' not in sys.argv: asm('pause'); asm('liquid')
assert rom[0x2dd:0x2e0]==bytes([0xcd,0x97,0x45]); asm('order')
assert rom[0x4b3:0x4b9]==bytes.fromhex('2113df3eab77') and rom[0xe8001:0xe8004]==bytes.fromhex('cd0048') and all(v==255 for v in rom[0xe8a00:0xe8c00])
assert rom[0xa0014:0xa0017]==bytes.fromhex('facfdc'); assert rom[0xa0037:0xa003a]==bytes.fromhex('fa0bdf') and rom[0xa0113:0xa0116]==bytes.fromhex('facfc1') and all(v==255 for v in rom[0xa0a00:0xa0b00])
asm('swap'); rom[0xe8b00:0xe8c00]=rom[0xa3400:0xa3500]
assert all(rom[0xa0000+(a&0x3fff):0xa0003+(a&0x3fff)]==bytes([0xfa,0x0f+n*32,0xc1]) for n,a in((0,0x405f),(1,0x407d),(2,0x409b),(3,0x40b9),(4,0x40d7),(5,0x40f5),(7,0x4131))) and all(v==255 for v in rom[0xa0320:0xa03b0]); asm('angry')
if 'nojp' not in sys.argv: exec(open('jptext.py').read()); exec(open('songs.py').read())
def fin():
    rom[0x14d]=(-sum(rom[0x134:0x14d])-25)&255
    rom[0x14e]=rom[0x14f]=0; s=sum(rom)&0xffff; rom[0x14e]=s>>8;rom[0x14f]=s&255
fin();open('jpc.gbc','wb').write(rom)
if '-v' in sys.argv: print('\n'.join(log))
