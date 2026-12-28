"""一寸法師の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/issun_boshi_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには hime.jpg issun.jpg saishou.jpg(渋川版『一寸法師』の、姫が眠る場面の挿絵を切り抜いたもの。国立国会図書館)
konrei.jpg(歌川国芳の婚礼の錦絵) kodomo.jpg(戦前の絵本の、姫と小さな一寸法師) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, INK, RED, W, Page

XS, PW, PH = (80, 870, 1660), 640, 700


def three(p: Page, names, labels, y):
    for x, name, label in zip(XS, names, labels):
        p.pic(name, x, y, PW, PH)
        p.text((x + PW / 2, y + PH + 95), label, 78)
    for x in (735, 1525):
        p.arrow(x, x + 120, y + PH / 2)


def sakusen(p: Page):
    p.text((W / 2, 140), "一寸法師の作戦", 130)
    three(p, ("issun", "hime", "saishou"), ("米を袋に入れておく", "眠る姫の口につける", "姫の父に泣きつく"), 280)
    p.text((W / 2, 1290), "『集めた米を、姫さまが食べた』", 112, RED)


def imi(p: Page):
    p.text((W / 2, 130), "口に米を入れる意味", 126)
    for x, name, label in ((120, "konrei", "結婚のしるし"), (1420, "hime", "だます作戦")):
        p.pic(name, x, 260, 840, 720)
        p.text((x + 420, 1085), label, 104, RED if x > W / 2 else INK)
    p.text((W / 2, 520), "作法が", 84)
    p.text((W / 2, 630), "忘れられた", 76)
    p.arrow(1000, 1380, 760)
    p.text((W / 2, 1300), "残ったのは『口』と『米』だけ (柳田国男の説)", 84, GRAY)


def kawari(p: Page):
    p.text((W / 2, 130), "形は同じ、意味だけ変わる", 126)
    three(p, ("konrei", "hime", "kodomo"), ("もと(説): 米や餅", "御伽草子: 米", "楠山正雄: お菓子の粉"), 260)
    for x, s in zip(XS, ("結婚のしるし", "嫁とりの作戦", "子どものいたずら")):
        p.text((x + PW / 2, 1245), s, 88, RED)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((17, "図_口に米をつける作戦", sakusen), (51, "図_結婚のしるしが作戦に変わる", imi), (63, "図_口につけた物", kawari)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
