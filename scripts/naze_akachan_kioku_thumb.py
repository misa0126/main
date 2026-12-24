"""赤ちゃんの記憶の回(台帳ニッチ版 No.17)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも、企画台帳の「消えた最初の記憶」。
  案1 デルタ風: ゆりかごの赤ちゃんとお母さんの版画(Wellcome Collection V0015082、著作権切れ)。赤ちゃんだけ金色に光り、光の粒になって消えていく。まわりは暗い紫
  案2 るーい風: 色のしぶきの中にすわる、赤ちゃんの後ろ姿(AIの絵。scripts/naze_akachan_kioku_bg.py)
  案3: くまのぬいぐるみの古い写真が、くだけて消えていく(くまはAIの絵)
PYTHONPATH=. python scripts/naze_akachan_kioku_thumb.py <出力フォルダ> <版画.jpg> <案2の絵.png> <案3のくま.png>
版画は https://iiif.wellcomecollection.org/image/V0015082/full/2000,/0/default.jpg"""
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


def blur(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def tsubu(pts, seed, size=(1.2, 4.5)):
    """光の粒。pts = (x, y, 明るさ)"""
    rnd = np.random.default_rng(seed)
    m = Image.new("L", (W * 2, H * 2), 0)
    d = ImageDraw.Draw(m)
    for x, y, v in pts:
        r = rnd.uniform(*size)
        d.ellipse([(x - r) * 2, (y - r) * 2, (x + r) * 2, (y + r) * 2], fill=int(255 * v))
    a = np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255
    return a + blur(a, 5) * 1.4 + blur(a, 16) * 1.2


# 幅745の版画で測った、赤ちゃんの形
AKA = [(478, 565), (492, 563), (505, 598), (532, 618), (538, 596), (556, 583), (580, 587), (598, 608), (599, 636), (586, 650), (582, 690), (560, 702), (546, 727), (506, 722), (420, 684), (384, 650), (430, 645), (498, 648), (516, 634), (496, 612)]


def hanga(path):
    im = Image.open(path).convert("RGB")
    y0 = 752
    im = im.crop((0, y0, 2000, y0 + 1125)).resize((W, H), Image.LANCZOS)
    f = lambda p: (p[0] / 745 * W, (p[1] / 745 * 2000 - y0) * W / 2000)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([f(p) for p in AKA], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(2.2)), np.float32) / 255
    a = np.asarray(t.hanga(im, (8, 5, 24), (176, 160, 214), (62, 46, 108), contrast=1.3, vig=.5).convert("RGB"), np.float32)
    b = np.asarray(t.hanga(im, (120, 40, 6), (255, 246, 205), (255, 176, 58), contrast=1.0, vig=.0).convert("RGB"), np.float32)
    g = np.asarray(im.convert("L"), np.float32) / 255
    halo = blur(m, 30) * .6 + blur(m, 95) * 1.0
    a += (halo * (.25 + g))[..., None] * np.array((255, 150, 50), np.float32) * .95        # 赤ちゃんの光が、お母さんとゆりかごを照らす
    img = a * (1 - m[..., None]) + b * m[..., None]
    rnd = np.random.default_rng(3)
    ys, xs = np.where(m > .6)
    pts = []
    for _ in range(420):                                       # 体から右上へ、粒になってのぼる
        i = rnd.integers(len(xs)); u = rnd.random() ** 1.5
        pts.append((xs[i] + u * 250 + np.sin(u * 7 + i) * 26, ys[i] - u * 560, (1 - u * .75) * rnd.uniform(.35, 1)))
    img += tsubu(pts, 5)[..., None] * np.array((255, 196, 90), np.float32)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def furui_shashin(path, seed=7):
    rnd = np.random.default_rng(seed)
    # つくえ: 暗い青緑
    n1, n2 = noise(12, 3, 6, .6), noise(31, 24, 4, .7)
    img = np.array((6, 34, 42), np.float32) + n1[..., None] ** 1.5 * np.array((22, 92, 98), np.float32) + ((n2 - .5) * 16)[..., None]
    # 写真の紙(少しかたむける)
    pw, ph, ue = 1010, 770, -72                                 # 下のふちが広い写真。くまの顔が文字の上に出るよう上へ
    py, px = np.mgrid[0:ph, 0:pw].astype(np.float32)
    kami = np.array((238, 222, 188), np.float32) + ((np.random.default_rng(2).normal(0, 1, (ph, pw)) * 4))[..., None]
    e = Image.open(path).convert("RGB").resize((1203, 677), Image.LANCZOS).crop((160, 0, 160 + pw, ph))
    g = np.asarray(e.convert("L"), np.float32)[..., None]            # 色あせた古い写真の色
    e = np.asarray(e, np.float32) * .45 + g / 255 * np.array((255, 214, 150), np.float32) * .62 + np.array((26, 12, 2))
    e *= (1 - .45 * np.clip(np.hypot(px / pw - .5, py / ph - .42) * 1.5 - .35, 0, 1))[..., None]
    fr = np.clip(np.minimum(np.minimum(px - 30, pw - 30 - px), np.minimum(py - 30, 677 - py)) / 2, 0, 1)[..., None]
    # くだける所: 右上ほど、こまかくちぎれて飛ぶ
    n = 1300
    c = rnd.uniform((0, 0), (pw, ph), (n, 2))
    dist, idx = cKDTree(c).query(np.dstack([px, py]).reshape(-1, 2), k=2)
    lab, crack = idx[:, 0].reshape(ph, pw), (dist[:, 1] - dist[:, 0]).reshape(ph, pw)
    for ex, ey in ((489, 230), (578, 228)):                          # ボタンの目(AIの絵に目がなかった)
        r = np.hypot(px - ex, py - ey)
        e *= (1 - .55 * np.exp(-np.clip(r - 14, 0, None) / 5))[..., None]
        al = np.clip(14.5 - r, 0, 1)[..., None]
        e = e * (1 - al) + np.array((22, 12, 8), np.float32) * al
        e += (np.exp(-(np.hypot(px - ex + 5, py - ey + 5) / 3.6) ** 2) * 225)[..., None]
    kami = kami * (1 - fr) + e * fr
    alp = np.ones((ph, pw), np.float32)
    go = np.clip((c[:, 0] / pw - .68) * 1.9 + (.45 - c[:, 1] / ph) * 1.0 + rnd.normal(0, .10, n), 0, 1.4)
    pieces = []
    for i in np.where(go > .18)[0]:
        x0, y0 = c[i]; r = 48
        s = np.s_[int(max(0, y0 - r)):int(min(ph, y0 + r)), int(max(0, x0 - r)):int(min(pw, x0 + r))]
        q = (lab[s] == i) * np.clip((crack[s] - 1) / 1.5, 0, 1)
        if q.max() < .5:
            continue
        pieces.append((i, Image.fromarray(np.dstack([np.clip(kami[s], 0, 255), q * 255]).astype(np.uint8), "RGBA")))
    alp *= 1 - np.isin(lab, np.where(go > .18)[0])
    photo = Image.fromarray(np.dstack([np.clip(kami, 0, 255), alp * 255]).astype(np.uint8), "RGBA").rotate(2.2, Image.BICUBIC, expand=True)
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    ox, oy = 135 - (photo.width - pw) // 2, ue - (photo.height - ph) // 2
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.paste((0, 0, 0, 200), (ox + 10, oy + 16), photo.getchannel("A"))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    base.paste(photo, (ox, oy), photo)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for i, p in sorted(pieces, key=lambda p: go[p[0]]):
        g = go[i] - .18
        x, y = c[i][0] + 135 + g ** 1.3 * rnd.uniform(60, 330), c[i][1] + ue - g ** 1.3 * rnd.uniform(10, 170)
        z = max(.3, 1 - .5 * g)
        p = p.resize((max(1, int(p.width * z)), max(1, int(p.height * z))), Image.LANCZOS).rotate(2.2 + rnd.uniform(-80, 80) * g, Image.BICUBIC, expand=True)
        lay.alpha_composite(p, (int(np.clip(x - p.width / 2, 0, W - p.width)), int(np.clip(y - p.height / 2, 0, H - p.height))))
    s2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s2.paste((0, 0, 0, 170), (5, 8), lay.getchannel("A"))
    base.alpha_composite(s2.filter(ImageFilter.GaussianBlur(5))); base.alpha_composite(lay)
    a = np.asarray(base.convert("RGB"), np.float32)
    v = 1 - .45 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H / 2) / (H * .75)) - .5, 0, 1)
    return Image.fromarray(np.clip(t.zara(a * v[..., None], 6), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    out = [("案1_昔の版画の赤ちゃん", t.ichigyou(hanga(sys.argv[2]), MOJI)), ("案3_くだける古い写真", t.ichigyou(furui_shashin(sys.argv[4]), MOJI))]
    b = ImageEnhance.Contrast(Image.open(sys.argv[3]).convert("RGB")).enhance(1.08).convert("RGBA")
    out.insert(1, ("案2_色の中の赤ちゃん", t.ichigyou(b, MOJI)))
    return out


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "kiokuT")
