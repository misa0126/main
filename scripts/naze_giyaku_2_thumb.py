"""偽薬の回(台帳ニッチ版 No.13)のサムネ、背景の描き直し(前の3案は「気にいらないから背景変えて」)。文字は同じ「偽薬が効く理由」。
主役が文字の上と下にはっきり見える形にした。
  案1 デルタ風: 痛みにたえる顔の版画(Wellcome Collection V0009352、著作権切れ)と、口もとの光る白い粒
     https://iiif.wellcomecollection.org/image/V0009352/full/1800,/0/default.jpg
  案2 るーい風: エメラルド色の薬瓶と、あふれる白い粒(AIの絵。scripts/naze_giyaku_2_bg.py)
  案3: 夕焼けの海からのぼる巨大な錠剤と、それを見る人(空と海はAIの絵)
PYTHONPATH=. python scripts/naze_giyaku_2_thumb.py <出力フォルダ> <版画.jpg> <瓶の絵.png> <海の絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "偽薬が効く理由"
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
A = lambda im: np.asarray(im, np.float32)
I = lambda a: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def jou(cx, cy, r, sq=1.0, rot=0.0, warm=(255, 250, 240), cool=(150, 140, 175), sen=True):
    """白い錠剤(ふちが丸く、真ん中に割る線)。色と形を返す"""
    c, s = np.cos(rot), np.sin(rot)
    u, v = ((X - cx) * c + (Y - cy) * s) / r, (-(X - cx) * s + (Y - cy) * c) / (r * sq)
    d = np.hypot(u, v)
    al = np.clip((1 - d) * r / 1.3, 0, 1)
    ramp = np.clip((d - .80) / .20, 0, 1)                    # ふちの面取り
    light = -(u * .55 + v * .83)                             # 左上から光
    lum = .80 + .10 * light + ramp * light * .42
    lum -= np.exp(-((d - .80) / .012) ** 2) * .10
    if sen:                                                  # 割る線
        g = np.exp(-(u / .028) ** 2) * (d < .82)
        g2 = np.exp(-((u - .045) / .02) ** 2) * (d < .82)
        lum = lum - g * .34 + g2 * .14
    lum = np.clip(lum + (noise(8, 40, 3, .6) - .5) * .05, 0, 1.1)[..., None]
    return np.array(cool, np.float32) * (1 - lum) + np.array(warm, np.float32) * lum, al[..., None]


def kao(path):
    im = Image.open(path).convert("L")
    q = .82
    im = im.resize((int(im.width * q), int(im.height * q)), Image.LANCZOS)
    ox, oy = 120, 612
    im = im.crop((ox, oy, ox + W, oy + H))
    g = A(im.filter(ImageFilter.UnsharpMask(8, 80, 0)))
    lo, hi = np.percentile(g, (2, 90))
    g = np.clip((g - lo) / (hi - lo), 0, 1)
    z = 1800 / 692 * q                                       # 692幅で測った形
    p = [((x - 900) * z - ox, (y - 555) * z - oy) for x, y in
         [(1010, 900), (1000, 800), (1030, 720), (1100, 680), (1130, 655), (1300, 645), (1420, 690), (1490, 780), (1505, 900), (1480, 960), (1475, 1100), (1440, 1130), (1415, 1150), (1420, 1200), (1500, 1200), (1540, 1240), (1580, 1445),
          (1150, 1445), (1150, 1260), (1165, 1180), (1130, 1140), (1122, 1100), (1100, 1075), (1112, 1045), (1085, 1040), (1064, 1025), (1068, 985), (1052, 955), (1060, 920), (1040, 905)]]
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(p, fill=255)
    m = A(m.filter(ImageFilter.GaussianBlur(3)))[..., None] / 255
    px, py, pr = 262, 566, 74
    dist = np.hypot(X - px, Y - py)
    near = np.exp(-dist / 330)[..., None]                    # 粒の光が顔に当たる
    g = g[..., None]
    lit = .84 + .5 * near
    face = (np.array((38, 4, 10)) * (1 - g) + np.array((246, 92, 40)) * g) * lit
    face = face * (1 - .55 * near * g) + np.array((255, 214, 150)) * .62 * near * g
    n = noise(14, 3, 6, .6)[..., None]
    bg = np.array((4, 20, 30)) + n ** 2 * np.array((16, 84, 98)) - (1 - g) * 14
    img = bg * (1 - m) + face * m
    img += (np.exp(-dist / 95) * .9 + np.exp(-dist / 260) * .32)[..., None] * np.array((255, 225, 170))
    c, a = jou(px, py, pr, .86, -.3, warm=(255, 253, 246), cool=(190, 160, 150))
    img = img * (1 - a) + c * a
    v = 1 - .5 * np.clip(np.hypot((X - W * .42) / (W * .62), (Y - H / 2) / (H * .75)) - .4, 0, 1)
    return I(t.zara(img * v[..., None], 9)).convert("RGBA")


def umi(path):
    a = Image.open(path).convert("RGB")
    a = ImageEnhance.Contrast(a.resize((1660, 934), Image.LANCZOS)).enhance(1.05)
    hz0 = int(934 * .513)                                    # 元の水平線
    hz = 520
    a = A(a.crop((190, hz0 - hz, 190 + W, hz0 - hz + H))) if hz0 >= hz else A(a.resize((W, int(H * hz / (H * .513))), Image.LANCZOS).crop((0, 0, W, H)))
    cx, cy, r = 640, 372, 330
    c, al = jou(cx, cy, r, 1, -.22, warm=(255, 250, 244), cool=(128, 60, 160))
    d = np.hypot(X - cx, Y - cy)
    f = np.clip((Y - 60) / 460, 0, 1)[..., None]
    c = c * (1 - .42 * f) + np.array((255, 128, 170)) * .42 * f    # 下は夕焼けの色
    a = a * .80 + (np.exp(-np.clip(d - r, 0, None) / 95) * .62 + np.exp(-np.clip(d - r, 0, None) / 24) * .3)[..., None] * np.array((255, 176, 190))
    al = al * np.clip((hz - Y) / 1.5, 0, 1)[..., None]
    a = a * (1 - al) + c * al
    # 海にうつる光
    dep = np.clip((Y - hz) / (H - hz), 0, 1)
    rnd = np.random.default_rng(4)
    wave = np.zeros((H, W), np.float32)                      # 横に細長い光の切れはし
    e = Image.new("L", (W, H), 0); w = ImageDraw.Draw(e)
    for _ in range(1500):
        q = rnd.random() ** 1.3
        x, y, l = cx + rnd.normal(0, 150 - 40 * q), hz + 2 + q * (H - hz), rnd.uniform(6, 34) * (.6 + 1.6 * q)
        w.ellipse((x - l, y - .5 - 1.6 * q, x + l, y + .5 + 1.6 * q), fill=int(rnd.uniform(90, 255)))
    wave = A(e.filter(ImageFilter.GaussianBlur(.9))) / 255
    path_ = np.exp(-((X - cx) / 330) ** 2) * (Y > hz) * (.22 + .8 * wave) * (1 - .25 * dep)
    a = a * (1 - .3 * (Y > hz))[..., None] + path_[..., None] * np.array((255, 226, 214)) * .85
    # 見上げる人(うしろ姿)
    S = 4
    m = Image.new("L", (W * S, H * S), 0); e = ImageDraw.Draw(m)
    bx, by, s = 640, 690, 1.45                               # 足もと
    q = lambda pts: [((bx + x * s) * S, (by + y * s) * S) for x, y in pts]
    e.ellipse([*q([(-9, -118)])[0], *q([(9, -96)])[0]], fill=255)
    e.polygon(q([(-4, -100), (4, -100), (6, -93), (19, -88), (22, -60), (20, -40), (15, -40), (15, -30), (12, 0), (3, 0), (1, -36), (-1, -36), (-3, 0), (-12, 0), (-15, -30), (-15, -40), (-20, -40), (-22, -60), (-19, -88), (-6, -93)]), fill=255)
    m = A(m.resize((W, H), Image.LANCZOS))[..., None] / 255
    ref = np.exp(-((X - bx) / 26) ** 2) * (Y > by) * .8
    a = a * (1 - ref[..., None])
    a = a * (1 - m) + np.array((26, 8, 44)) * m
    v = 1 - .45 * np.clip(np.hypot((X - W / 2) / (W * .62), (Y - H / 2) / (H * .75)) - .5, 0, 1)
    return I(t.zara(a * v[..., None], 6)).convert("RGBA")


def plans():
    b = Image.open(sys.argv[3]).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    return [("案1_痛む顔と白い粒", t.ichigyou(kao(sys.argv[2]), MOJI, width=1200)), ("案2_緑の瓶と白い粒", t.ichigyou(b, MOJI, width=1200)),
            ("案3_海からのぼる錠剤", t.ichigyou(umi(sys.argv[4]), MOJI, width=1200))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "giyakuH")
