"""パンドラの箱(No.16)の図解2枚。昔の絵と甕の写真を並べて、しっぽり明朝の極太で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/pandora_hako_figs.py <絵のフォルダ> <フォント> <選んだ画像>
絵のフォルダには kame_e.jpg(ボナゾーネの版画) kibou.jpg(ラッカムの希望) kame1.jpg kame2.jpg(甕の写真)を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, RED, W, Page


def where_is_hope(p: Page):
    p.text((W / 2, 145), "希望は、どこにいた？", 130)
    w, h, y = 860, 760, 400
    for x, name, head, label, color, c in (
            (170, "kame_e", "いちばん古い詩", "甕の中", RED, (.6, 1)),
            (1350, "kibou", "子どもの本", "箱の外", "#1c1a17", (.5, .3))):
        p.text((x + w / 2, 320), head, 92)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 140), label, 150, color)
    p.d.line([W / 2, 290, W / 2, 1390], fill=GRAY, width=4)


def two_jars(p: Page):
    p.text((W / 2, 145), "甕の中身が、入れかわった？", 130)
    w, h, y = 640, 760, 400
    for x, name, head, label, c in (
            (330, "kame1", "もっと前の話", "良い物の甕", (.5, .5)),
            (1410, "kame2", "ヘシオドスの詩", "災いの甕", (.5, .5))):
        p.text((x + w / 2, 320), head, 92)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 95), label, 110)
    p.arrow(1080, 1300, y + h / 2)
    p.text((W / 2, 1400), "希望だけが、取り残された", 100, RED)


if __name__ == "__main__":
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((44, "図_希望の居場所", where_is_hope), (68, "図_2つの甕", two_jars)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")
