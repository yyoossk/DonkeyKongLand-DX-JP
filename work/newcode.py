# 追加バンクの中の、もとの領域（バンク0ほか）への呼び出しを日本版の番地へ
import sys as _s
_s.argv=_s.argv[:1]+[a for a in _s.argv[1:]]
import importlib.util as _u,io as _io,contextlib as _c
_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tools/tr1.py')).read().split('bk={}')[0]
_g={};exec(_src,_g)
for (b,pc),(n,t,r) in sorted(_g['seen'].items()):
    if n==3 and r and r[0] in 'jc' and 0x150<=r[1]<0x4000:
        q=M[0][r[1]];o=b*0x4000+pc-0x4000;assert q>=0
        rom[o+1]=q&255;rom[o+2]=q>>8;log.append('new %02x:%04x %s -> %04x'%(b,pc,t,q))
# バンク24＝もとのバンク6（相棒がふつうのとき用）のうつし → 日本版のものにする
assert all(dx[0x24*0x4000+i]==us[6*0x4000+i] for i in range(1,0x4000)); rom[0x24*0x4000+1:0x25*0x4000]=jp[6*0x4000+1:7*0x4000]
# 追跡から漏れていた所：面2cを倒したあとのエンディングの準備（ここが海外版の番地のままだと固まる）
_o=0x32*0x4000+0x32b9;assert rom[_o:_o+3]==bytes([0xc3,0x07,0x1d]);rom[_o+1]=0x18
# 念のため：追加バンクに、海外版の番地のままの呼び出しが残っていないか
for _i in range(0x80000,len(rom)-3):
    if rom[_i] in(0xc3,0xcd) and rom[_i+1:_i+3] in(b'\x07\x1d',b'\x0e\x1d') and _i>>14 not in(0x24,) : assert 0,hex(_i)
