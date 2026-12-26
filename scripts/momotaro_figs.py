"""桃太郎の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/momotaro_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには osan.jpg(赤本: お産のあとの夫婦) ubuyu.jpg(赤本: 産湯) dango.jpg(赤本: だんご作り)
wareru.jpg(1886年の本: 桃が割れる) otomo.jpg(同: だんごをあげる) taiji.jpg(同: 鬼との戦い) jigoku.jpg(地獄の絵巻) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, RED, W, Page


def two_momotaro(p: Page):
    p.text((W / 2, 150), "江戸の、2つの桃太郎", 130)
    w, h, y = 900, 800, 290
    for x, name, label, c in ((190, "osan", "桃を食べて、若返って産む", (.5, .2)), (1290, "wareru", "桃から生まれる", (.5, .75))):
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 95), label, 78)
    p.d.line([W / 2, 290, W / 2, 1210], fill=GRAY, width=4)
    p.text((W / 2, 1370), "どちらも知られていた", 116, RED)


def one_chosen(p: Page):
    p.text((W / 2, 150), "教科書にのったのは、1つだけ", 126)
    w, h, y = 680, 800, 290
    for x, name, label, c, faded in ((80, "wareru", "桃から生まれる", (.5, .75), False), (870, "osan", "若返って産む", (.5, .2), True), (1620, "jigoku", "地獄へ行く", (.1, .5), True)):
        p.pic(name, x, y, w, h, c, faded=faded)
        p.text((x + w / 2, y + h + 95), label, 84, GRAY if faded else "#1c1a17")
    p.d.line([815, 290, 815, 1210], fill=GRAY, width=4)
    p.text((W / 2, 1370), "ほかの話が、まちがいに見えた", 112, RED)


def kept_and_lost(p: Page):
    p.text((W / 2, 105), "今も残っている所", 104)
    w, h, y = 450, 420, 185
    xs = [215, 965, 1715]
    for x, name, label, c in zip(xs, ("wareru", "otomo", "taiji"), ("桃から生まれる", "だんごをあげる", "鬼を退治する"), ((.5, .9), (.55, .3), (.5, .4))):
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 62), label, 66)
    p.d.line([80, 752, W - 80, 752], fill=GRAY, width=4)
    p.text((W / 2, 850), "消えた所", 104, RED)
    y = 935
    for x, name, label, c in zip(xs, ("osan", "ubuyu", "dango"), ("若返った2人", "母のお産", "見送る親の気持ち"), ((.5, .08), (.5, .55), (.5, .3))):
        p.pic(name, x, y, w, h, c, faded=True)
        p.text((x + w / 2, y + h + 66), label, 66)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((29, "図_2つの桃太郎", two_momotaro), (42, "図_選ばれた1つ", one_chosen), (66, "図_残った物と消えた物", kept_and_lost)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
