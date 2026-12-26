import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sameboy-harness/python'))
from gr import GR
g=GR('jpc.gbc')
for k,w in eval(sys.argv[1]):
    if k: g.press(k,4,w)
    else: g.wait(w)
g.cmd('wild 30000000')
L=[]
while 1:
    l=g.line()
    if l.startswith('END'):break
    L.append(l[2:])
print(l);print(' | '.join(L[-int(sys.argv[2]):]))
