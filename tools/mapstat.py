us=open('us.gb','rb').read();jp=open('jp.gb','rb').read()
for b in range(32):
    m=[int(x) for x in open('maps/map%d.txt'%b)]
    base=b<<14
    un=sum(x<0 for x in m);mis=sum(x>=0 and us[base+i]!=jp[base+x] for i,x in enumerate(m))
    segs=[];last=None
    for i,x in enumerate(m):
        d=None if x<0 else x-i
        if d is not None and d!=last: segs.append((i,d));last=d
    print('%02x unmapped %d mism %d segs %d %s'%(b,un,mis,len(segs),[(hex(a),d) for a,d in segs[:14]]))
