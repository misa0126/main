"""スカスカの体の回(台帳ニッチ版 No.5)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「スカスカの人体」で、背景だけ変える。
  案1 デルタ風: 腕を広げる骨の版画(Wellcome Collection V0008384、著作権切れ)。骨だけ青緑に光り、まわりは暗い赤紫
  案2: 砂の粒になって風に散っていく人(形は人体の版画 Wellcome Collection V0008023EL、著作権切れ)。AIの横顔は、偽薬の回と似るのと顔が不気味なのでやめた
  案3: れんがの壁にあいた人の形の穴。穴の中は、小さな光がぽつぽつあるだけの空っぽの空間
PYTHONPATH=. python scripts/naze_kabe_surinuke_thumb.py <出力フォルダ> <V0008384.jpg> <V0008023EL.jpg>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from material_collector import thumb_ichigyou as t, thumb_kata as k
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "スカスカの人体"


def blur(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def hone(path):
    """案1: 骨だけ光らせた版画"""
    im = Image.open(path).convert("RGB")
    w, h = im.size
    x0, x1, y0 = int(w * .055), int(w * .955), int(h * .085)
    im = im.crop((x0, y0, x1, y0 + int((x1 - x0) * 9 / 16))).resize((W, H), Image.LANCZOS)
    a = t.hanga(im, (14, 3, 20), (168, 66, 92), (74, 20, 54), contrast=1.25, vig=.55)
    b = t.hanga(im, (4, 10, 26), (232, 255, 250), (36, 176, 186), contrast=1.55, vig=.15)
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for p in ([(398, 90), (420, 62), (470, 50), (525, 62), (556, 100), (560, 160), (550, 196), (525, 200), (520, 235), (490, 260), (445, 255), (428, 200), (402, 170)],
              [(478, 240), (530, 240), (540, 325), (640, 330), (685, 340), (718, 392), (650, 402), (640, 480), (645, 640), (615, 658), (545, 600), (552, 720), (480, 720), (478, 600),
               (400, 640), (372, 615), (385, 480), (360, 400), (340, 415), (300, 400), (302, 360), (325, 340), (440, 335), (470, 318)],
              [(302, 370), (345, 375), (342, 420), (312, 480), (282, 640), (275, 690), (215, 720), (195, 720), (222, 655), (250, 645), (285, 480)],
              [(660, 350), (690, 350), (725, 400), (880, 490), (945, 510), (1120, 560), (1215, 610), (1252, 712), (1205, 712), (1190, 650), (1165, 690), (1120, 600), (960, 552), (905, 562), (870, 520), (690, 402), (650, 395)]):
        d.polygon(p, fill=255)
    a.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(3)))
    lum = np.asarray(b.convert("L"), np.float32) / 255 * np.asarray(m, np.float32) / 255
    g = np.clip(lum - .45, 0, 1) * 1.8
    out = np.asarray(a.convert("RGB"), np.float32) + (blur(g, 10) * .55 + blur(g, 38) * .8)[..., None] * np.array((20, 150, 165), np.float32)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")


def suna(path, seed=3):
    """案2: 右へ砂になって散っていく人"""
    r = np.random.default_rng(seed)
    im = Image.open(path).convert("L")
    w, h = im.size
    x0, y0, cw = int(w * .03), int(h * .012), int(w * .95)
    im = im.crop((x0, y0, x0 + cw, y0 + int(cw * 9 / 16))).resize((W, H), Image.LANCZOS)
    g = np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    paper = np.percentile(g, 85)
    # 紙の外がわから塗りつぶして、線で囲まれた人の形を取り出す
    line = Image.fromarray(((g < paper - .13) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(11)).convert("L")
    pad = Image.new("L", (W + 2, H + 2), 0); pad.paste(line, (1, 1)); ImageDraw.Draw(pad).rectangle((0, H - 2, W + 2, H + 2), fill=255)
    ImageDraw.floodfill(pad, (0, 0), 128)
    m = Image.fromarray(((np.asarray(pad)[1:-1, 1:-1] != 128) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))
    from scipy.ndimage import label
    lab, n = label(np.asarray(m) > 0)
    big = np.bincount(lab[:H - 8].ravel())[1:].argmax() + 1
    m = blur((lab == big).astype(np.float32), 1.2); m[H - 6:] = m[H - 7]
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    n1, n2 = noise(21, 5, 6, .6), noise(22, 9, 5, .6)
    go = np.clip((x - 610) / 330 + (n1 - .5) * 1.5 + (y - 300) / 1500, 0, 1.6)            # 大きいほど、ばらばら
    shade = np.clip(g / paper, .25, 1.05)
    c1, c2, c3 = np.array((255, 228, 140)), np.array((250, 112, 46)), np.array((150, 18, 66))
    tt = (1.12 - shade * .92 + (n2 - .5) * .3)[..., None].clip(0, 1)
    body = np.where(tt < .5, c1 * (1 - 2 * tt) + c2 * 2 * tt, c2 * (2 - 2 * tt) + c3 * (2 * tt - 1))
    top, bot = np.array((18, 118, 138), np.float32), np.array((112, 206, 196), np.float32)
    k_ = np.clip(y / H * .75 + (n1 - .5) * .8 + (noise(23, 3, 6, .6) - .5) * .5, 0, 1)[..., None]
    bg = top * (1 - k_) + bot * k_
    bg *= (1.1 - .5 * np.clip(np.hypot((x - 640) / 860, (y - 340) / 520), 0, 1.3) ** 2)[..., None]
    solid = m * np.clip((.26 - go) * 9 + r.normal(0, .8, (H, W)), 0, 1)
    out = bg * (1 - blur(m, 26) * .35)[..., None]
    out = out * (1 - solid[..., None]) + body * solid[..., None]
    lay = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).resize((W * 2, H * 2), Image.BICUBIC)
    d = ImageDraw.Draw(lay)
    ys, xs = np.where((m > .5) & (go > .06))
    pick = r.choice(len(ys), min(len(ys), 62000), replace=False)
    pick = pick[np.argsort(-go[ys[pick], xs[pick]])]
    for i in pick:
        a, b = ys[i], xs[i]
        q = go[a, b]
        if r.random() < q * .42:
            continue
        f = max(0, q - .2) ** 1.7 * r.gamma(1.7, .62)
        X = b + f * 400 + r.normal(0, 3 + 26 * f)
        Y = a - f * 105 + np.sin(b / 60 + a / 90) * 30 * f + r.normal(0, 2 + 34 * f)
        s = r.uniform(.8, 2.1) * (1.5 if r.random() < .06 else 1)
        col = tuple(int(v) for v in np.clip(body[a, b] * r.uniform(.8, 1.2) + 12, 0, 255))
        d.ellipse(((X - s) * 2, (Y - s) * 2, (X + s) * 2, (Y + s) * 2), fill=col)
    out = np.asarray(lay.resize((W, H), Image.LANCZOS), np.float32)
    return Image.fromarray(np.clip(t.zara(out, 7), 0, 255).astype(np.uint8)).convert("RGBA")


def hito():
    """両手を広げた人の形(頭から腰まで)"""
    S = 2
    m = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    q = lambda *v: tuple(int(p * S) for p in v)
    d.ellipse(q(548, 18, 732, 246), fill=255)                                        # 頭
    d.rectangle(q(590, 200, 690, 300), fill=255)                                     # 首
    d.polygon([q(590, 255), q(690, 255), q(800, 300), q(870, 335), q(850, 470), q(815, 560), q(805, 740), q(475, 740), q(465, 560), q(430, 470), q(410, 335), q(480, 300)], fill=255)
    for s in (1, -1):
        X = lambda x: 640 + s * (x - 640)
        d.line([q(X(835), 372), q(X(985), 395), q(X(1075), 215)], fill=255, width=100 * S, joint="curve")   # 腕
        for x, y in ((835, 372), (985, 395)):
            d.ellipse(q(X(x) - 50, y - 50, X(x) + 50, y + 50), fill=255)
        d.ellipse(q(X(1086) - 50, 130, X(1086) + 50, 240), fill=255)                 # 手
        for x, y, w in ((1040, 78, 22), (1068, 56, 23), (1098, 58, 23), (1128, 78, 21)):
            d.line([q(X(1086) + (X(x) - X(1086)) * .6, 180), q(X(x), y)], fill=255, width=w * S)
            d.ellipse(q(X(x) - w / 2, y - w / 2, X(x) + w / 2, y + w / 2), fill=255)
        d.line([q(X(1052), 205), q(X(1010), 160)], fill=255, width=25 * S); d.ellipse(q(X(1010) - 12, 148, X(1010) + 12, 172), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(9)).point(lambda p: max(0, min(255, (p - 118) * 14)))
    return np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255


def kabe(seed=5):
    """案3: れんがの壁にあいた人の形の穴"""
    r = np.random.default_rng(seed)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    x += (noise(3, 5, 5) - .5) * 5; y += (noise(4, 5, 5) - .5) * 5
    bw, bh, me = 128, 56, 7
    row = np.floor(y / bh).astype(int)
    xs = x + (row % 2) * bw / 2
    col = np.floor(xs / bw).astype(int)
    u, v = xs % bw, y % bh
    e = np.minimum(np.minimum(u, bw - u), np.minimum(v, bh - v)) - me / 2            # れんがのふちからの距離
    brick = np.clip(e / 2.5, 0, 1)
    tone = r.uniform(.72, 1.18, (40, 40))[row % 40, col % 40]
    warm = r.uniform(-1, 1, (40, 40))[row % 40, col % 40]
    h = np.clip(e / 7, 0, 1) * 1.0 + (noise(7, 7, 5) - .5) * 1.1
    gy, gx = np.gradient(blur(np.clip(h * .5 + .25, 0, 1), 1.2))
    lit = np.clip(1 - (gx * .8 + gy) * -7, .45, 1.6)
    c = np.stack([224 + warm * 14, 104 + warm * 22, 46 + warm * 8], -1) * (tone * (.72 + .56 * noise(9, 4, 5)))[..., None]
    mortar = np.array((92, 44, 34), np.float32)
    a = (mortar * (1 - brick[..., None]) + c * brick[..., None]) * lit[..., None]
    vig = 1.08 - .62 * np.clip(np.hypot((x - 640) / 820, (y - 300) / 520), 0, 1) ** 1.8
    a *= vig[..., None]
    m = hito()
    # 穴のふち: 壁の厚み(左上は暗く、右下の内がわが明るく見える)
    dx, dy = 13, 15
    inner = np.zeros_like(m); inner[dy:, dx:] = m[:-dy, :-dx]
    inner = np.minimum(inner, m)
    side = np.clip(m - inner, 0, 1)
    void = np.array((6, 9, 34), np.float32) + noise(15, 3, 6, .6)[..., None] ** 2 * np.array((20, 46, 128), np.float32)
    star = np.zeros((H, W), np.float32)
    for _ in range(330):
        star[r.integers(0, H), r.integers(0, W)] = r.uniform(.25, 1)
    void += (star * 190 + blur(star, 1.0) * 1700)[..., None] * np.array((.7, .9, 1), np.float32)
    dots = Image.new("L", (W, H), 0); dd = ImageDraw.Draw(dots)
    for px, py, pr in ((604, 92, 5), (686, 158, 6), (640, 212, 4), (520, 520, 6), (706, 566, 7), (610, 640, 5), (770, 520, 5), (1084, 178, 6), (196, 172, 6), (560, 690, 5), (742, 668, 5)):
        dd.ellipse((px - pr, py - pr, px + pr, py + pr), fill=255)
    q = np.asarray(dots, np.float32) / 255
    void += (q * 255)[..., None] + (blur(q, 7) * 2.6 + blur(q, 20) * 5)[..., None] * np.array((60, 190, 255), np.float32)
    shade = np.clip(1.0 - blur(1 - inner, 16) * .9, .15, 1)
    void *= shade[..., None]
    out = a * (1 - m[..., None]) + (a * .34 + np.array((14, 8, 12))) * side[..., None] + void * inner[..., None]
    rim = np.clip(blur(m, 1.4) * 4 * (1 - blur(m, 1.4)), 0, 1) * (1 - m)              # 欠けたふちの明るい線
    out += (rim * 95)[..., None] * np.array((1, .72, .5), np.float32)
    out += (blur(m, 34) * (1 - m) * 46)[..., None] * np.array((.3, .7, 1), np.float32)
    return Image.fromarray(np.clip(t.zara(out, 9), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    return [("案1_" + MOJI, t.ichigyou(hone(sys.argv[2]), MOJI)), ("案2_" + MOJI, t.ichigyou(suna(sys.argv[3]), MOJI)),
            ("案3_" + MOJI, t.ichigyou(kabe(), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "kabeH")
