"""イザナギとイザナミの図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/izanagi_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには izanami.jpg izanagi.jpg(古事記絵伝の黄泉の国の場面) izanami2.jpg izanagi2.jpg(古事記絵伝の国生みの場面)
iwa.jpg(黄泉比良坂の岩) makura.jpg(石枕) tsuki.jpg(月夜の絵) haka.jpg(天武天皇陵) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, INK, RED, W, Page


def farewell(p: Page):
    p.text((W / 2, 110), "岩をはさんだ、別れの言葉", 112)
    w, h, y = 640, 800, 290
    for x, name, head, love, line in ((90, "izanami", "イザナミ", "『愛しいあなた』", "1日に1000人、死なせる"), (1650, "izanagi", "イザナギ", "『愛しい妻よ』", "1日に1500人、生まれさせる")):
        p.pic(name, x, y, w, h)
        p.text((x + w / 2, 240), head, 76)
        p.text((x + w / 2, y + h + 95), love, 88, RED)
        p.text((640 if x < W / 2 else 1740, 1345), line, 76)
    p.pic("iwa", 830, 420, 720, 670, (.45, .5))
    p.text((W / 2, 1185), "大きな岩", 76)


def mogari(p: Page):
    p.text((W / 2, 140), "殯(もがり)の時間", 126)
    w, h, y = 640, 720, 300
    xs = (80, 870, 1660)
    for x, name, label, c in zip(xs, ("makura", "tsuki", "haka"), ("寝かせて見守る", "体が変わっていく", "土に埋める"), ((.5, .5), (.42, .5), (.5, .5))):
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 90), label, 80)
    for x in (740, 1530):
        p.arrow(x, x + 110, y + h / 2)
    p.text((xs[0] + w / 2, 1290), "『帰ってきて』", 92, RED)
    p.text((xs[2] + w / 2, 1290), "『さようなら』", 92, RED)
    p.arrow(xs[0] + w + 20, xs[2] - 20, 1290, RED)


def reply(p: Page):
    p.text((W / 2, 120), "別の本なのに、返事に見える", 114)
    w, h, y = 620, 610, 340
    for cx, name, head, lines, col in ((600, "izanagi2", "古事記のイザナギ", ("『国は、まだ完成していない』", "『だから帰ろう』"), INK), (1780, "izanami2", "日本書紀のイザナミ", ("『もう国を生みました』", "『いっしょには帰りません』"), RED)):
        p.text((cx, 275), head, 84)
        p.pic(name, int(cx - w / 2), y, w, h, (.5, .1))
        for i, line in enumerate(lines):
            p.text((cx, 1040 + i * 115), line, 76, col)
    p.d.line([W / 2, 230, W / 2, 1210], fill=GRAY, width=4)
    p.text((W / 2, 1365), "『もう十分よ』と言ってくれたように読める", 92)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((35, "図_岩をはさんだ言葉", farewell), (42, "図_殯の時間", mogari), (52, "図_2つの本の言葉", reply)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
