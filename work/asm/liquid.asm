; 溶岩・毒の水・水面の色：画面いっぱいになると、2画面ずつ白くちらつくのを直す
; もとは、画面を描き始めたあとで水面の位置を計算して色を変えていたので、水面が画面の上の端に近いと間に合わなかった。
; 画面を描いていない間（縦の位置を決める所）に計算をすませ、水面の行の割りこみまで用意しておく
SECTION "liqA",ROMX[$4c03],BANK[$28]     ; ラーバラグーン
  jp Liquid
SECTION "liqB",ROMX[$4e03],BANK[$28]     ; スライムクライム・クラッパーの洞くつ・トキシックタワー
  jp Liquid
SECTION "liq",ROMX[$6600],BANK[$28]
Liquid:
  push bc
  push de
  xor a
  ld [$dcd2],a
  ld a,[$df7b]
  inc a
  jr z,.none
  ldh a,[$ffec]              ; 水のない場面
  and a
  jr z,.none
  ld a,[$df6f]               ; 冷えている間は色なし。もどる直前は点滅
  and a
  jr z,.calc
  cp $10
  jr nc,.none
  ld a,[$de9e]
  and $0f
  cp $0b
  jr c,.none
.calc:                       ; 画面の中の水面の行 = $80-(カメラ+$86+水面)
  ld hl,$c5eb
  ld a,[hl+]
  ld b,a
  ld c,[hl]
  ld hl,$de82
  ld a,[hl+]
  ld l,[hl]
  ld h,a
  ld de,$0086
  add hl,de
  add hl,bc
  bit 7,h
  jr nz,.none                ; まだ画面の下
  ld a,h
  and a
  jr nz,.full
  ld a,$80
  sub l
  jr c,.full
  ld b,a
  ldh a,[$ffe6]
  sub 2
  cp b
  jr c,.none
  ld a,b
  cp 3
  jr c,.full
  ldh [$ff45],a              ; この行の割りこみで色を変える
  ld a,1
  ldh [$ffeb],a
  jr .white
.none:
  xor a
  ldh [$ffeb],a
.white:
  ld bc,$7fff
  jr .put
.full:                       ; 画面いっぱい：最初から水の色
  xor a
  ldh [$ffeb],a
  ld bc,$4a40
  ldh a,[$ffa6]
  cp $25
  jr nz,.put
  ld bc,$20bf
.put:
  ld a,6
  ld e,c
  call .col
  ld a,7
  ld e,b
  call .col
  xor a
  ldh [$ff44],a
  pop de
  pop bc
  pop hl
  pop af
  ret
.col:
  ldh [$ff68],a
.w: ld a,e
  ldh [$ff69],a
  ldh a,[$ff69]
  cp e
  jr nz,.w
  ret
; 描き始めたあとの計算はやめる（スプライトの表示だけもとどおり入れる）
SECTION "liq5",ROMX[$46c7],BANK[5]
  ld a,$1b
  ldh [$ff47],a
  ld a,$e7
  ldh [$ff40],a
  ret
