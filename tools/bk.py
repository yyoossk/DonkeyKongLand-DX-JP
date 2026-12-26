us=open('us.gb','rb').read();o=open('usc.gbc','rb').read()
# runs of diffs in original area
i=0;R=[]
while i<0x80000:
    if us[i]!=o[i]:
        j=i
        while j<0x80000 and any(us[k]!=o[k] for k in range(j,min(j+4,0x80000))): j+=1
        while us[j-1]==o[j-1]: j-=1
        R.append((i,j));i=j
    else:i+=1
for a,b in R: print('%05x-%05x %s -> %s'%(a,b,us[a:b].hex()[:120],o[a:b].hex()[:120]))
for b in range(0x20,0x80):
    d=o[b*0x4000:b*0x4000+0x4000]
    nz=sum(x!=0 for x in d)
    if nz:
        rs=[];s=None
        for i in range(0,0x4000,256):
            u=any(d[i:i+256])
            if u and s is None:s=i
            if not u and s is not None:rs.append('%04x-%04x'%(s+0x4000,i+0x3fff));s=None
        if s is not None:rs.append('%04x-7fff'%(s+0x4000))
        print('%02x %d %s'%(b,nz,' '.join(rs)))
