"""かぐや姫の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/kaguyahime_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには take.jpg(竹を見つけるおじいさん。明治のちりめん本) hime.jpg(泣く姫。同じ本) tenjin.jpg(天人と車。絵巻)
ie.jpg(おじいさんの家。絵巻) kyokasho.jpg(昭和の小学国語読本 巻四の挿絵) emaki.jpg(別れの場面。絵巻) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, INK, RED, W, Page


def pair(p: Page, title, left, right, bottom, h=560):
    p.text((W / 2, 140), title, 126)
    w, y = 960, 390
    for x, (name, head, lines, c) in ((120, left), (1300, right)):
        p.text((x + w / 2, 310), head, 96)
        p.pic(name, x, y, w, h, c)
        for i, s in enumerate(lines):
            p.text((x + w / 2, y + h + 90 + i * 112), s, 84 if len(s) < 11 else 74, INK)
    p.d.line([W / 2, 270, W / 2, 1230], fill=GRAY, width=4)
    p.text((W / 2, 1375), bottom, 112, RED)


def two_reasons(p):
    pair(p, "月の王が言った、2つのわけ", ("take", "おじいさん", ("わずかな善いこと", "→ 黄金がとどく"), (.5, .55)),
         ("hime", "かぐや姫", ("月でつくった罪", "→ 地上に落とされる"), (.5, .5)), "罰には、期限があった")


def moon_and_earth(p):
    pair(p, "月の都と、地上", ("tenjin", "月の都", ("年を取らない", "悩むこともない"), (.5, .5)),
         ("ie", "地上", ("年を取り、悩む", "大事な人と別れる"), (.3, .5)), "罰の場所が、家になった")


def farewell_words(p):
    pair(p, "別れぎわの、かぐや姫", ("kyokasho", "昭和の教科書", ("『ご恩は、けっして", "忘れません』"), (.3, .5)),
         ("emaki", "『竹取物語』", ("悲しいと思う心も、", "消えてしまった"), (.6, .5)), "忘れると知って、手紙を書いた")


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((30, "図_黄金と姫", two_reasons), (39, "図_月にない物", moon_and_earth), (54, "図_別れの言葉", farewell_words)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
