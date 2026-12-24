"""男の乳首の回(台帳ニッチ版 No.25)のサムネ、2回目。ユーザー「サムネ気にいらないから背景変えて」(2026年12月24日)で、裸の像・設計図の3案(naze_chikubi_thumb.py)をやめた。文字は台帳の「男の乳首の謎」のまま。
  案1 デルタ風: この謎を考えたダーウィンの石版画(Wellcome Collection V0001468、著作権切れ)。朱色の紙にこい紺
     https://iiif.wellcomecollection.org/image/V0001468/full/2400,/0/default.jpg
  案2 るーい風: 絵の具のはじける男女の横顔(scripts/naze_chikubi_2_bg.py)
  案3: 乳首のないオスの馬(同じスクリプト)
PYTHONPATH=. python scripts/naze_chikubi_2_thumb.py <出力フォルダ> <ダーウィン.jpg> <kao.png> <uma.png>"""
from __future__ import annotations

import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t

W, H = 1280, 720
MOJI = "男の乳首の謎"
KAO = [(262, 160), (300, 125), (350, 113), (410, 120), (455, 155), (482, 210), (492, 260), (482, 330), (472, 400), (460, 480), (430, 512), (400, 545), (340, 527), (290, 520), (235, 480), (211, 420), (225, 330), (232, 260), (245, 200)]


def darwin(path):
    im = Image.open(path).convert("RGB")
    im = im.resize((700, int(im.height * 700 / im.width)), Image.LANCZOS) if im.width < 700 else im
    q = im.width / 700
    x0, y0, w = -80, 127, 860
    big = Image.new("RGB", (int(w * q), int(w * q * 9 / 16)), (222, 196, 150))
    big.paste(im, (int(-x0 * q), int(-y0 * q)))
    im = big.resize((W, H), Image.LANCZOS)
    z = W / w
    pos = dict(contrast=1.35, vig=.5)
    a = t.hanga(im, (10, 10, 34), (236, 74, 34), (120, 26, 34), **pos)
    b = t.hanga(im, (10, 10, 34), (255, 240, 208), (150, 116, 116), **pos)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([((x - x0) * z, (y - y0) * z) for x, y in KAO], fill=255)
    a.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(9)))
    return a


def e(path):
    b = Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS)
    return ImageEnhance.Color(ImageEnhance.Contrast(b).enhance(1.08)).enhance(1.1).convert("RGBA")


def plans():
    return [("案1_ダーウィンの版画", t.ichigyou(darwin(sys.argv[2]), MOJI, width=1120)), ("案2_男女の横顔", t.ichigyou(e(sys.argv[3]), MOJI, width=1120)),
            ("案3_オスの馬", t.ichigyou(e(sys.argv[4]), MOJI, width=1120))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "chikubiJ")
