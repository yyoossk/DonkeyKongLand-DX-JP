; キャラクターの絵の書きこみ：垂直帰線の時間からあふれると絵が欠けていたのを直す
SECTION "up",ROM0[$34ed]
Upload:
  ld [$deae],sp
  ld a,$fb
  ldh [$ffa0],a
  jp $c3c0                ; 先に、間に合うのが確実な展開済みの分（15枚目から）を書く
Phase1:                   ; 続いて1〜14枚目。1枚ごとに書ける時間かどうかを確かめる
.loop:
  ld d,h
  ld e,l
  ld c,$a0
  ld a,[$ff00+c]
  add 6
  ld [$ff00+c],a
  ld l,a
  ld h,$c3
  ld a,[hl]
  and a
  jr nz,.cont
  ld sp,hl
  pop af
  ld [$2000],a
  pop de
  pop hl
  ld sp,hl
  ld h,d
  ld l,e
  jr .copy
.cont:
  inc a
  jr z,Done
  ld h,d
  ld l,e
.copy:
  ldh a,[$ff44]
  cp $90
  jr nc,.go               ; 垂直帰線中ならそのまま
.w1: ldh a,[$ff41]        ; 表示が始まっていたら、描画が終わって水平帰線に入るのを待つ
  cpl
  and 3
  jr nz,.w1
.w2: ldh a,[$ff41]
  and 2
  jr nz,.w2
.go:
  REPT 8
  pop de
  ld a,e
  ld [hl+],a
  ld a,d
  ld [hl+],a
  ENDR
  jr .loop
  ds $3558-@,0
Done:
SECTION "tpl",ROM0[$34bc]
  jp Phase1
; 相棒がついてくる計算：垂直帰線の時間を使わないよう、書きこみのあとに回す
SECTION "f27",ROMX[$400b],BANK[$27]
  push de
  ld hl,Follow
  push hl
  ld a,$28
  jp $1d18
Back27:
  pop de
  ret
SECTION "f28",ROMX[$400a],BANK[$28]
  jp FixCont
  ds $4013-@,0
SECTION "f28b",ROMX[$47c0],BANK[$28]
Follow:
  ld a,[$dcd0]
  cp 0
  call nz,$7000
  ld hl,Back27
  push hl
  ld a,$27
  jp $1d18
FollowEnd:

; 展開済みの分が、前の1枚の「続き」から始まっているとき：先に書けるように、場所を計算して入れておく
SECTION "f28c",ROMX[$5350],BANK[$28]
FixCont:
  di                         ; このあと sp で絵を読む。その間に水面などの割りこみが入ると暴走する（呼び元が最後に ei する）
  ld hl,$c3c0
  ld a,[hl]
  cp $18                     ; jr で始まる＝続き
  ret nz
  ldh a,[$ffe7]              ; hl=$c301+6×枚数
  ld c,a
  add a
  add c
  add a
  add $01
  ld l,a
  ld h,$c3
  jr nc,.n
  inc h
.n:
  ld de,-6
  ld b,0                     ; b=何枚前から続いているか
.back:
  add hl,de
  inc b
  ld a,[hl]
  and a
  jr nz,.back
  ld a,b
  swap a
  ld e,a
  and $0f
  ld d,a                     ; de=16×枚数
  ld a,e
  and $f0
  ld e,a
  inc hl
  ld a,$3e
  ld [$c3c0],a
  ld a,$ea
  ld [$c3c2],a
  ld a,[hl+]
  ld [$c3c1],a               ; バンク
  ld a,[hl+]                 ; 書く先
  add e
  ld [$c3c6],a
  ld a,[hl+]
  adc d
  ld [$c3c7],a
  ld a,[hl+]                 ; もとの絵
  add e
  ld [$c3c9],a
  ld a,[hl]
  adc d
  ld [$c3ca],a
  ret
FixContEnd:

; キャラクターの色番号：毎回、前の番号を消してから足す（文字の表示中などに二重に足されて、色が変わっていた）
SECTION "f28e",ROMX[$4148],BANK[$28]
  call MaskAttr
SECTION "f28f",ROMX[$53a0],BANK[$28]
MaskAttr:
  ld hl,$c003
.a:
  REPT 4
  ld a,[hl]
  and $f0
  ld [hl+],a
  inc l
  inc l
  inc l
  ENDR
  ld a,l
  cp $a3
  jr c,.a
  ld hl,$c002
  ret
MaskAttrEnd:
