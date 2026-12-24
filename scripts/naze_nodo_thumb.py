"""のどの回(台帳ニッチ版 No.16)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「のどの設計ミス」。台帳に比べ図の案はない
  案1 デルタ風: 頭の断面の版画(Wellcome Collection V0008397、著作権切れ)。鼻からの空気(青)と口からの食べ物(オレンジ)がのどで交わる
  案2 るーい風: 口を大きく開けた鯉(AIの絵。scripts/naze_nodo_bg.py)。のどの作りは魚だったころの名残
  案3: 設計図の紙の上で、ぶつかって火花を散らす2本の管
版画は https://iiif.wellcomecollection.org/image/V0008397/full/2400,/0/default.jpg
PYTHONPATH=. python scripts/naze_nodo_thumb.py <出力フォルダ> <版画.jpg> <AIの絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from scipy.interpolate import splev, splprep
from scipy.spatial import cKDTree

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "のどの設計ミス"
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
BLUE, ORANGE = np.array((40, 170, 255), np.float32), np.array((255, 140, 20), np.float32)


def michi(pts, n=900):
    """点をなめらかにつないだ線。画素ごとの、線までの距離と、線の上の位置(0〜1)と、線の左右どちらか"""
    p = np.array(pts, float)
    tck, _ = splprep(p.T, s=0, k=min(3, len(p) - 1))
    c = np.array(splev(np.linspace(0, 1, n), tck)).T
    d, i = cKDTree(c).query(np.dstack([XX, YY]).reshape(-1, 2))
    tan = np.gradient(c, axis=0)[i]
    side = tan[:, 0] * (YY.ravel() - c[i, 1]) - tan[:, 1] * (XX.ravel() - c[i, 0])
    return d.reshape(H, W), (i / (n - 1)).reshape(H, W), np.sign(side).reshape(H, W)


def boke(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def hikari(img, pts, col, w, seed):
    """流れる光: 細いすじの束と、まわりの光"""
    d, s, side = michi(pts)
    u = d * side / w
    suji = sum(np.clip(1 - np.abs(u - o - .22 * np.sin(s * f + o * 9)) / .075, 0, 1) for o, f in ((-.7, 9), (-.4, 13), (-.1, 8), (.2, 12), (.5, 10), (.78, 14)))
    body = np.clip(1.15 - np.abs(u), 0, 1) ** .7
    img = img * (1 - .62 * boke((np.abs(u) < 1.25) * 1., 7)[..., None])
    core = np.clip(suji, 0, 1)
    img += body[..., None] * col * .62 + core[..., None] * (col * .5 + 115)
    for r, q in ((14, .5), (50, .55)):
        img += boke(body, r)[..., None] * col * q
    # 流れる粒
    rnd = np.random.default_rng(seed)
    p = np.array(pts, float); tck, _ = splprep(p.T, s=0, k=min(3, len(p) - 1))
    for v in rnd.uniform(0, 1, 90):
        x, y = splev(v, tck); x += rnd.normal(0, w * .75); y += rnd.normal(0, w * .75); r = rnd.uniform(1.2, 4.2)
        img += (np.clip(r + .6 - np.hypot(XX - x, YY - y), 0, 1) * .9)[..., None] * (col * .4 + 150)
    return img


def shoutotsu(img, x, y, r, col=(255, 235, 160), n=26, seed=2):
    """ぶつかった所の光とすじ"""
    rnd = np.random.default_rng(seed)
    dist, th = np.hypot(XX - x, YY - y), np.arctan2(YY - y, XX - x)
    ray = np.zeros((H, W), np.float32)
    for a, l, w in zip(rnd.uniform(-np.pi, np.pi, n), rnd.uniform(.6, 1.7, n), rnd.uniform(.012, .035, n)):
        da = np.abs((th - a + np.pi) % (2 * np.pi) - np.pi)
        ray = np.maximum(ray, np.clip(1 - da / w, 0, 1) * np.clip(1 - dist / (r * l * 1.6), 0, 1))
    g = np.exp(-(dist / (r * .34)) ** 2) * 1.2 + np.exp(-(dist / (r * .95)) ** 2) * .5 + ray * .9
    return img + g[..., None] * np.array(col, np.float32)


def danmen(path):
    """案1"""
    q, ox, oy = .8 / 1.757, 290, -453                                 # 元の画素 → 画面
    im = Image.open(path).convert("RGB")
    w, h = im.size
    x0, y0 = int(w * .1), int(h * .25)
    at = lambda x, y: ((x * 1.757) * q + ox, (y * 1.757) * q + oy + 120)   # 1032幅で測った点 → 画面
    src = im.crop((x0, y0, int(w * .95), int(h * .8)))
    src = src.resize((int(src.width * q), int(src.height * q)), Image.LANCZOS)
    base = Image.new("RGB", (W, H), (214, 198, 172)); base.paste(src, (ox, oy + 120))
    a = np.asarray(t.hanga(base, (16, 3, 8), (255, 232, 200), (150, 92, 80), contrast=1.35, vig=.1).convert("RGB"), np.float32)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([at(*p) for p in KAO], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    m = m[..., None]
    n = noise(12, 3, 6, .6)[..., None]
    bg = np.array((44, 5, 14)) + n ** 2 * np.array((190, 26, 34))
    bg += boke(m[..., 0], 45)[..., None] * np.array((95, 14, 12))
    img = t.zara(bg, 12, 5) * (1 - m) + a * .72 * m
    fuchi = np.clip(m[..., 0] - boke(m[..., 0], 7), 0, 1) * 2 * np.clip((760 - XX) / 300, 0, 1)   # 横顔のふちの光
    img += fuchi[..., None] * np.array((255, 205, 165))
    air = [at(*p) for p in ((-420, 730), (-150, 640), (20, 585), (95, 560), (210, 552), (330, 540), (415, 590), (430, 690), (385, 800), (365, 950), (360, 1150), (360, 1400))]
    food = [at(*p) for p in ((-420, 790), (-150, 712), (0, 665), (140, 640), (260, 622), (360, 635), (440, 720), (500, 830), (545, 960), (590, 1150), (630, 1400))]
    img = hikari(img, food, ORANGE, 24, 3)
    img = hikari(img, air, BLUE, 24, 4)
    x, y = at(418, 672)
    img = shoutotsu(img, x, y - 14, 58)
    return Image.fromarray(np.clip(t.zara(img, 7), 0, 255).astype(np.uint8)).convert("RGBA")


KAO = [(560, 18), (400, 40), (280, 90), (190, 170), (140, 260), (115, 330), (103, 400), (98, 450), (64, 520), (70, 556), (125, 566), (122, 600), (112, 620), (140, 655), (112, 680), (115, 705), (135, 715), (130, 760), (135, 810),
       (180, 835), (290, 850), (305, 900), (325, 985), (400, 1000), (490, 975), (585, 1055), (640, 1010), (715, 1000), (760, 945), (780, 870), (860, 800), (870, 750), (850, 670), (850, 620), (900, 540), (935, 430), (930, 300), (880, 190), (800, 110), (680, 40)]


def koi(path):
    """案2: 絵を上へずらし、目と口を文字の上に出す"""
    return ImageEnhance.Contrast(Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS)).enhance(1.08).convert("RGBA")


def kan(seed=5):
    """案3: 設計図の紙の上の、ぶつかる2本の管"""
    n = noise(8, 4, 6, .6)
    paper = np.array((250, 214, 142)) * (.74 + .42 * n[..., None])
    S = 2
    ln = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(ln)
    for x in range(0, W + 1, 40): d.line((x * S, 0, x * S, H * S), fill=130 if x % 200 else 235, width=S * (1 if x % 200 else 2))
    for y in range(0, H + 1, 40): d.line((0, y * S, W * S, y * S), fill=130 if y % 200 else 235, width=S * (1 if y % 200 else 2))
    c = (640, 150)
    for r in (150, 215, 330, 470):
        d.ellipse([(c[0] - r) * S, (c[1] - r) * S, (c[0] + r) * S, (c[1] + r) * S], outline=255, width=3 * S)
    for a in np.arange(0, 360, 15):
        p = np.deg2rad(a); d.line([(c[0] + np.cos(p) * 215) * S, (c[1] + np.sin(p) * 215) * S, (c[0] + np.cos(p) * (238 if a % 45 else 262)) * S, (c[1] + np.sin(p) * (238 if a % 45 else 262)) * S], fill=200, width=2 * S)
    ln = np.asarray(ln.resize((W, H), Image.LANCZOS), np.float32)[..., None] / 255
    img = paper * (1 - ln * .75) + np.array((84, 38, 12)) * ln * .75
    v = 1 - .55 * np.clip(np.hypot((XX - W / 2) / (W * .6), (YY - H * .4) / (H * .75)) - .35, 0, 1)
    img = img * v[..., None]
    R = 74
    A = [(-60, 40), (250, 35), (520, 80), (760, 235), (900, 430), (960, 620), (975, 800)]
    B = [(1340, 40), (1030, 35), (760, 80), (520, 235), (380, 430), (320, 620), (305, 800)]
    for pts, col in ((B, ORANGE), (A, BLUE)):
        dd, s, side = michi(pts)
        u = np.clip(dd / R, 0, 1) * side
        al = np.clip(R - dd, 0, 1)[..., None]
        img = img * (1 - .75 * boke(np.roll(np.clip(R + 6 - dd, 0, 1), (16, 10), (0, 1)), 13)[..., None])
        nz = np.sqrt(1 - u * u)
        tsuya = np.exp(-((u + .48) / .13) ** 2) * .85 + np.exp(-((u - .72) / .09) ** 2) * .22
        tube = col * (.12 + .95 * nz ** 1.4)[..., None] * (.82 + .36 * noise(seed, 6, 5, .6))[..., None] + tsuya[..., None] * 235
        L = 2000                                              # つなぎ目の輪
        ring = np.zeros((H, W), np.float32)
        for p in (.13, .30, .56, .72, .87):
            ring = np.maximum(ring, np.clip(1 - (np.abs(s - p) * L - 13) / 2, 0, 1))
        tube = tube * (1 - ring[..., None] * .62) + ring[..., None] * (nz ** 2 * 60 + tsuya * 150)[..., None]
        img = img * (1 - al) + tube * al
    img = shoutotsu(img, c[0], c[1] - 12, 135, (255, 90, 30), 40, seed)
    img = shoutotsu(img, c[0], c[1] - 12, 62, (255, 235, 180), 18, seed + 1)
    return Image.fromarray(np.clip(t.zara(img, 8), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    return [("案1_昔の版画のど", t.ichigyou(danmen(sys.argv[2]), MOJI)), ("案2_口を開けた魚", t.ichigyou(koi(sys.argv[3]), MOJI)), ("案3_ぶつかる2本の管", t.ichigyou(kan(), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "nodoT")
