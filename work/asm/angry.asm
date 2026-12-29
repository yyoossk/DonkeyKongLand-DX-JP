; グランチャ（種類 $02）は、怒りのポーズ（絵 $16）だけ赤く、怒って歩いている間（絵 $15）は青に戻っていた。
; 怒っている間は +$16 の上4ビットが 5（ふだんは 6）。その間は絵 $16 と同じ色（赤）を使う。
; 色を決める処理（28:4030）は、物ごとに ld a,[$c1xf]（絵の番号）で色の表を引く。そこを差しかえる。
MACRO angry ; 物の番号, 差しかえる所
SECTION "ang\1",ROMX[\2],BANK[$28]
  call Angry\1
ENDM
  angry 0,$405f
  angry 1,$407d
  angry 2,$409b
  angry 3,$40b9
  angry 4,$40d7
  angry 5,$40f5
  angry 7,$4131
MACRO color
Angry\1:
  ld a,[$c10f+\1*32]
  cp $15
  ret nz
  ld a,[$c116+\1*32]
  and $f0
  cp $50
  ld a,$15
  ret nz
  inc a
  ret
ENDM
SECTION "angcode",ROMX[$4320],BANK[$28]
  color 0
  color 1
  color 2
  color 3
  color 4
  color 5
  color 6                      ; swap.asm の ColF から使う
  color 7
