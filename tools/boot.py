import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sameboy-harness/python'))
from gr import GR
from PIL import Image
roms=[('jp.gb','dmg'),('usc.gbc','cgb'),('jpc.gbc','cgb')]
script=eval(sys.argv[1]);out=sys.argv[2]
rows=[]
for r,m in roms:
    g=GR(r,model=m);fs=[]
    for i,(k,w) in enumerate(script):
        if k: g.press(k,4,w)
        else: g.wait(w)
        f='s/_%s_%02d.png'%(r[:3],i);g.shot(f);fs.append(f)
    print(r,g.pc(),g.peek(0xffa6,1),g.peek(0xffad));rows.append(fs);g.close()
im=Image.new('RGB',(162*len(script),146*3))
for y,fs in enumerate(rows):
    for x,f in enumerate(fs): im.paste(Image.open(f).convert('RGB'),(x*162,y*146))
im.save(out)
