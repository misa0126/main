"""赤ちゃんの記憶の回(台帳ニッチ版 No.17)のサムネ、2回目。1回目(naze_akachan_kioku_thumb.py)は「気にいらないから背景変えて」と言われ、背景を全部変えた。
文字は3案とも、企画台帳の「消えた最初の記憶」。
  案1: 頭の中に、たくさんの場面がつまった昔の図(1850年ごろの骨相学の版画。Wellcome Collection V0009493、著作権切れ)。後ろから、くだけて消えていく
  案2: 緑に光る脳(AIの絵)。緑 = 新しく生まれる神経
  案3: からっぽのゆりかごから、光るチョウ(記憶)が飛び去る夜(AIの絵)
PYTHONPATH=. python scripts/naze_akachan_kioku_2_thumb.py <出力フォルダ> <版画.jpg> <脳.png> <ゆりかご.png>
版画は https://iiif.wellcomecollection.org/image/V0009493/full/2000,/0/default.jpg 、AIの絵は scripts/naze_akachan_kioku_2_bg.py"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from scipy.spatial import cKDTree

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "消えた最初の記憶"
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# 版画の (200,150) を左上にして測った、頭と脳の形
ATAMA = [(140, 830), (135, 900), (100, 985), (60, 1100), (38, 1190), (45, 1235), (80, 1275), (150, 1300), (165, 1360), (180, 1400), (200, 1430), (205, 1470), (240, 1510), (232, 1590), (262, 1660), (320, 1710), (420, 1725), (500, 1740), (540, 1800), (575, 1850),
         (1600, 1850), (1480, 1700), (1370, 1590), (1315, 1490), (1305, 1400), (1330, 1310), (1400, 1240), (1470, 1130), (1530, 1000), (1556, 830), (1547, 650), (1500, 500), (1430, 372), (1320, 250), (1180, 160), (1000, 104), (830, 85), (670, 105), (520, 165), (370, 265), (270, 370), (200, 500), (160, 650)]
NOU = [(140, 830), (150, 890), (230, 940), (290, 965), (365, 925), (440, 890), (570, 915), (650, 800), (690, 840), (650, 920), (665, 1010), (760, 1050), (870, 1030), (860, 900), (900, 830), (985, 830), (1060, 890), (1090, 960), (1180, 1150), (1240, 1260), (1330, 1300), (1400, 1240)] + ATAMA[27:]


def blur(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def atama(path, seed=5, z=.5, ox=232, oy=-26):
    im = Image.open(path).convert("RGB").crop((200, 150, 1850, 2000))
    d = ImageDraw.Draw(im)                                     # 人魚の胸を、髪の色でかくす
    d.ellipse((728, 272, 772, 318), fill=(70, 44, 30))
    w, h = int(im.width * z), int(im.height * z)
    im = im.resize((w, h), Image.LANCZOS)
    def m_(p, b):
        m = Image.new("L", (w * 2, h * 2), 0)
        ImageDraw.Draw(m).polygon([(x * z * 2, y * z * 2) for x, y in p], fill=255)
        return np.asarray(m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(b)), np.float32) / 255
    kao, nou = m_(ATAMA, .8), m_(NOU, 1.5)
    g = np.clip((np.asarray(im.convert("L"), np.float32)[..., None] / 255 - .12) * 1.25, 0, 1)
    lo, md, hi = (np.array(c, np.float32) for c in ((8, 10, 26), (52, 70, 104), (232, 220, 196)))
    face = np.where(g < .5, lo * (1 - 2 * g) + md * 2 * g, md * (2 - 2 * g) + hi * (2 * g - 1))
    c = np.asarray(ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.75)).enhance(1.12), np.float32) * 1.06
    a = face * (1 - nou[..., None]) + c * nou[..., None]
    # 後ろの上から、かけらになって飛ぶ
    rnd = np.random.default_rng(seed)
    n = 950
    p = rnd.uniform((0, 0), (w, h), (n, 2))
    qy, qx = np.mgrid[0:h, 0:w]
    dist, idx = cKDTree(p).query(np.dstack([qx, qy]).reshape(-1, 2), k=2)
    lab, crack = idx[:, 0].reshape(h, w), (dist[:, 1] - dist[:, 0]).reshape(h, w)
    go = np.clip((p[:, 0] / w - .66) * 2.2 + (.24 - p[:, 1] / h) * 1.5 + rnd.normal(0, .09, n), 0, 1.4) * (p[:, 1] / h < .52)
    fly = go > .16
    n1 = noise(12, 3, 6, .6)[..., None]
    r = np.hypot((xx - 640) / 760, (yy - 330) / 470)
    img = np.array((226, 84, 30), np.float32) * (1.12 - .72 * np.clip(r, 0, 1.2))[..., None] + (n1 - .5) * np.array((70, 40, 20), np.float32)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lay.paste(Image.fromarray(np.dstack([np.clip(a, 0, 255), kao * ~np.isin(lab, np.where(fly)[0]) * 255]).astype(np.uint8), "RGBA"), (ox, oy))
    for i in sorted(np.where(fly)[0], key=lambda i: go[i]):
        x0, y0 = p[i]; s = np.s_[int(max(0, y0 - 40)):int(min(h, y0 + 40)), int(max(0, x0 - 40)):int(min(w, x0 + 40))]
        q = (lab[s] == i) * kao[s] * np.clip((crack[s] - .6) / 1.2, 0, 1)
        if q.max() < .5:
            continue
        e, u = Image.fromarray(np.dstack([np.clip(a[s] * 1.08, 0, 255), q * 255]).astype(np.uint8), "RGBA"), go[i] - .16
        f = max(.4, 1 - .5 * u)
        e = e.resize((max(1, int(e.width * f)), max(1, int(e.height * f))), Image.LANCZOS).rotate(rnd.uniform(-90, 90) * u, Image.BICUBIC, expand=True)
        x, y = x0 + ox + u ** 1.2 * rnd.uniform(90, 520), y0 + oy + u ** 1.2 * rnd.uniform(-70, 60)
        X, Y = int(x - e.width / 2), int(y - e.height / 2)
        if 0 <= X < W - e.width and 0 <= Y < H - e.height:
            lay.alpha_composite(e, (X, Y))
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.paste((30, 4, 0, 215), (8, 12), lay.getchannel("A"))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); base.alpha_composite(lay)
    return Image.fromarray(np.clip(t.zara(np.asarray(base.convert("RGB"), np.float32), 8), 0, 255).astype(np.uint8)).convert("RGBA")


def yurikago(path, seed=11):
    """AIの絵からゆりかごとチョウを切り出し、月の光の夜に、ゆりかごから右上へ舞い上がる流れに並べる"""
    from scipy.ndimage import label, find_objects
    src = Image.open(path).convert("RGB")
    a = np.asarray(src, np.float32)
    rnd = np.random.default_rng(seed)
    ki = (a[..., 0] > 135) & (a[..., 0] - a[..., 2] > 70)
    lab, _ = label(ki)
    cho = []
    for i, s in enumerate(find_objects(lab), 1):
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        if s[0].stop < 400 and s[0].start > 2 and 38 < w < 100 and 38 < h < 95 and (lab[s] == i).sum() > 750:
            q = np.s_[s[0].start - 2:s[0].stop + 2, max(0, s[1].start - 2):s[1].stop + 2]
            cho.append(Image.fromarray(np.dstack([a[q], blur((lab[q] == i).astype(np.float32), .8) * 255]).astype(np.uint8), "RGBA"))
    print("切り出したチョウ:", len(cho))
    # 夜の部屋: 右上から月の光
    f = np.clip(yy / H, 0, 1)[..., None]
    img = np.array((6, 12, 48), np.float32) * (1 - f) + np.array((14, 40, 104), np.float32) * f
    ray = np.exp(-((((xx - 1090) * .80 + (yy + 40) * .60) / 210) ** 2))
    img += (ray * (.35 + .65 * noise(4, 5, 5, .6)))[..., None] * np.array((60, 120, 190), np.float32) * .8
    img += (np.exp(-np.hypot((xx - 1120) / 1.0, yy - 78) / 130))[..., None] * np.array((150, 190, 230), np.float32)
    img += (noise(9, 4, 6, .6)[..., None] - .5) * 34
    m = np.clip((66 - np.hypot(xx - 1120, yy - 78)), 0, 1)[..., None]
    img = img * (1 - m) + (np.array((250, 244, 220), np.float32) * (.86 + .2 * noise(6, 9, 4, .6)[..., None])) * m
    # ゆりかごと床(元の絵の下の所を、ふちをぼかしてのせる)
    k_ = Image.new("L", (W, H), 0)
    ImageDraw.Draw(k_).polygon([(372, 440), (850, 440), (838, 590), (860, 760), (350, 760), (384, 590)], fill=255)
    kk = np.asarray(k_.filter(ImageFilter.GaussianBlur(16)), np.float32)[..., None] / 255
    img = img * (1 - kk) + a * kk
    img += (np.exp(-(((xx - 600) / 230) ** 2 + ((yy - 440) / 120) ** 2)) * 1.0)[..., None] * np.array((190, 120, 30), np.float32)   # ゆりかごからの光
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for u in np.sort(rnd.random(95) ** .8):                      # ゆりかご(0)から、うずをまいて手前(1)へ
        ang = u * 7.2 + .6
        r = 40 + u * 560
        x = 620 + np.cos(ang) * r * 1.05 + rnd.normal(0, 26 + 40 * u)
        y = 470 - u * 330 + np.sin(ang) * r * .42 + rnd.normal(0, 20 + 26 * u)
        e = cho[rnd.integers(len(cho))]
        z = (.28 + u ** 1.6 * 1.5) * rnd.uniform(.8, 1.2)
        e = e.resize((max(4, int(e.width * z)), max(4, int(e.height * z))), Image.LANCZOS).rotate(rnd.uniform(-40, 40), Image.BICUBIC, expand=True)
        X, Y = int(x - e.width / 2), int(y - e.height / 2)
        if -20 < X < W and -20 < Y < 640:
            tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); tmp.paste(e, (X, Y), e); lay.alpha_composite(tmp)
    al = np.asarray(lay.getchannel("A"), np.float32) / 255
    b = np.asarray(base.convert("RGB"), np.float32) + (blur(al, 22) * .8 + blur(al, 7) * .4)[..., None] * np.array((235, 140, 30), np.float32)
    base = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).convert("RGBA")
    base.alpha_composite(ImageEnhance.Brightness(lay).enhance(1.12))
    return Image.fromarray(np.clip(t.zara(np.asarray(base.convert("RGB"), np.float32), 5), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    return [("案1_頭の中の場面", t.ichigyou(atama(sys.argv[2]), MOJI)),
            ("案2_緑に光る脳", t.ichigyou(Image.open(sys.argv[3]).convert("RGBA"), MOJI)), ("案3_からっぽのゆりかご", t.ichigyou(yurikago(sys.argv[4]), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "kiokuU")
