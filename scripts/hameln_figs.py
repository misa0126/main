"""ハーメルンの笛吹き男の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/hameln_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには wakamono.jpg(マネッセ写本の笛吹き) akuma.jpg(悪魔の木版画) nezumi.jpg(ネズミと笛吹き男) jujigun.jpg(ドレ: 少年十字軍)
kishi.jpg(マネッセ写本の騎士) fuefuki.jpg(1592年の絵) kokushibyo.jpg(トゥルネーの黒死病) mon.jpg(町の門の笛吹き男) ukeoi.jpg(ザクセンシュピーゲルの請負人) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, INK, RED, W, Page


def three_faces(p: Page):
    p.text((W / 2, 140), "笛吹き男の正体は、変わっていった", 118)
    w, h, y = 620, 740, 370
    xs = (90, 880, 1670)
    for x, name, head, label, c in zip(xs, ("wakamono", "akuma", "nezumi"), ("1400年代", "1556年", "1565年ごろ"), ("美しい若者", "悪魔", "ネズミ捕りの男"), ((.4, .2), (.5, .2), (.5, .55))):
        p.text((x + w / 2, 300), head, 88)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 88), label, 88)
    for x in (740, 1530):
        p.arrow(x, x + 110, y + h / 2)
    p.text((W / 2, 1355), "ネズミが来たのは、事件から280年もあと", 100, RED)


def years(p: Page):
    p.text((W / 2, 140), "どの説も、年が合わない", 126)
    w, h, y = 500, 640, 290
    xs = (70, 650, 1230, 1810)
    names = ("jujigun", "kishi", "fuefuki", "kokushibyo")
    for x, name, label, year, note, c in zip(xs, names, ("少年十字軍", "戦争", "130人が消える", "黒死病"), ("1212年", "1260年", "1284年", "1347年"), ("72年前", "24年前", "", "63年後"), ((.3, 1), (.5, .5), (.05, .5), (.3, .5))):
        hot = name == "fuefuki"
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 80), label, 68, RED if hot else INK)
        p.d.ellipse([x + w / 2 - 20, 1120, x + w / 2 + 20, 1160], fill=RED if hot else INK)
        p.text((x + w / 2, 1235), year, 104, RED if hot else INK)
        p.text((x + w / 2, 1360), note, 84)
    p.d.line([60, 1140, W - 60, 1140], fill=GRAY, width=5)


def piper_and_recruiter(p: Page):
    p.text((W / 2, 130), "似ている2人", 122)
    w, h, y = 960, 640, 350
    for x, name, head, c in ((120, "mon", "古い文章の男", (.5, .3)), (1300, "ukeoi", "請負人", (.5, .5))):
        p.text((x + w / 2, 275), head, 96)
        p.pic(name, x, y, w, h, c)
    rows = (("りっぱな服", "派手な服", INK), ("若者たちがついて行く", "若者たちを集める", INK), ("東の門へ", "東の土地へ", RED))
    for i, (a, b, col) in enumerate(rows):
        yy = 1085 + i * 130
        p.text((600, yy), a, 84, col)
        p.text((1780, yy), b, 84, col)
    p.d.line([W / 2, 240, W / 2, 1410], fill=GRAY, width=4)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((25, "図_笛吹き男の正体", three_faces), (39, "図_説と年", years), (51, "図_古い文章の男と請負人", piper_and_recruiter)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
