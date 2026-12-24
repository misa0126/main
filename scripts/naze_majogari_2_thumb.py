"""魔女狩りの回(台帳ニッチ版 No.189)のサムネの作り直し。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「魔女が生まれた理由」。
1回目(naze_majogari_thumb.py)は「サムネ気にいらないから背景変えて」と言われた
  案1: ふつうの女の人の影だけが、魔女になっている(女の人はAIの油絵。影は描いた形)
  案2 るーい風: 村の上の嵐の雲が、魔女の帽子の形(AIの絵。scripts/naze_majogari_2_bg.py)
  案3 デルタ風: ろうそくを持つ魔女の版画(J. Kay 1805年。Wellcome Collection V0025881、著作権切れ)。紫の闇と金の光
PYTHONPATH=. python scripts/naze_majogari_2_thumb.py <出力フォルダ> <切り抜いた女の人.png> <雲の絵.png> <V0025881.jpg>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "魔女が生まれた理由"
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
C = lambda *v: np.array(v, np.float32)
im8 = lambda a: Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def glow(cx, cy, rx, ry, p=1.0):
    return np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2) ** p)[..., None]


def kage():
    """壁にうつった影だけが魔女"""
    n, g = noise(4, 4, 6, .6)[..., None], noise(9, 60, 3, .6)[..., None]
    lit = .16 + 1.0 * glow(800, 170, 620, 430)
    wall = C(236, 122, 40) * lit * (.72 + .5 * n) * (.9 + .2 * g)
    S = 2
    m = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    # 左を向いた横顔: 先の曲がった帽子・つば・かぎ鼻・とがったあご・髪・肩
    P = [(742, 118), (772, 88), (806, 48), (846, 14), (898, 2), (950, 16), (984, 44), (940, 40), (918, 50), (930, 80), (956, 118), (1010, 126), (1078, 128), (1130, 118), (1100, 142), (1036, 158), (985, 162),
         (1000, 200), (1012, 250), (1030, 300), (1090, 340), (1160, 400), (1210, 500), (1236, 720), (640, 720), (662, 520), (712, 400), (790, 330), (826, 292), (806, 276), (770, 272), (742, 262), (752, 246), (772, 236), (762, 226),
         (772, 216), (752, 212), (718, 222), (700, 214), (716, 196), (738, 178), (752, 160), (700, 154), (646, 138), (612, 112), (660, 124)]
    d.polygon([(x * S, y * S) for x, y in P], fill=255)
    m = np.asarray(m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3.2)), np.float32)[..., None] / 255
    img = wall * (1 - m * .93) + C(20, 4, 14) * m * .9
    w = Image.open(sys.argv[2]).convert("RGBA")
    q = .56
    w = w.resize((round(w.width * q), round(w.height * q)), Image.LANCZOS)
    x0, y0 = 28, 6 - round(65 * q)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lay.paste(w, (x0, y0))
    a = np.asarray(lay, np.float32)
    al = a[..., 3:] / 255 * np.clip((532 - yy) / 90, 0, 1)[..., None]     # 絵の下の切れ目は、やみに溶かす
    # 女の人のすぐ後ろの、うすい影
    s = np.asarray(lay.getchannel("A").filter(ImageFilter.GaussianBlur(26)), np.float32)[..., None] / 255
    img = img * (1 - .55 * s)
    rgb = np.clip((a[..., :3] - 18) * 1.32, 0, 255) * C(1.06, .98, .86)
    img = img * (1 - al) + rgb * al
    img *= 1 - .9 * np.clip((yy - 400) / 160, 0, 1)[..., None]     # 下はやみに溶かす
    img += glow(640, 760, 560, 150) * C(120, 46, 12) * (.7 + .6 * n)
    return im8(t.zara(img, 7)).convert("RGBA")


def rousoku():
    im = Image.open(sys.argv[4]).convert("L")
    im = im.resize((900, round(900 * im.height / im.width)), Image.LANCZOS)
    a = np.asarray(im, np.float32)
    q, ox, oy = .70, 392 - 243 * .70, -168 * .70             # 炎を「が」の真上に置く
    s = a[60:180, 420:840]                                   # まわりは、版画の暗い所の点々で広げる
    s = np.concatenate([s, s[::-1]], 0); s = np.concatenate([s, s[:, ::-1]], 1)
    hh, ww = int(H / q) + 2, int(W / q) + 2
    c = np.tile(s, (hh // s.shape[0] + 1, ww // s.shape[1] + 1))[:hh, :ww]
    dx, dy = int(ox / q), int(oy / q)
    y0, y1, x0, x1 = 168, 985, 60, 838
    p = a[y0:y1, x0:x1]
    e = lambda n, a_, b_: np.clip(np.minimum((np.arange(n) + 1) / a_, (n - np.arange(n)) / b_), 0, 1)
    w = e(p.shape[1], 40, 40)[None] * np.clip((p.shape[0] - np.arange(p.shape[0])) / 60, 0, 1)[:, None]
    Y, X = y0 + dy, x0 + dx
    h = min(p.shape[0], hh - Y)
    c[Y:Y + h, X:X + p.shape[1]] = c[Y:Y + h, X:X + p.shape[1]] * (1 - w[:h]) + p[:h] * w[:h]
    g = im8(c).resize((round(ww * q), round(hh * q)), Image.LANCZOS).crop((0, 0, W, H)).convert("RGB")
    kw = dict(contrast=1.25)
    yami = np.asarray(t.hanga(g, (10, 4, 30), (150, 96, 226), (62, 28, 128), vig=.45, **kw).convert("RGB"), np.float32)
    hi = np.asarray(t.hanga(g, (40, 8, 4), (255, 240, 176), (244, 128, 24), vig=.1, **kw).convert("RGB"), np.float32)
    fx, fy = 392, (555 - 168) * q
    l = np.clip(1.25 * glow(fx + 60, fy - 60, 360, 340, .9), 0, 1)
    img = yami * (1 - l) + hi * l
    img += glow(fx - 2, fy, 90, 100) * C(255, 170, 60) * .7 + glow(fx, fy, 300, 260) * C(120, 50, 10) * .5
    return im8(img).convert("RGBA")


def arashi():
    b = Image.open(sys.argv[3]).convert("RGB").resize((W, H), Image.LANCZOS)
    b = np.asarray(ImageEnhance.Color(ImageEnhance.Contrast(b).enhance(1.15)).enhance(1.35), np.float32)
    b = b * (1 - .45 * np.clip(np.hypot((xx - 640) / 760, (yy - 330) / 460) - .45, 0, 1)[..., None])      # まわりを暗くして、帽子の雲に目を集める
    b = b + glow(640, 250, 520, 120) * C(70, 62, 24)                                                       # 雲の下の、金色の空
    return im8(t.zara(b, 5)).convert("RGBA")


def plans():
    b = arashi()
    return [("案1_影だけが魔女", t.ichigyou(kage(), MOJI)), ("案2_魔女の帽子の嵐", t.ichigyou(b, MOJI)), ("案3_ろうそくの魔女", t.ichigyou(rousoku(), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "majoM")
