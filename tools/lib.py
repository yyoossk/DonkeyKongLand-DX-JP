import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sameboy-harness/python'))
from gr import GR
from PIL import Image,ImageDraw
MD=lambda r:'cgb' if r.endswith('gbc') else 'dmg'
def boot(r):
    return GR(r,state='/tmp/%s_map.st'%r.split('.')[0],model=MD(r))
def until(g,pc):
    g.cmd('untilpc %x'%pc)
    while not g.line().startswith('END'): pass
def enter(g,l,w=240):
    g.down('A');g.wait(4);g.up('A');until(g,0x1a4);g.poke(0xffa6,l);g.wait(w)
def sheet(rows,out,lab=None,cols=None):
    W=max(len(r) for r in rows);im=Image.new('RGB',(W*162,len(rows)*156));d=ImageDraw.Draw(im)
    for y,r in enumerate(rows):
        for x,f in enumerate(r):
            im.paste(Image.open(f).convert('RGB').crop((0,0,160,144)),(x*162,y*156+12))
            if lab:d.text((x*162+2,y*156),lab[y][x],fill='white')
    im.save(out)
