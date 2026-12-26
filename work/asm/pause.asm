; ポーズ中の色：背景の色0に明るい色を使っている面（甲板など）で、その部分が真っ黒になるのを直す
; 面ごとの表（PauseMap：1パレット1バイト、2ビットずつ）で、どの色をどの明るさに置きかえるかを決める
SECTION "pz",ROMX[$7d20],BANK[$21]
  jp Pause
SECTION "pz2",ROMX[$6a00],BANK[$21]
Pause:
  push de
  ldh a,[$ffa6]
  cp $30
  jr c,.k
  xor a
.k: ld l,a                    ; hl=PauseMap+面×6
  ld h,0
  add hl,hl
  ld d,h
  ld e,l
  add hl,hl
  add hl,de
  ld de,$6800
  add hl,de
  ld d,0                     ; 色の番号（0〜47）
.pal:
  ld b,[hl]
  inc hl
  push hl
  ld c,4
.col:
  ld a,b
  and 3
  add a
  ld l,a
  ld h,$74                   ; もとのポーズの色 $7400〜
  rrc b
  rrc b
  ld a,[hl+]
  call .put
  ld a,[hl]
  call .put
  dec c
  jr nz,.col
  pop hl
  ld a,d
  cp 48
  jr nz,.pal
  jp $7d46                   ; （積んだ de は、もとのプログラムが別の形で取り出す）
.put:
  ld e,a
.r: ld a,d
  ldh [$ff68],a
  ld a,e
  ldh [$ff69],a
  ld a,d
  ldh [$ff68],a
  ldh a,[$ff69]
  cp e
  jr nz,.r
  inc d
  ret
