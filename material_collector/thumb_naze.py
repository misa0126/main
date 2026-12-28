"""「ゆっくり物語の裏側」のサムネ: 物語の古い絵1枚 + 上の段「なぜ〇〇は」+ 下の段「〇〇された？」+ 下の両すみに霊夢と魔理沙。
ユーザーの希望(2026年12月25日「サムネはなぜ方式がいいな 上と下で文字分けて だからいまより長めでいい」)。
  e()     絵を切り取り、上下の文字の後ろを暗くする(box=左,上,横幅の割合。絵の外まで書いてよい。外は絵のぼかしでうまる。soto=外の明るさ。紙の色が明るい浮世絵は1にすると境目が消える。真ん中の高さ20〜78%に顔や主役が来るようにする)
ユーザーの希望(同じ日、試しの10枚を見て「めっちゃいいやん 霊夢と魔理沙はなしで 文字は横枠いっぱいで 字数が少ないものは横枠いっぱいにしない方がバランスいいか」)。
  joge()  上下2段。横枠いっぱい(ippai=True で、字数が少ない段も必ず横いっぱい)。字数が少ない段は高さの上限で止めて真ん中に置く。aka= の1語だけ赤
ユーザーの希望(同じ日「文字に隠れて絵が良く見えないからいい感じに見えるようにできる？」): 文字は上下の端に寄せる。
絵は引いて、主役の顔と体が文字の間(縦20〜78%)に全部入るようにする。暗くするのは文字のすぐ後ろだけ。
次の見本で「文字つぶれてよがんでみえる 絵もできれば横いっぱいほしいけどよがむよね」: 字は縦につぶさない。絵は伸ばさず、box の横幅を1以下にして左右いっぱいに敷く。
縦長で合わない絵は、横長の絵(三枚続の錦絵など)に替える。上は文字の後ろなので、絵の外へ少しはみ出してよい。
実例: scripts/monogatari_thumb_1_10.py"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

from . import thumb_ichigyou as t, thumb_kata as k

W, H = k.W, k.H
TATE = 1.1         # 字の縦の倍率。.92 につぶしたら「文字つぶれてよがんでみえる」と言われたので、1より小さくしない


def e(path, box=(0, 0, 1), color=1.1, light=1.0, contrast=1.08, yami=.5, seed=3, boke=75, soto=.72):
    im = Image.open(path).convert("RGB")
    x, y, q = box
    w, h = im.width * q, im.width * q * H / W
    x, y = im.width * x, im.height * y
    # はみ出す所は、絵を折り返してぼかした物でうめる。絵のふちは、はみ出す幅に合わせてなだらかにつなぐ
    m = [max(0, int(np.ceil(v))) for v in (-y, y + h - im.height, -x, x + w - im.width)]
    if any(m):
        big = Image.fromarray(np.pad(np.asarray(im), ((m[0], m[1]), (m[2], m[3]), (0, 0)), mode="symmetric"))
        yy, xx = np.mgrid[0:big.height, 0:big.width].astype(np.float32)
        naka = np.ones((big.height, big.width), np.float32)
        for d, n, hi in ((yy - m[0], m[0], .015), (big.height - m[1] - 1 - yy, m[1], .015), (xx - m[2], m[2], .11), (big.width - m[3] - 1 - xx, m[3], .11)):
            if n:
                f = min(hi * w, 8 + n * .6)      # 上下は文字の後ろなので短く、左右は長くなじませる
                naka *= np.clip(d / f, 0, 1)
        naka = naka * naka * (3 - 2 * naka)
        soft = np.asarray(big.filter(ImageFilter.GaussianBlur(boke * w / W)), np.float32)
        im = Image.fromarray((np.asarray(big, np.float32) * naka[..., None] + soft * soto * (1 - naka[..., None])).astype(np.uint8))
        x, y = x + m[2], y + m[0]
    im = im.resize((W, H), Image.LANCZOS, box=(x, y, min(im.width, x + w), min(im.height, y + h))).filter(ImageFilter.UnsharpMask(2, 60, 2))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(color)).enhance(contrast)
    a = np.asarray(im, np.float32) * light
    yy, xx = np.mgrid[0:H, 0:W] / np.array([H, W]).reshape(2, 1, 1)
    d = np.clip(np.maximum((.24 - yy) / .14, (yy - .74) / .14), 0, 1)
    v = (1 - yami * d) * (1 - .15 * np.clip(np.abs(xx - .5) * 2 - .6, 0, 1))
    return Image.fromarray(np.clip(t.zara(a * v[..., None], 5, seed), 0, 255).astype(np.uint8)).convert("RGBA")


def dan(moji, y, saidai, aka="", meishi=(), haba=1224):
    """1段。横枠いっぱい(haba)にする。ただし漢字の高さは saidai まで。字数が少なくて届かない段は、
    いっぱいまで広げずに真ん中に置く(あと少しで届くときだけ、縦横いっしょに1.12倍まで大きくする)"""
    def ink(im):
        a = np.asarray(im)
        m = (a[..., 3] > 200) & (a[..., 0] > 120)
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        return xs[0], xs[-1] + 1, ys[0], ys[-1] + 1
    kw = dict(tall=TATE, fat=5, aka=aka, meishi=meishi)
    x0, x1, _, _ = ink(t.gin(moji, size=100, **kw))
    size = min(saidai, 100 * haba / (x1 - x0))
    im = t.gin(moji, size=size, **kw)
    x0, x1, _, _ = ink(im)
    q = haba / (x1 - x0)
    if q <= 1.12:                          # 縦横いっしょに大きくする(横だけ伸ばすと字がつぶれて見える)
        im = t.gin(moji, size=size * q, **kw)
    x0, x1, y0, y1 = ink(im)
    return "文字_" + moji, im, round(W / 2 - (x0 + x1) / 2), round(y - (y0 + y1) / 2), moji


def dan_ippai(moji, haji, saidai, ue, aka="", meishi=(), haba=1224):
    """1段を必ず横枠いっぱいにする(ユーザーの希望。2026年12月28日「文字横いっぱいバージョンもみたい」)。
    字の形は横に伸ばさない。saidai まで縦横いっしょに大きくし、残りは字と字の間を広げてうめる。haji = 画面の端がわの字のふちの高さ"""
    def ink(im):
        a = np.asarray(im)
        m = (a[..., 3] > 200) & (a[..., 0] > 120)
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        return xs[0], xs[-1] + 1, ys[0], ys[-1] + 1
    kw = dict(tall=TATE, fat=5, aka=aka, meishi=meishi, okuri=.86, joshi=.68)
    x0, x1, _, _ = ink(t.gin(moji, size=100, **kw))
    size, aki = min(saidai, 100 * haba / (x1 - x0)), 24
    for _ in range(3):                     # 字の間を、幅がちょうどになるまで合わせる
        im = t.gin(moji, size=size, aki=round(aki), **kw)
        x0, x1, y0, y1 = ink(im)
        aki += (haba - (x1 - x0)) * 400 / size / (len(moji) - 1)
    return "文字_" + moji, im, round(W / 2 - (x0 + x1) / 2), round(haji - (y0 if ue else y1)), moji


def joge(bg, ue, shita, aka="", meishi=(), ippai=False):
    if ippai:
        return [("背景", bg, 0, 0, ""), dan_ippai(ue, 16, 172, True, aka if aka in ue else "", meishi), dan_ippai(shita, H - 16, 192, False, aka if aka in shita else "", meishi)]
    return [("背景", bg, 0, 0, ""), dan(ue, 80, 134, aka if aka in ue else "", meishi), dan(shita, 630, 158, aka if aka in shita else "", meishi)]
