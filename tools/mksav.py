def mk(path,worlds=1,kong=0,coins=9,boss=0,lv=0x81,corrupt=()):
    d=bytearray(0x2000)
    for s in range(3):
        b=bytearray(0x4e)
        if s==0:
            b[0]=kong;b[1]=0;b[2]=worlds;b[3]=0;b[7]=coins
            for i in range(0x2e): b[0x13+i]=lv
            for i in range(8): b[0xb+i]=boss
        c=sum(b)&0xffff
        for k in range(3):
            o=k*0x100+s*0x50;d[o]=c>>8;d[o+1]=c&255;d[o+2:o+0x50]=b
    for a in corrupt: d[a]^=0x5a
    open(path,'wb').write(d)
