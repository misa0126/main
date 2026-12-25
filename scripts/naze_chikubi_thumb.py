"""男の乳首の回(台帳ニッチ版 No.25)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも、企画台帳の「男の乳首の謎」。
  案1 デルタ風: ファルネーゼのヘラクレス像の版画(1562年。Wellcome Collection V0035859、著作権切れ)。胸の2か所だけ光る
     https://iiif.wellcomecollection.org/image/V0035859/full/2400,/0/default.jpg
  案2 るーい風: 絵の具のはじけるアポロン像(scripts/naze_chikubi_bg.py)
  案3: 体の設計図。乳首だけ最初から書いてある
PYTHONPATH=. python scripts/naze_chikubi_thumb.py <出力フォルダ> <版画.jpg> <案2の絵 ai_0.45.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "男の乳首の謎"


def hikari(img, pts, col, core=9):
    """小さな光の点"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    for cx, cy in pts:
        r = np.hypot(x - cx, y - cy)
        img += (np.exp(-(r / 62) ** 1.3) * .75 + np.exp(-(r / 22) ** 2) * .8)[..., None] * np.array(col, np.float32)
        img += np.exp(-(r / core) ** 4)[..., None] * 200
    return img


def hercules(path):
    im = Image.open(path).convert("RGB").resize((2334, 3391))
    im = im.crop((420, 228, 2110, 1178)).resize((W, H), Image.LANCZOS)
    pos = dict(contrast=1.25, vig=.45)
    a = t.hanga(im, (2, 12, 12), (92, 150, 140), (18, 62, 62), **pos)       # まわりは暗い緑
    b = t.hanga(im, (22, 6, 4), (255, 232, 190), (196, 104, 62), **pos)     # 体は赤銅色
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(x, y - 21) if y < 720 else (x, y) for x, y in KARADA], fill=255)
    a.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(3)))
    o = hikari(np.asarray(a.convert("RGB"), np.float32) * .92, [(427, 547), (718, 545)], (255, 190, 40), 8)
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).convert("RGBA")


KARADA = [(548, 150), (556, 80), (600, 42), (660, 28), (730, 40), (785, 80), (803, 130), (795, 185), (768, 200), (764, 262), (740, 300), (800, 312), (880, 335), (930, 370), (955, 420), (962, 470), (1000, 540), (1030, 620),
          (1045, 720), (905, 720), (880, 560), (850, 480), (818, 468), (795, 500), (770, 600), (760, 720), (0, 720), (22, 650), (60, 590), (120, 520), (170, 460), (200, 390), (240, 345), (330, 320), (420, 290), (500, 250), (545, 200)]


def sekkeizu(seed=5):
    """青い設計図の紙に、白い線の男の体。乳首の2点だけ黄色く光る"""
    S = 3
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    n = noise(8, 3, 6, .6)[..., None]
    o = np.array((8, 44, 112), np.float32) + n * np.array((14, 46, 74), np.float32)
    for q, v in ((32, 9), (160, 20)):                                      # 方眼
        o += (((x % q) < 1.3) | ((y % q) < 1.3))[..., None] * v
    li, th = Image.new("L", (W * S, H * S), 0), Image.new("L", (W * S, H * S), 0)
    d, e = ImageDraw.Draw(li), ImageDraw.Draw(th)
    c = W / 2

    def cur(pts, w=7, both=True, dr=d):
        p = [np.array(pts[0], float)] + [np.array(v, float) for v in pts] + [np.array(pts[-1], float)]
        L = []
        for a, b, g, f in zip(p, p[1:], p[2:], p[3:]):
            for u in np.linspace(0, 1, 24):
                L.append(.5 * (2 * b + (g - a) * u + (2 * a - 5 * b + 4 * g - f) * u ** 2 + (3 * b - a - 3 * g + f) * u ** 3))
        for s in (1, -1) if both else (1,):
            dr.line([((c + s * X) * S, Y * S) for X, Y in L], fill=255, width=int(w * S), joint="curve")
            for X, Y in (L[0], L[-1]):
                dr.ellipse(((c + s * X - w / 2) * S, (Y - w / 2) * S, (c + s * X + w / 2) * S, (Y + w / 2) * S), fill=255)
    cur([(0, 8), (62, 22), (92, 70), (90, 130), (66, 182), (30, 212), (0, 218)])           # 頭
    cur([(90, 100), (108, 98), (108, 130), (88, 146)], 6)                                 # 耳
    cur([(58, 192), (62, 235), (100, 262), (200, 284), (290, 310), (350, 372), (376, 470), (398, 590), (420, 730)])   # 首から腕の外
    cur([(262, 445), (268, 520), (262, 620), (246, 730)])                                 # わき腹
    cur([(262, 445), (290, 540), (308, 640), (316, 730)])                                 # 腕の内
    cur([(18, 292), (90, 286), (180, 300)], 5)                                            # 鎖骨
    cur([(262, 470), (246, 548), (208, 596), (100, 606), (8, 584)], 5)                    # 胸
    cur([(0, 470), (0, 584), (0, 730)], 4, False)
    cur([(14, 690), (70, 700), (120, 690)], 4)
    # 寸法の線
    P = [(-168, 548), (168, 548)]
    for X, Y in P:
        s = 1 if X > 0 else -1
        e.ellipse(((c + X - 34) * S, (Y - 34) * S, (c + X + 34) * S, (Y + 34) * S), outline=255, width=3 * S)
        for a, b in (((X - 52, Y), (X - 22, Y)), ((X + 22, Y), (X + 52, Y)), ((X, Y - 52), (X, Y - 22)), ((X, Y + 22), (X, Y + 52))):
            e.line(((c + a[0]) * S, a[1] * S, (c + b[0]) * S, b[1] * S), fill=255, width=3 * S)
    for X in (-560, 560):
        e.line(((c + X) * S, 40 * S, (c + X) * S, 500 * S), fill=130, width=2 * S)
        for Y in range(40, 501, 23):
            q = 20 if (Y - 40) % 115 == 0 else 10
            e.line(((c + X - q) * S, Y * S, (c + X + q) * S, Y * S), fill=130, width=2 * S)
    for Y in (12, 292):
        for X in range(-540, 540, 26):
            if abs(X) > 120 + (Y > 100) * 230:
                e.line(((c + X) * S, Y * S, (c + X + 14) * S, Y * S), fill=110, width=2 * S)
    li, th = (np.asarray(v.resize((W, H), Image.LANCZOS), np.float32) / 255 for v in (li, th))
    g = Image.fromarray((li * 255).astype(np.uint8))
    o += np.asarray(g.filter(ImageFilter.GaussianBlur(10)), np.float32)[..., None] / 255 * np.array((60, 150, 230)) * .9
    chalk = .8 + .3 * noise(3, 60, 3, .7)
    o = o * (1 - li[..., None]) + (li * chalk)[..., None] * np.array((232, 246, 255))
    near = np.clip(1.6 - np.minimum.reduce([np.hypot(x - c - X, y - Y) for X, Y in P]) / 50, 0, 1)[..., None]
    o = o * (1 - th[..., None] * .8) + th[..., None] * .8 * (np.array((255, 225, 90)) * near + np.array((190, 222, 250)) * (1 - near))
    o = hikari(o.astype(np.float32), [(c + X, Y) for X, Y in P], (255, 185, 20), 11)
    v = 1 - .55 * np.clip(np.hypot((x - W / 2) / (W * .62), (y - H / 2) / (H * .75)) - .4, 0, 1)
    return Image.fromarray(np.clip(t.zara(o * v[..., None], 8, seed), 0, 255).astype(np.uint8)).convert("RGBA")


def apollo(path):
    b = Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS)
    b = ImageEnhance.Color(ImageEnhance.Contrast(b).enhance(1.12)).enhance(1.3)
    o = np.asarray(b, np.float32) * 1.18
    rnd = np.random.default_rng(2)                                         # 飛びちる絵の具のつぶ
    p = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(p)
    for _ in range(420):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.gamma(1.4, 1.5) + .6
        if 380 < x < 960:
            continue
        d.ellipse((x - r, y - r, x + r, y + r), fill=(60, 130, 255) if x < 500 else (255, 110, 60) if rnd.random() < .6 else (240, 70, 200))
    o += np.asarray(p.filter(ImageFilter.GaussianBlur(.8)), np.float32) * .9 + np.asarray(p.filter(ImageFilter.GaussianBlur(9)), np.float32) * 1.2
    o = hikari(o, [(586, 567), (803, 529)], (255, 190, 50), 8)
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    b = apollo(sys.argv[3])
    return [("案1_ヘラクレス像の版画", t.ichigyou(hercules(sys.argv[2]), MOJI, width=1120)), ("案2_絵の具のアポロン像", t.ichigyou(b, MOJI, width=1120)),
            ("案3_体の設計図", t.ichigyou(sekkeizu(), MOJI, width=1120))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "chikubiG")
