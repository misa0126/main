"""人魚姫の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/ningyohime_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには ningyo.jpg(ハーバー: 人魚とサンゴ) awa.jpg(デュラック: 泡になる人魚姫) hito.jpg(クレイン: 王子と王女) sora.jpg(夜明けの海)
tanken.jpg(昔の短剣) umi.jpg(フレーリヒ: 泡と船) musume.jpg(ペーデルセン: 空気の娘たち) kumo.jpg(ロビンソン: 空へのぼる)
collin.jpg(マーストラン: コリン夫婦) te.jpg(手紙を書く手) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, RED, W, Page


def rows(p: Page, title, data, bottom):
    """2段の流れの比べ: 名前 → 絵 → 長さ → 絵(その先)"""
    p.text((W / 2, 110), title, 116)
    w, h = 660, 470
    for i, (name, a, ca, mid, b, cb, end) in enumerate(data):
        y = 215 + i * 540
        color = GRAY if i == 0 else RED
        p.text((210, y + h / 2), name, 90)
        p.pic(a, 420, y, w, h, ca)
        p.text((1240, y + h / 2 - 70), mid, 70)
        p.arrow(1120, 1360, y + h / 2 + 20)
        p.pic(b, 1400, y, w, h, cb, faded=i == 0)
        p.text((2220, y + h / 2 - 60), end[0], 92, color)
        p.text((2220, y + h / 2 + 60), end[1], 92, color)
    p.text((W / 2, 1385), bottom, 104, RED)


def lifespan(p: Page):
    rows(p, "死んだら、どうなる？", (
        ("人魚", "ningyo", (.5, .75), "３００年", "awa", (.4, .5), ("泡で", "終わる")),
        ("人間", "hito", (.5, .12), "短い", "sora", (.8, .3), ("魂は", "続く")),
    ), "長いけど終わる命と、短いけど続く魂")


def two_300(p: Page):
    rows(p, "どちらも、同じ３００年", (
        ("刺す", "tanken", (.5, .3), "３００年", "umi", (.5, .75), ("泡で", "終わる")),
        ("刺さない", "musume", (.55, .2), "３００年", "kumo", (.4, .25), ("先へ", "続く")),
    ), "長さは同じで、行き先が正反対")


def last_kiss(p: Page):
    p.text((W / 2, 130), "ふたつの、別れのキス", 122)
    w, h, y = 960, 740, 380
    for x, head, name, c, label in (
        (120, "作者の手紙", "collin", (.5, .4), "花嫁にたのんだ"),
        (1300, "人魚姫の最後", "umi", (.5, .8), "花嫁の額にした"),
    ):
        p.text((x + w / 2, 295), head, 98)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 92), label, 94)
    p.d.line([W / 2, 250, W / 2, 1250], fill=GRAY, width=4)
    p.text((W / 2, 1375), "手紙の５か月あとに、原稿ができあがる", 104, RED)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((22, "図_人魚の命と人間の命", lifespan), (53, "図_2つの300年", two_300), (65, "図_手紙と人魚姫", last_kiss)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
