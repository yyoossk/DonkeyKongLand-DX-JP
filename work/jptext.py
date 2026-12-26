# 日本語の文字（build.py から exec される）
from PIL import Image as _I,ImageDraw as _D,ImageFont as _FT
_ft=_FT.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../misaki.ttf'),8)
def glyph(ch):
    c=chr(ord(ch)+0xfee0) if ch.isascii() and ch.isalnum() else ch
    im=_I.new('1',(8,8));_D.Draw(im).text((0,0),c,font=_ft,fill=1)
    r=[sum(128>>x for x in range(8) if im.getpixel((x,y))) for y in range(8)];assert any(r),ch;return r
class Font:
    def __init__(s,first): s.f=first;s.m={' ':0};s.d=bytearray();s.n=first
    def t(s,txt,n):
        o=[]
        for c in txt:
            if c not in s.m: s.m[c]=s.n;s.n+=1;s.d+=bytes(x for r in glyph(c) for x in(r,r))
            o.append(s.m[c])
        assert len(o)<=n,(txt,len(o));return bytes(o)+bytes(n-len(o))
def _blank(a,n): assert not any(x not in(0,255) for x in rom[a:a+n]),hex(a)
# --- 起動画面：メニューの案内
F=Font(0x80);_b=0x47*0x4000
for i,s in enumerate(['マップ画面で','SELECTを押すと','メニューが開く']):
    rom[_b+0x800+(i+1)*32+9:_b+0x800+(i+1)*32+20]=F.t(s,11)
    rom[_b+0x100+(i+15)*32+9:_b+0x100+(i+15)*32+20]=b'\x09'*11
_blank(_b+0x1800,0x700);rom[_b+0x1900:_b+0x1900+len(F.d)]=F.d;_n1=len(F.d)
# --- 追加機能のメニュー
F=Font(0x40);_b=0x2f*0x4000
for i,s in enumerate(['ついてくる相棒','ひかえのコングが','うしろをついてくる','ディンキーモード','タルからディンキーコングも','出てミスを1回ふせいでくれる','']):
    rom[_b+0x2150+i*16:_b+0x2160+i*16]=F.t(s,16)
rom[_b+0x21fa:_b+0x2200]=F.t('ON',3)+F.t('OFF',3)
_blank(_b+0x3000,0x800);rom[_b+0x3100:_b+0x3100+len(F.d)]=F.d;_n2=len(F.d);assert F.n<=0x80
_s=open('asm/jptext.asm').read()
open('asm/_jp.asm','w').write('DEF INTROFONT EQU %d\nDEF MENUFONT EQU %d\n'%(_n1,_n2)+_s);asm('_jp');os.remove('asm/_jp.asm')
