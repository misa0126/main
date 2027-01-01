"""図解(イラスト・文字・矢印を、セリフに合わせて1つずつ出す)の書き方と、図解の背景を作るコマンド。

ユーザーの希望(2026年12月7日。るーいのゆっくり科学 @RuiScience のような、イラストとテキストに、いつもの人物・作品・風景の
写真を組み合わせた画面。「画像を作るのではなく、途中で➔が出たり、タイミングを合わせてイラストを出したり」)。

区切り表で、ふつうの区切りの行の下に「~行番号: 種類 …」と書くと、その区切りの画像(写真や図解の背景)の上に重ねて、
その行のセリフが始まる所から区切りの終わりまで(または「~行: 消す」まで)出る。YMM4には1つずつ別のアイテムとして置くので、
あとからYMM4で位置や長さを動かせる。

    120: 図解の背景 古紙=自作 @うつ病
    ~120: 絵 うつ病 シルエット アイコン=depression silhouette icon 左 @うつ病
    ~120: 文字「うつ病」 左上 @うつ病
    ~122: 絵 強迫性障害 シルエット アイコン=OCD silhouette icon 右 @強迫性障害
    ~122: 文字「強迫性障害」 右上 @強迫性障害
    ~124: 矢印 ✕→ 中央 赤 @逆
    ~126: 文字「誤報 多い」 下 黄 箱=紺
    ~127: 枠 左 幅=40 高さ=80 @こっち
    ~130: 消す

種類:
  絵    … 検索ワードで探す画像(番号が付き、ふつうの画像と同じように貼る。背景は透明にする)。「|名前」も書ける
  文字  … 「」の中の文字(「\\n」で改行)。箱=色 で色付きの箱の上に出す
  矢印  … → ← ↑ ↓ ↔ ↗ ↘ ↙ ↖ のどれか。前に ✕ か ○ を付けると、矢印のまん中に✕・○が付く
          太さ: 細・(ふつう)・太・太さ=数。太さは意味で変える(弱い流れは細い点線、強い流れは太く)。
          位置=30,40 先=60,40 と書くと、その2点をつなぐ。曲げ=8 で弓なり、点線、下「〜」で線の下にも言葉
          (2026年12月22日「矢印の太さ変えたり」。例: 矢印 → 「一晩」 下「工事」 位置=35,30 先=61,30)
          「絵 … 高さ=40」で、自作の図の大きさを画面の高さの%で決める。
          「絵 写真 〇〇=英語 位置=… 高さ=20」は小さな写真のカード(白いふちが付き、背景は透明にしない。同じ画面に書き足す)
  枠    … 強調の四角い枠(幅=・高さ= は画像の枠に対する%)
  棒    … 数字をくらべる棒グラフの棒(塗った横長の四角。位置=は棒の左の端、幅=が長さ、高さ=が太さ。書かなければ黄)
  消す  … この行で、それまでに出した図解を全部消す(見出しは残る。「消す 全部」なら見出しも消す。「消す 文字「A」「B」」「消す 絵「名前」」ならそれだけ消す)
  薄く  … この行で、それまでに出した図解を薄くする(次に出す物を目立たせる)。「薄く「脂質」」ならその文字の入った図解だけ、
          「薄く 絵」ならその種類だけ。見出しと写真のカードは「薄く」だけでは薄くならない
  引き出し … 文字の下に線を引き、斜めの線で 先=横%,縦% の点を指す(「大量の蛋白質」のような、物を指す説明)
  円グラフ … 割合=30,70(上から時計回り)。色分け=オレンジ,黄緑 で色を決める(書かなければ オレンジ・黄緑・青…)。
          「割合=1*24 色分け=黄*12,紺*12」のように「*数」でくり返せる。出るときは上から時計回りに0.8秒で広がる
  時計 … 自分で描く時計の文字盤。目盛り=12(10・24も)で数字の数、時刻=8:00 で針(目盛り=10 なら1時間=100分で置く)。色=で外の輪の色
  玉   … 光る玉(太陽・月・星・惑星)。色=黄 などで色(るーいの「白色矮星」「中性子星」のような、光る丸い天体)
  説明  … 【使わない。2026年12月22日にやめた。写真の画面は名前だけにし、比べ・数字は下地の図解に切り替える。古い区切り表のために残す】
          写真1枚だけの区切り(「写真 左」を書かない区切り)で、大きく出した写真の下の端に重ねる1行。次の「説明」で入れかわる。
          大事な所は［〜］で黄色(強調=薄赤 などで変える)。位置は書かない。18字くらいまで
          例: ~51: 説明「1867年『沈めない風呂』」 @1867年  (2026年12月22日「画像が入った時のテキストが微妙」)
  棒人間 … 自分で描く白い棒人間。ポーズ: 立つ 歩く 走る 座る 寝る 喜ぶ 驚く 困る 怒る 考える 指す 疲れる 倒れる
          浮く 新聞を読む うつ伏せ 沈む 縛られる 飛び込む 顔をつける 水をかける なめる ひらめく 運ぶ ひげそり 湯船 落ちる 得意げ 泣く
          顔=笑う/大笑い/気持ちいい/驚く/困る/焦る/泣く/怒る/苦い/痛い/得意/考える/寝る、向き=左(ふつうは右向き)、
          マーク=汗/怒/電球/！/？、持つ=新聞/本/スマホ/コップ/カミソリ/袋(塩)/荷物(字のない袋)/縄/水しぶき、色=水色 などで体の色
          ポーズがないときは、話に合わせて自分で作る(2026年12月22日「内容にあった棒人間を作って使ってほしい」):
          手=30,10/-20,50 足=-12,98/12,98 頭=0,4 首=0,24 腰=0,60 回転=90(高さの%。横は体の真ん中が0で前が+、縦はてっぺんが0で
          足が98。手・足は2つを / で区切る。ひじ・ひざは自動。書かない所は元のポーズのまま。回転=90 で横になって頭が右)
          動く=横%,縦% で、出ているあいだずっと、書いた位置とその位置のあいだを行ったり来たりする(秒=1.5 で片道の速さ。
          歩く・走るは足を動かし続け、戻るときは向きを変える)。動く= のない棒人間は動かない。動かすのは、動きそのものが話の所だけ
          丸い頭・太い体・点の目の「まるい人」(2026年12月22日「もっとまるっこく親しみやすく」「表情もきもい」)。1本で8画面くらいまで。
          だれ=霊夢・だれ=魔理沙 で、ユーザーの立ち絵の顔に体の付いた2人になる(2026年12月30日。ポーズの名前は同じ。例: 棒人間 驚く だれ=霊夢)。
          出たときに気持ちに合わせて2回動き、あとは4秒おきに1回とまばたき。行ったり来たりは、歩はばに合った速さで、はしで0.6秒止まる
          物で言える所は「絵 カミソリ=fluent razor」のように物の絵にする(同じ日「棒人間多用しすぎ」)
          例: ~12: 棒人間 歩く 位置=25,40 動く=45,40 小 @駅へ
  水そう … 自分で描く水そう(コップ・プール・お風呂・海にも)。幅=・高さ=(画面の%)、水位=0〜100、塩=20 で水の中に塩の粒を20個。
          あとに書いた物ほど手前なので、体が沈む人は「棒人間」→「水そう」の順、水に浮く人は「水そう」→「棒人間」の順に書く
  湖   … 自分で描く湖の断面(茶色い地面のくぼみに水)。水そうと同じ指定に、出口 と書くと右のふちから水が流れ出る
          (2026年12月22日「ここ図書いてほしい」。円グラフの丸1つを湖に見立てていた所を、見て分かる絵にした)
  動く=(玉・絵なども)… 切り替わるまで行ったり来たりし続ける(2026年12月21日「動くイラストはループして」。前は1回動いて止まった)
  動き … どれも0.3秒のフェードで出るが、まっすぐの矢印・線・棒は根元から0.4秒で伸び、円グラフは時計回りに広がる
          (目盛り=10 の時計は1日で針が1周し、てっぺんが5＝正午、いちばん下が10＝真夜中)
          (ユーザーの希望。2026年12月18日「るーいだと図を作ったり動かしたりしてて見やすい」)
参考の動画(2026年12月12日、ユーザーが送ったスクショ)に合わせた書き方:
  文字の中の《〜》… 小さい白い文字を暗い板にのせる(2段の文字の上の段。「《栄養バランス》\n重要性［低］」)
  文字の中の［〜］… 大きさはそのままで強調の色(【〜】は大きく強調の色)
  開く=行 … (使わない。2026年12月16日「？？？の演出いらない」) 伏せずに、その行から出す
  衝撃 … 文字をまん中に特大で1つだけ出し、後ろに暗い幕を敷く(次の「~行」で元の画面に戻る)。揺れ … 出たときに揺れる
  印「(題)」… タイトルコールの題を、古い紙のカードの真ん中に出す。「第1章 〜」「まとめ」のカードは使わない(2026年12月25日「第〇章って間に入ってるの無くす」)
       印「(題)」… タイトルコール。「第〇章」「まとめ」でない印は、特大の文字を叩きつけてバンッと出し、揺らす(2026年12月23日)
  暗く … 画面全体を暗くし、その上に次の図解を出す(るーいの寄り道)。戻す … 暗くした幕と、そのあとの図解を消して元に戻る
  グラフ … 値=0,70,0,70 の線を、左から右へ描いていく。幅=・高さ= は画面の%、軸 で左と下に白い軸
  写真のカード(写真1枚の区切り・「写真 左」)は動かさない
  写真 左・右 … 白いふちまで入れて下地の枠の上下75%の高さのカード。左は霊夢の上から真ん中の手前まで(横17〜49%)、右は真ん中から
          魔理沙の上まで(横51〜79%)。横に長すぎる写真は高さをそろえたまま両はしを切る。カードが出ているあいだの文字・絵は、
          反対側の空いた所に自動で寄せる(はみ出す文字は小さくなる)。大きさの言葉(小・中)は効かない
          (2026年12月21日「左に配置する画像がちいさすぎるから大きさは枠の上下85パーセントのサイズにする。テキストは被らないようにする」。見比べて75%に)
  題 … その画面の見出し(文字「〜」 題。上の真ん中・1行)。「消す」「薄く」では消えず、次の「題」で入れかわる
  幅=・高さ= … 箱=札・箱=白札 の文字の箱の大きさ(画面の%。横に並べる箱をそろえる)。同じ縦の位置に並べた同じ大きさ・同じ箱の
          文字(吹き出し)は、何も書かなくても箱の大きさがいちばん大きいものにそろう
  箱=札 … 暗い半透明の板(角は丸めない)。箱=白札 は明るい半透明の板に黒い文字
  丸=色 … 文字の後ろに色の付いた半透明の丸(「蛋白質」「炭水化物」の後ろの丸)
  吹き出し … ふつうは暗い灰色の板に白い文字。箱=水色・箱=白(クリーム色)で明るい板に黒い文字
  矢印 太 … 短く太い矢印(書かなければ黒)。 絵 半透明 … 文字の後ろにうすく置く大きなシルエット
  泡=色 … 文字・絵を丸い吹き出しに入れる(「?」をピンクの丸に)
  写真1枚だけの区切りは、何も書かなくても、ぼかした同じ写真の上にカードで真ん中に出る(画面の上ギリギリから字幕の帯の上まで(縦68%・横58%まで)。名前はカードの下の端に重ねる。字幕の帯と霊夢・魔理沙の場所にかかる図解は、自動で内側・上へ寄せる。後ろのぼかした写真は左右・上下・寄る・引くのどれかで動く)
  見た目はるーい風(2026年12月18日。docs/rui_style_study.md): 白い文字に細い黒いふち(板・色の丸は敷かない。箱= 丸= は描かない)、
  大事な1語だけ［］【】で色(大きさは同じ)、絵は小さく(黒いシルエットは白にして細い黒いふち)、矢印は白い細い線。
  どの図解も0.3秒のフェードで出て消える。グラフの線だけ1.2秒かけて左から描く(YMM4に並べるとき自動で付く)
位置(どれか1つ。書かなければ中央): 左上 上 右上 左 中央 右 左下 下 右下、または 位置=横%,縦%(画面全体 1920×1080 の左上が0,0。
  下の25%は字幕、左右の下のすみ(横16%まで・縦55%より下)は霊夢・魔理沙なので、縦は55%くらいまでに置く)
大きさ: 巨大(絵だけ。画面に1つだけ大きく見せる主役の絵) 特大 大 中 小(書かなければ中)
色: 白 黄 緑 水色 薄赤 オレンジ 赤 青 ピンク 紫 黄緑 クリーム 薄ピンク 黒 紺 灰(文字・矢印の色。書かなければ白、枠は水色)

図解の背景を作る(区切り表で「図解の背景 古紙」「図解の背景 宇宙」「図解の背景 黒板」「図解の背景 紺」の番号に):
    python -m material_collector.zukai 背景 scripts/<名前>_scenes.txt <作業フォルダ>

絵(アイコン)を、下に敷く画像の上で見えるようにする(fetch のあとに。直す前の画像は 作業フォルダ/絵の色前/):
    python -m material_collector.zukai 絵の色 scripts/<名前>_scenes.txt <作業フォルダ>
  ユーザーの希望(2026年12月8日、ゼンメルワイスで「イラストが背景と同化してる」「イラストも見やすいように背景の色を気を付けて」)。
  黒いシルエットが紺・黒板・宇宙など暗い所に重なるときは白に(白いアイコンが明るい所に重なるときは黒に)変え、
  まわりにアイコンと反対の色のふち(白か黒)を付ける。赤・青など色の付いた所は変えない。
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

# 位置は画面全体(1920×1080)の割合。下の25%は字幕、左右の下のすみは霊夢・魔理沙なので、図解は上の4分の3に置く
# (2026-12-12 参考の動画に合わせて、図解の回は画面全体に下地と図解を置くようにした)
POSITIONS = {
    "左上": (22, 18), "上": (50, 14), "右上": (78, 18),
    "左": (26, 42), "中央": (50, 42), "真ん中": (50, 42), "右": (74, 42),
    "左下": (26, 64), "下": (50, 64), "右下": (74, 64),
}
SIZES = ("巨大", "特大", "大", "中", "小", "極小")  # 極小: カードの上に並べる小さな絵(2026年12月15日「イラスト沢山使ったもの」)
COLORS = {
    "白": "FFFFFF", "黄": "FAF65A", "赤": "E8303A", "青": "4294F5", "水色": "5CF2F0", "ピンク": "F7C3EE",
    "緑": "6EF56E", "オレンジ": "FFB347", "紫": "D116B1", "黒": "1A1A1A", "紺": "1F2E5C", "灰": "9A9A9A",
    "黄緑": "C8E62A", "薄赤": "FF6B6B", "薄ピンク": "FFE3F1", "クリーム": "FFF8C4", "朱": "D9502F",
}
# 箱=札(暗い半透明の板。参考の動画の「セルロース」「適切な食事」のような文字の下の板)。箱=白札 は明るい半透明の板
BOXES = ("札", "白札")
# 「題」: 画面の見出し(上の真ん中に1行)。「消す」「薄く」では消えず、次の「題」が出るまで残る(授業ノートの見出しのように)
# (ユーザーの希望。2026年12月15日「よくまとめられた授業ノートのような出来にして」)
TITLE_POS = (50, 12.5)  # 右上の章の印と1%以上あける(2026年12月15日「章とテキスト被ってない？」)
# YouTube で見続けてもらうための書き方(ユーザーの希望。2026年12月15日「もっとyoutube動画として刺さる編集方法ないかな？」で
# 案を出し、「1.2.3.5」= 伏せて開く・衝撃カット・動き・進み具合の印 を選んだ)
#   開く=行 … 伏せる演出はやめた(2026年12月16日)。その行から出すだけ
#   衝撃    … 文字を画面のまん中に特大で1つだけ出す。後ろに暗い幕を敷いてほかの図解を隠し、次の「~行」で元に戻る。揺れも付く
#   揺れ    … 出たときに左右に小さく揺れる(驚きの言葉に)
#   印「ナゾ ①/3」… 進み具合の印。画面の右上に小さく出て(下地の枠からはみ出してよい)、次の「印」か「消す 印」まで区切りをまたいで出続ける
SHOCK_POS = (50, 36)
BADGE_POS = (98.6, 3.0)  # 画面の右上(下地の枠からはみ出してよい。ユーザーの希望。2026年12月15日)
ARROWS = "→←↑↓↔↗↘↙↖↷↶"
# 文字を書く種類(「」の中が文字)。絵・矢印・枠・丸・線・消す は「」なし(矢印は「」でラベルを付けられる)
TEXT_KINDS = ("見出し", "吹き出し", "文字", "注", "引き出し", "印", "説明")
# 暗く … 画面全体を暗くし(黒い幕)、その上に次の図解を出す(るーいの「寄り道」の話。表の中の1つをくわしく話すとき)
# 戻す … 「暗く」の幕と、そのあとに出した図解を消して、元の画面に戻す。「戻す」がないときは幕が自動で濃くなる(次の図に移るとき)
# グラフ … 値=10,30,80,40 の線を、左から右へ描いていく(るーいのグラフ。幅=・高さ= は画面の%、軸 で左と下に白い軸)
# 時計 … 自分で描く時計の文字盤(目盛り=12/10/24 で数字の数、時刻=8:00 で針。10進法の時計は1時間=100分で針を置く)
# 玉   … 光る玉(星・惑星・太陽・月。色=で色。るーいの「白色矮星」「中性子星」の玉)
# 棒人間 … 自分で描く白い棒人間(るーいの棒人間)。ポーズ・顔・向き・マークを書ける。動く=横%,縦% で歩いて(走って)動く
KINDS = TEXT_KINDS + ("絵", "写真", "矢印", "枠", "丸", "線", "棒", "円グラフ", "グラフ", "時計", "玉", "棒人間", "水そう", "湖", "消す", "薄く", "暗く", "戻す")
POSES = ("立つ", "歩く", "走る", "座る", "寝る", "喜ぶ", "驚く", "困る", "怒る", "考える", "指す", "疲れる", "倒れる",
         "浮く", "新聞を読む", "うつ伏せ", "沈む", "縛られる", "飛び込む", "顔をつける", "水をかける", "なめる", "ひらめく",
         "運ぶ", "ひげそり", "湯船", "落ちる", "得意げ", "泣く")
PROPS = ("新聞", "本", "スマホ", "コップ", "カミソリ", "袋", "荷物", "縄", "水しぶき")
FACES = ("ふつう", "笑う", "大笑い", "気持ちいい", "驚く", "困る", "焦る", "泣く", "怒る", "苦い", "痛い", "得意", "考える", "寝る")
BACKGROUND_PREFIX = "図解の背景"
UNDERLAY_PREFIX = "下地"


def is_background(ja: str) -> bool:
    return ja.replace(" ", "").startswith(BACKGROUND_PREFIX)


def is_underlay(ja: str) -> bool:
    """「下地 牛 牧場」: 図解の下に敷く写真。保存するときに灰色っぽく薄めて、ざらつきを足す(参考の動画のように、色を少し残してコントラストを下げる)。"""
    return ja.strip().startswith(UNDERLAY_PREFIX)


def _color(name: str) -> str:
    if name not in COLORS:
        raise ValueError(f"色「{name}」が分かりません(使える色: {' '.join(COLORS)})")
    return name


def _option(token: str, spec: dict) -> bool:
    """token が位置・大きさ・色などの指定なら spec に入れて True。"""
    if token in POSITIONS:
        spec["pos"] = list(POSITIONS[token])
        spec["posSet"] = True
    elif token in SIZES:
        spec["size"] = token
    elif token in COLORS:
        spec["color"] = token
    elif token in ("左揃え", "右揃え"):
        spec["align"] = "left" if token == "左揃え" else "right"
    elif token in ("縦", "横"):
        spec["vertical"] = token == "縦"
    elif token in POSES:
        spec["pose"] = token
    elif m := re.fullmatch(r"だれ[=＝](霊夢|魔理沙)", token):
        spec["who"] = m.group(1)
    elif m := re.fullmatch(r"向き[=＝](左|右)", token):
        spec["facing"] = m.group(1)
    elif m := re.fullmatch(r"顔[=＝](\S+)", token):
        if m.group(1) not in FACES:
            return False
        spec["face"] = m.group(1)
    elif m := re.fullmatch(r"マーク[=＝](汗|怒|電球|！|？|!|\?)", token):
        spec["mark"] = {"!": "！", "?": "？"}.get(m.group(1), m.group(1))
    elif m := re.fullmatch(r"動く[=＝](\d+(?:\.\d+)?)[,，、](\d+(?:\.\d+)?)", token):
        spec["move"] = [float(m.group(1)), float(m.group(2))]
    elif m := re.fullmatch(r"秒[=＝](\d+(?:\.\d+)?)", token):
        spec["moveSec"] = float(m.group(1))
    elif m := re.fullmatch(r"持つ[=＝](\S+)", token):
        if m.group(1) not in PROPS:
            return False
        spec["hold"] = m.group(1)
    elif m := re.fullmatch(r"(頭|首|腰|手|足)[=＝](-?[\d.]+[,，]-?[\d.]+(?:/-?[\d.]+[,，]-?[\d.]+)*)", token):
        # 棒人間の体の点(高さの%。横は体の真ん中が0・前が+、縦はてっぺんが0・足が98)
        pts = [[float(v) for v in re.split("[,，]", q)] for q in m.group(2).split("/")]
        key = {"頭": "head", "首": "neck", "腰": "hip", "手": "hands", "足": "feet"}[m.group(1)]
        if len(pts) != (2 if key in ("hands", "feet") else 1):
            return False
        spec.setdefault("joints", {})[key] = pts if key in ("hands", "feet") else pts[0]
    elif token == "キラキラ":
        spec["sparkle"] = True
    elif token == "半透明":
        spec["faint"] = True
    elif token == "太":
        spec["fat"] = True
    elif token == "細":
        spec["fine"] = True
    elif token == "点線":
        spec["dotted"] = True
    elif m := re.fullmatch(r"(太さ|曲げ)[=＝](-?\d+(?:\.\d+)?)", token):
        spec["thick" if m.group(1) == "太さ" else "bend"] = float(m.group(2))
    elif token == "軸":
        spec["axis"] = True
    elif token == "題":
        spec["title"] = True
    elif token == "衝撃":
        spec["shock"] = True
    elif token == "揺れ":
        spec["shake"] = True
    elif m := re.fullmatch(r"開く[=＝](\d+)", token):
        spec["reveal"] = int(m.group(1))
    elif m := re.fullmatch(r"位置[=＝](\d+(?:\.\d+)?)[,，、](\d+(?:\.\d+)?)", token):
        spec["pos"] = [float(m.group(1)), float(m.group(2))]
        spec["posSet"] = True
    elif m := re.fullmatch(r"箱[=＝](札|白札)", token):
        spec["box"] = m.group(1)
    elif m := re.fullmatch(r"(箱|光|色|強調|丸|泡)[=＝](\S+)", token):
        spec[{"箱": "box", "光": "glow", "色": "tint", "強調": "emph", "丸": "disc", "泡": "bubble"}[m.group(1)]] = _color(m.group(2))
    elif m := re.fullmatch(r"先[=＝](\d+(?:\.\d+)?)[,，、](\d+(?:\.\d+)?)", token):
        spec["to"] = [float(m.group(1)), float(m.group(2))]
    elif m := re.fullmatch(r"(割合|値)[=＝](-?[\d.,，、*-]+)", token):
        vals = []
        for v in re.split(r"[,，、]", m.group(2)):
            if not v:
                continue
            num, _, n = v.partition("*")
            vals += [float(num)] * (int(n) if n else 1)
        spec["values"] = vals
    elif m := re.fullmatch(r"色分け[=＝](\S+)", token):
        # 「黄*12,紺*12」のように「*数」で同じ色をくり返せる(24等分の円など)
        cols = []
        for c in re.split(r"[,，、]", m.group(1)):
            if not c:
                continue
            name, _, n = c.partition("*")
            cols += [_color(name)] * (int(n) if n else 1)
        spec["colors"] = cols
    elif m := re.fullmatch(r"目盛り[=＝](\d+)", token):
        spec["ticks"] = int(m.group(1))
    elif m := re.fullmatch(r"時刻[=＝](\d+)[:：](\d+)", token):
        spec["time"] = [int(m.group(1)), int(m.group(2))]
    elif m := re.fullmatch(r"(水位|塩)[=＝](\d+(?:\.\d+)?)", token):
        spec["level" if m.group(1) == "水位" else "salt"] = float(m.group(2))
    elif token == "出口":
        spec["outlet"] = True
    elif m := re.fullmatch(r"しっぽ[=＝](上|下|左|右|なし)", token):
        spec["tail"] = m.group(1)
    elif m := re.fullmatch(r"(幅|高さ|長さ)[=＝](\d+(?:\.\d+)?)", token):
        spec[{"幅": "w", "高さ": "h", "長さ": "len"}[m.group(1)]] = float(m.group(2))
    elif m := re.fullmatch(r"回転[=＝](-?\d+(?:\.\d+)?)", token):
        spec["rot"] = float(m.group(1))
    else:
        return False
    return True


def parse_overlay(at: int, body: str) -> dict:
    """「~行: 」の後ろを読む。絵なら "words"(検索ワードと「|名前」)が入る。"""
    raw = body.strip()
    text, has_at, trigger = raw.rpartition("@") if "@" in raw else (raw, "", "")
    text = text.strip()
    spec: dict = {"at": at, "pos": list(POSITIONS["中央"]), "size": "中", "color": "", "trigger": None}
    if has_at:
        spec["trigger"] = "/".join(t.strip() for t in trigger.split("/") if t.strip()) or "-"
    kind = next((k for k in sorted(KINDS, key=len, reverse=True) if text.startswith(k)), None)
    if not kind:
        raise ValueError(f"「~{at}:」の種類が分かりません({'・'.join(KINDS)} のどれかで始める): {raw!r}")
    spec["kind"] = kind
    rest = text[len(kind):].strip()
    if kind in TEXT_KINDS:
        # 「」の中の『』はそのまま(いちばん後ろの」までが文字)
        m = re.match(r"「(.*)」(.*)$", rest) or re.match(r"『(.*)』(.*)$", rest)
        if not m or not m.group(1):
            raise ValueError(f"「~{at}: {kind}」は {kind}「〜」 の形で書いてください: {raw!r}")
        spec["text"] = m.group(1).replace("\\n", "\n")
        rest = m.group(2)
        if kind == "注":
            spec.update(pos=[82, 67], align="right", size="小")
        elif kind == "見出し":
            spec["pos"] = [50, 0]
        elif kind == "吹き出し":
            spec["tail"] = "上"
        elif kind == "印":
            spec.update(pos=list(BADGE_POS), size="小", box="札", align="right")
    elif kind == "写真":
        # 区切りの写真を、カードにして左(か右)に置く。後ろは同じ写真をぼかして薄めたものになる
        spec["pos"] = list(POSITIONS["左"])
    if kind == "矢印":
        m = re.match(rf"([✕×xX○〇]?)\s*([{ARROWS}])(.*)$", rest)
        if not m:
            raise ValueError(f"「~{at}: 矢印」の向き(→ ← ↑ ↓ ↔ ↷ など)がありません: {raw!r}")
        spec["mark"] = {"×": "✕", "x": "✕", "X": "✕", "〇": "○"}.get(m.group(1), m.group(1))
        spec["dir"] = m.group(2)
        rest = m.group(3)
        below = re.search(r"下「([^」]*)」", rest)
        if below:
            spec["label2"] = below.group(1)
            rest = rest[:below.start()] + rest[below.end():]
        label = re.search(r"「(.*)」", rest)
        if label:
            spec["label"] = label.group(1).replace("\\n", "\n")
            rest = rest[:label.start()] + rest[label.end():]
    if kind in ("薄く", "消す"):
        # 「薄く」だけなら見出しのほかを全部、「薄く「炭水化物」「脂質」」ならその文字の入った図解だけ薄くする(「消す「敏感」」も同じ)
        spec["match"] = [t.replace("\\n", "\n") for t in re.findall(r"「(.*?)」", rest)]
        rest = re.sub(r"「.*?」", " ", rest)
    tokens = rest.split()
    if kind in ("消す", "薄く"):
        # 「消す」だけなら見出しのほかを全部、「消す 吹き出し 矢印」ならその種類だけ消す
        # 「消す 全部」は見出し(題)も消す
        spec["targets"] = [t for t in tokens if t in KINDS or t == "全部"]
        tokens = [t for t in tokens if t not in spec["targets"]]
    opts: list[str] = []
    while tokens and _option(tokens[-1], spec):
        opts.insert(0, tokens.pop())
    spec["opts"] = " ".join(opts)
    if kind == "絵":
        if not tokens:
            raise ValueError(f"「~{at}: 絵」に検索ワードがありません: {raw!r}")
        spec["words"] = " ".join(tokens)
    elif tokens:
        raise ValueError(f"「~{at}: {kind}」の「{' '.join(tokens)}」が分かりません(位置・大きさ・色などを書く): {raw!r}")
    if kind == "引き出し" and "to" not in spec:
        raise ValueError(f"「~{at}: 引き出し」は 先=横%,縦% (線の先の点の位置)を書いてください: {raw!r}")
    if kind == "グラフ" and len(spec.get("values") or []) < 2:
        raise ValueError(f"「~{at}: グラフ」は 値=0,30,80,20 のように2つ以上書いてください: {raw!r}")
    if kind == "円グラフ" and not spec.get("values"):
        raise ValueError(f"「~{at}: 円グラフ」は 割合=30,70 のように書いてください: {raw!r}")
    if kind in TEXT_KINDS:
        src = f"{kind}「{spec['text']}」 {spec['opts']}"
    elif kind == "矢印":
        src = f"矢印 {spec['mark']}{spec['dir']} " + (f"「{spec['label']}」 " if spec.get("label") else "") + (f"下「{spec['label2']}」 " if spec.get("label2") else "") + spec["opts"]
    elif kind in ("消す", "薄く"):
        src = " ".join([kind] + spec["targets"] + [f"「{t}」" for t in spec.get("match", [])])
    elif kind in ("暗く", "戻す"):
        src = kind
    else:
        src = f"{kind} {spec['opts']}"
    spec["src"] = src.strip().replace("\n", "\\n")
    if spec.get("title") and not spec.get("posSet"):
        spec["pos"] = list(TITLE_POS)
    if spec.get("shock"):
        if not spec.get("posSet"):
            spec["pos"] = list(SHOCK_POS)
        if spec["size"] == "中":
            spec["size"] = "特大"
    if spec.get("reveal") is not None:
        if kind not in ("文字", "吹き出し"):
            raise ValueError(f"「開く=」は 文字・吹き出し に書いてください: {raw!r}")
        if spec["reveal"] <= at:
            raise ValueError(f"「開く={spec['reveal']}」は、出す行({at}行目)より後ろの行にしてください: {raw!r}")
    spec.pop("posSet", None)
    if kind == "写真" and spec["pos"] in ([26, 42], [74, 42]):
        # 写真のカードは、下のすみの霊夢・魔理沙にかからないよう、少し内側・上に置く
        spec["pos"] = [30, 38] if spec["pos"][0] < 50 else [70, 38]
    return spec


def overlay_text(table_text: str) -> str:
    """区切り表の図解に出てくる文字(HTMLに入れる字体を、使う文字だけにするため)。"""
    return "".join(re.findall(r"「(.*)」", "\n".join(l for l in table_text.splitlines() if l.strip()[:1] in "~～〜")))


# ---------- 図解の背景を作る ----------

BG_SIZE = (1920, 1080)  # 図解の回は、画面全体に下地を敷く(2026-12-12)


def make_background(kind: str):
    import numpy as np
    from PIL import Image, ImageFilter

    w, h = BG_SIZE
    rng = np.random.default_rng(7)

    def noise(scale: float, sigma: float) -> "np.ndarray":
        small = rng.random((int(h / scale) + 2, int(w / scale) + 2))
        img = Image.fromarray((small * 255).astype("uint8")).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(sigma))
        return np.asarray(img, dtype="float32") / 255.0

    yy, xx = np.mgrid[0:h, 0:w]
    vignette = 1 - 0.55 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) ** 1.4
    vignette = np.clip(vignette, 0, 1)[..., None]
    if kind in ("古紙", "羊皮紙", "紙"):
        base = np.array([122, 106, 78], dtype="float32")  # るーいの章の始まりの、くすんだ茶色の紙(2026年12月18日)
        n = 0.55 * noise(40, 6) + 0.3 * noise(8, 1.5) + 0.15 * rng.random((h, w)).astype("float32")
        img = base * (0.82 + 0.3 * n[..., None])
        img = img * (0.62 + 0.38 * vignette)
    elif kind in ("灰", "グレー", "コンクリート"):
        # デルタのゆっくり科学 のような、青みのある灰色のざらついた壁
        base = np.array([132, 146, 146], dtype="float32")
        n = 0.5 * noise(90, 18) + 0.3 * noise(14, 2) + 0.2 * rng.random((h, w)).astype("float32")
        img = base * (0.72 + 0.45 * n[..., None])
        img = img * (0.7 + 0.3 * vignette)
    elif kind == "宇宙":
        base = np.array([8, 10, 28], dtype="float32")
        neb = noise(120, 20)
        img = base + np.stack([neb * 40, neb * 18, neb * 70], -1)
        stars = rng.random((h, w)) > 0.9985
        img[stars] = 255
        img = img * (0.7 + 0.3 * vignette)
    elif kind == "黒板":
        base = np.array([38, 70, 52], dtype="float32")
        img = base * (0.85 + 0.3 * noise(30, 8)[..., None]) * (0.7 + 0.3 * vignette)
    elif kind in ("紺", "暗い"):
        base = np.array([16, 26, 58], dtype="float32")
        img = base * (0.85 + 0.3 * noise(60, 12)[..., None]) * (0.75 + 0.25 * vignette)
    elif kind in ("白", "明るい"):
        base = np.array([238, 236, 230], dtype="float32")
        img = base * (0.95 + 0.06 * noise(30, 6)[..., None])
    else:
        raise ValueError(f"図解の背景「{kind}」は作れません(灰・古紙・宇宙・黒板・紺・白)")
    return Image.fromarray(np.clip(img, 0, 255).astype("uint8"), "RGB")


def mute_photo(img, target: float = 85.0):
    """図解の下に敷く写真(「下地 〇〇」)を、るーいのゆっくり科学のように暗くして少しぼかす。
    ユーザーの希望(2026年12月18日、るーいの5本を見て「背景は画面の作りを適用する(大きさは今の枠のまま)」「全部るーい風にして」)。
    るーいの背景は、章の話に合う写真の色を残したまま、明るさを255のうち40〜70くらいまで落とし、少しぼかしたもの(白い文字が
    どこに置いても読める)。
    2026年12月30日、るーい30本・デルタ102本の396コマを測ったら、背景の明るさは真ん中の値で110〜119あり、前の42は暗すぎた
    (白い文字は黒いふちが付くので85でも読める)。何の写真か分かるくらいのぼかしにする。ざらつき・コントラストを下げる加工はしない。画像は 1920×1080 にまん中で切り取る
    (画像リストが下地の枠 1498×775 に切り取って置く)。"""
    import numpy as np
    from PIL import Image, ImageEnhance, ImageFilter, ImageOps

    w, h = BG_SIZE
    img = ImageOps.fit(img.convert("RGB"), (w, h), Image.LANCZOS)
    sat = np.asarray(img.convert("HSV"), dtype="float32")[..., 1].mean() / 255
    if sat > 0.55:  # 色の強すぎる写真だけ少し落とす(るーいの背景は色が残っている)
        img = ImageEnhance.Color(img).enhance(0.55 / sat)
    img = img.filter(ImageFilter.GaussianBlur(7))
    arr = np.asarray(img, dtype="float32")
    lum = arr @ np.array([0.299, 0.587, 0.114], dtype="float32")
    arr = arr * float(np.clip(target / max(float(lum.mean()), 1), 0.25, 1.6))  # 平均の明るさを target くらいに
    hi = float(np.percentile(lum, 98)) * float(np.clip(target / max(float(lum.mean()), 1), 0.25, 1.6))
    if hi > 150:  # 明るい空・光の所だけ残っていると白い文字が読めないので、明るい所を抑える
        arr = np.where(arr > 130, 130 + (arr - 130) * 0.3, arr)
    arr = arr * 0.75 + min(target, 90.0) * 0.25  # 真っ黒につぶれる所をなくす(参考の背景はコントラストが弱い)
    yy, xx = np.mgrid[0:h, 0:w]
    vignette = np.clip(1 - 0.35 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2), 0, 1)[..., None]
    arr = arr * (0.75 + 0.25 * vignette)
    return Image.fromarray(np.clip(arr, 0, 255).astype("uint8"), "RGB")


def cmd_backgrounds(table: Path, work: Path) -> int:
    from .auto_images import numbered_keywords, safe_name

    out = work / "選んだ画像"
    out.mkdir(parents=True, exist_ok=True)
    made = 0
    for row in numbered_keywords(table.read_text(encoding="utf-8")):
        if not is_background(row["ja"]):
            continue
        kind = row["ja"].replace(" ", "")[len(BACKGROUND_PREFIX):] or "灰"
        path = out / f"{row['no']:03d}_{safe_name(row['ja'])}.png"
        for old in out.glob(f"{row['no']:03d}_*"):
            old.unlink()
        make_background(kind).save(path)
        made += 1
        print(f"{row['no']:03d} 図解の背景({kind})を作りました")
    print(f"図解の背景を {made} 枚作りました: {out}")
    return 0


# ---------- 絵(アイコン)を背景の上で見えるようにする ----------

PIC_SIZE = {"巨大": (0.5, 0.5), "特大": (0.34, 0.26), "大": (0.22, 0.17), "中": (0.15, 0.12), "小": (0.11, 0.09), "極小": (0.08, 0.065)}  # 画像リストの ZK_PIC と同じ(高さ・横幅)


def _luma(rgb):
    return rgb[..., 0] * 0.299 + rgb[..., 1] * 0.587 + rgb[..., 2] * 0.114


def readable_icon(icon, base, pos, size: str, flat: bool = False):
    """icon(RGBA)を、base(下に敷く画像。なければ None)の pos(%)の所に重ねても見えるように直す。(直した画像, 説明) を返す。"""
    import numpy as np
    from PIL import Image, ImageFilter

    icon = icon.convert("RGBA")
    a = np.asarray(icon, dtype="float32")
    alpha = a[..., 3] / 255.0
    if alpha.sum() < 1:
        return icon, ""
    rgb = a[..., :3]
    lum = _luma(rgb)
    icon_lum = float((lum * alpha).sum() / alpha.sum())
    bg_lum = 128.0
    if base is not None:
        b = np.asarray(base.convert("RGB"), dtype="float32")
        bh, bw = b.shape[:2]
        # 画像の枠(BG_SIZE の形)に収めたときの場所。下に敷く画像は枠に contain で入る
        fh, fw = PIC_SIZE.get(size, PIC_SIZE["中"])
        cx, cy, hw, hh = pos[0] / 100 * bw, pos[1] / 100 * bh, fw * bw / 2, fh * bh / 2
        x0, x1 = int(max(0, cx - hw)), int(min(bw, cx + hw))
        y0, y1 = int(max(0, cy - hh)), int(min(bh, cy + hh))
        if x1 > x0 and y1 > y0:
            bg_lum = float(_luma(b[y0:y1, x0:x1]).mean())
    sat = rgb.max(-1) - rgb.min(-1)
    gray = sat < 60  # 色の付いていない所(黒・白・灰)
    note = []
    # 2026年12月12日(参考の動画は、中くらいの明るさの写真の上でも黒いシルエットのまま白い光のふち): 黒→白は、とても暗い所だけ
    # flat: 色の付いた平らなイラスト(fluent)と自作の絵。白黒を入れかえると髪や服が白くなって別人に見えるので、そのまま使う(2026年12月22日、筋肉痛の回)
    if flat:
        pass
    elif icon_lum < 110 and bg_lum < 70:
        rgb = np.where(gray[..., None], 255 - rgb, rgb)
        note.append("黒→白")
    elif icon_lum > 160 and bg_lum > 150:
        rgb = np.where(gray[..., None], 255 - rgb, rgb)
        note.append("白→黒")
    out_lum = float((_luma(rgb) * alpha).sum() / alpha.sum())
    edge = (20, 20, 20) if out_lum > 128 else (255, 255, 255)
    img = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a[..., 3]]).astype("uint8"), "RGBA")
    # ふち・光は画像リストが描く(黒いシルエットには、参考の動画のようなやわらかい白い光。2026-12-12)
    note.append("そのまま" if len(note) == 0 else "")
    return img, "・".join(n for n in note if n) + f"(アイコンの明るさ{icon_lum:.0f}、背景{bg_lum:.0f})"


def cmd_icon_colors(table: Path, work: Path) -> int:
    from PIL import Image

    from .auto_images import is_drawn, is_photo_card, numbered_keywords
    from .html_sheet import parse_scene_table

    folder = work / "選んだ画像"
    backup = work / "絵の色前"
    files = {int(p.name[:3]): p for p in folder.glob("[0-9][0-9][0-9]_*") if p.name[:3].isdigit()}
    rows = numbered_keywords(table.read_text(encoding="utf-8"))
    flat = {r["no"] for r in rows if is_drawn(r)}
    photos = {r["no"] for r in rows if is_photo_card(r)}  # 写真のカードは色を変えない(2026年12月26日、ライオンの写真の色が反転していた)
    no, fixed = 0, 0
    for seg in parse_scene_table(table.read_text(encoding="utf-8")):
        nos = []
        for ov in seg["overlay"]:
            no += 1
            nos.append((no, ov))
        base_no = next((n for n, ov in nos if not ov), None)
        base = None
        if base_no in files:
            base = Image.open(files[base_no])
            base.load()
        for n, ov in nos:
            if not ov or n not in files or n in photos:
                continue
            path = files[n]
            backup.mkdir(parents=True, exist_ok=True)
            src = backup / path.name
            if not src.exists():
                src.write_bytes(path.read_bytes())
            icon = Image.open(src)
            icon.load()
            out, note = readable_icon(icon, base, ov.get("pos", [50, 50]), ov.get("size", "中"), flat=n in flat)
            out_path = path.with_suffix(".png")
            out.save(out_path)
            if out_path != path:
                path.unlink()
            fixed += 1
            print(f"{n:03d} {note}")
    print(f"絵を {fixed} 枚直しました(直す前: {backup})")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="図解の背景を作る・絵を見やすくする")
    sub = parser.add_subparsers(dest="cmd", required=True)
    bg = sub.add_parser("背景", help="区切り表の「図解の背景 〇〇」の番号に、背景の画像を作る")
    bg.add_argument("table", type=Path)
    bg.add_argument("work", type=Path)
    ic = sub.add_parser("絵の色", help="図解の絵を、下に敷く画像の上で見えるように(暗い所の黒いアイコンは白に)し、ふちを付ける")
    ic.add_argument("table", type=Path)
    ic.add_argument("work", type=Path)
    args = parser.parse_args(argv)
    if args.cmd == "絵の色":
        return cmd_icon_colors(args.table, args.work)
    return cmd_backgrounds(args.table, args.work)


if __name__ == "__main__":
    raise SystemExit(main())
