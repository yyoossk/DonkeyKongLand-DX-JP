import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gbdis import one
o=open('usc.gbc','rb').read()
def off(b,pc): return pc if pc<0x4000 else b*0x4000+pc-0x4000
FAR={0x37a1:('b',0x4001),0x382e:('b',0x4001),0x1d0e:('a',0x4001)}
NAMED={0x1cf8:0x21,0x1cfd:0x37,0x1d01:0x22,0x336b:0x45,0x3821:None}
seen={} # (bank,pc)->(n,t,r)
xref={}
todo=[]
def add(b,pc,src):
    xref.setdefault((b,pc),[]).append(src);todo.append((b,pc))
notes=[]
def run():
    while todo:
        b,pc=todo.pop();ra=rb=None
        while (b,pc) not in seen:
            if not 0x4000<=pc<0x8000: break
            p=off(b,pc);n,t,r=one(o[p:p+3]+b'\0\0',0,pc)
            seen[b,pc]=(n,t,r)
            if t.startswith('ld a,$'): ra=int(t[6:],16)
            elif t.startswith('ld b,$') : rb=int(t[6:],16)
            elif t in('pop bc','ld b,a','inc b','dec b'): rb=None
            elif t.startswith(('ld a,','ldh a,','pop af','add a','and ','xor a','dec a','inc a','ldi a')): ra=None
            if r and r[0] in'jcr':
                a=r[1]
                if a in FAR and FAR[a][0]:
                    v=ra if FAR[a][0]=='a' else rb
                    if v is None: notes.append(('FAR?',hex(b),hex(pc),t))
                    else: add(v,0x4001,(b,pc))
                elif 0x4000<=a<0x8000: add(b,a,(b,pc))
                elif a<0x4000: xref.setdefault((0,a),[]).append((b,pc))
                else: notes.append(('RAM',hex(b),hex(pc),t))
            if t.startswith('ld ($2000),a'): notes.append(('BANKSW',hex(b),hex(pc),ra))
            if t.startswith('db'): notes.append(('BAD',hex(b),hex(pc),t))
            if t in('ret','reti','jp hl') or (t.startswith(('jr $','jp $'))):
                if t=='jp hl':notes.append(('JPHL',hex(b),hex(pc)))
                break
            pc+=n
