"""るーい・デルタのゆっくり科学の作り: 絵1枚を画面いっぱい+銀色の明朝を1行+霊夢と魔理沙を下の両すみ。札・矢印・小さい絵は足さない。
ユーザーの希望(2026年12月23日「短いから一行でもいいし、るーいとかデルタのゆっくり科学みたいなセンスのいい背景で」)。
  hanga()  昔の版画を2色にして、ざらつきを足す(デルタ)
  gin()    銀色で、ふちが浮き上がった明朝
実例: scripts/naze_osu_3_thumb.py"""
from __future__ import annotations

import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import thumb_kata as k, thumb_rui as tr

W, H = k.W, k.H


def zara(a, amount=20, seed=1):
    """紙のような粗いざらつき(2画素の粒)"""
    r = np.random.default_rng(seed).normal(0, amount, (H // 2, W // 2, 1))
    return a + np.repeat(np.repeat(r, 2, 0), 2, 1)


def hanga(im, dark, light, mid=None, cx=.5, cy=.5, zoom=1.0, contrast=1.25, seed=1, vig=.5):
    """版画を切り取り、暗い色と明るい色の2色にする。mid を書くと、間の色も決められる"""
    mid = mid or tuple((p + q) / 2 for p, q in zip(dark, light))
    g = np.asarray(k.cover(im, cx=cx, cy=cy, zoom=zoom).convert("L").filter(ImageFilter.GaussianBlur(.8)).filter(ImageFilter.UnsharpMask(14, 90, 0)), np.float32)
    lo, hi = np.percentile(g, (2, 97))
    t = np.clip(((g - lo) / (hi - lo) - .5) * contrast + .5, 0, 1)[..., None]
    y, x = np.mgrid[0:H, 0:W]
    v = 1 - vig * np.clip(np.hypot((x - W / 2) / (W * .62), (y - H / 2) / (H * .7)) - .35, 0, 1)
    a = np.where(t < .5, np.array(dark, np.float32) * (1 - 2 * t) + np.array(mid, np.float32) * 2 * t,
                 np.array(mid, np.float32) * (2 - 2 * t) + np.array(light, np.float32) * (2 * t - 1)) * v[..., None]
    return Image.fromarray(np.clip(zara(a, 15, seed), 0, 255).astype(np.uint8)).convert("RGBA")


FONT_B = "https://fonts.gstatic.com/s/notoserifjp/v34/xn71YHs72GKoTvER4Gn3b5eMRtWGkp6o7MjQ2bzWPebA.ttf"      # Noto Serif JP Bold


def bold():
    p = Path.home() / ".cache" / "material_collector" / "NotoSerifJP-Bold.ttf"
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(FONT_B, p)
    return str(p)


def gin(t, width=1180, size=None, joshi=.76, tall=1.36, fat=12, aki=22):
    """銀色の明朝1行。漢字とカタカナは同じ大きさにそろえ、助詞などのひらがなだけ joshi 倍にして、漢字の高さの真ん中に置く。
    字と字のすき間は、文字の枠ではなく見た目の形で測って同じにする。width か size(漢字の高さ)で大きさを決める"""
    f0, m, x = 400, 160, 160
    runs, boxes = [], []
    for c in t:
        hira = "ぁ" <= c <= "ゖ"
        f = ImageFont.truetype(bold(), int(f0 * (joshi if hira else 1)))
        l, a, r, b = f.getbbox(c, anchor="ls")
        kata = "ァ" <= c <= "ヺ"
        pad = 8 if kata else 0                                 # カタカナは形が斜めですき間が広く見える
        runs.append((x - l - pad, c, f, hira))
        x += r - l + aki - pad * 2
    full = (int(x - aki + m), int(f0 * 1.3 + m * 2))
    q = size / f0 if size else width / (full[0] - m * 2)
    size = (int(full[0] * q), int(full[1] * q * tall))
    big, base = Image.new("L", full, 0), m + int(f0 * .95)
    d = ImageDraw.Draw(big)
    for x0, c, f, hira in runs:
        up = (f0 * .38 - f.size * .38) * .8 if hira else 0
        d.text((x0, base - up), c, font=f, fill=255, anchor="ls", stroke_width=fat, stroke_fill=255)
    a = np.asarray(big.resize(size, Image.LANCZOS), np.float32) / 255
    # 字の内がわの高さから光の当たり方を出して、ふちを浮き上がらせる
    h = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3.2)), np.float32) / 255
    gy, gx = np.gradient(h)
    light = np.clip((gx + gy) * 9, -1, 1)                    # 左上から光
    ys = np.where(a.max(1) > .5)[0]
    t = np.clip((np.arange(size[1]) - ys[0]) / (ys[-1] - ys[0]), 0, 1)[:, None]
    v = np.clip(250 - 34 * t + light * np.where(light > 0, 14, 105), 60, 255) * 1.0
    mask = Image.fromarray((a * 255).astype(np.uint8))
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    edge = mask.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.2))
    for blur, k_ in ((26, 1.25), (9, 1.3)):
        s = edge.filter(ImageFilter.GaussianBlur(blur)).point(lambda p, k_=k_: min(255, int(p * k_)))
        lay = Image.new("RGBA", size, (0, 0, 0, 255)); lay.putalpha(s); out.alpha_composite(lay)
    out.paste((0, 0, 0, 255), (0, 0), edge)
    out.paste(Image.fromarray(np.dstack([v, v, np.minimum(255, v * 1.015)]).astype(np.uint8)), (0, 0), mask)
    return out.crop(out.getchannel("A").getbbox())


def ichigyou(bg, moji, y=None, width=1220, faces=176, **kw):
    ps = [("背景", bg, 0, 0, "")]
    im = gin(moji, width, **kw)
    a = np.asarray(im)                                         # 影ではなく、白い字の形で真ん中を測る
    ink = (a[..., 3] > 200) & (a[..., 0] > 120)
    ys, xs = np.where(ink.any(1))[0], np.where(ink.any(0))[0]
    y = H / 2 if y is None else y                              # 書かなければ、画面のちょうど真ん中
    ps.append(("文字", im, round(W / 2 - (xs[0] + xs[-1] + 1) / 2), round(y - (ys[0] + ys[-1] + 1) / 2), moji))
    re_, ma = tr.face("reimu", "ふつう", faces), tr.face("marisa", "ふつう", faces)
    return ps + [("霊夢", re_, 12, H - re_.height - 10, ""), ("魔理沙", ma, W - ma.width - 12, H - ma.height - 10, "")]
