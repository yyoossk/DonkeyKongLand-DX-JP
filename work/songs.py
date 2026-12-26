# サウンドテストの曲名（build.py から exec される）
SONG={'RARE LOGO':'レア社のロゴ','OVERWORLD':'全体マップ','TITLE':'タイトル','LOSE A LIFE':'ミス',"LOCKJAW'S SAGA":'ロックジョーのサガ',"SWANKY'S THEME":'スワンキーのテーマ',
'SNAKEY CHANTEY':'へびの舟うた','BAYOU BOOGIE':'バイユーブギ',"WRINKLY'S THEME":'リンクリーのテーマ',"FUNKY'S THEME":'ファンキーのテーマ','FLIGHT OF ZINGER':'ジンガーの飛行','HOT HEAD BOP':'ホットヘッドバップ',
'RUN RAMBI RUN':'走れランビ','END OF LEVEL':'ステージクリア','BONUS STAGE':'ボーナスステージ','BONUS FAILURE':'ボーナス失敗','BONUS SUCCESS':'ボーナス成功','STICKERBUSH':'とげとげタルめいろ','DISCO TRAIN':'ディスコトレイン',
'BOSS BOSSANOVA':'ボスのボサノバ','FILE SELECT':'ゲームセレクト',"KROOK'S MARCH":'クルックのマーチ',"KLUBBA'S THEME":'クラッバのテーマ','SNOWBOUND LAND':'雪にとざされた地','LOST WORLD':'ロストワールド','VS. K. ROOL':'VSクルール',
'D.K. RESCUED':'DK救出','GAME OVER':'ゲームオーバー','BROTHERS BEAR':'ブラザーズベア','BONUS INTRO':'ボーナスのはじまり','BONUS TIME':'ボーナスタイム','STILT VILLAGE':'水の上の村','RIVERBANK':'川べり',
'NUTS AND BOLTS':'ナットとボルト','TREETOP TUMBLE':'木の上のタンブル','ROCKFACE RUMBLE':'岩かべのランブル','WATER WORLD':'水の世界','MILL FEVER':'ミルフィーバー','HOT PURSUIT':'ホットパースート','JUNGLE JITTER':'ジャングルジッター',
'ROCKET RUN':'ロケットラン','CASCADE CAPERS':'カスケードケイパー','CAVERN CAPRICE':'どうくつのカプリス','LEVEL COMPLETE':'ステージクリア','BIG BOSS BLUES':'ビッグボスブルース',"WRINKLY'S CAVE":'リンクリーのどうくつ','SCRAPBOOK':'スクラップブック',
"CONKER'S GAMEBOY":'コンカーズゲームボーイ','INTRO':'イントロ','WILLOW WOODS':'ウィローウッズ','BOSS BATTLE':'ボスバトル','INSIDE THE HOUSE':'家の中','SPOOKY FOREST':'ぶきみな森','VULTUREVILLE':'バルチャービル','WILD WEST INDOOR':'西部の家の中',"KROW'S KEEP":'クロウのとりで',
'MAKO ISLANDS':'マコアイランド','CLAW SWAMP':'クロースワンプ','THE OLD CHAP':'おじいさん','FOUND INVITATION':'しょうたいじょう発見','GOT FINAL GIFT':'さいごのプレゼント','CONVERSATION':'会話','AZTEC TEMPLE':'アステカの神殿',
'MINIGAME SUCCESS':'ミニゲーム成功','UNDER THE WATER':'水の中','ENTER YOUR NAME':'なまえの入力','EVIL ACORN TALKS':'わるいドングリの話'}
GAME={'DK LAND 2':'ドンキーコングランド','DK LAND 3':'ドンキーコングGB',"CONKER'S P TALES":"コンカーのポケットテイルズ"}
_b=0x41*0x4000;_cm={0:' ',0xc7:"'",0xc9:'.',0xbc:'2',0xbd:'3'};_cm.update({0xa0+i:chr(65+i) for i in range(26)})
_g={' ':0};_gd=bytearray(16);_rows=[];_i=0
while True:
    r=rom[_b+0x100+_i*32:_b+0x120+_i*32]
    if not any(r): break
    a,b=[''.join(_cm[x] for x in r[k:k+16]).strip() for k in(0,16)]
    _o=[]
    for s in(GAME[a],SONG[b]):
        assert len(s)<=16,s
        for c in s.ljust(16):
            if c not in _g: _g[c]=len(_g);_gd+=bytes(x for q in glyph(c) for x in(q,q))
            _o.append(_g[c])
    _rows.append(bytes(_o));_i+=1
assert len(_g)<=256
_blank(_b+0x1000,0x3000)
rom[_b+0x1100:_b+0x1100+len(_rows)*32]=b''.join(_rows);assert len(_rows)*32<=0xf00
rom[_b+0x2000:_b+0x2000+len(_gd)]=_gd
if '-v' in sys.argv: print('曲',len(_rows),'文字',len(_g))
asm('sound')
