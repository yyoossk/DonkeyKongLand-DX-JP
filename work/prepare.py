#!/usr/bin/env python3
"""手持ちのROMと元パッチから、組み立てに使う3つのファイルを work/ に作る
使い方: python3 prepare.py 海外版2.gb 日本版.gb "DKL2 V1.2.ips" """
import sys,os,zlib
us,jp,ips=[open(p,'rb').read() for p in sys.argv[1:4]]
assert zlib.crc32(us)==0x2827e5d4,'海外版のROMがちがいます';assert zlib.crc32(jp)==0x9aeca05c,'日本版のROMがちがいます'
r=bytearray(us);i=5
while ips[i:i+3]!=b'EOF':
    o=int.from_bytes(ips[i:i+3],'big');n=int.from_bytes(ips[i+3:i+5],'big');i+=5
    if n:d=ips[i:i+n];i+=n
    else:d=ips[i+2:i+3]*int.from_bytes(ips[i:i+2],'big');i+=3
    if len(r)<o+len(d):r+=bytes(o+len(d)-len(r))
    r[o:o+len(d)]=d
assert zlib.crc32(bytes(r))==0x7751df7b,'元パッチがちがいます'
W=os.path.dirname(os.path.abspath(__file__))
for n,d in(('us.gb',us),('jp.gb',jp),('usc.gbc',r)):open(os.path.join(W,n),'wb').write(d)
print('us.gb / jp.gb / usc.gbc を作りました')
