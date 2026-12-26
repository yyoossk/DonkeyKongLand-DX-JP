; もとのゲームにあったバグの修正
DEF CamDY EQU $c5cf          ; この画面でカメラが上下に動いた量（動けないときは0）

; ---- 1. 高い所から落ちると、下に床があってもミスになる
; カメラは1画面に4ドットしか下がれないのに、落ちる速さはその倍以上。画面の下に出た瞬間にミスになっていた。
SECTION "cam",ROMX[$5fa8],BANK[5]
  jp CamFix
  ds $5fb0-@,0
CamBack:
SECTION "b5",ROMX[$7800],BANK[5]
CamFix:
  ld a,h
  ld [$de82],a
  ld a,l
  ld [$de83],a
  ld a,[$df13]
  and $7f
  cp $18                     ; タルから飛び出しているとき
  jp z,Shot
  push af
  call SavePrev
  pop af
  cp 6                       ; 落ちている
  jr nz,.end
  ld a,[CamDY]
  dec a
  cp 4
  jr nc,.end                 ; カメラがまだ下へ動けるときだけ
  push hl
  push de
  ld de,$0078                ; 主人公を画面の下の端で止め、カメラといっしょに落とす
  add hl,de
  ld a,[$df07]
  ld d,a
  ld a,[$df08]
  ld e,a
  ld a,e
  sub l
  ld e,a
  ld a,d
  sbc h
  jr nz,.ok                  ; まだ画面の中（または大きく外れている）なら何もしない
  ld a,e
  cp 32
  jr nc,.ok
  ld a,h
  ld [$df07],a
  ld a,l
  ld [$df08],a
.ok:
  pop de
  pop hl
.end:
  jp CamBack
; ---- タルから続けて飛ぶとカメラが追いつかず、次のタルが出る前に通りすぎて落ちる
; 画面の外に出そうなときは、カメラが追いつくまで その場で待たせる（飛ぶ時間も止める）
DEF Prev EQU $dce2           ; 2バイト＋$dcf4 の2バイト：前の画面での位置
DEF Prev2 EQU $dcf4
SECTION "shot",ROMX[$79c0],BANK[5]
Shot:
  push hl
  push de
  ld a,[$c5ce]
  ld d,a
  ld a,[CamDY]
  or d
  jr z,.save                 ; カメラが止まっている（面の端など）ならそのまま
  ld hl,$df05
  ld de,$de80
  ld bc,168
  call .out
  jr nc,.hold
  ld hl,$df07
  ld de,$de82
  ld bc,140
  call .out
  jr nc,.hold
.save:
  call SavePrev
  jr .end
.hold:
  ld hl,$df05
  ld a,[Prev]
  ld [hl+],a
  ld a,[Prev+1]
  ld [hl+],a
  ld a,[Prev2]
  ld [hl+],a
  ld a,[Prev2+1]
  ld [hl],a
  ld l,$25
  ld a,[hl]
  and a
  jr z,.a
  inc [hl]
.a: inc l
  ld a,[hl]
  and a
  jr z,.end
  inc [hl]
.end:
  pop de
  pop hl
  jp CamBack
.out:                        ; 位置[hl]-カメラ[de] が 0〜bc なら C=1
  ld a,[hl+]
  ld l,[hl]
  ld h,a
  inc de
  ld a,[de]
  dec de
  cpl
  add 1
  push af
  add l
  ld l,a
  jr nc,.n1
  inc h
.n1: pop af
  jr c,.n2                   ; 下位が0だったときはくり下がりなし
  dec h
.n2: ld a,[de]
  ld e,a
  ld a,h
  sub e
  jr nz,.no
  ld a,l
  cp c
  ret
.no: or a
  ret
SavePrev:
  ld a,[$df05]
  ld [Prev],a
  ld a,[$df06]
  ld [Prev+1],a
  ld a,[$df07]
  ld [Prev2],a
  ld a,[$df08]
  ld [Prev2+1],a
  ret
ShotEnd:
SECTION "pit",ROM0[$0e48]
  call PitCheck
  nop
  nop
; ---- 2. 画面に物が多いと、敵やタルが出てこないことがある（1回失敗するとそのまま忘れられていた）
; 出せなかった物を4つまで覚えておき、空きができたら出しなおす
DEF SpFail  EQU $dce0
DEF SpCnt   EQU $dce1
DEF SpList  EQU $dce4          ; 4バイト×4
DEF SpRing  EQU $ded7          ; もとの出現待ちの列（8個）
SECTION "sp",ROMX[$7880],BANK[5]
Spawn5:
  ld a,[$ded5]
  and 7
  ld b,a
  ld a,[$ded6]
  and 7
  cp b
  jr nz,.go
  ld a,[SpCnt]                 ; 列が空のときだけ、出しなおしを1つ試す
  and a
  ret z
  ld a,[$de9e]
  and 3
  ret nz
  ld hl,SpCnt
  dec [hl]
  ld a,b
  add a
  add a
  add LOW(SpRing)
  ld e,a
  ld d,HIGH(SpRing)
  ld hl,SpList
  REPT 4
  ld a,[hl+]
  ld [de],a
  inc e
  ENDR
  ld b,12                    ; 残りを前に詰める（hl=SpList+4）
  ld de,SpList
.sh:
  ld a,[hl+]
  ld [de],a
  inc e
  dec b
  jr nz,.sh
  ld a,[$ded5]               ; まだ画面の近くか（y, x）
  and 7
  add a
  add a
  add LOW(SpRing)+2
  ld l,a
  ld h,HIGH(SpRing)
  ld a,[$defa]
  ld c,a
  ld a,[hl+]
  ld b,a
  sub c
  cp 7
  ret nc
  ld a,[$defb]
  ld c,a
  ld a,[hl]
  sub c
  cp 7
  ret nc
  ld c,[hl]
  ld hl,$df05                ; 主人公と重なる場所には急に出さない
  call .blk
  cp b
  jr nz,.ok
  call .blk
  cp c
  jr z,.again
.ok:
  ld hl,$ded5
  inc [hl]
.go:
  xor a
  ld [SpFail],a
  call .cur
  push hl
  call Call1702
  pop hl
  ld a,[SpFail]
  and a
  ret z
.keep:
  ld a,[SpCnt]
  cp 4
  ret nc
  ld b,a
  inc a
  ld [SpCnt],a
  ld a,b
  add a
  add a
  add LOW(SpList)
  ld e,a
  ld d,HIGH(SpList)
  ld b,4
.cp:
  ld a,[hl+]
  ld [de],a
  inc e
  dec b
  jr nz,.cp
  ret
.again:
  call .cur                  ; 列は空なので、いま入れた場所と同じ
  jr .keep
.cur:
  ld a,[$ded6]
  and 7
  add a
  add a
  add LOW(SpRing)
  ld l,a
  ld h,HIGH(SpRing)
  ret
.blk:                        ; 位置(2バイト)→32ドット単位の番号
  ld a,[hl+]
  ld d,a
  ld a,[hl+]
  sla a
  rl d
  sla a
  rl d
  sla a
  rl d
  ld a,d
  ret
SpawnEnd:
SECTION "sp1",ROM0[$1462]
  call Spawn
SECTION "sp2",ROM0[$25d0]
  call Spawn
SECTION "sp4",ROM0[$225a]
  jp SlotFull
  nop
SECTION "sp5",ROM0[$2281]
  pop de
  jp SlotFull3
; 面の始まりに一度だけ動く準備（$2557）をバンク5へ移し、空いた場所に上の処理の入り口を置く
SECTION "init",ROM0[$2557]
  ld a,5
  ld [$2000],a
  jp LevelInit
Spawn:
  ld a,5
  ld [$2000],a
  jp Spawn5
Call1702:
  call $1702
  ld a,5
  ld [$2000],a
  ret
SlotFull3:
  ld d,$ff
  jr SlotFull2
SlotFull:
  add sp,4
SlotFull2:
  ld a,1
  ld [SpFail],a
  ld a,d
  ret
PitCheck:                    ; カメラがまだ下へ動いている間は、画面の外に出てもミスにしない
  ld a,[CamDY]
  dec a
  cp 4
  jr nc,.die
  ld a,[$df13]
  and $7f
  cp $14                     ; やられて落ちていくときは、これまでどおり
  jr z,.die
  pop hl
  jp $0e82
.die:
  ld a,1
  ld [$df67],a
  ret

InitTail:
  call $25a9
  xor a
  ld [$df68],a
  ret
CarryJump:
  ld a,5
  ld [$2000],a
  jp CarryType
  ds $25a9-@,0
SECTION "init5",ROMX[$7960],BANK[5]
LevelInit:                   ; もとの $2557-$25a8 と同じ＋覚えている物を消す
  xor a
  ld [$df69],a
  ld [SpCnt],a
  inc a
  ld [$df68],a
  ld hl,$c100
  ld e,8
  ld bc,$0020
  ld a,$ff
.a: ld [hl],a
  add hl,bc
  dec e
  jr nz,.a
  ld hl,$c2e0
  ld e,12
  xor a
.b: ld [hl+],a
  dec e
  jr nz,.b
  ld hl,$c200
  ld e,20
  ld a,$ff
  ld bc,7
.c: ld [hl+],a
  add hl,bc
  dec e
  jr nz,.c
  ld hl,$ffb7
  ld e,8
  ld a,$7f
.d: ld [hl+],a
  ld [hl+],a
  dec e
  jr nz,.d
  ld hl,$ded5
  xor a
  ld [hl+],a
  ld [hl+],a
  call $4733
  jp InitTail
LevelInitEnd:

; ---- 3. セーブが壊れたとき、予備から直せない（書きもどす先を取りちがえていた）
SECTION "sav",ROMX[$627f],BANK[2]
SavFix:
  push hl
  call $62ce
  jr z,.ok
  inc h
  call $62ce
  jr z,.rest
  inc h
  call $62ce
  jr z,.rest
  pop hl                     ; 3つとも壊れているときだけ消す
  push hl
  ld a,$0a
  ld [$0000],a
  xor a
  ld e,$50
.c: ld [hl+],a
  dec e
  jr nz,.c
  ld [$0000],a
  jr .ok
.rest:                       ; hl=無事な予備 → 本体へ
  pop bc
  push bc
  call .copy
.ok:                         ; 本体 → 予備2つへ
  pop hl
  push hl
  ld b,h
  ld c,l
  inc b
  call .copy
  pop hl
  ld b,h
  ld c,l
  inc b
  inc b
.copy:
  ld a,$0a
  ld [$0000],a
  ld e,$50
.l: ld a,[hl+]
  ld [bc],a
  inc bc
  dec e
  jr nz,.l
  xor a
  ld [$0000],a
  ret
  ds $62ce-@,0

; ---- 4. 電源を切ってつづきから始めると、バナナコインが0枚になる
SECTION "coin",ROMX[$4097],BANK[5]
  nop
  nop

; ---- 5. ディクシーでボスをたおしても、全体の地図のしるしがいつもディディーになる
SECTION "boss",ROMX[$41a0],BANK[5]
  call BossIcon
  nop
SECTION "b5b",ROMX[$7860],BANK[5]
BossIcon:
  ld a,[bc]
  bit 0,a
  ret nz                     ; もうたおしてある
  and $7f
  or 1
  push hl
  ld h,a
  ldh a,[$ffac]
  and a
  jr z,.d
  set 7,h
.d: ld a,h
  ld [bc],a
  pop hl
  ret
; ---- 7. ロープから隣のロープへ手をのばしている間にクリンガーに触れると、倒せてしまう
; 手をのばす動作($0e)だけ「ロープにつかまっている」印が消え、落ちて踏みつけるときと同じ扱いになっていた
SECTION "klinger",ROMX[$5247],BANK[5]
  call RopeSwitch            ; Z=0 なら踏みつけの印を付けない
SECTION "klinger2",ROMX[$7a60],BANK[5]
RopeSwitch:
  ld a,c
  cp $0e
  jr z,.no
  ld a,[hl]                  ; もとの処理
  and $0c
  ret
.no:
  or a
  ret
; ---- 8. タルの足場の上に木箱やタルを置くと、すり抜けて下に落ちる
; 下から通りぬけられる床を上の段で見つけると、足元の段を調べずに「床なし」にしていた。
; 持てる物だけ、主人公の処理と同じように続けて下の段も調べる（敵の動きは変えない）
SECTION "objfloor",ROM0[$2abb]
ObjFloor:
  ld bc,$df7c
  pop hl
  ld a,$e0
.loop:
  push af
  call $2bc5                 ; この段の床の高さ
  jr nc,.next
  ld [$deca],a
  pop af
  push af
  push hl
  ld hl,$deca
  add [hl]
  ld l,$c2
  sub [hl]
  pop hl
  ld [$deca],a
  bit 2,e
  jr z,.hit
  bit 7,a
  jr z,.hit
  cp $fc
  jr nc,.hit
  call CarryJump             ; 持てない物なら、ここから「床なし」で終わる
.next:
  inc bc
  pop af
  add $20
  cp $40
  jr nz,.loop
  ld a,$20
  ld [$deca],a
.no:
  and a
  ret
.hit:
  pop bc
  ld b,a
  ld a,d
  and $e0
  ld [$dec0],a
  ld a,[$debd]
  ld d,a
  ld a,b
  dec a
  sub d
  bit 7,a
  jr z,.no
  ld a,b
  dec a
  scf
  ret
  ds $2b0f-@,0
SECTION "carry",ROMX[$7a70],BANK[5]
CarryType:
  push hl
  ld a,[$c5f4]               ; いま動かしている物の番号 → 種類
  sub $a0
  add a
  add a
  add $1e
  ld l,a
  ld h,$c1
  ld a,[hl]
  ld hl,.list
  push bc
  ld b,9
.l:
  cp [hl]
  jr z,.yes
  inc hl
  dec b
  jr nz,.l
  pop bc
  pop hl
  pop bc                     ; 呼び出し元を1つ飛ばす（bc はこのあと使わない）
  pop af
  and a
  ret
.yes:
  pop bc
  pop hl
  ret
.list:
  db $4e,$22,$25,$37,$26,$24,$0c,$29,$38
