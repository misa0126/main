"""オスの回(台帳ニッチ版 No.1)のサムネ、3回目。るーい・デルタのゆっくり科学の作り(material_collector/thumb_ichigyou.py)。文字は「なぜ」を言わない名詞の1行(問いはタイトルに任せる)。
  案1 デルタ風: 眠るオスとメスのライオンの版画(Wellcome Collection V0021507、著作権切れ)。オスだけ燃えるオレンジ、メスとまわりは冷たい青
  案2 るーい風: 絵の具のたてがみのライオン(AIの絵。sd-turbo)
  案3: 砕けて消えていく ♂
PYTHONPATH=. python scripts/naze_osu_3_thumb.py <出力フォルダ> <版画.jpg> <AIの絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise



def kudake(seed=4):
    """右上へ砕けて散っていく、光る青い ♂"""
    S, W, H = 2, 1280, 720
    m = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    p = lambda *v: tuple(int(q * S) for q in v)
    d.ellipse(p(400, 190, 850, 640), outline=255, width=82 * S)
    d.line(p(775, 272, 975, 92), fill=255, width=82 * S)
    d.line(p(765, 84, 1005, 84), fill=255, width=78 * S); d.line(p(967, 46, 967, 296), fill=255, width=78 * S)
    m = np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255
    rnd = np.random.default_rng(seed)
    # かけら(ボロノイ)に分け、右上ほど遠くへ飛ばす
    n = 1500
    c = rnd.uniform((0, 0), (W, H), (n, 2))
    from scipy.spatial import cKDTree
    yy, xx = np.mgrid[0:H, 0:W]
    dist, idx = cKDTree(c).query(np.dstack([xx, yy]).reshape(-1, 2), k=2)
    lab, crack = idx[:, 0].reshape(H, W), (dist[:, 1] - dist[:, 0]).reshape(H, W)
    go = np.clip((570 - c[:, 0]) / 330 + (c[:, 1] - 420) / 900 + rnd.normal(0, .12, n), 0, 1.4)
    out = np.zeros((H, W, 4), np.float32)
    shade = np.clip(1.05 - (yy - 60) / 900 + (noise(3, 5, 4) - .5) * .7, .3, 1.3)
    order = np.argsort(go)
    for i in order:
        x0, y0 = c[i]
        r = 46
        ya, yb, xa, xb = int(max(0, y0 - r)), int(min(H, y0 + r)), int(max(0, x0 - r)), int(min(W, x0 + r))
        piece = (lab[ya:yb, xa:xb] == i) * m[ya:yb, xa:xb]
        if piece.max() < .5:
            continue
        g = go[i]
        piece = piece * np.clip((crack[ya:yb, xa:xb] - (0 if g < .12 else 1.2)) / 1.5, 0, 1) if g >= .12 else piece
        dx, dy = int(-g ** 2 * rnd.uniform(60, 420)), int(-g ** 2 * rnd.uniform(-90, 260))
        im = Image.fromarray((piece * 255).astype(np.uint8))
        z = max(.25, 1 - .5 * g)
        im = im.resize((max(1, int(im.width * z)), max(1, int(im.height * z))), Image.LANCZOS)
        if g > .15:
            im = im.rotate(rnd.uniform(-70, 70) * g, Image.BICUBIC)
        X, Y = int(x0 + dx - im.width / 2), int(y0 + dy - im.height / 2)
        if X < 0 or Y < 0 or X + im.width >= W or Y + im.height >= H:
            continue
        a = np.asarray(im, np.float32)[..., None] / 255
        tone = shade[int(y0), int(x0)] * rnd.uniform(.82 if g > .1 else .97, 1.12 if g > .1 else 1.03)
        col = np.array((105, 220, 255), np.float32) * tone
        reg = out[Y:Y + im.height, X:X + im.width]
        reg[..., :3] = reg[..., :3] * (1 - a) + col * a
        reg[..., 3:] = np.maximum(reg[..., 3:], a)
    al = out[..., 3]
    q = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4)), np.float32) / 255
    gy, gx = np.gradient(q)
    out[..., :3] += (np.clip((gx + gy) * 8, -.8, 1) * 150)[..., None]
    glow = sum(np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(b)), np.float32) / 255 * w for b, w in ((14, .55), (60, .75)))
    n1 = noise(12, 3, 6, .6)
    bg = np.array((10, 6, 34), np.float32) + n1[..., None] ** 2 * np.array((120, 20, 95), np.float32) + noise(31, 4, 6, .6)[..., None] ** 3 * np.array((10, 50, 130), np.float32)
    star = (rnd.random((H, W)) > .9985) * rnd.uniform(80, 255, (H, W))
    bg += np.asarray(Image.fromarray(star.astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7)), np.float32)[..., None] * 1.7
    bg += glow[..., None] * np.array((20, 120, 235), np.float32)
    a = al[..., None]
    img = bg * (1 - a) + out[..., :3] * a
    return Image.fromarray(np.clip(t.zara(img, 7), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    im = Image.open(sys.argv[2]).convert("RGB")
    im = im.crop((int(im.width * .125), int(im.height * .10), int(im.width * .92), int(im.height * .865)))
    pos = dict(cx=.5, cy=.45, zoom=1.0, contrast=1.3, vig=.3)
    a = t.hanga(im, (4, 8, 18), (118, 150, 172), (32, 56, 78), **pos)               # まわりとメスは冷たい青
    osu = t.hanga(im, (16, 2, 2), (255, 226, 150), (236, 78, 22), **pos)             # オスだけ燃える色
    m = Image.new("L", (900, 506), 0)
    ImageDraw.Draw(m).polygon([(0, 506), (0, 425), (110, 385), (135, 330), (120, 240), (150, 165), (250, 125), (420, 140), (478, 205), (482, 300), (455, 350), (462, 395),
                               (430, 440), (375, 470), (330, 480), (260, 470), (140, 506)], fill=255)
    a.paste(osu, (0, 0), m.resize((k.W, k.H)).filter(ImageFilter.GaussianBlur(9)))
    a = a.resize((1856, 1044), Image.LANCZOS).crop((170, 324, 1450, 1044))               # 真ん中の文字の上に目が出るようにずらす
    b = Image.open(sys.argv[3]).resize((1600, 900), Image.LANCZOS).crop((255, 180, 1535, 900))   # 目が文字の上に出る
    b = ImageEnhance.Contrast(b.convert("RGB")).enhance(1.1).convert("RGBA")
    return [("案1_オスの存在理由", t.ichigyou(a, "オスの存在理由")), ("案2_オスの必要性", t.ichigyou(b, "オスの必要性", width=1200)),
            ("案3_オスが消えない理由", t.ichigyou(kudake(), "オスが消えない理由", width=1240))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "osuE")
