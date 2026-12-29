"""鶴の恩返しの図解3枚。本物の昔の絵・写真を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/tsuru_no_ongaeshi_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには tsuru.jpg(古邨の鶴) nuno.jpg(鶴もようの着物) karasu.jpg(古邨のからす) futari.jpg(春信の相合傘)
tsuru2.jpg(若冲の鶴) tobu.jpg(飛んでいく鶴の群れ) hari.jpg(古い針) sara.jpg(古い皿) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, RED, W, Page


def two_secrets(p: Page):
    p.text((W / 2, 130), "鶴が隠していた、２つの秘密", 122)
    w, h, y = 960, 740, 380
    for x, head, name, c, label, color in (
        (120, "１つ目", "tsuru", (.5, .5), "『私は鶴です』", None),
        (1300, "２つ目", "nuno", (.5, .75), "『この布は私の体です』", RED),
    ):
        p.text((x + w / 2, 295), head, 98)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 92), label, 94, *([color] if color else []))
    p.d.line([W / 2, 250, W / 2, 1250], fill=GRAY, width=4)
    p.text((W / 2, 1375), "恩返しの値段を、知られたくなかった", 104, RED)


def raven_crane(p: Page):
    p.text((W / 2, 110), "秘密を、いつ明かしたか", 116)
    w, h = 620, 470
    for i, (name, a, ca, mid, b, cb, end) in enumerate((
        ("からす", "karasu", (.5, .1), "初めに言う", "futari", (.5, .35), ("結婚で", "終わる")),
        ("鶴", "tsuru2", (.5, .2), "言えない", "tobu", (.5, .45), ("別れで", "終わる")),
    )):
        y = 215 + i * 540
        p.text((210, y + h / 2), name, 100)
        p.pic(a, 420, y, w, h, ca)
        p.text((1235, y + h / 2 - 70), mid, 60)
        p.arrow(1090, 1380, y + h / 2 + 20)
        p.pic(b, 1430, y, w, h, cb)
        color = RED if i else "#1c1a17"
        p.text((2215, y + h / 2 - 60), end[0], 92, color)
        p.text((2215, y + h / 2 + 60), end[1], 92, color)
    p.text((W / 2, 1385), "話の順番が、正反対", 104, RED)


def needle_letter(p: Page):
    p.text((W / 2, 110), "針と皿の手紙", 116)
    w, h = 700, 470
    for i, (name, c, word, place) in enumerate((
        ("hari", (.5, .6), "はり", "播磨の国"),
        ("sara", (.5, .5), "皿と水", "皿の池"),
    )):
        y = 215 + i * 540
        p.pic(name, 160, y, w, h, c)
        p.text((1130, y + h / 2), word, 104)
        p.arrow(1400, 1620, y + h / 2)
        p.text((1970, y + h / 2), place, 132)
    p.text((W / 2, 1385), "『播磨の国の皿池にいます』", 112, RED)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((34, "図_2つの秘密", two_secrets), (45, "図_からすと鶴", raven_crane), (53, "図_針と皿の手紙", needle_letter)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
