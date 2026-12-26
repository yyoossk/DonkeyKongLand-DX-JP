r=open('jpc.gbc','rb').read();o=0x32*0x4000;b=r[o:o+0x4000]
def dec(a):
    p=a-0x4000;out=[]
    while b[p]!=0xff: out+=[b[p+1]]*b[p];p+=2
    return out,p+1+0x4000
if __name__=='__main__':
    for i in range(0x3ffd):
        if b[i] in(0xcd,0xc3) and b[i+1]==0x1d and b[i+2]==0x50:
            j=i
            hl=None
            for k in range(i-1,i-24,-1):
                if b[k]==0x21: hl=b[k+1]|b[k+2]<<8;break
            d,e=dec(hl) if hl and 0x4000<=hl<0x8000 else ([],0)
            print('%04x'%(i+0x4000),'hl',hex(hl or 0),len(d),hex(e),b[max(0,i-12):i+6].hex(' '),set(d) if len(d)<2000 else '')
