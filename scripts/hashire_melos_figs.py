"""走れメロスの図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/hashire_melos_figs.py <選んだ画像のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵は、画像リストに入れた画像の一部を番号で切り抜いて使う。
"""
import sys
import tempfile
from pathlib import Path

from PIL import Image

from urashima_taro_3_figs import GRAY, RED, W, Page

# 名前: (画像の番号, 左, 上, 右, 下)(切り抜く所の割合)
PICS = {
    "utagau": (29, .1, .02, .95, .62),
    "korosu": (2, .42, .08, 1, .98),
    "uramu": (12, .3, .2, .62, .88),
    "shi": (40, .3, .1, .9, .9),
    "dazai": (13, 0, 0, .62, 1),
    "tamesu": (47, .2, 0, .9, 1),
    "honmono": (45, .1, 0, 1, 1),
    "nakama": (49, .05, .05, .98, .98),
}


def row(p: Page, title, data, bottom, last_gray=False):
    """3枚の流れ: 絵 → 絵 → 絵"""
    p.text((W / 2, 150), title, 124)
    w, h, y = 640, 700, 290
    xs = [80, 870, 1660]
    for i, (x, (name, label, c)) in enumerate(zip(xs, data)):
        gray = last_gray and i == 2
        p.pic(name, x, y, w, h, c, faded=gray)
        p.text((x + w / 2, y + h + 90), label, 92, GRAY if gray else "#1c1a17")
    for x in (735, 1525):
        p.arrow(x, x + 120, y + h / 2)
    p.text((W / 2, 1370), bottom, 108, RED)


def loop(p: Page):
    row(p, "王がはまった輪", (("utagau", "疑う", (.5, .2)), ("korosu", "殺す", (.5, .3)), ("uramu", "うらまれる", (.5, .4))), "だから、また疑う")
    y = 1235  # 右の絵から左の絵へ戻る矢印
    p.d.line([1980, 1160, 1980, y, 400, y, 400, 1185], fill=RED, width=7)
    p.d.polygon([(400, 1150), (379, 1186), (421, 1186)], fill=RED)


def two_kings(p: Page):
    p.text((W / 2, 130), "２人の王", 124)
    w, h, y = 960, 740, 350
    for x, head, name, c, label in (
        (120, "手本の詩", "shi", (.5, .5), "玉座の前に呼びよせる"),
        (1300, "太宰の小説", "dazai", (.4, .2), "赤い顔で歩いてくる"),
    ):
        p.text((x + w / 2, 275), head, 98)
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 92), label, 90)
    p.d.line([W / 2, 240, W / 2, 1230], fill=GRAY, width=4)
    p.text((W / 2, 1360), "太宰が足したのは、王の心", 108, RED)


def tested(p: Page):
    row(p, "友情を試した王", (("tamesu", "芝居で試す", (.5, .5)), ("honmono", "本物だと分かる", (.45, .5)), ("nakama", "仲間になれない", (.5, .5))), "試すのは、信じていない人", last_gray=True)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    with tempfile.TemporaryDirectory() as t:
        for name, (no, a, b, c, d) in PICS.items():
            im = Image.open(next(src.glob(f"{no:03d}_*"))).convert("RGB")
            w, h = im.size
            im.crop((int(a * w), int(b * h), int(c * w), int(d * h))).save(Path(t) / f"{name}.jpg", quality=95)
        for no, name, draw in ((24, "図_王の輪", loop), (42, "図_2人の王", two_kings), (50, "図_試した王", tested)):
            page = Page(Path(t), font)
            draw(page)
            page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
