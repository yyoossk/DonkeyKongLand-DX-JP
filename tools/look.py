import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sameboy-harness/python'))
from gr import GR
from PIL import Image
st=sys.argv[1];ims=[]
for r,m in (('jp.gb','dmg'),('jpc.gbc','cgb'),('usc.gbc','cgb')):
    g=GR(r,state='/tmp/%s_%s.st'%(r.split('.')[0],st),model=m);g.wait(3);g.shot('/tmp/l.png');ims.append(Image.open('/tmp/l.png').convert('RGB').crop((0,120,160,144)).resize((1280,192),0))
    print(r,[hex(x) for x in (g.peek(0xff40)[0],g.peek(0xff4a)[0],g.peek(0xff4b)[0],g.peek(0xff45)[0],g.peek(0xffa6)[0])],[hex(x) for x in g.peek(0xffe6,3)],'map9c',bytes(g.vpeek(0,0x9c00,20)).hex(),bytes(g.vpeek(0,0x9c20,20)).hex(),'at',bytes(g.vpeek(1,0x9c00,20)).hex());g.close()
im=Image.new('RGB',(1280,600))
for i,x in enumerate(ims): im.paste(x,(0,i*200))
im.save('s/look.png')
