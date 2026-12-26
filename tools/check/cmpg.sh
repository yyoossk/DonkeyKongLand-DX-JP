cd "$(dirname "$0")/../../work"
for l in 03 05 07 0c 12 18 1b 21 25 28 2b; do echo "$l"; done | FLY=1 xargs -P2 -I{} ../tools/pair v0.gbc /tmp/lv_jpc_{}.st jpc.gbc /tmp/lv_jpc_{}.st ../sameboy-harness/bin/cgb_boot.bin 1 1 1500 /tmp/vf_{} 
