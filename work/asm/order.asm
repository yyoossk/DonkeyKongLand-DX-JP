; 敵がちらつくのを直す：1行に表示できるキャラの部品は10枚まで（先に並んだもの優先）。
; 面によっては、ついてくる相棒が敵より先に並び、あふれた敵の部品が消えていた。
; 1画面ぶんを並べ終えたところで、相棒の部品（絵 $80-$8b）を最後へ移す。ほかの並び順は変えない。
SECTION "ord0",ROM0[$02dd]
  call Order
SECTION "ord",ROMX[$7b00],BANK[5]
Order:
  call $4597
  ld a,[$dcd0]               ; ついてくる相棒が OFF
  and a
  ret z
  ld a,[$c1c0]
  inc a
  ret z
  ld a,[$c1de]               ; 6番の物が相棒でない
  cp $46
  ret nz
  ld a,[$debb]               ; c=並べた終わり（$ff は満杯）
  ld c,a
  inc a
  jr nz,.a
  ld c,$a0
.a:
  ld hl,$c000
.f:                          ; 最初の相棒の部品をさがす
  ld a,l
  cp c
  ret nc
  ld a,[hl]                  ; 縦の位置が0＝空き（番号は前の画面の残り）
  and a
  jr z,.n
  inc l
  inc l
  ld a,[hl-]
  dec l
  sub $80
  cp $0c
  jr c,.found
.n:
  ld a,l
  add 4
  ld l,a
  jr .f
.found:
  ld d,h
  ld e,l                     ; de=詰めて書く所
  ld b,c                     ; b=後ろに足していく所
.l:
  ld a,l
  cp c
  jr nc,.tail
  ld a,[hl]
  and a
  jr z,.skip                 ; 空きは詰める
  inc l
  inc l
  ld a,[hl-]
  dec l
  sub $80
  cp $0c
  jr nc,.move
  ld a,b
  cp $a0
  jr nc,.skip                ; 40枚いっぱいなら、相棒の部品をあきらめる
  push de
  ld e,b
  call Copy4
  ld b,e
  pop de
  jr .l
.skip:
  ld a,l
  add 4
  ld l,a
  jr .l
.move:
  call Copy4
  jr .l
.tail:                       ; 後ろに足した分を詰める
  ld a,l
  cp b
  jr nc,.clr
  call Copy4
  jr .tail
.clr:                        ; 余った所を消す
  ld a,e
  cp b
  ret nc
  xor a
  ld [de],a
  ld a,e
  add 4
  ld e,a
  jr .clr
Copy4:
  REPT 4
  ld a,[hl+]
  ld [de],a
  inc e
  ENDR
  ret
