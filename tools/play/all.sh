#!/bin/bash
# 見つけた操作（keys/）を全46面で最初から再生して、クリアできるか確かめる → result.txt
cd "$(dirname "$0")/../../work"; R=${1:-jpc.gbc}
declare -A W=([27]=1 [28]=2 [29]=4 [2a]=5 [2b]=6 [2c]=6 [2d]=7)
export R
for f in ../tools/play/keys/*; do l=$(basename $f); echo "$l ${W[$l]:-0}"; done | xargs -P"$(nproc)" -L1 sh -c 'f=../tools/play/field/$0.txt; [ -f $f ] || f=; [ $1 = 0 ] || export WORLD=$1
o=$(../tools/play/replay $R $0 ../tools/play/keys/$0 900 0 x $f); case "$o" in *○*) ;; *) o=$(XF=1 ../tools/play/replay $R $0 ../tools/play/keys/$0 900 0 x $f);; esac; echo "$o"' | sort > ../tools/play/result.txt
grep -c "○" ../tools/play/result.txt
