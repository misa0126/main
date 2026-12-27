"""「なぜゼウスは浮気ばかりするのか？」の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/zeus_uwaki_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには danae.jpg(バーン=ジョーンズ) europa.jpg(グイド・レーニ) alcmene.jpg(窓辺のアルクメネの壺絵) argos.jpg arcadia.jpg sparta.jpg(19世紀の風景)
kizoku.jpg(馬に乗る貴族) haha.jpg(子を抱くレト像) zeushera.jpg(ゼウスとヘラ) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, INK, RED, W, Page

XS, PW = (80, 850, 1620), 680


def down(p: Page, x, y1, y2, fill=INK):
    p.d.line([x, y1, x, y2 - 14], fill=fill, width=7)
    p.d.polygon([(x, y2), (x - 21, y2 - 34), (x + 21, y2 - 34)], fill=fill)


def names(p: Page):
    p.text((W / 2, 130), "名前は忘れても、子どもは忘れない", 122)
    h, y = 640, 260
    rows = (("danae", "ダナエ", "ペルセウス", (0, .3)), ("europa", "フェニキアの王の娘", "ミノス", (.5, .25)), ("alcmene", "アルクメネ", "ヘラクレス", (.5, .38)))
    for x, (name, mother, child, c) in zip(XS, rows):
        p.pic(name, x, y, PW, h, c)
        p.text((x + PW / 2, y + h + 85), mother, 72 if len(mother) > 6 else 92)
        down(p, x + PW / 2, y + h + 160, y + h + 260)
        p.text((x + PW / 2, y + h + 345), child, 112, RED)
        p.text((x + PW / 2 + 125, y + h + 205), "産んだ", 54, GRAY)


def places(p: Page):
    p.text((W / 2, 130), "ゼウスの子の名前が、地名になっている", 116)
    h, y = 560, 720
    rows = (("argos", "アルゴス", "アルゴスの町", (.4, .5)), ("arcadia", "アルカス", "アルカディア", (.3, .5)), ("sparta", "ラケダイモン", "スパルタの国", (.5, .35)))
    for x, (name, child, land, c) in zip(XS, rows):
        p.text((x + PW / 2, 330), "ゼウスの子", 58, GRAY)
        p.text((x + PW / 2, 430), child, 100, RED)
        down(p, x + PW / 2, 520, 660)
        p.pic(name, x, y, PW, h, c)
        p.text((x + PW / 2, y + h + 95), land, 96)


def one_more(p: Page):
    p.text((W / 2, 130), "町が1つ、名乗るたびに", 126)
    w, h, y = 620, 700, 300
    xs = (80, 880, 1680)
    rows = (("kizoku", "「先祖はゼウスの子」", (.45, .4), 58), ("haha", "母親が1人いる", (.45, .12), 84), ("zeushera", "浮気が1回増える", (.6, .5), 76))
    for i, (x, (name, label, c, size)) in enumerate(zip(xs, rows)):
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 100), label, size, RED if i == 2 else INK)
        if i:
            p.arrow(x - 155, x - 25, y + h / 2)
    p.text((W / 2, 1330), "10の町が名乗れば、10回の浮気になる", 104)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((7, "図_口説き文句の7人", names), (22, "図_子どもの名前と地名", places), (26, "図_名乗ると浮気が1回増える", one_more)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
