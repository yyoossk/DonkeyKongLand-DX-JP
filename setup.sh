#!/bin/bash
# 作業環境をまるごと用意する（Linux x86_64。GitHub に届くこと。最初は数分）
#   ./setup.sh                                          … 道具だけ用意
#   ./setup.sh 海外版2.gb 日本版.gb "DKL2 V1.2.ips"      … 続けて ROM を組み立て、CRC も確かめる
set -e
H="$(cd "$(dirname "$0")" && pwd)"
A=(); for f in "$@"; do A+=("$(realpath "$f")"); done
python3 -c 'import PIL,numpy' 2>/dev/null || pip install pillow numpy --break-system-packages
D="$H/sameboy-harness/deps"; mkdir -p "$D"
# 組み立て用の RGBDS 0.9.4
if [ ! -x "$D/rgbds/rgblink" ]; then
  [ -d "$D/rgbds" ] || git clone -q --branch v0.9.4 --depth 1 https://github.com/gbdev/rgbds.git "$D/rgbds"
  make -C "$D/rgbds" -j"$(nproc)" rgbasm rgblink rgbfix rgbgfx >/dev/null
fi
export PATH="$D/rgbds:$PATH"
# テスト用の SameBoy ハーネス
[ -x "$H/sameboy-harness/bin/gbrec" ] || "$H/sameboy-harness/setup.sh" build
# 検査の道具（SameBoy のコアを -O3 で組んで速くする）
O="$D/o3"; mkdir -p "$O"
(cd "$D/SameBoy/Core" && ls *.c | xargs -P"$(nproc)" -I{} sh -c '[ -f "'"$O"'/{}.o" ] || gcc -O3 -march=native -std=gnu11 -DGB_INTERNAL -DGB_VERSION="\"x\"" -DGB_COPYRIGHT_YEAR="\"x\"" -D_GNU_SOURCE -w -I.. -c {} -o "'"$O"'/{}.o"')
for t in pair crash shot drop scan spawn objcmp blink glitch play/sbreplay; do gcc -O3 -march=native -std=gnu11 -DGB_INTERNAL -w -I"$D/SameBoy" "$H/tools/$t.c" "$O"/*.o -lm -o "$H/tools/$t"; done
gcc -O3 -w "$H/tools/al.c" -o "$H/tools/al"
# 通しプレイの道具（libretro 版 Gambatte）
G="$D/gambatte"
if [ ! -f "$G/gambatte_libretro.so" ]; then
  [ -d "$G" ] || git clone -q --depth 1 https://github.com/libretro/gambatte-libretro.git "$G"
  make -C "$G" -f Makefile.libretro -j"$(nproc)" >/dev/null 2>&1
fi
for t in play replay; do gcc -O3 -march=native -w "$H/tools/play/$t.c" -o "$H/tools/play/$t" -ldl -lm; done
echo "OK: 道具の用意ができました"
[ ${#A[@]} -eq 3 ] || exit 0
cd "$H/work"; mkdir -p s
python3 prepare.py "${A[@]}"; python3 build.py; python3 ../tools/ips.py; python3 ../tools/mkfix.py
python3 - <<'P'
import zlib;c=zlib.crc32(open('jpc.gbc','rb').read());print('jpc.gbc CRC32 %08X'%c,'(公開した版と同じ)' if c==0x570EFD67 else '(公開した版とちがいます)')
P
