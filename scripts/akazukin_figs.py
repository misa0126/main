"""赤ずきんの図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/akazukin_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには mura.jpg(農家の夜の版画) kyutei.jpg(17世紀の紳士と貴婦人の絵) haha.jpg(送り出す母親) hana.jpg(花をつむ赤ずきん)
beddo.jpg(ドレ: ベッドのオオカミ) sumomo.jpg(スモモの木) ryoshi.jpg(猟師と赤ずきんの食卓) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, RED, W, Page


def two_listeners(p: Page):
    p.text((W / 2, 150), "だれに聞かせる話か", 130)
    w, h, y = 960, 720, 420
    for x, name, head, label, c in ((120, "mura", "村の娘", "逃げる知恵", (.5, .5)), (1300, "kyutei", "宮廷の娘", "甘い言葉への警告", (.5, .35))):
        p.text((x + w / 2, 330), head, 100)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 110), label, 104, RED)
    p.d.line([W / 2, 290, W / 2, 1310], fill=GRAY, width=4)


def mothers_warning(p: Page):
    p.text((W / 2, 150), "出かける前の、母親の注意", 126)
    w, h, y = 900, 700, 420
    for x, name, head, label, c in ((150, "haha", "ペローの母親", "何も言わない", (.5, .12)), (1330, "hana", "グリムの母親", "『道からそれてはいけません』", (.5, .3))):
        p.text((x + w / 2, 330), head, 100)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 110), label, 76 if "『" in label else 100, RED if "『" in label else "#1c1a17")
    p.d.line([W / 2, 290, W / 2, 1310], fill=GRAY, width=4)


def three_endings(p: Page):
    p.text((W / 2, 140), "赤ずきんの、三つの結末", 126)
    w, h, y = 680, 640, 380
    for x, name, head, label, c in ((70, "beddo", "ペロー", "助からない", (.6, .5)), (850, "sumomo", "村の話", "自分で逃げる", (.4, .5)), (1630, "ryoshi", "グリム", "猟師が助ける", (.5, .35))):
        p.text((x + w / 2, 300), head, 92)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 100), label, 92)
    p.text((W / 2, 1340), "聞く人が変わると、結末も変わる", 112, RED)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((39, "図_村の娘と宮廷の娘", two_listeners), (51, "図_母親の注意", mothers_warning), (59, "図_3つの結末", three_endings)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
