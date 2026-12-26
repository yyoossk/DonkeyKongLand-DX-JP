; サウンドテストの文字：1マスごとに文字の絵を書きかえる（追加の絵の側 $8800〜 の32枚）
SECTION "s41",ROMX[$4001],BANK[$41]
  jp Sound
SECTION "s41b",ROMX[$5000],BANK[$41]
Sound:
  push bc
  push de
  ld a,[$dcd8]
  dec a
  ld l,a                     ; hl=$5100+(番号-1)×32
  ld h,0
  REPT 5
  add hl,hl
  ENDR
  ld de,$5100
  add hl,de
  ld a,1
  ldh [$ff4f],a
  ld de,$8800
  ld c,32
.ch:
  ld a,[hl+]
  push hl
  ld l,a
  ld h,0
  REPT 4
  add hl,hl
  ENDR
  ld a,h
  add $60
  ld h,a
  ld b,16
.by: ld a,[hl]
  ld [de],a
  ld a,[de]
  cp [hl]
  jr nz,.by
  inc hl
  inc de
  dec b
  jr nz,.by
  pop hl
  dec c
  jr nz,.ch
  ld b,8                     ; 色0・追加の絵の側
  call .fill
  xor a
  ldh [$ff4f],a
  ld hl,$9c00
  ld a,$80
  call .num
  ld hl,$9c22
  call .num
.ar: ld a,$d0                ; 上下の矢印
  ld [$9c32],a
  ld a,[$9c32]
  cp $d0
  jr nz,.ar
  pop de
  pop bc
  ret
.fill:
  ld hl,$9c00
  call .f16
  ld hl,$9c22
.f16: ld c,16
.f1: ld [hl],b
  ld a,[hl]
  cp b
  jr nz,.f1
  inc hl
  dec c
  jr nz,.f1
  ret
.num: ld c,16
.n1: ld [hl],a
  cp [hl]
  jr nz,.n1
  inc hl
  inc a
  dec c
  jr nz,.n1
  ret
; Bで戻るとき、文字の側をもとに戻す
SECTION "s28",ROMX[$57a7],BANK[$28]
  call SoundEnd
  nop
  nop
SECTION "s28b",ROMX[$4800-$28],BANK[$28]
SoundEnd:
  ld a,1
  ldh [$ff4f],a
  ld hl,$9c00
.a: ld [hl],0
  ld a,[hl]
  and a
  jr nz,.a
  inc l
  ld a,l
  cp $40
  jr nz,.a
  xor a
  ldh [$ff4f],a
  ld a,$1c
  jp $39e6
SECTION "s28c",ROMX[$570e],BANK[$28]
  call z,SoundStart
SECTION "s28d",ROMX[$5340],BANK[$28]
SoundStart:                  ; 絵の書きかえ待ちが残っているときは始めない（主人公の絵がくずれたまま止まるため）
  ld a,[$c300]
  and a
  ret nz
  jp $571d
