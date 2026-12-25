"""聖人になったブッダの回(台帳ニッチ版 No.114)のサムネ。絵1枚と白い明朝1行。文字は3案とも台帳の「聖人になったブッダ」で、背景だけ変える。
  案1 デルタ風: バルラームとヨサファトの銅版画(1680年、シモン・ウシャコフの下絵。Wikimedia Commons「Varlaam and Joasath, based on Simon Ushakov.jpg」、著作権切れ)。王子(ブッダ)だけ燃える金色
  案2 るーい風: AIの絵(sd-turbo。scripts/naze_buddha_seijin_bg.py)
  案3: 暗い教会のステンドグラスに浮かぶ、座って瞑想する人の形(顔は描かない)
PYTHONPATH=. python scripts/naze_buddha_seijin_thumb.py <出力フォルダ> <版画.jpg> <AIの絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from scipy.ndimage import distance_transform_edt as edt
from scipy.spatial import cKDTree

from material_collector import thumb_ichigyou as t, thumb_kata as k
from material_collector.thumb_haikei import noise

MOJI = "聖人になったブッダ"


def blur(a, r):
    return np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def hanga(path):
    im = Image.open(path).convert("RGB").crop((92, 478, 1030, 1006))
    pos = dict(contrast=1.3, vig=.35)
    a = t.hanga(im, (3, 10, 20), (112, 158, 172), (24, 62, 80), **pos)
    ouji = t.hanga(im, (26, 4, 2), (255, 232, 158), (238, 116, 22), **pos)
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    q = lambda *p: [(x - 92, y - 478) for x, y in p]
    d.ellipse(q((750, 524), (918, 690)), fill=255)                                   # 光輪
    d.polygon(q((790, 670), (735, 760), (725, 850), (690, 900), (690, 1010), (1000, 1010), (985, 860), (985, 760), (920, 690), (890, 660)), fill=255)
    m = m.resize((k.W, k.H)).filter(ImageFilter.GaussianBlur(8))
    a.paste(ouji, (0, 0), m)
    glow = Image.new("L", (k.W, k.H), 0)
    ImageDraw.Draw(glow).ellipse((840, -60, 1190, 330), fill=150)
    lay = Image.new("RGBA", (k.W, k.H), (255, 150, 40, 255)); lay.putalpha(glow.filter(ImageFilter.GaussianBlur(70)).point(lambda v: int(v * .4)))
    a.alpha_composite(lay)
    return a


def hito(d, cx, S=1, fill=255):
    """あぐらで瞑想する人(顔は描かない。頭の上のまげと長い耳で、ブッダと分かる形にする)"""
    e = lambda x0, y0, x1, y1: d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill)
    g = lambda pts: d.polygon([(x * S, y * S) for x, y in [(cx - a, b) for a, b in pts] + [(cx + a, b) for a, b in pts[::-1]]], fill=fill)
    e(cx - 25, 34, cx + 25, 84); e(cx - 57, 62, cx + 57, 206)
    for s in (-1, 1): e(cx + s * 60 - 10, 122, cx + s * 60 + 10, 196)                # 長い耳
    g([(32, 185), (36, 232), (60, 250)])
    g([(40, 236), (110, 254), (150, 284), (166, 340), (176, 410), (188, 470), (176, 505), (142, 520), (120, 545)])
    g([(110, 470), (200, 492), (268, 530), (282, 566), (256, 596), (180, 606), (0, 608)])
    for s in (-1, 1): e(cx + s * 226 - 58, 520, cx + s * 226 + 58, 606)


def kami_(d, cx, S=1, fill=255):
    """髪(まげと、丸い生えぎわ)"""
    e = lambda x0, y0, x1, y1, f=fill: d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=f)
    e(cx - 25, 34, cx + 25, 84); e(cx - 57, 62, cx + 57, 206); e(cx - 47, 102, cx + 47, 250, 0)
    d.rectangle([(cx - 70) * S, 152 * S, (cx + 70) * S, 260 * S], fill=0)


def mado(seed=7):
    """暗い石の教会と、光る大きなとがり窓。窓のガラスで、光輪のある座る人の形を作る"""
    W, H, S = 1280, 720, 2
    rnd = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    def shape(fn):
        m = Image.new("L", (W * S, H * S), 0); fn(ImageDraw.Draw(m)); return np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255
    p = lambda pts: [(x * S, y * S) for x, y in pts]

    def arch(cx, w, top, spring, bottom):                                           # とがったアーチ
        r = w * 1.05
        h = np.sqrt(r * r - (r - w / 2) ** 2)
        u = np.linspace(0, 1, 60)
        ex = np.sqrt(np.maximum(0, r * r - (h * u) ** 2)) - (r - w / 2)
        f = (spring - top) / h
        L = [(cx - e, spring - h * v * f) for e, v in zip(ex, u)]
        R = [(cx + e, spring - h * v * f) for e, v in zip(ex, u)][::-1]
        return [(cx - w / 2, bottom)] + L + R + [(cx + w / 2, bottom)]
    cx = W / 2
    win = shape(lambda d: d.polygon(p(arch(cx, 700, 4, 400, 760)), fill=255))
    side = shape(lambda d: [d.polygon(p(arch(c, 190, 60, 230, 610)), fill=255) for c in (150, W - 150)])

    man = np.clip((blur(shape(lambda d: hito(d, cx, S)), 3) - .5) * 7 + .5, 0, 1)
    kami = shape(lambda d: [kami_(d, cx, S)]) > .5

    # ガラスの切れ目: 光輪は同心の輪、まわりは放射、人は大きめのかけら
    hx, hy = cx, 132
    rr, th = np.hypot(xx - hx, yy - hy), np.arctan2(yy - hy, xx - hx)
    pts = rnd.uniform((0, 0), (W, H), (900, 2))
    dd, ii = cKDTree(pts).query(np.dstack([xx, yy]).reshape(-1, 2), k=2)
    vor, vcr = ii[:, 0].reshape(H, W), (dd[:, 1] - dd[:, 0]).reshape(H, W) / 2
    pts2 = rnd.uniform((0, 0), (W, H), (420, 2))
    dd, ii = cKDTree(pts2).query(np.dstack([xx, yy]).reshape(-1, 2), k=2)
    vor2, vcr2 = ii[:, 0].reshape(H, W), (dd[:, 1] - dd[:, 0]).reshape(H, W) / 2

    halo = (rr < 124)
    n = 24
    seg = np.floor((th + np.pi) / (2 * np.pi) * n)
    segd = np.abs(((th + np.pi) / (2 * np.pi) * n) % 1 - .5) * 2                      # 1 が切れ目
    lead_h = np.minimum(np.minimum(np.abs(rr - 124), np.abs(rr - 96)), (1 - segd) * rr * np.pi / n)
    tone = rnd.uniform(.72, 1.15, 4000)
    blue = np.array([(18, 70, 190), (24, 120, 215), (60, 40, 170), (12, 150, 190), (110, 40, 170), (170, 30, 90)], np.float32)
    pick = rnd.choice(6, 900, p=(.3, .25, .16, .14, .09, .06))
    col = blue[pick[vor]] * tone[vor][..., None]
    red = np.array([(236, 120, 24), (246, 160, 40), (222, 84, 20), (250, 190, 70)], np.float32)   # 黄土色の衣
    pk2 = rnd.choice(4, 420, p=(.38, .3, .18, .14))
    mcol = red[pk2[vor2]] * tone[vor2 + 1000][..., None]
    face = (yy < 244)
    mcol = np.where((face)[..., None], np.array((205, 128, 66), np.float32) * tone[vor2 + 2000][..., None], mcol)
    hair = kami
    mcol = np.where((hair & face)[..., None], np.array((44, 26, 96), np.float32), mcol)
    hcol = np.where((rr < 96)[..., None], np.array((236, 188, 66), np.float32), np.array((226, 128, 22), np.float32)) * tone[(seg + 3000).astype(int) + (rr < 96) * 40][..., None]
    lead = np.where(halo, lead_h, vcr)
    col = np.where(halo[..., None], hcol, col)
    inside = man > .5
    lead = np.where(inside, np.where(face, 9, vcr2), lead)
    col = np.where(inside[..., None], mcol, col)
    te = shape(lambda d: [d.ellipse(p([(cx - 74, 516), (cx + 74, 562)]), fill=255), d.polygon(p([(cx - 190, 470), (cx - 150, 480), (cx - 40, 530), (cx - 60, 556)]), fill=255),
                          d.polygon(p([(cx + 190, 470), (cx + 150, 480), (cx + 40, 530), (cx + 60, 556)]), fill=255)]) > .5   # ひざの上で組んだ手
    col = np.where((te & inside)[..., None], np.array((205, 128, 66), np.float32) * tone[vor2 + 2000][..., None], col)
    lead = np.where(te & inside, 9, lead)
    for m in (inside, kami & inside, te & inside, face & inside):                    # 形のさかいにも鉛の線
        lead = np.minimum(lead, np.where(m, edt(m), edt(~m)) - (1.2 if m is inside else 0))
    edge = lambda m, r: np.clip(blur(m, r) * 2 - 1, 0, 1)
    lead = np.minimum(lead, np.where((blur(win, 5) < .93), 0, 9))
    glass = np.clip((lead - 1.6) / 1.6, 0, 1)[..., None]
    bright = 1.12 - .35 * np.clip(rr / 620, 0, 1) + (noise(5, 5, 4) - .5) * .5 + (noise(9, 40, 3) - .5) * .25
    g = col * bright[..., None] * (.05 + .95 * glass)
    # 石の壁
    st = 26 + noise(21, 6, 6) * 34 + noise(22, 60, 2) * 12
    by, bx = yy % 74, (xx + (yy // 74) % 2 * 70) % 140
    st *= 1 - .45 * np.clip(1 - np.minimum(np.minimum(by, 74 - by), np.minimum(bx, 140 - bx)) / 3, 0, 1)
    wall = st[..., None] * np.array((.62, .7, 1.0), np.float32)
    fr = np.clip(blur(win, 16) * 3, 0, 1) - win
    wall *= (1 + 1.2 * np.clip(fr, 0, 1))[..., None]
    sg = blue[pick[vor]] * (tone[vor] * .5)[..., None] * (.08 + .92 * np.clip((vcr - 1.6) / 1.6, 0, 1))[..., None]
    img = wall * (1 - side[..., None]) + sg * side[..., None]
    img = img * (1 - win[..., None]) + g * win[..., None]
    # 窓からこぼれる光
    for r, w in ((10, .16), (45, .26), (120, .42)):
        for c in range(3):
            img[..., c] += np.asarray(Image.fromarray(np.clip(g[..., c] * win, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) * w
    img *= (1 - .3 * np.clip(np.hypot((xx - cx) / 800, (yy - 330) / 520) - .5, 0, 1))[..., None]
    return Image.fromarray(np.clip(t.zara(img, 7), 0, 255).astype(np.uint8)).convert("RGBA")


def iro(path):
    b = Image.open(path).convert("RGB").resize((k.W, k.H), Image.LANCZOS)
    return ImageEnhance.Contrast(b).enhance(1.05).convert("RGBA")


if __name__ == "__main__":
    bg = [hanga(sys.argv[2]), iro(sys.argv[3]), mado()]
    k.build([(f"案{i}_{MOJI}", t.ichigyou(b, MOJI)) for i, b in enumerate(bg, 1)], sys.argv[1], "buddha")
