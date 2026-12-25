"""ゾウとがんの回(台帳ニッチ版 No.10)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。
  案1 デルタ風: ゾウの版画(Wellcome Collection V0044039、著作権切れ)。ゾウは燃える色、まわりは暗い青緑
  案2 るーい風: 数えきれない光る細胞でできたゾウ(形と明るさは Wellcome Collection V0021545 の絵から。AIの絵は体がくずれたので使わない)
  案3 比べ図: 守る遺伝子が1組の人間と、約20組のゾウ
文字は3案とも、企画台帳の「ゾウとがんの謎」。前の3案(「がんに強い巨体の謎」「3000兆個の細胞の謎」と、
idenshi() の絵を使った「ゾンビ遺伝子の正体」)は、ユーザーの「台帳のサムネ案で作り直して」で替えた
PYTHONPATH=. python scripts/naze_zou_gan_thumb.py <出力フォルダ> <版画.jpg> <案2の元の絵.jpg>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720


def idenshi(seed=7):
    """斜めに横たわる大きな二重らせん。左は灰色で欠けていて、右は緑に光る"""
    rnd = np.random.default_rng(seed)
    L = 1700
    ang = np.deg2rad(-13)
    ux, uy = np.array((np.cos(ang), np.sin(ang))), np.array((-np.sin(ang), np.cos(ang)))
    at = lambda s, o: np.array((W / 2, H / 2 + 6)) + ux * (s - L / 2) + uy * o
    amp, per = 262, 760
    ball = []                                                # (奥行き, x, y, 半径, 生きている度)
    life = lambda x: float(np.clip((x - 430) / 420, 0, 1))
    for s in np.arange(0, L, 9):
        for ph in (0, np.pi):
            th = s / per * 2 * np.pi + ph + .5
            z = np.cos(th)
            x, y = at(s, amp * np.sin(th))
            l = life(x)
            if l < .35 and noise_s(s, ph) > .80:
                continue                                     # 死んだ側は欠ける
            ball.append((z, x, y, 27 + 8 * z, l))
    for s in np.arange(20, L, 63):
        th = s / per * 2 * np.pi + .5
        x0, _ = at(s, 0)
        l = life(x0)
        cut = rnd.uniform(.3, .8) if l < .3 and rnd.random() < .6 else 2
        for q in np.linspace(-1, 1, 44):
            if (q + 1) > cut and l < .3:
                continue
            x, y = at(s, amp * np.sin(th) * q)
            ball.append((np.cos(th) * q - .05, x, y, 11 + 3 * np.cos(th) * q, l))
    # 死んだ側からこぼれる、かけら
    for _ in range(90):
        x = rnd.uniform(20, 560)
        ball.append((rnd.uniform(-1, 1), x, rnd.uniform(330, 720), rnd.uniform(2, 9), 0))
    ball.sort(key=lambda b: b[0])
    n1 = noise(12, 3, 6, .6)
    bg = np.array((5, 12, 14), np.float32) + n1[..., None] ** 2 * np.array((20, 52, 50), np.float32)
    img = bg.copy()
    lit = np.zeros((H, W), np.float32)
    grit = noise(5, 24, 4, .7)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for z, x, y, r, l in ball:
        a0, a1, b0, b1 = int(max(0, y - r - 2)), int(min(H, y + r + 2)), int(max(0, x - r - 2)), int(min(W, x + r + 2))
        if a0 >= a1 or b0 >= b1:
            continue
        dx, dy = (xx[a0:a1, b0:b1] - x) / r, (yy[a0:a1, b0:b1] - y) / r
        d = np.hypot(dx, dy)
        al = np.clip((1 - d) * r, 0, 1)[..., None]
        nz = np.sqrt(np.clip(1 - d * d, 0, 1))
        sh = np.clip(-dx * .45 - dy * .6 + nz * .65, 0, 1.2)
        dep = .5 + .5 * (z + 1) / 2
        g = grit[a0:a1, b0:b1]
        dead = (38 + 150 * sh * (.55 + .8 * g))[..., None] * np.array((.98, 1.0, 1.0)) * dep
        live = (np.array((20, 150, 60)) + sh[..., None] * np.array((110, 125, 80)) + (np.clip(sh - .85, 0, 1) * 3)[..., None] * 160) * dep
        col = dead * (1 - l) + live * l
        img[a0:a1, b0:b1] = img[a0:a1, b0:b1] * (1 - al) + col * al
        lit[a0:a1, b0:b1] = lit[a0:a1, b0:b1] * (1 - al[..., 0]) + al[..., 0] * l * dep
    m = Image.fromarray((np.clip(lit, 0, 1) * 255).astype(np.uint8))
    for b, w in ((10, .45), (38, .7), (110, .8)):
        img += (np.asarray(m.filter(ImageFilter.GaussianBlur(b)), np.float32) / 255 * w)[..., None] * np.array((40, 210, 95), np.float32)
    v = 1 - .5 * np.clip(np.hypot((xx - W * .6) / (W * .62), (yy - H / 2) / (H * .7)) - .45, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * v[..., None], 9), 0, 255).astype(np.uint8)).convert("RGBA")


def saibou(src, seed=3, q=1.42, ox=-40, oy=-14, c1=(40, 130, 255), c2=(255, 70, 170), bg=None, hito=False):
    """ゾウの形を、光る細胞(まわりの膜・中の核)でうめる"""
    from scipy.spatial import cKDTree
    rnd = np.random.default_rng(seed)
    pt = lambda x, y: (x * q + ox, y * q + oy)               # 950x701 で測った形を、画面に合わせる
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    if hito:                                                 # 人間は、頭と体の簡単な形
        d.ellipse((ox - 58, oy, ox + 58, oy + 124), fill=255)
        d.rounded_rectangle((ox - 98, oy + 136, ox + 98, oy + 440), 62, fill=255)
        d.rounded_rectangle((ox - 66, oy + 300, ox - 6, 760), 20, fill=255); d.rounded_rectangle((ox + 6, oy + 300, ox + 66, 760), 20, fill=255)
    else:
        for p in (KARADA, HANA):
            d.polygon([pt(*v) for v in p], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    g = src.resize((int(950 * q), int(701 * q)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(4))
    c = Image.new("L", (W, H), 0); c.paste(g, (ox, oy))
    g = np.asarray(c, np.float32)
    lo, hi = np.percentile(g[m > .9], (4, 93))
    g = np.clip((g - lo) / (hi - lo), 0, 1)
    g = np.full((H, W), .55, np.float32) if hito else np.clip(g * 1.25 + .06, 0, 1)
    ear = Image.new("L", (W, H), 0); e = ImageDraw.Draw(ear)
    mimi = [pt(*v) for v in ((594, 92), (612, 80), (640, 82), (662, 92), (660, 118), (650, 140), (632, 152), (622, 180), (606, 187), (598, 160), (594, 120))]
    e.polygon(mimi, fill=255)
    ed = Image.new("L", (W, H), 0); ImageDraw.Draw(ed).line(mimi + mimi[:1], fill=255, width=11, joint="curve")
    g = np.clip(g + np.asarray(ear, np.float32) / 255 * .3, 0, 1) * (1 - np.asarray(ed.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255 * .95)
    if hito:
        g[:] = .55
    # 細胞の中心: 近すぎない点をまく
    pts, tree = [], np.zeros((H, W), bool)
    for x, y in rnd.uniform((0, 0), (W, H), (60000, 2)):
        i, j = int(y), int(x)
        r = 7
        if m[i, j] < .3 or tree[max(0, i - r):i + r + 1, max(0, j - r):j + r + 1].any():
            continue
        tree[i, j] = True; pts.append((x, y))
    pts = np.array(pts)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist, idx = cKDTree(pts).query(np.dstack([xx, yy]).reshape(-1, 2), k=2)
    d1, d2, lab = dist[:, 0].reshape(H, W), dist[:, 1].reshape(H, W), idx[:, 0].reshape(H, W)
    val = g[pts[:, 1].astype(int), pts[:, 0].astype(int)][lab]
    rn = rnd.uniform(.75, 1.25, len(pts))[lab]
    body = np.clip((d2 - d1) / 2.6, 0, 1)                    # 膜のすき間は暗い
    core = np.clip(1.4 - np.abs(d1 - 0) / 2.3, 0, 1)
    f = np.clip((xx * .75 + yy * .5) / 1150, 0, 1)[..., None]    # 左上は青、右下はピンク
    tint = np.array(c1) * (1 - f) + np.array(c2) * f
    lum = (.16 + .95 * val ** 1.1) * rn
    cell = tint * (lum * (.35 + .65 * body) * (.75 + .25 * np.clip(d1 / 6, 0, 1)))[..., None] + (core * (.25 + .9 * val))[..., None] * np.array((255, 225, 190)) * .62
    n1 = noise(21, 3, 6, .6)
    first = bg is None
    if first:
        bg = np.array((8, 5, 30), np.float32) + n1[..., None] ** 2 * np.array((60, 22, 100), np.float32)
    # まわりにただよう細胞
    fl = Image.new("L", (W, H), 0); fd = ImageDraw.Draw(fl)
    for _ in range(170 if first else 0):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 8)
        v = int(rnd.uniform(50, 190))
        fd.ellipse((x - r, y - r, x + r, y + r), outline=v, width=max(1, int(r / 3))); fd.ellipse((x - r / 3, y - r / 3, x + r / 3, y + r / 3), fill=v)
    bg += np.asarray(fl.filter(ImageFilter.GaussianBlur(.8)), np.float32)[..., None] / 255 * tint * .9
    mm = Image.fromarray((m * 255).astype(np.uint8))
    for b, w in ((16, .5), (60, .65)):
        bg += (np.asarray(mm.filter(ImageFilter.GaussianBlur(b)), np.float32) / 255 * w)[..., None] * tint * .75
    rim = np.clip(np.asarray(mm, np.float32) / 255 - np.asarray(mm.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255, 0, 1) * 2
    img = bg * (1 - m[..., None]) + (cell + rim[..., None] * tint * .7) * m[..., None]
    ex, ey = pt(706, 176)                                    # 目
    for r, col in () if hito else ((13 * q / 1.42, (14, 4, 24)), (4 * q / 1.42, (255, 245, 250))):
        z = np.clip(r + .5 - np.hypot((xx - ex + (3 if r < 5 else 0)) / 1.25, yy - ey + (3 if r < 5 else 0)), 0, 1)[..., None]
        img = img * (1 - z) + np.array(col, np.float32) * z
    if not first:
        return img
    return Image.fromarray(np.clip(t.zara(img, 6), 0, 255).astype(np.uint8)).convert("RGBA")


KARADA = [(120, 215), (128, 170), (150, 130), (190, 90), (245, 60), (310, 43), (385, 37), (460, 43), (520, 52), (570, 66), (598, 78), (625, 70), (668, 68), (692, 82), (708, 110), (722, 150), (736, 205), (742, 245), (752, 285),
          (760, 330), (764, 380), (764, 430), (760, 470), (742, 498), (712, 507), (690, 495), (687, 470), (695, 450), (712, 450), (722, 462), (730, 440), (724, 400), (712, 350), (700, 318), (672, 285), (664, 300), (650, 280),
          (628, 268), (606, 264), (586, 272), (584, 330), (588, 400), (592, 470), (610, 515), (602, 530), (545, 532), (538, 545), (490, 545), (466, 535), (478, 480), (480, 410), (474, 360), (455, 338), (400, 342), (340, 345), (300, 350),
          (262, 395), (238, 435), (246, 480), (276, 515), (270, 526), (214, 524), (208, 541), (165, 545), (142, 532), (152, 480), (146, 420), (136, 350), (130, 300), (126, 400), (130, 500), (124, 498), (116, 400), (111, 300)]
HANA = [(676, 288), (692, 290), (740, 335), (828, 373), (815, 383), (770, 372), (715, 332)]


def noise_s(s, ph):
    return (np.sin(s * .031 + ph * 3) + np.sin(s * .073 + 1 + ph)) / 4 + .5


def kurabe(src):
    """左に守る遺伝子が1組の人間、右に約20組のゾウ"""
    n = noise(17, 3, 6, .6)[..., None] ** 2
    xx = np.mgrid[0:H, 0:W][1][..., None]
    f = np.clip((xx - 330) / 160, 0, 1)
    bg = (np.array((30, 9, 5)) + n * np.array((90, 34, 14))) * (1 - f) + (np.array((3, 14, 34)) + n * np.array((14, 60, 110))) * f
    img = saibou(src, 5, ox=205, oy=16, c1=(255, 130, 40), c2=(255, 110, 30), bg=bg.astype(np.float32), hito=True)
    img = saibou(src, 3, 1.15, 306, -14, (40, 150, 255), (40, 190, 255), bg=img)
    # 守る遺伝子(小さならせん)
    S = 3
    lay, dark = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)), Image.new("L", (W, H), 0)
    d, e = ImageDraw.Draw(lay), ImageDraw.Draw(dark)
    pos = [(205, 190)] + [(560 + 46 * i, 92 + 92 * j) for j in range(2) for i in range(10)]
    for cx, cy in pos:
        h, w = 70, 14
        e.rounded_rectangle((cx - w - 6, cy - h / 2 - 8, cx + w + 6, cy + h / 2 + 8), 14, fill=225)
        ys = np.linspace(-h / 2, h / 2, 40)
        th = (ys + h / 2) / h * 2 * np.pi * 1.0 + .6
        for y, a in list(zip(ys, th))[3::6]:
            d.line(((cx - w * np.sin(a)) * S, (cy + y) * S, (cx + w * np.sin(a)) * S, (cy + y) * S), fill=(200, 255, 170, 255), width=3 * S)
        for sg in (-1, 1):
            d.line([((cx + sg * w * np.sin(a)) * S, (cy + y) * S) for y, a in zip(ys, th)], fill=(150, 255, 90, 255), width=6 * S, joint="curve")
    lay = lay.resize((W, H), Image.LANCZOS)
    al = lay.getchannel("A")
    img = img * (1 - np.asarray(dark.filter(ImageFilter.GaussianBlur(5)), np.float32)[..., None] / 255 * .8)
    img += np.asarray(al.filter(ImageFilter.GaussianBlur(9)), np.float32)[..., None] / 255 * np.array((60, 230, 60)) * .9
    out = Image.fromarray(np.clip(t.zara(img, 6), 0, 255).astype(np.uint8)).convert("RGBA")
    out.alpha_composite(lay)
    return out


def plans():
    im = Image.open(sys.argv[2]).convert("RGB")
    w, h = im.size
    x0, y0, ww = .03, .27, .72                               # 花・虫とサルをなるべく外し、目が文字の上に出る所
    im = im.crop((int(w * x0), int(h * y0), int(w * (x0 + ww)), int(h * y0 + w * ww * 9 / 16))).resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for box in ((420, 473, 545, 545), (1085, 507, 1280, 539)):   # 版画に書かれた字を消す
        d.rectangle(box, fill=(205, 196, 180))
    pos = dict(cx=.5, cy=.5, zoom=1.0, contrast=1.3, vig=.35)
    a = t.hanga(im, (1, 8, 14), (26, 92, 104), (10, 44, 56), **pos)
    zou = t.hanga(im, (20, 4, 3), (255, 226, 150), (232, 100, 28), **pos)
    m = Image.new("L", (W, H), 0)
    q = ImageDraw.Draw(m)
    q.polygon([(x, y - 35 if y < 720 else 720) for x, y in ZOU], fill=255)
    q.polygon([(732, 470), (746, 466), (762, 570), (758, 625), (728, 590)], fill=0)   # 前足のすき間
    a.paste(zou, (0, 0), m.filter(ImageFilter.GaussianBlur(2.5)))
    b = saibou(Image.open(sys.argv[3]).convert("L"))
    c = t.ichigyou(kurabe(Image.open(sys.argv[3]).convert("L")), MOJI, width=1120, meishi=("がん",))
    for w, x in (("遺伝子1組", 350), ("約20組", 800)):                  # 図の答え。上の文字と同じ字で小さく
        n = t.gin(w, size=74)
        c.append((w, n, x - n.width // 2, 590 - n.height // 2, w))
    return [("案1_昔の版画のゾウ", t.ichigyou(a, MOJI, width=1200, meishi=("がん",))), ("案2_細胞でできたゾウ", t.ichigyou(b, MOJI, width=1200, meishi=("がん",))), ("案3_守る遺伝子の比べ", c)]


MOJI = "ゾウとがんの謎"
ZOU = [(105, 0), (75, 60), (62, 150), (60, 240), (68, 330), (88, 420), (72, 520), (60, 620), (72, 720), (205, 720), (200, 620), (262, 530), (270, 580), (298, 640), (300, 720), (490, 720), (505, 660),
       (445, 625), (428, 590), (420, 480), (548, 500), (556, 580), (580, 660), (590, 720), (975, 720), (915, 650), (908, 520), (945, 590), (1010, 660), (1090, 705), (1190, 712), (1262, 670), (1262, 625), (1190, 605),
       (1178, 640), (1200, 670), (1130, 672), (1070, 630), (1020, 540), (1110, 540), (1180, 516), (1252, 488), (1160, 490), (1080, 485), (1035, 440), (1055, 400), (1058, 335), (1078, 338), (1097, 250), (1080, 150), (1020, 95),
       (985, 45), (920, 12), (860, 0)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "zouG")
