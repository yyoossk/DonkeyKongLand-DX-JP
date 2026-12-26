# ドンキーコングランド フルカラー化
ゲームボーイ『ドンキーコングランド』をゲームボーイカラー用にフルカラー化し、もとのゲームのバグも直すパッチのソースと作業環境です。
色と追加機能は Donkey Kong Land 2: GameBoy Color Edition V1.2 をもとにしています。**ROM と元パッチは入っていません。**

![画面](docs/screens.png)

## 使い方（Linux x86_64、GitHub に届く環境）
```
./setup.sh 海外版2.gb 日本版.gb "DKL2 V1.2.ips"
```
RGBDS 0.9.4 と SameBoy を取ってきて組み、検査の道具を作り、ROM を組み立てて CRC まで確かめます。
できるもの（`work/`）：`jpc.gbc`（完成 ROM、CRC32 `17A901BF`）、`DonkeyKongLand_FullColor.ips`

必要なファイルの CRC32：海外版2 `2827E5D4`、日本版 `9AECA05C`

直したあとの組み直しは `cd work && python3 build.py && python3 ../tools/ips.py` だけです。

## 中身
- `work/` … パッチ本体
  - `build.py`, `newcode.py`, `maps/` … 元パッチを日本版の番地に直して組みこむ（`maps/` は `tools/al.c` で作った番地の対応表）
  - `asm/upload.asm` … キャラクターの絵の欠け・色番号の二重足しの修正
  - `asm/bugfix.asm` … もとのゲームのバグ修正（長い落下でミス・物が出ない・セーブの復旧・コイン・ボスのしるし・タルの連射・クリンガー・タルの足場）
  - `asm/liquid.asm` … 溶岩・毒の水が画面いっぱいになるとちらつくのを修正
  - `asm/pause.asm` … ポーズ中に一部が真っ黒になるのを修正
  - `jptext.py`, `songs.py`, `asm/jptext.asm`, `asm/sound.asm` … 起動画面・メニュー・サウンドテストの日本語
- `tools/` … 調査と検査の道具（使い方は [NOTES.md](NOTES.md)）
  - `tools/play/` … ボタン操作だけでゴール・ボス撃破までの道を探す道具と、見つけた操作の記録（`keys/`）
  - `tools/check/` … 作業中に使った、場面ごとの確認スクリプト
- `sameboy-harness/` … SameBoy を画面なしで動かす道具（このゲーム用に命令を足したもの）
- `NOTES.md` … 作業メモ（番地・注意点・確かめたこと・残っていること）
- `misaki.ttf` … 美咲ゴシック（門真なむ氏）
