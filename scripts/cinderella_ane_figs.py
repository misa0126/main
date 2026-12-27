"""シンデレラの姉の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/cinderella_ane_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには kutsu.jpg(オフターディンガー: 靴をためす) naifu.jpg(17世紀の静物画のナイフ) uma.jpg(フォーゲル: 馬に乗せる王子)
kao.jpg(デュラック: 踊る2人) hirou.jpg(クルックシャンク: 靴を拾う王子) yasashii.jpg(姉たちとシンデレラ) haha.jpg(母と娘)
hato.jpg(クレイン: 鳩の飾り絵) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, RED, W, Page


def in_the_room(p: Page):
    p.text((W / 2, 140), "部屋の中で起きたこと", 122)
    w, h, y = 620, 740, 280
    xs = (90, 880, 1670)
    for x, name, label, c in zip(xs, ("kutsu", "naifu", "uma"), ("靴が入らない", "母のナイフ", "花嫁として馬へ"), ((.6, .5), (.75, 1), (.5, .3))):
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 92), label, 86)
    for x in (740, 1530):
        p.arrow(x, x + 110, y + h / 2)
    p.text((W / 2, 1345), "『もう自分の足で歩くことはないのだから』", 100, RED)


def only_the_shoe(p: Page):
    p.text((W / 2, 140), "王子が花嫁を決めた物", 122)
    w, h, y = 960, 700, 380
    p.text((120 + w / 2, 300), "三日も踊った顔", 96, GRAY)
    p.pic("kao", 120, y, w, h, (.5, .45), faded=True)
    p.text((120 + w / 2, y + h + 92), "見ていない", 92, GRAY)
    p.text((1300 + w / 2, 300), "靴に合う足", 96)
    p.pic("hirou", 1300, y, w, h, (.05, .5))
    p.text((1300 + w / 2, y + h + 92), "見たのは、これだけ", 92)
    p.d.line([W / 2, 250, W / 2, 1220], fill=GRAY, width=4)
    p.text((W / 2, 1365), "だから姉は、足のほうを変えた", 108, RED)


def removed_and_added(p: Page):
    p.text((W / 2, 120), "二冊目で変わった所", 116)
    w, h, y = 640, 620, 400
    p.text((790, 270), "消えた所", 100, GRAY)
    for x, name, label, c in ((100, "yasashii", "下の姉の優しいひと言", (.25, .5)), (840, "haha", "母の長いセリフ", (.5, .3))):
        p.pic(name, x, y, w, h, c, faded=True)
        p.text((x + w / 2, y + h + 80), label, 62, GRAY)
    p.d.line([1560, 230, 1560, 1160], fill=GRAY, width=4)
    p.text((1950, 270), "足された所", 100)
    p.pic("hato", 1630, y, w, h, (.6, .5))
    p.text((1950, y + h + 80), "鳩が目をつつく罰", 72)
    p.text((W / 2, 1335), "姉たちは、ただの悪い人になった", 108, RED)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((25, "図_部屋の中", in_the_room), (33, "図_靴だけを見る", only_the_shoe), (59, "図_消えた物と足された物", removed_and_added)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
