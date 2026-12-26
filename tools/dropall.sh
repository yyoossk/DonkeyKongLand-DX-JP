#!/bin/bash
# 全46面のあちこちから落とし、元ロム(jp.gb)と修正入り(jpfix.gb)をくらべる（先に st.py と lvst.py jp.gb）。結果は /tmp/dr_*.txt
cd "$(dirname "$0")/../work"
[ -f jpfix.gb ] || python3 ../tools/mkfix.py
for l in $(seq 0 45); do for r in jp jpfix; do printf '%02x %s\n' $l $r; done; done | xargs -P"$(nproc)" -L1 sh -c 'nice ../tools/drop $1.gb /tmp/lv_jp_$0.st ../sameboy-harness/bin/dmg_boot.bin 96 192 > /tmp/dr_$0_$1.txt'
echo done > /tmp/dr_done
