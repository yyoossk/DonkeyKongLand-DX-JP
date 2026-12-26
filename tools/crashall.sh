#!/bin/bash
# 全46面をでたらめ操作で動かす（先に st.py と lvst.py jpc.gbc で開始状態を作る）。結果は /tmp/cr.txt
cd "$(dirname "$0")/../work"; N=${1:-5000}
for l in $(seq 0 45); do for s in 1 2; do printf '%02x %d\n' $l $s; done; done | N=$N xargs -P"$(nproc)" -L1 sh -c '../tools/crash jpc.gbc /tmp/lv_jpc_$0.st ../sameboy-harness/bin/cgb_boot.bin $1 $N' > /tmp/cr.txt; echo done >> /tmp/cr.txt
