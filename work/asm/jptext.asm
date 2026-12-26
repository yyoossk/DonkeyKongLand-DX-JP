; 日本語の文字を出すための処理
SECTION "in47",ROMX[$4089],BANK[$47]
  jp Intro
SECTION "in47b",ROMX[$5800],BANK[$47]
Intro:                       ; ここでは VBK=1（追加の絵の側）
  ld hl,$5900
  ld de,$8800
  ld bc,INTROFONT
.a: ld a,[hl]
  ld [de],a
  ld a,[de]
  cp [hl]
  jr nz,.a
  inc hl
  inc de
  dec bc
  ld a,b
  or c
  jr nz,.a
  xor a                      ; もとのパッチは戻し忘れていて、著作権の行が消えていた
  ldh [$ff4f],a
  pop bc
  pop de
  pop hl
  ret
SECTION "mn",ROMX[$445b],BANK[$2f]
  call Menu
  nop
SECTION "mn2",ROMX[$7000],BANK[$2f]
Menu:                        ; ここでは VBK=1
  ld hl,$7100
  ld de,$8400
  ld bc,MENUFONT
.a: ld a,[hl]
  ld [de],a
  ld a,[de]
  cp [hl]
  jr nz,.a
  inc hl
  inc de
  dec bc
  ld a,b
  or c
  jr nz,.a
  ld hl,$9c61                ; 4行目から下の文字は、追加した文字の側を使う（左端の矢印だけはもとのまま）
.b: ld a,l
  and $1f
  ld b,$06
  jr z,.c
  ld b,$0e
.c: ld [hl],b
  ld a,[hl]
  cp b
  jr nz,.c
  inc hl
  ld a,h
  cp $9e
  jr nz,.b
  xor a
  ldh [$ff4f],a
  ret
