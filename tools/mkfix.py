#!/usr/bin/env python3
"""バグ修正だけを元の日本版(jp.gb)に入れた work/jpfix.gb を作る（落下などの前後比較用。色は付かない）"""
import os,subprocess as sp
H=os.path.dirname(os.path.abspath(__file__));os.chdir(os.path.join(H,'../work'))
R=os.environ.get('RGBDS',os.path.join(H,'../sameboy-harness/deps/rgbds'))+'/'
if not os.path.exists(R+'rgbasm'):R=''
sp.run([R+'rgbasm','-o','_f.o','asm/bugfix.asm'],check=True);sp.run([R+'rgblink','-O','jp.gb','-o','jpfix.gb','_f.o'],check=True);os.remove('_f.o')
