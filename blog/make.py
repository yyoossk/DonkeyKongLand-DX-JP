#!/usr/bin/env python3
"""見出し画像とブログ用 HTML（画像は埋めこみ）、公開用 zip を作る：python3 make.py（先に work/ で build.py と ips.py）"""
import base64,io,os,zipfile,zlib
from PIL import Image,ImageDraw,ImageFont,ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
VER='1.0.2';NAME='ドンキーコングランド フルカラー';OUT=os.environ.get('OUT','out');os.makedirs(OUT,exist_ok=True)
rom=open('../work/jpc.gbc','rb').read();CRC='%08X'%zlib.crc32(rom);assert zlib.crc32(open('../work/jp.gb','rb').read())==0x9AECA05C
S=lambda n:Image.open('shots/%s.png'%n).convert('RGB').crop((0,0,160,144))
# ---- 見出し画像
def banner():
    W,H=1440,850;bg=Image.new('RGB',(2,H))
    a,b,c=(16,92,52),(8,58,36),(3,22,16)
    for y in range(H):
        t=y/(H-1);p,q,u=(a,b,t*2) if t<.5 else (b,c,t*2-1)
        for x in range(2): bg.putpixel((x,y),tuple(int(p[i]+(q[i]-p[i])*u) for i in range(3)))
    im=bg.resize((W,H));gl=Image.new('L',(W//8,H//8),0);ImageDraw.Draw(gl).ellipse((40,-46,140,34),fill=120)
    im=Image.composite(Image.new('RGB',(W,H),(58,160,74)),im,gl.filter(ImageFilter.GaussianBlur(14)).resize((W,H)).point(lambda v:v*2//3))
    F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s,index=0)
    def text(t,y,size,top,bot,st,edge):
        f=F(size);d=ImageDraw.Draw(im);l,tp,r,bt=d.textbbox((0,0),t,font=f);x=(W-(r-l))//2-l
        d.text((x+5,y+8),t,font=f,fill=(0,12,6),stroke_width=st,stroke_fill=(0,12,6));d.text((x,y),t,font=f,fill=edge,stroke_width=st,stroke_fill=edge)
        m=Image.new('L',(W,H),0);ImageDraw.Draw(m).text((x,y),t,font=f,fill=255);g=Image.new('RGB',(1,H),bot)
        for yy in range(y+tp,y+bt): k=(yy-y-tp)/(bt-tp);g.putpixel((0,yy),tuple(int(top[i]+(bot[i]-top[i])*k) for i in range(3)))
        im.paste(g.resize((W,H)),(0,0),m)
    text(NAME,14,86,(255,248,150),(255,190,24),12,(150,14,18))
    text('全46ステージが あざやかな色に！　元のゲームのバグも8つ修正',140,37,(255,255,255),(226,250,214),5,(4,48,28))
    d=ImageDraw.Draw(im)
    def put(s,x,y,k,cr):
        a=s.crop(cr).resize(((cr[2]-cr[0])*k,(cr[3]-cr[1])*k),0);d.rectangle((x-5,y-5,x+a.width+4,y+a.height+4),fill=(255,214,51));im.paste(a,(x,y))
    put(S('t3'),46,222,4,(0,0,160,144))
    for i,n in enumerate(('cap_16_05','cap_06_01','cap_22_03','cap_18_05')): put(S(n),734+i%2*342,222+i//2*290,2,(0,0,160,143))
    im.save('banner.png');return im
banner()
def uri(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def pair(a,b): im=Image.new('RGB',(328,144),'white');im.paste(S(a),(0,0));im.paste(S(b),(168,0));return im
C1,C2,C3,C4,LK='#0f5a34','#ffe45c','#d4251b','#eefaf0','#0b6b3a'  # 見出しの地・見出しの字・赤・うすい緑・リンク
BD='#3fae5a'
PX='image-rendering:-moz-crisp-edges;image-rendering:crisp-edges;image-rendering:pixelated;'
def fig(im,cap,px=True,w=656): return '<div style="text-align:center;margin:1.2em 0;">\n<img src="%s" alt="%s" style="width:100%%;max-width:%dpx;height:auto;border:0;%s" />\n<div style="font-size:85%%;color:#666;margin-top:4px;">%s</div>\n</div>'%(uri(im),cap,w,PX if px else '',cap)
h2=lambda t:'<h2 style="background:%s;color:%s;padding:6px 10px;border-left:6px solid %s;border-radius:4px;margin:2em 0 0.8em;font-size:1.25em;">%s</h2>'%(C1,C2,C3,t)
h3=lambda t:'<h3 style="border-bottom:2px solid %s;padding-bottom:3px;margin:1.6em 0 0.6em;font-size:1.1em;">%s</h3>'%(BD,t)
h4=lambda t:'<h4 style="margin:1.2em 0 0.4em;">■ %s</h4>'%t
p=lambda t:'<p style="line-height:1.9;">%s</p>'%t
ul=lambda *a:'<ul style="line-height:1.9;">%s</ul>'%''.join('<li>%s</li>'%x for x in a)
link=lambda u,t=None:'<a href="%s" target="_blank" rel="noopener" style="color:%s;font-weight:bold;word-break:break-all;">%s</a>'%(u,LK,t or u)
box=lambda t,b:'<div style="background:%s;border:1px solid %s;border-radius:6px;padding:8px 14px;margin:1em 0;"><div style="font-weight:bold;color:%s;">%s</div>%s</div>'%(C4,BD,C1,t,b)
def table(hd,row):
    c='border:1px solid %s;padding:6px 10px;text-align:left;'%BD
    return '<table style="border-collapse:collapse;margin:0.8em 0;"><tr>%s</tr><tr>%s</tr></table>'%(''.join('<th style="%sbackground:%s;">%s</th>'%(c,C4,x) for x in hd),''.join('<td style="%s">%s</td>'%(c,x) for x in row))
code=lambda t:'<code style="font-size:1.05em;">%s</code>'%t
MG='https://yyoossk.blogspot.com/2026/12/mgba.html';IPS='%s v%s.ips'%(NAME,VER)
H=['<div style="max-width:720px;margin:0 auto;">',fig(Image.open('banner.png'),NAME,False,720),
p('ゲームボーイの『ドンキーコングランド』を、<b>ゲームボーイカラー用のフルカラー</b>にするパッチです。<br />海賊船、マグマのどうくつ、はちみつパーク、あやしの森、さんちょうのとりでまで、ボス戦をふくむ<b>全46ステージ</b>と、地図・お店・タイトル画面・エンディングに色がつきます。<br />背景とコングや敵の見分けがつきやすくなり、ぐっと遊びやすくなりました。<br /><b>ついてくる相棒</b>、<b>ディンキーモード</b>、<b>サウンドテスト</b>などの追加機能のほか、元のゲームにあった<b>8つのバグも直しています</b>。'),
]
# 報告の前の注意
H.append('''<div style="border:2px solid #d00;border-radius:6px;padding:10px 14px;margin:1.2em 0;background:#fff;">
<div style="font-weight:bold;font-size:1.1em;color:#d00;">バグ報告をする前に確認してください</div>
<p style="line-height:1.9;margin:6px 0 4px;">次のどれかに当てはまるときは、パッチの不具合ではないことがあります。<br />報告の前に確認してください。</p>
<ul style="line-height:1.9;margin:0 0 8px;">
<li><b>パッチを当てた後のROMのCRC32が合っているか</b>（この記事の下の方にある「パッチ後のROMの確認用の値」と比べてください。<br />ちがうときは、元のROMか当て方がまちがっています）</li>
<li><b>ゲームボーイカラーとして動かしているか</b>：このパッチは<b>ゲームボーイカラー専用</b>です。<br />パッチを当てたROMの拡張子を <b>.gbc</b> にして、<b>ゲームボーイカラーのコア（設定）</b>で起動してください。<br />ゲームボーイ（白黒）やスーパーゲームボーイの設定では、正しく動きません。</li>
<li><b>チートを使っていないか</b>（チートコード・改造コードを使うと、絵や動きがおかしくなったり、フリーズしたりすることがあります）</li>
<li><b>パッチを当てる前や、古いパッチで作ったエミュレーターの途中セーブ（ステートセーブ）を使っていないか</b></li>
<li><b>セーブしてすぐにアプリを終了していないか（RetroArch など）</b>：RetroArch は、設定によってはセーブデータを数秒おきにファイルへ書き出します。<br />セーブの直後にアプリを終了すると、セーブが残らないことがあります。<br />終わるときは、セーブのあと<b>10秒以上待つ</b>か、クイックメニューの<b>「コンテンツを閉じる」</b>で閉じてから終了してください。</li>
<li><b>おすすめのエミュレーターで遊んでいるか</b>：Android 用のエミュレーターは、以下のものがおすすめです。<br />'''+link(MG)+'''</li>
<li><b>古い中華エミュレーター機や、エミュレーターそのものの不具合</b>のときは、パッチでは直せないことがあります。<br />その場合でも、<b>セーブデータ</b>をいっしょに送ってもらえれば対応できるかもしれません。</li>
</ul>
<p style="line-height:1.9;margin:0 0 8px;">セーブデータを送るときは、<a href="https://gigafile.nu/" target="_blank" rel="noopener" style="font-weight:bold;color:#d00;">ギガファイル便</a>（https://gigafile.nu/）にアップロードして、そのリンクを送ってください。</p>
<div style="font-weight:bold;font-size:1.1em;color:#d00;">バグ報告をするときの注意</div>
<p style="line-height:1.9;margin:6px 0 4px;">報告は、<b>次のテンプレートのとおりに</b>書いてください。<br />足りないところがあると、原因を調べられないことがあります。</p>
<div style="font-family:monospace;font-size:14px;background:#fff4f4;border:1px solid #f2b0b0;border-radius:4px;padding:8px 10px;line-height:1.8;">【パッチのファイル名】<br />（例：'''+IPS+'''）<br />【パッチを当てた後のROMのCRC32】<br />（例：'''+CRC+'''）<br />【使っている端末とエミュレーター】<br />（例：パソコン（Windows）・mGBA／Android・RetroArch（Gambatte）／iPhone・Delta／中華エミュレーター機（機種名））<br />【バグの詳しい内容】<br />（どのステージの・どこで・何をしたら・どうなったか）<br />【画像】<br />（バグが出ている画面の写真やスクリーンショット）<br />【セーブデータ（あれば）】<br />（ギガファイル便にアップロードしたリンク）</div>
</div>''')
G=lambda n:Image.open('shots/%s.png'%n).convert('RGB')
H+=[h2('このパッチの特徴'),h3('1. 全46ステージがフルカラーに'),
p('白黒だった画面が、ステージごとにちがう色になります。<br />同じ海賊船でも昼・夕方・雨の日のように、ステージが変わると色合いも変わります。<br />敵のグランチャは、ふむと怒って赤くなり、<b>怒りがおさまるまで赤いまま</b>です。'),
fig(pair('cmp_dmg','cmp_col'),'元の画面（左）。フルカラー（右）'),
h4('かいぞくせん　バッドクルール'),fig(G('w1'),'海賊船の甲板・マスト・船の底。右下はボス・ゾッキー'),
h4('マグマのどうくつ　クロコドーム'),fig(G('w2'),'マグマ・こうざん・熱気球・川べり・船。右下はボス・クリーバー'),
h4('はちみつパーク　クレムランド'),fig(G('w3'),'はちの巣・コースター・とげとげ・ぬま。右下はボス・キングBとの戦い'),
h4('あやしの森　ダークレム'),fig(G('w4'),'おばけの出る森と、夜のコースター。右下はおばけボス・ゾッキー'),
h4('さんちょうのとりで　クロコブルグ'),fig(G('w5'),'こおりのみずうみ・こうざん・ダンジョン・どくどくタワー'),
h4('空とぶせんかん　デビルクルールと、かくしステージ'),fig(G('w6'),'キャプテンクルールとの決戦と、クラッバのみはりごやの先のステージ'),
h3('2. ついてくる相棒'),p('ディディーとディクシーが2人そろっているときは、<b>ひかえのコングがうしろをついてきます</b>。<br />いま敵に当たってもミスにならないかどうかが、ひと目で分かります。<br />ついてこないようにすることもできます。<br />キャラクターがたくさん並んだときは、敵の表示を優先するため、ついてくるコングの一部が一瞬消えることがあります。<br />コングがうしろにいるときに <b>SELECT ボタン</b>を押すと、煙を出さずに、<b>その場で前と後ろが入れかわります</b>。'),
fig(pair('follow','fall13'),'ひかえのコングが、うしろをついてくる'),
fig(pair('swap0','swap1'),'SELECT で前と後ろが入れかわる'),
h3('3. ディンキーモード'),p('タルから<b>ディンキーコング</b>も出るようになる、やさしいモードです。<br />ディンキーがいるときに敵に当たると、かわりにミスを1回ふせいでくれます。'),
fig(pair('kid2','menu2'),'ディンキーコング（左）。追加メニュー（右）'),
h3('4. 追加メニュー'),p('<b>全体の地図の画面で SELECT ボタン</b>を押すと、追加のメニューが開きます。<br />上下で選んで、Aボタンで ON と OFF を切りかえます。Bボタンで地図にもどります。'),
ul('<b>ついてくる相棒</b>：ひかえのコングが、うしろをついてくるかどうか','<b>ディンキーモード</b>：タルからディンキーコングも出るかどうか'),
fig(pair('boot','map0'),'起動したときの画面（左）。全体の地図（右）'),
h3('5. サウンドテスト'),p('「<b>クラッバのみはりごや</b>」で SELECT ボタンを押すと、サウンドテストが始まります。<br />『ドンキーコングランド』のほか、『ドンキーコングGB』『コンカーのポケットテイルズ』の曲も合わせて、<b>77曲</b>を聞けます。'),
fig(pair('snd','snd2'),'サウンドテスト。下に曲名が出る'),
h3('6. 雨の演出'),p('「<b>ラトリーとうじょう</b>」と「<b>ふっかつ！おばけボス・ゾッキー</b>」では、雨がふるようになりました。'),
h2('元のゲームのバグを直した内容'),p('元の『ドンキーコングランド』にあった、次のバグを直しています。'),
h3('1. 高い所から落ちると、下に床があってもミスになる'),p('画面の動きが落ちる速さに追いつかず、画面の下に出ただけでミスになっていました。<br />下に床があるときは画面が追いかけ、<b>ちゃんと着地できる</b>ようにしました。<br />床のない穴に落ちたときは、これまでどおりミスになります。'),
fig(pair('fall4','fall13'),'高い所から落ちても（左）。床に着地できる（右）'),
h3('2. 敵やタルが出てこないことがある'),p('画面に物が多いと、次に出るはずの敵やタルが出ないまま忘れられていました。<br />空きができたら出しなおすようにしました。<br />「<b>ねつききゅうライド</b>」で、足場になるトンボの敵が出てこず、熱気球に乗れなくなるのもこれが原因でした。'),
h3('3. タルから続けて素早く飛ぶと、次のタルを通りすぎて落ちる'),p('画面の動きが追いつかず、次のタルが出る前に通りすぎていました。<br />「<b>とげとげタルめいろ</b>」などで、Aボタンを連打しても次のタルに入れるようにしました。'),
h3('4. セーブが壊れたとき、予備から直せない'),p('ゲームの中には予備のセーブが2つありますが、書きもどす先をまちがえていて、役に立っていませんでした。<br />予備から元にもどるようにしました。'),
h3('5. つづきから始めると、バナナコインが0枚になる'),p('集めたバナナコインが、電源を切ってもそのまま残るようにしました。'),
h3('6. ディクシーでボスをたおしても、しるしがディディーになる'),p('全体の地図のボスのしるしは、だれでたおしてもいつもディディーでした。<br />たおしたコングの顔が出るようにしました。'),
fig(pair('world','map0'),'ディクシーでたおしたときのしるし（左）。最初の地図（右）'),
h3('7. ロープを移る途中でクリンガーに触れると、たおせてしまう'),p('となりのロープへ手をのばしている間だけ、ふみつけたときと同じ扱いになっていました。<br />ふつうに触れたときと同じになるようにしました。'),
h3('8. タルの足場に置いた物が、すり抜けて落ちる'),p('積み上がったタルの上に木箱などを置くと、足場をすり抜けて下に落ちていました。<br />足場の上に残るようにしました。'),
fig(pair('bar0','bar1'),'木箱を持って（左）。足場の上に置ける（右）'),
h2('遊ぶときのヒント'),ul('セーブは「<b>リンクリーの学校</b>」でできます。1回目は無料で、そのあとはバナナコインを使います','ディディーとディクシーは、SELECT ボタンで交代できます','ディクシーは、ジャンプ中にBボタンを押しつづけると、ポニーテールを回してゆっくり落ちます'),
h2('遊び方（パッチの当て方）'),h3('1. パッチをダウンロードする'),
ul(link('https://github.com/yyoossk/DK/releases/tag/1.0','GitHub'),link('https://drive.google.com/drive/folders/1kOft62Fi19Tc8onuTbmVLAYV5VswKAow','Google ドライブ')),
p('「%s v%s.zip」を展開すると、次のようにパッチが入っています。'%(NAME,VER)),
'<pre style="background:%s;border:1px solid %s;border-radius:4px;padding:8px 10px;line-height:1.6;overflow:auto;">%s v%s/\n└ %s</pre>'%(C4,BD,NAME,VER,IPS),
h3('2. ゲームをバックアップ（吸い出し）する'),p('手持ちの『ドンキーコングランド』のカートリッジから、ROMをパソコンに吸い出します。<br />ゲームのバックアップ方法は下のリンク<br />'+link('https://yyoossk.blogspot.com/2017/11/blog-post_13.html')),
h3('3. ROMをCRC32で確かめる'),p('吸い出したROMのCRC32を調べて、下の表と見くらべてください。<br />調べ方はこちら：'+link('https://yyoossk.blogspot.com/2026/10/crcrom-checker.html','CRC32の確認方法（ROM Checker）')),
table(('ソフト','元のROMのCRC32'),('ドンキーコングランド',code('9AECA05C'))),p('ファイルサイズは 524,288 バイト（512KB）です。<br />パッチを当てると %s バイト（2MB）になります。'%format(len(rom),',')),
h3('4. UniPatcher でパッチを当てる'),p('パッチを当てるには、<b>UniPatcher</b>（Windows・Android で使えます）を使ってください。<br />ダウンロードと使い方はこちら：'+link('https://yyoossk.blogspot.com/2026/11/pcunipatcher.html','パッチを当てる＆パッチを作成できるソフト「UniPatcher」')),p('このパッチは <b>.ips</b> 形式です。'),
'<ol style="line-height:1.9;"><li>吸い出したROMをコピーしておく（元のROMは残しておくと安心です）</li><li>UniPatcher を起動して、吸い出したROMとパッチ（.ips）を選び、パッチを当てる</li><li>できたROMの拡張子を <b>.gbc</b> にする</li><li>できたROMのCRC32が、下の「パッチ後のROMの確認用の値」と同じか確かめる</li></ol>',
h3('5. 当てた後のROMを確かめて遊ぶ'),p('当てた後のROMのCRC32が、下の「パッチ後のROMの確認用の値」と同じなら成功です。<br />ゲームボーイカラーに対応したエミュレーターで遊べます。'),
box('ゲームボーイカラー専用です',ul('拡張子は <b>.gbc</b> にして、<b>ゲームボーイカラーのコア</b>で起動してください','ゲームボーイ（白黒）の本体や、スーパーゲームボーイでは遊べません')),
p('Android 用のエミュレーターは、以下のものがおすすめです。<br />'+link(MG)),
box('セーブデータについて',ul('はじめから遊んでください','元の『ドンキーコングランド』のセーブデータがあるときは、念のためコピーして残しておいてください')),
h2('パッチ後のROMの確認用の値'),table(('パッチ','パッチ後のROMのCRC32'),(IPS,code(CRC))),
h2('更新履歴'),ul('<b>v1.0.2</b>（2026年12月29日）<br />・怒ったグランチャが、怒りがおさまるまで赤いままになるように変更（これまでは、怒ったポーズのあとすぐに青にもどっていました）','<b>v1.0.1</b>（2026年12月29日）<br />・ついてくるコングがうしろにいるときの SELECT ボタンの交代を、煙を出さずに前と後ろが入れかわるように変更<br />・「こおりのみずうみ」の水中で、2人そろっていると突然リセットされたり止まったりすることがある不具合を修正','<b>v1.0.0</b>（2026年12月27日）：公開'),
h2('クレジット・注意事項'),ul('<b>Donkey Kong Land 2: GameBoy Color Edition V1.2</b>：Specialagentape さん（色と追加機能のもとになったパッチ。'+link('https://www.romhacking.net/hacks/6866/','Romhacking.net')+'）','<b>美咲ゴシック</b>：門真なむ さん（メニューと曲名の文字）','このパッチは、ROMのデータを含んでいません。<br />遊ぶには、自分で持っているソフトから吸い出したROMが必要です。','ドンキーコングは、任天堂の登録商標です。<br />このパッチは個人が作った非公式のもので、任天堂・レア社とは関係ありません。'),'</div>']
html='\n'.join(H)
for w in('日本語','日本版','海外版','欧州版','移植'): assert w not in html.replace(html[:0],''),w
open('%s/%s.html'%(OUT,NAME),'w',encoding='utf-8').write(html)
Image.open('banner.png').save('%s/%s バナー.png'%(OUT,NAME))
z='%s/%s v%s.zip'%(OUT,NAME,VER)
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as f: f.writestr('%s v%s/%s'%(NAME,VER,IPS),open('../work/DonkeyKongLand_FullColor.ips','rb').read())
i=zipfile.ZipFile(z).infolist()[0];assert i.flag_bits&0x800;print(CRC,len(html),i.filename,os.path.getsize(z))
