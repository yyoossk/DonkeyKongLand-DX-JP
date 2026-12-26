import zlib
r=lambda p:open(p,'rb').read()
import glob
jp=r(glob.glob('in/jp/*.gb')[0]);us=r(glob.glob('in/us/*.gb')[0]);ips=r(glob.glob('in/gbc/*.ips')[0])
open('work/jp.gb','wb').write(jp);open('work/us.gb','wb').write(us)
o=bytearray(us);p=5
while ips[p:p+3]!=b'EOF':
    a=int.from_bytes(ips[p:p+3],'big');n=int.from_bytes(ips[p+3:p+5],'big');p+=5
    if n: d=ips[p:p+n];p+=n
    else: n=int.from_bytes(ips[p:p+2],'big');d=ips[p+2:p+3]*n;p+=3
    if a+n>len(o):o.extend(b'\0'*(a+n-len(o)))
    o[a:a+n]=d
print('trail',ips[p+3:].hex());open('work/usc.gbc','wb').write(o)
print(len(o),hex(zlib.crc32(o)),o[0x134:0x150].hex())
for b in range(len(o)//0x4000):
    s=slice(b*0x4000,b*0x4000+0x4000)
    f=lambda x,y:sum(a!=c for a,c in zip(x[s],y[s]))
    print('%02x jp-us %5d  usc-us %5d  usfree %5d jpfree %5d'%(b,f(jp,us),f(o,us),0x4000-len(us[s].rstrip(b'\0\xff')) if us[s] else -1,0x4000-len(jp[s].rstrip(b'\0\xff'))if jp[s] else -1))
