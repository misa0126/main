"""ペストの仮面の回(台帳ニッチ版 No.138)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも、企画台帳の「鳥の仮面の医者」。
  案1 デルタ風: フュルストの版画「ローマのくちばし先生」(1656年ごろ、著作権切れ)。医者は赤い炎の色、まわりは暗い青
  案2 るーい風: 青緑とオレンジの煙の中の、仮面の医者(AIの絵。scripts/naze_pest_kamen_bg.py)
  案3: 薬草と花でできたくちばしの仮面(形は描き、葉と花の絵を流しこむ)。まわりはくさい空気の黄色いもや
PYTHONPATH=. python scripts/naze_pest_kamen_thumb.py <出力フォルダ> <版画.jpg> <案2の絵.png> <葉と花の絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "鳥の仮面の医者"
# 853x1190 の版画で測った、医者の形
ISHA = [(357, 24), (400, 17), (470, 18), (506, 28), (503, 60), (545, 90), (540, 100), (480, 98), (478, 120), (500, 165), (560, 225), (580, 250), (582, 380), (596, 600), (290, 600), (330, 400), (300, 440), (262, 500),
        (240, 560), (195, 560), (150, 520), (128, 480), (190, 465), (195, 440), (240, 380), (290, 290), (345, 230), (385, 195), (388, 172), (368, 150), (330, 147), (283, 160), (280, 150), (310, 112), (366, 90), (318, 76), (330, 66), (366, 60)]
TSUE = [(60, 95), (190, 565)]


def hanga(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).copy()
    z, x0, y0 = 1.58, 22, 8                                  # 拡大と、切り取る左上
    m0 = Image.new("L", im.size, 0)
    e = ImageDraw.Draw(m0)
    e.polygon(ISHA, fill=255); e.line(TSUE, fill=255, width=6); e.polygon([(0, 78), (45, 48), (68, 48), (128, 78), (62, 102)], fill=255)   # 杖と、つばさの砂時計
    body = np.asarray(m0.filter(ImageFilter.MaxFilter(3))) > 0
    sky = a[82:158][::-1]                                     # 上の字の札を、空の線で消す
    sky = np.concatenate([sky, sky[::-1]])[-84:]
    sky = sky[:, np.abs((np.arange(853) - 610) % 480 - 240) + 610]   # 医者と砂時計のない右の空を、折り返してならべる
    a[:84] = np.where(body[:84, :, None], a[:84], sky)
    im = Image.fromarray(a).crop((x0, y0, int(x0 + W / z), int(y0 + H / z))).resize((W, H), Image.LANCZOS)
    m = m0.crop((x0, y0, int(x0 + W / z), int(y0 + H / z))).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))
    out = t.hanga(im, (3, 8, 24), (92, 128, 168), (26, 48, 86), contrast=1.2, vig=.45)
    out.paste(t.hanga(im, (24, 2, 6), (255, 232, 176), (222, 62, 30), contrast=1.35, vig=.2), (0, 0), m)
    return out


def curve(pts, n=16):
    L, c = [], len(pts)
    for i in range(c):
        p = [np.array(pts[(i + j) % c], float) for j in (-1, 0, 1, 2)]
        for u in np.linspace(0, 1, n, endpoint=False):
            L.append(tuple(.5 * (2 * p[1] + (p[2] - p[0]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u ** 2 + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * u ** 3)))
    return L


def mask_(draw, blur=1.0):
    m = Image.new("L", (W * 2, H * 2), 0)
    draw(ImageDraw.Draw(m), lambda ps: [(x * 2, y * 2) for x, y in ps])
    return np.asarray(m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255


def bl(m, b):
    return np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(b)), np.float32) / 255


def yakusou(path):
    """薬草でできた仮面。黒い帽子と丸いガラスの目、右へのびるくちばし"""
    tex = np.asarray(ImageEnhance.Color(Image.open(path).convert("RGB").resize((1152, 648), Image.LANCZOS)).enhance(1.25), np.float32)
    tex = np.pad(tex, ((72, 0), (128, 0), (0, 0)), mode="reflect")
    n1, n2 = noise(12, 3, 6, .6)[..., None], noise(31, 4, 6, .6)[..., None]
    img = np.array((120, 40, 8), np.float32) + n1 ** 1.5 * np.array((150, 130, 40), np.float32) + n2 ** 2 * np.array((60, 70, 40), np.float32)
    face = curve([(400, 92), (560, 84), (700, 92), (770, 118), (900, 132), (1040, 150), (1140, 190), (1205, 246), (1110, 232), (980, 232), (850, 250), (765, 290), (700, 350), (690, 460), (740, 580), (860, 740), (240, 740), (330, 560), (385, 420), (380, 250)])
    kao = mask_(lambda d, s: d.polygon(s(face), fill=255), 1.5)
    boushi = mask_(lambda d, s: (d.polygon(s(curve([(395, -40), (700, -40), (712, 40), (700, 92), (550, 104), (400, 92), (390, 40)])), fill=255),
                                 d.polygon(s(curve([(215, 84), (330, 62), (550, 72), (770, 58), (880, 78), (790, 112), (560, 128), (320, 118)])), fill=255)), 1.2)
    for b, w in ((14, .5), (60, .6)):
        img += bl(np.maximum(kao, boushi), b)[..., None] * np.array((120, 110, 60), np.float32) * w
    # 丸みの影: ふちほど暗く、上から光
    inn = np.clip((bl(kao, 26) - .5) * 2, 0, 1)
    c = tex * (.5 + .9 * inn)[..., None]
    img = img * (1 - kao[..., None]) + c * kao[..., None]
    ku = mask_(lambda d, s: d.line(s([(1180, 234), (1080, 204), (960, 194), (860, 200), (785, 222)]), fill=255, width=12, joint="curve"), 2.0) * kao   # くちばしの合わせ目
    img *= 1 - .85 * ku[..., None]
    rim = np.clip(kao - bl(kao, 3), 0, 1) * 2                 # 明るいふち
    img += rim[..., None] * np.array((190, 230, 120), np.float32) * .6
    # 帽子
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = bl(boushi, 5); gy, gx = np.gradient(g)
    hat = np.array((22, 16, 32), np.float32) + (np.clip((gy + gx * .4) * 14, 0, 1) * 150)[..., None] * np.array((.75, .6, 1)) + (noise(5, 24, 4, .7) * 14)[..., None]
    sh = np.roll(bl(boushi, 12), 20, 0) * kao                 # つばの影
    img *= 1 - .6 * sh[..., None]
    img = img * (1 - boushi[..., None]) + hat * boushi[..., None]
    # 目
    cx, cy, R = 668, 184, 50
    r = np.hypot(xx - cx, yy - cy)
    al = lambda q: np.clip(q - r + .5, 0, 1)[..., None]
    img *= 1 - .7 * np.exp(-np.clip(r - R - 12, 0, None) / 14)[..., None]
    a = al(R + 13); ang = np.arctan2(yy - cy, xx - cx)
    ring = np.array((214, 150, 62), np.float32) * (.75 + .45 * np.sin(-ang + .8 - np.pi / 2 + np.pi / 2))[..., None]
    img = img * (1 - a) + ring * a
    a = al(R); glass = np.array((10, 8, 26), np.float32) + np.exp(-np.hypot(xx - cx - 14, yy - cy - 20) / 30)[..., None] * np.array((255, 180, 60), np.float32) * .8
    img = img * (1 - a) + glass * a
    img += np.exp(-(np.hypot((xx - cx + 17) / 1.3, yy - cy + 20) / 10) ** 4)[..., None] * 215
    v = 1 - .45 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H / 2) / (H * .75)) - .45, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * v[..., None], 6), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    b = ImageEnhance.Contrast(Image.open(sys.argv[3]).convert("RGB")).enhance(1.05).convert("RGBA")
    return [("案1_昔の版画の医者", t.ichigyou(hanga(sys.argv[2]), MOJI, width=1200)), ("案2_煙の中の医者", t.ichigyou(b, MOJI, width=1200)),
            ("案3_薬草でできた仮面", t.ichigyou(yakusou(sys.argv[4]), MOJI, width=1200))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "pestK")
