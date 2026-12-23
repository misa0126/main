"""酸素の回(台帳ニッチ版 No.12)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも、企画台帳の「酸素という猛毒」。
  案1 デルタ風: プリーストリーの気体の実験の版画(1774年の本。Wellcome Collection L0077125、著作権切れ)。ガラスの筒とネズミのびんの中だけ毒の緑に光る
     https://iiif.wellcomecollection.org/image/L0077125/full/2400,/0/default.jpg
  案2 るーい風: 毒の煙がうずまく肺(AIの絵。scripts/naze_sanso_bg.py)
  案3: 水の中を上る泡が集まってできたどくろ
PYTHONPATH=. python scripts/naze_sanso_thumb.py <出力フォルダ> <版画.jpg> <AIの絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "酸素という猛毒"
# ガラスの中(元の絵 2401x2036 の位置)
BIN = [[(2 * x, 2 * y) for x, y in ((a, b), (c, b), (c, d), (a, d))] for a, b, c, d in
       ((297, 382, 357, 578), (395, 354, 453, 548), (514, 120, 566, 425), (637, 172, 711, 480), (977, 288, 1045, 572), (920, 424, 956, 590), (840, 520, 881, 755), (561, 632, 699, 838))]


def hanga(path):
    im = Image.open(path).convert("RGB")
    im = im.resize((2400, 2036), Image.LANCZOS)
    e = ImageDraw.Draw(im)
    for x, y in ((938, 409), (608, 313), (1011, 273), (720, 192)):      # 図の番号の字を消す
        e.ellipse((2 * x - 17, 2 * y - 15, 2 * x + 17, 2 * y + 15), fill=(236, 228, 212))
    import cv2
    a, n = np.asarray(im), np.zeros((im.height, im.width), np.uint8)      # Fig.1 と a の字を、まわりの線でうめる
    n[2 * 636:2 * 660, 2 * 478:2 * 530] = n[2 * 658:2 * 678, 2 * 422:2 * 440] = 1
    dark = cv2.dilate(((cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY), (0, 0), 2.5) < 150) * n).astype(np.uint8), np.ones((7, 7)))
    im = Image.fromarray(cv2.inpaint(a, dark, 5, cv2.INPAINT_TELEA))
    x0, y0, w = 246, 548, 2040
    z = W / w
    im = im.crop((x0, y0, x0 + w, y0 + int(w * 9 / 16))).resize((W, H), Image.LANCZOS)
    pos = dict(contrast=1.3, vig=.45)
    a = t.hanga(im, (7, 8, 22), (112, 96, 150), (46, 36, 82), **pos)
    b = t.hanga(im, (4, 26, 10), (240, 255, 150), (110, 215, 40), **pos)
    m = Image.new("L", (W, H), 0)
    e = ImageDraw.Draw(m)
    for pts in BIN:
        e.polygon([((x - x0) * z, (y - y0) * z) for x, y in pts], fill=255)
    a.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(3)))
    out = np.asarray(a.convert("RGB"), np.float32)
    for r, g in ((22, .55), (80, .5)):
        out += np.asarray(m.filter(ImageFilter.GaussianBlur(r)), np.float32)[..., None] / 255 * np.array((70, 190, 30), np.float32) * g
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")


def dokuro_mask():
    """どくろの形(白=骨)。目は文字の上、歯は文字の下に出る大きさ"""
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    c = W / 2
    d.ellipse((c - 330, -70, c + 330, 460), fill=255)
    d.rounded_rectangle((c - 262, 300, c + 262, 470), 70, fill=255)
    d.rounded_rectangle((c - 178, 400, c + 178, 672), 60, fill=255)
    for s in (-1, 1):
        d.ellipse((c + s * 150 - 98, 92, c + s * 150 + 98, 272), fill=0)
    d.polygon([(c, 285), (c - 48, 385), (c + 48, 385)], fill=0)
    for i in range(-2, 3):
        d.rounded_rectangle((c + i * 62 - 6, 545, c + i * 62 + 6, 690), 6, fill=0)
    return m


def awa(seed=4):
    rnd = np.random.default_rng(seed)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    n = noise(9, 3, 6, .6)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H)), np.float32) / 255
    q = np.clip(1 - y / H, 0, 1)
    img = np.array((2, 14, 30), np.float32) + (q ** 1.6 * (.55 + .6 * n))[..., None] * np.array((4, 92, 112), np.float32)
    ray = np.clip(sum(np.sin((x - W / 2) / (y + 260) * f + p) for f, p in ((9, 1), (17, 2.2), (31, .5))) / 3, 0, 1)
    img += (ray * q ** 1.4)[..., None] * np.array((20, 90, 90), np.float32)
    m = dokuro_mask()
    M = np.asarray(m) > 128
    glow = np.asarray(m.filter(ImageFilter.GaussianBlur(46)), np.float32) / 255
    img = img * (1 - .35 * glow[..., None]) + glow[..., None] * np.array((60, 20, 16), np.float32)
    # 泡を、大きいものから重ならないように詰める
    dist = np.zeros((H, W), np.float32)
    try:
        import cv2
        dist = cv2.distanceTransform(M.astype(np.uint8), cv2.DIST_L2, 5)
    except ImportError:
        pass
    ys, xs = np.where(M)
    bub = []
    free = dist.copy()
    for rmax, rmin, tries in ((34, 22, 900), (22, 13, 2500), (13, 7, 6000), (7, 3.5, 12000)):
        for i in rnd.integers(0, len(ys), tries):
            r = min(free[ys[i], xs[i]], rmax)
            if r < rmin:
                continue
            cx, cy = float(xs[i]), float(ys[i])
            bub.append((cx, cy, r - .6, 1))
            a, b, c_, d_ = int(max(0, cy - r - 36)), int(cy + r + 36), int(max(0, cx - r - 36)), int(cx + r + 36)
            free[a:b, c_:d_] = np.minimum(free[a:b, c_:d_], np.hypot(x[a:b, c_:d_] - cx, y[a:b, c_:d_] - cy) - r)
    # まわりを上る、はぐれた泡
    for _ in range(170):
        cx, cy, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.gamma(2, 3.2) + 2
        if dist[int(cy), int(cx)] == 0 and abs(cx - W / 2) > 345:
            bub.append((cx, cy, min(r, 26), 0))
    warm, cold = np.array((255, 92, 58), np.float32), np.array((90, 215, 225), np.float32)
    for cx, cy, r, on in bub:
        a, b, c_, d_ = int(max(0, cy - r - 2)), int(min(H, cy + r + 3)), int(max(0, cx - r - 2)), int(min(W, cx + r + 3))
        yy, xx = y[a:b, c_:d_] - cy, x[a:b, c_:d_] - cx
        e = np.hypot(xx, yy) / r
        al = np.clip((1 - e) * r, 0, 1)
        col = warm if on else cold
        body = (.46 + .85 * e ** 3.2) * (.8 + .35 * -yy / r)
        hi = np.exp(-(((xx + r * .36) ** 2 + (yy + r * .40) ** 2) / (r * .20) ** 2)) + .35 * np.exp(-(((xx - r * .42) ** 2 + (yy - r * .45) ** 2) / (r * .16) ** 2))
        c = col * body[..., None] * (1.1 if on else .8) + hi[..., None] * np.array((255, 246, 225), np.float32) * (1 if on else .7)
        o = (al * (.96 if on else .55))[..., None]
        img[a:b, c_:d_] = img[a:b, c_:d_] * (1 - o) + c * o
    v = 1 - .5 * np.clip(np.hypot((x - W / 2) / (W * .62), (y - H / 2) / (H * .75)) - .45, 0, 1)
    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    img = np.asarray(out, np.float32) + np.asarray(out.filter(ImageFilter.GaussianBlur(16)), np.float32) * .35
    return Image.fromarray(np.clip(t.zara(img * v[..., None], 6), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    b = Image.open(sys.argv[3]).convert("RGB").resize((W, H), Image.LANCZOS)
    b = ImageEnhance.Contrast(b).enhance(1.06).convert("RGBA")
    return [("案1_酸素の実験の版画", t.ichigyou(hanga(sys.argv[2]), MOJI, width=1200)), ("案2_毒の煙の肺", t.ichigyou(b, MOJI, width=1200)),
            ("案3_泡のどくろ", t.ichigyou(awa(), MOJI, width=1200))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "sansoG")
