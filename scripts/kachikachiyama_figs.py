"""かちかち山の図解3枚。本物の昔の絵本の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/kachikachiyama_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには shiru.jpg(1886年の本: 狸が汁をすすめる) fune.jpg(1881年の本: 泥の船) tsurusu.jpg(江戸の赤本: つるされた狸)
usagi.jpg(1881年の本: 立つうさぎと狸) hanasu.jpg(1886年の本: うさぎと話す狸) hi.jpg(同: 背中の火) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, RED, W, Page


def two_stories(p: Page):
    p.text((W / 2, 150), "もともと、別々の話", 130)
    w, h, y = 780, 790, 400
    for x, name, head, c in ((210, "shiru", "狸が人間に勝つ話", (.5, .42)), (1390, "fune", "うさぎが狸に勝つ話", (.5, .0))):
        p.text((x + w / 2, 330), head, 100)
        p.pic(name, x, y, w, h, c)
    p.d.line([W / 2, 300, W / 2, 1190], fill=GRAY, width=4)
    p.text((W / 2, 1330), "敵討ちで、ひとつにくっついた", 116, RED)


def lighter_crime(p: Page):
    p.text((W / 2, 150), "やさしくした絵本", 130)
    w, h, y = 940, 700, 400
    for x, name, head, label, c, faded in ((130, "shiru", "狸の罪", "汁の話は消えて、けがだけに", (.5, .3), True),
                                           (1310, "hi", "うさぎの罰", "火、とうがらし、泥の船", (.5, .5), False)):
        p.text((x + w / 2, 330), head, 104)
        p.pic(name, x, y, w, h, c, faded=faded)
        p.text((x + w / 2, y + h + 85), label, 80)
    p.d.line([W / 2, 300, W / 2, 1220], fill=GRAY, width=4)
    p.text((W / 2, 1350), "罪だけ軽くして、罰はそのまま", 116, RED)


def core_changed(p: Page):
    p.text((W / 2, 150), "話の芯が、変わっていった", 130)
    w, h, y = 640, 720, 410
    xs = [80, 870, 1660]
    for x, name, head, l1, l2, c in ((xs[0], "tsurusu", "いちばん古い本", "食べるか", "食べられるか", (.5, 1)),
                                     (xs[1], "usagi", "敵討ちの話", "悪い狸と", "正しいうさぎ", (.4, .05)),
                                     (xs[2], "hanasu", "今の絵本", "いたずら狸が", "反省する", (.5, .25))):
        p.text((x + w / 2, 325), head, 86, RED)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 95), l1, 88)
        p.text((x + w / 2, y + h + 210), l2, 88)
    for x in (725, 1515):
        p.arrow(x + 5, x + 140, y + h / 2)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((33, "図_2つの話が1つに", two_stories), (58, "図_罪だけ軽く", lighter_crime), (72, "図_話の芯", core_changed)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
