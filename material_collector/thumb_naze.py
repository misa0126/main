"""「ゆっくり物語の裏側」のサムネ: 物語の古い絵1枚 + 上の段「なぜ〇〇は」+ 下の段「〇〇された？」+ 下の両すみに霊夢と魔理沙。
ユーザーの希望(2026年12月25日「サムネはなぜ方式がいいな 上と下で文字分けて だからいまより長めでいい」)。
  e()     絵を切り取り、上下の文字の後ろを暗くする(box=左,上,横幅の割合。絵の外まで書いてよい。真ん中の高さ30〜68%に顔や主役が来るようにする)
ユーザーの希望(同じ日、試しの10枚を見て「めっちゃいいやん 霊夢と魔理沙はなしで 文字は横枠いっぱいで 字数が少ないものは横枠いっぱいにしない方がバランスいいか」)。
  joge()  上下2段。横枠いっぱい。字数が少ない段は高さの上限で止めて真ん中に置く。aka= の1語だけ赤
実例: scripts/monogatari_thumb_1_10.py"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

from . import thumb_ichigyou as t, thumb_kata as k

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


def dan(moji, y, saidai, aka="", meishi=(), haba=1224):
    """1段。横枠いっぱい(haba)にする。ただし漢字の高さは saidai まで。字数が少なくて届かない段は、
    いっぱいまで広げずに真ん中に置く(あと少しで届くときだけ、横に1.12倍まで伸ばす)"""
    def ink(im):
        a = np.asarray(im)
        m = (a[..., 3] > 200) & (a[..., 0] > 120)
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        return xs[0], xs[-1] + 1, ys[0], ys[-1] + 1
    kw = dict(tall=1.2, fat=5, aka=aka, meishi=meishi)
    x0, x1, _, _ = ink(t.gin(moji, size=100, **kw))
    size = min(saidai, 100 * haba / (x1 - x0))
    im = t.gin(moji, size=size, **kw)
    x0, x1, _, _ = ink(im)
    q = haba / (x1 - x0)
    if q <= 1.12:
        im = im.resize((round(im.width * q), im.height), Image.LANCZOS)
    x0, x1, y0, y1 = ink(im)
    return "文字_" + moji, im, round(W / 2 - (x0 + x1) / 2), round(y - (y0 + y1) / 2), moji


def joge(bg, ue, shita, aka="", meishi=()):
    return [("背景", bg, 0, 0, ""), dan(ue, 112, 150, aka if aka in ue else "", meishi), dan(shita, 606, 172, aka if aka in shita else "", meishi)]
