; ついてくる相棒がうしろにいるときの交代（SELECT）を、煙なしの「前後の入れかえ」にする。
; 相棒が見えていないとき・OFF のときは、これまでどおり煙で変わる。
DEF SwapState EQU $dcf6         ; 交代したあとの主人公の状態（$ab=煙、$80=立ち、$a3=泳ぎ）
; 色は絵の番号ですぐ変わるが、絵は数コマ遅れて書きかわる。そろうまで、前の番号の色を使う
DEF WaitP EQU $dcf7            ; 待つ残り（主人公）
DEF OldP  EQU $dcf8
DEF PtrP  EQU $dcf9            ; 2バイト：交代したときの絵の場所。変わったら新しい絵
DEF WaitF EQU $dcfb            ; 同じく、ついてくる相棒
DEF OldF  EQU $dcfc
DEF PtrF  EQU $dcfd
DEF OldK  EQU $dcff            ; 交代したときディンキーだったか（色の表がちがう）
SECTION "sw0",ROM0[$04b3]
  ld a,[SwapState]
  ld [$df13],a
SECTION "sw1",ROMX[$4001],BANK[$3a]
  call SwapFront                 ; もとは call $4800（相棒の足あとを消して、いったん隠す）
SECTION "sw2",ROMX[$4a00],BANK[$3a]
SwapFront:
  push hl
  push bc
  push de
  ld a,[$df0b]
  ld [OldP],a
  ld a,[$df02]
  ld [PtrP],a
  ld a,[$df03]
  ld [PtrP+1],a
  ld a,[$dccf]
  ld [OldK],a
  ld a,20
  ld [WaitP],a
  ld a,[$dcd0]
  and a
  jr z,.smoke
  ld a,[$c1de]
  cp $46
  jr nz,.smoke
  ld a,[$c1c0]                 ; 隠れている
  inc a
  jr z,.smoke
  ldh a,[$ffad]
  dec a
  jr z,.ok                     ; ディディーとディクシーだけ
  cp 2
  jr nz,.smoke
  ld a,[$df00]                 ; ディンキーもいる：ディディー→ディンキー→ディクシー→ディディーの順
  ld b,a
  ld a,[$dccf]                 ; 今ディンキー
  or b
  jr z,.keep                   ; ディディー→ディンキー：うしろはディクシーのまま
.ok:
  ld d,HIGH(Pair)
  ld a,[$c1cf]
  ld e,a
  ld a,[de]
  and a
  jr z,.smoke
  ld [$c1cf],a                 ; うしろの絵をすぐに変える
  ld a,e
  ld [OldF],a
  ld a,[$c1c4]
  ld [PtrF],a
  ld a,[$c1c5]
  ld [PtrF+1],a
  ld a,20
  ld [WaitF],a
  ld a,3
  ld [$c1dc],a                 ; 相棒の次の絵までの残り：主人公の絵が書きかわるのと同じころにする
  ld a,3
  ldh [$ff70],a
  ld hl,$d300                  ; 足あと（32個×6バイト、先頭が絵の番号）も、もう一人の絵に置きかえる
  ld b,32
.l:
  ld a,[hl]
  cp $ff
  jr z,.n
  ld e,a
  ld a,[de]
  and a
  jr z,.n
  ld [hl],a
.n:
  ld a,l
  add 6
  ld l,a
  dec b
  jr nz,.l
  xor a
  ldh [$ff70],a
.keep:
  ld a,[$df13]
  or $80
  jr .end
.smoke:
  call $4800
  ld a,$ab
.end:
  ld [SwapState],a
  pop de
  pop bc
  pop hl
  ret
SECTION "sw3",ROMX[$4b00],BANK[$3a]
Pair:                          ; ディディーの絵⇔ディクシーの絵（28:7400 と同じ表。build.py が写す）
  ds 256,0

SECTION "sw4",ROMX[$4037],BANK[$28]
  call ColP                    ; もとは ld a,[$df0b]
SECTION "sw4b",ROMX[$4014],BANK[$28]
  call ColK                    ; もとは ld a,[$dccf]
SECTION "sw5",ROMX[$4113],BANK[$28]
  call ColF                    ; もとは ld a,[$c1cf]（ここは $ff70=5）
SECTION "sw6",ROMX[$4a00],BANK[$28]
ColP:
  ld a,[WaitP]
  and a
  jr z,.new
  cp 21
  jr nc,.off
  dec a
  ld [WaitP],a
  push hl
  ld hl,PtrP
  ld a,[$df02]
  cp [hl]
  jr nz,.chg
  inc l
  ld a,[$df03]
  cp [hl]
  jr nz,.chg
  pop hl
  ld a,[OldP]
  ret
.chg:
  pop hl
.off:
  xor a
  ld [WaitP],a
.new:
  ld a,[$df0b]
  ret
ColF:
  ld a,1
  ldh [$ff70],a
  call .get
  ld c,a                       ; スタックも $dfxx にあるので、切りかえをまたいで push/pop しない
  ld a,5
  ldh [$ff70],a
  ld a,c
  ret
.get:
  ld a,[WaitF]
  and a
  jr z,.new
  cp 21
  jr nc,.off
  dec a
  ld [WaitF],a
  push hl
  ld hl,PtrF
  ld a,[$c1c4]
  cp [hl]
  jr nz,.chg
  inc l
  ld a,[$c1c5]
  cp [hl]
  jr nz,.chg
  pop hl
  ld a,[OldF]
  ret
.chg:
  pop hl
.off:
  xor a
  ld [WaitF],a
.new:
  jp $438c                     ; angry.asm の Angry6：$c1cf を読む（グランチャが怒っている間は赤）
ColK:
  ld a,[WaitP]
  and a
  ld a,[$dccf]
  ret z
  ld a,[OldK]
  ret
