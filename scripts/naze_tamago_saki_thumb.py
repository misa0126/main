"""卵が先の回(台帳ニッチ版 No.100)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「卵が先という答え」。
  案1 デルタ風: オンドリの版画(Wellcome Collection V0022136、著作権切れ)。卵の形の中だけ燃える色、外は暗い緑
  案2 るーい風: 絵の具の色がはじける卵(AIの絵。scripts/naze_tamago_saki_bg.py)
  案3: 光る卵の中の設計図(二重らせん)。1段だけ色が変わっている
PYTHONPATH=. python scripts/naze_tamago_saki_thumb.py <出力フォルダ> <版画.jpg> <AIの絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "卵が先という答え"
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def tamago(cx, cy, a, b, rot=0):
    """卵の形の距離(1が殻)。a=横の半径 b=縦の半径。上がとがる"""
    r = np.deg2rad(rot)
    x, y = xx - cx, yy - cy
    x, y = x * np.cos(r) + y * np.sin(r), -x * np.sin(r) + y * np.cos(r)
    return np.hypot(x / (a * (1 + .16 * np.clip(y / b, -1.3, 1.3))), y / b)


def bokasi(a, s):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s)), np.float32)[..., None] / 255


def hanga_tamago(im):
    im = im.convert("RGB")
    s = im.width / 2212
    im = im.crop([int(v * s) for v in (90, 95, 2120, 95 + 2030 * 9 / 16)]).resize((W, H), Image.LANCZOS)
    pos = dict(cx=.5, cy=.5, zoom=1.0, contrast=1.3)
    soto = np.asarray(t.hanga(im, (2, 12, 10), (44, 104, 84), (14, 50, 42), vig=.45, **pos).convert("RGB"), np.float32)
    naka = np.asarray(t.hanga(im, (30, 3, 3), (255, 186, 72), (232, 84, 20), vig=.12, **pos).convert("RGB"), np.float32)
    d = tamago(655, 362, 322, 500, -82)                       # 横にねた卵。とがった先は左
    m = np.clip((1 - d) * 180, 0, 1)[..., None]
    naka = naka * np.clip(1.12 - .45 * np.clip(d - .55, 0, 1) ** 1.2 * 2, .4, 1.15)[..., None]      # 殻の丸み
    kage = np.exp(-(((xx - 180) / 90) ** 2 + ((yy - 590) / 80) ** 2))[..., None]     # 左下の小屋の柱(十字に見える)は暗くする
    soto = soto * (1 - kage) + np.array((10, 38, 32), np.float32) * kage
    img = soto * (1 - m) + naka * m + bokasi(np.clip(1 - d, 0, 1) > 0, 45) * (1 - m) * np.array((190, 80, 14), np.float32) * .75
    rim = np.exp(-((d - 1) / .011) ** 2)[..., None]
    img = img * (1 - rim) + np.array((255, 236, 180), np.float32) * rim
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def sekkeizu(seed=8):
    """暗い紫の宇宙にうかぶ、すきとおった金色の卵。中に二重らせん。上の1段だけ水色"""
    rnd = np.random.default_rng(seed)
    n1, n2 = noise(12, 3, 6, .6), noise(31, 4, 6, .6)
    bg = np.array((12, 5, 34), np.float32) + n1[..., None] ** 2 * np.array((110, 22, 130), np.float32) + n2[..., None] ** 3 * np.array((20, 40, 140), np.float32)
    star = (rnd.random((H, W)) > .9985) * rnd.uniform(.3, 1, (H, W))
    bg += bokasi(star, .7) * 430
    cx, cy, a, b = 640, 362, 300, 346
    d = tamago(cx, cy, a, b)
    m = np.clip((1 - d) * 170, 0, 1)[..., None]
    bg += (bokasi(d < 1, 18) * .5 + bokasi(d < 1, 80) * .9) * np.array((255, 130, 30), np.float32) * .8
    body = (.10 + .95 * np.clip(d, 0, 1) ** 5)[..., None] * np.array((255, 165, 50), np.float32) + n2[..., None] ** 2 * np.array((120, 40, 20), np.float32)
    hi = np.exp(-(((xx - 500) * .8 + (yy - 190) * .6) / 26) ** 2 - ((-(xx - 500) * .6 + (yy - 190) * .8) / 85) ** 2)[..., None]
    img = bg * (1 - m) + (body + bg * .22) * m
    # らせん
    S = 2
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    q = ImageDraw.Draw(lay)
    items, amp, per = [], 128, 400
    th = lambda y: (y - 60) / per * 2 * np.pi + .75
    lim = lambda y: 1 if 62 < y < 672 else 0
    for i, y in enumerate(np.arange(70, 670, 27)):
        s = np.sin(th(y)) * amp
        if abs(s) > 22:
            items.append((-.05, "r", y, s, i))
    for y in np.arange(62, 672, 2.2):
        for ph in (0, np.pi):
            items.append((np.cos(th(y) + ph), "b", y, np.sin(th(y) + ph) * amp, 0))
    ys = [v[2] for v in items if v[1] == "r" and abs(v[3]) > 105 and v[2] < 235]
    kawari = ys[len(ys) // 2]                                 # 変わった1段
    for z, ty, y, s, i in sorted(items, key=lambda v: v[0]):
        if ty == "r":
            c1, c2 = ((60, 235, 255), (190, 255, 255)) if y == kawari else ((255, 120, 60), (255, 205, 90))
            w = 17 if y == kawari else 11
            q.line(((cx - s * .93) * S, y * S, cx * S, y * S), fill=c1 + (255,), width=w * S)
            q.line((cx * S, y * S, (cx + s * .93) * S, y * S), fill=c2 + (255,), width=w * S)
        else:
            r, v = 12 + 4 * z, .78 + .22 * z
            q.ellipse(((cx + s - r) * S, (y - r) * S, (cx + s + r) * S, (y + r) * S), fill=(int(255 * v), int(244 * v), int(215 * v), 255))
    lay = lay.resize((W, H), Image.LANCZOS)
    L = np.asarray(lay, np.float32)
    al = L[..., 3:] / 255
    img += (bokasi(al[..., 0], 9) * .6 + bokasi(al[..., 0], 30) * .5) * np.array((255, 150, 50), np.float32) * m
    # 立体に見えるように、ふちを明るく
    gy, gx = np.gradient(bokasi(al[..., 0], 2.5)[..., 0])
    img = img * (1 - al) + (L[..., :3] + (np.clip((gx + gy) * 6, -.6, .8) * 120)[..., None]) * al
    g = np.exp(-((yy - kawari) / 26) ** 2 - ((xx - cx) / 190) ** 4)[..., None]
    img += g * np.array((20, 170, 230), np.float32) * .55
    img += hi * 150
    return Image.fromarray(np.clip(t.zara(img, 6), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    a = hanga_tamago(Image.open(sys.argv[2]))
    b = Image.open(sys.argv[3]).convert("RGB")
    b = ImageEnhance.Color(ImageEnhance.Contrast(b).enhance(1.12)).enhance(1.15).convert("RGBA")
    return [("案1_卵の中のオンドリ", t.ichigyou(a, MOJI)), ("案2_色のはじける卵", t.ichigyou(b, MOJI)), ("案3_卵の中の設計図", t.ichigyou(sekkeizu(), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "tamagoS")
