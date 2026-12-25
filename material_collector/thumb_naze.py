"""「ゆっくり物語の裏側」のサムネ: 物語の古い絵1枚 + 上の段「なぜ〇〇は」+ 下の段「〇〇された？」+ 下の両すみに霊夢と魔理沙。
ユーザーの希望(2026年12月25日「サムネはなぜ方式がいいな 上と下で文字分けて だからいまより長めでいい」)。
  e()     絵を切り取り、上下の文字の後ろを暗くする(box=左,上,横幅の割合。絵の外まで書いてよい。真ん中の高さ30〜68%に顔や主役が来るようにする)
  joge()  上下2段。字の高さはどの回も同じで、長いときは横だけ縮める。aka= の1語だけ赤
実例: scripts/monogatari_thumb_1_10.py"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

from . import thumb_ichigyou as t, thumb_kata as k, thumb_rui as tr

W, H = k.W, k.H


def e(path, box=(0, 0, 1), color=1.1, light=1.0, contrast=1.08, yami=.62, seed=3):
    im = Image.open(path).convert("RGB")
    x, y, q = box
    w, h = im.width * q, im.width * q * H / W
    x, y = im.width * x, im.height * y
    # はみ出す所は、絵を折り返してぼかした物でうめる(文字の後ろ・左右のはしだけに使う)
    m = [max(0, int(np.ceil(v))) for v in (-y, y + h - im.height, -x, x + w - im.width)]
    if any(m):
        a = np.asarray(im)
        big = Image.fromarray(np.pad(a, ((m[0], m[1]), (m[2], m[3]), (0, 0)), mode="symmetric"))
        mask = Image.new("L", big.size, 0)
        mask.paste(255, (m[2] + 12 * (m[2] > 0), m[0] + 12 * (m[0] > 0), big.width - m[3] - 12 * (m[3] > 0), big.height - m[1] - 12 * (m[1] > 0)))
        soft = big.filter(ImageFilter.GaussianBlur(14))
        im, x, y = Image.composite(big, soft, mask.filter(ImageFilter.GaussianBlur(6))), x + m[2], y + m[0]
    im = im.resize((W, H), Image.LANCZOS, box=(x, y, min(im.width, x + w), min(im.height, y + h))).filter(ImageFilter.UnsharpMask(2, 60, 2))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(color)).enhance(contrast)
    a = np.asarray(im, np.float32) * light
    yy, xx = np.mgrid[0:H, 0:W] / np.array([H, W]).reshape(2, 1, 1)
    d = np.clip(np.maximum((.36 - yy) / .22, (yy - .62) / .2), 0, 1)
    v = (1 - yami * d) * (1 - .35 * np.clip(np.abs(xx - .5) * 2 - .55, 0, 1))
    return Image.fromarray(np.clip(t.zara(a * v[..., None], 5, seed), 0, 255).astype(np.uint8)).convert("RGBA")


def dan(moji, takasa, max_w, y, aka="", meishi=()):
    """1段。takasa = 漢字の高さ。max_w より長ければ横だけ縮める"""
    im = t.gin(moji, size=takasa, tall=1.2, fat=5, aka=aka, meishi=meishi)

    def ink(im):
        a = np.asarray(im)
        m = (a[..., 3] > 200) & (a[..., 0] > 120)
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        return xs[0], xs[-1] + 1, ys[0], ys[-1] + 1
    x0, x1, y0, y1 = ink(im)
    if x1 - x0 > max_w:
        q = max_w / (x1 - x0)
        if q < .68:
            print(f"★文字が長くて細くなりすぎる({q:.2f}): {moji}")
        im = im.resize((round(im.width * q), im.height), Image.LANCZOS)
        x0, x1, y0, y1 = ink(im)
    return "文字_" + moji, im, round(W / 2 - (x0 + x1) / 2), round(y - (y0 + y1) / 2), moji


def joge(bg, ue, shita, aka="", meishi=(), faces=176):
    re_, ma = tr.face("reimu", "ふつう", faces), tr.face("marisa", "ふつう", faces)
    return [("背景", bg, 0, 0, ""),
            dan(ue, 118, 1180, 104, aka if aka in ue else "", meishi),
            dan(shita, 146, W - re_.width - ma.width - 84, 604, aka if aka in shita else "", meishi),
            ("霊夢", re_, 12, H - re_.height - 10, ""), ("魔理沙", ma, W - ma.width - 12, H - ma.height - 10, "")]
