us=open('us.gb','rb').read();jp=open('jp.gb','rb').read()
idx={}
for i in range(len(jp)-24): idx.setdefault(jp[i:i+24],i)
R=[]
i=0;last=None
while i<len(us)-24:
    k=us[i:i+24]
    if len(set(k))<4: i+=1;continue
    j=idx.get(k)
    if j is None: i+=1;continue
    n=24
    while i+n<len(us) and j+n<len(jp) and us[i+n]==jp[j+n]: n+=1
    R.append((i,j,n));i+=n
# merge by delta
M=[]
for a,b,n in R:
    if M and M[-1][1]-M[-1][0]==b-a and M[-1][3]>>14==a>>14: M[-1][2]+=n;M[-1][3]=a+n
    else:M.append([a,b,n,a+n])
for a,b,n,e in M:
    if n>=48: print('%05x-%05x -> %05x bank%02x->%02x d=%d matched %d'%(a,e,b,a>>14,b>>14,(b&0x3fff)-(a&0x3fff),n))
