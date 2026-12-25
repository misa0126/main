"""白雪姫の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/shirayukihime_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには negai.jpg(窓辺で縫うお后) kagami.jpg(鏡の前のお后) mori.jpg(森の白雪姫) hitsugi.jpg(ガラスの棺) chichi.jpg(娘を悲しむ王) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, RED, W, Page


def same_person(p: Page):
    p.text((W / 2, 150), "1812年の、最初の本", 130)
    w, h, y = 940, 800, 290
    for x, name, label in ((150, "negai", "娘がほしいと願った母"), (1290, "kagami", "鏡の前のお后")):
        p.pic(name, x, y, w, h, C[name])
        p.text((x + w / 2, y + h + 95), label, 88)
    for dy in (-24, 24):
        p.d.line([W / 2 - 58, y + h / 2 + dy, W / 2 + 58, y + h / 2 + dy], fill=RED, width=16)
    p.text((W / 2, 1370), "同じ人", 120, RED)


def father_saved(p: Page):
    p.text((W / 2, 150), "1810年の、手書きの原稿", 130)
    w, h, y = 640, 800, 290
    for x, name, label in ((80, "mori", "母が森に捨てる"), (870, "hitsugi", "棺の中で眠る"), (1660, "chichi", "父が見つける")):
        p.pic(name, x, y, w, h, C[name])
        p.text((x + w / 2, y + h + 95), label, 80)
    for x in (742, 1532):
        p.arrow(x, x + 106, y + h / 2)
    p.text((W / 2, 1370), "助けたのは、父親", 120, RED)


def two_sentences(p: Page):
    p.text((W / 2, 130), "1819年に足された、2つの文", 118)
    p.text((W / 2, 300), "『子どもが生まれると、お后は死んでしまった』", 88, RED)
    p.text((W / 2, 430), "『1年たって、王は別の妻をもらった』", 88, RED)
    w, h, y = 900, 730, 560
    for x, name, label, faded in ((150, "negai", "実の母", True), (1330, "kagami", "継母", False)):
        p.pic(name, x, y, w, h, C[name], faded=faded)
        p.text((x + w / 2, y + h + 100), label, 100)
    p.d.line([W / 2, y, W / 2, 1450], fill=GRAY, width=4)


C = {"negai": (.5, .3), "kagami": (.5, .3), "mori": (.4, .4), "hitsugi": (.6, .4), "chichi": (.5, .4)}


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((9, "図_同じ人", same_person), (31, "図_助けた人", father_saved), (51, "図_足した2つの文", two_sentences)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
