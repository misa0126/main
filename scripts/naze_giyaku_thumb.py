"""偽薬の回(台帳ニッチ版 No.13)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも、企画台帳の「偽薬が効く理由」。
  案1 デルタ風: パーキンスの金属の棒で治療する版画(1801年。Wellcome Collection L0013820、著作権切れ)。患者と光は金色、まわりは暗い紫
     https://iiif.wellcomecollection.org/image/L0013820/full/2400,/0/default.jpg
  案2 るーい風: 絵の具の色がはじける脳の横顔(AIの絵。scripts/naze_giyaku_bg.py)
  案3: 開いた空っぽのカプセルからあふれる光
PYTHONPATH=. python scripts/naze_giyaku_thumb.py <出力フォルダ> <版画.jpg> <AIの絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "偽薬が効く理由"


def hanga(path):
    im = Image.open(path).convert("RGB")
    q = im.width / 1400                                      # 1400幅で測った位置
    d = ImageDraw.Draw(im)
    for a, b, w in (((568, 357), (640, 351), 17), ((757, 282), (806, 228), 20), ((792, 303), (854, 268), 18), ((844, 324), (896, 308), 18)):
        d.line([tuple(v * q for v in p) for p in (a, b)], fill=(246, 246, 246), width=int(w * q))   # 光の中の英語を消す
    x0, y0, w = 235, 150, 1040
    im = im.crop(tuple(int(v * q) for v in (x0, y0, x0 + w, y0 + w * 9 / 16))).resize((W, H), Image.LANCZOS)
    pos = dict(contrast=1.25, vig=.4)
    a = t.hanga(im, (9, 5, 24), (104, 88, 158), (44, 32, 84), **pos)
    b = t.hanga(im, (26, 6, 2), (255, 236, 150), (238, 142, 24), **pos)
    m = Image.new("L", (W, H), 0)
    e = ImageDraw.Draw(m)
    z = W / w
    p = lambda pts: [((x - x0) * z, (y - y0) * z) for x, y in pts]
    e.polygon(p([(585, 230), (640, 210), (690, 235), (712, 300), (770, 325), (830, 335), (835, 400), (800, 430), (790, 480), (770, 530), (850, 560), (925, 640), (925, 760), (900, 900),
                 (640, 900), (560, 800), (555, 640), (540, 590), (560, 520), (570, 440), (590, 380), (585, 300)]), fill=255)
    for pts in ([(715, 350), (840, 150), (885, 160)], [(715, 350), (880, 230), (905, 268)], [(715, 350), (930, 285), (935, 325)], [(715, 345), (440, 325), (415, 392), (715, 358)], [(715, 350), (850, 535), (885, 520)]):
        e.polygon(p(pts), fill=255)
    a.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(5)))
    # 棒の先の光
    yy, xx = np.mgrid[0:H, 0:W]
    cx, cy = p([(715, 348)])[0]
    r = np.hypot(xx - cx, yy - cy)
    g = np.exp(-r / 60) * 1.0 + np.exp(-r / 230) * .45
    out = np.asarray(a.convert("RGB"), np.float32) + g[..., None] * np.array((255, 170, 60))
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")


def capsule(seed=5):
    """上と下に開いた空っぽのカプセル。間から光と粒があふれる"""
    S = 2
    w, h = W * S, H * S
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    xx, yy = xx / S - W / 2, yy / S - H / 2
    rnd = np.random.default_rng(seed)
    r = np.hypot(xx, yy * 1.25)
    n = np.asarray(Image.fromarray((noise(9, 3, 6, .6) * 255).astype(np.uint8)).resize((w, h)), np.float32) / 255
    img = np.array((3, 10, 26), np.float32) + n[..., None] ** 2 * np.array((10, 46, 84), np.float32)
    ang = np.arctan2(yy, xx)
    ray = sum(np.sin(ang * f + p) * a for f, p, a in ((9, 1, .3), (17, 2, .3), (31, .4, .25), (53, 3, .15)))
    glow = np.exp(-r / 210) * (1 + .5 * ray) + .55 * np.exp(-(yy / 150) ** 2) * np.exp(-(xx / 520) ** 2)
    img += np.clip(glow, 0, 2)[..., None] * np.array((24, 225, 220), np.float32) + np.exp(-r / 95)[..., None] * np.array((190, 235, 170), np.float32)
    al = np.deg2rad(-14)
    u, v = xx * np.cos(al) + yy * np.sin(al), -xx * np.sin(al) + yy * np.cos(al)   # v: カプセルの軸
    R, E = 172, 46
    for sg, col in ((-1, np.array((255, 112, 24), np.float32)), (1, np.array((235, 242, 250), np.float32))):
        s = sg * v                                           # 外へ向かう距離
        cut, dome = 168, 262
        rim = np.sqrt(np.clip(1 - (u / R) ** 2, 0, 1)) * E   # 口のだ円
        body = (np.abs(u) < R) & (s > cut - rim) & ((s < dome) | (np.hypot(u, (s - dome)) < R))
        hole = ((u / R) ** 2 + ((s - cut) / E) ** 2) < 1
        nx = np.clip(u / R, -1, 1)
        nz = np.sqrt(np.clip(1 - nx ** 2 - np.clip((s - dome) / R, 0, 1) ** 2, 0, 1))
        lum = .30 + .62 * nz + .30 * np.clip(-nx, 0, 1)
        shine = np.exp(-((nx + .52) / .10) ** 2) * .95 + np.exp(-((nx - .66) / .05) ** 2) * .4
        light = np.exp(-np.clip(s - cut, 0, None) / 90)      # 中から照らされる
        c = col * lum[..., None] + shine[..., None] * 200 * (nz > .05)[..., None] + light[..., None] * np.array((70, 150, 110), np.float32)
        ed = np.clip((1 - nz) * 1.2 - .55, 0, 1)
        c = c * (1 - .6 * ed[..., None])
        o = .93 * body[..., None]
        img = img * (1 - o) + c * o
        # 口の中: 空っぽで、奥まで光っている
        d = np.clip((s - cut) / E, -1, 1)
        inner = col * .30 + np.array((40, 215, 190), np.float32) * (.75 - .35 * d)[..., None]
        img = np.where(hole[..., None], inner, img)
        ring = np.exp(-((np.sqrt((u / R) ** 2 + ((s - cut) / E) ** 2) - 1) / .045) ** 2)
        img += ring[..., None] * np.array((190, 235, 225), np.float32) * .85
    img = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32)
    # 光の粒
    sp = Image.new("L", (W, H), 0); e = ImageDraw.Draw(sp)
    for _ in range(620):
        a, q = rnd.uniform(0, 2 * np.pi), rnd.gamma(3, 105)
        x, y = W / 2 + np.cos(a) * q * 1.35, H / 2 + np.sin(a) * q * .62
        z = rnd.uniform(.8, 4.2)
        e.ellipse((x - z, y - z, x + z, y + z), fill=int(rnd.uniform(90, 255)))
    for b, g in ((.6, 1), (7, 1.3)):
        img += np.asarray(sp.filter(ImageFilter.GaussianBlur(b)), np.float32)[..., None] / 255 * np.array((200, 255, 215), np.float32) * g
    y, x = np.mgrid[0:H, 0:W]
    vig = 1 - .5 * np.clip(np.hypot((x - W / 2) / (W * .62), (y - H / 2) / (H * .75)) - .45, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * vig[..., None], 6), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    b = Image.open(sys.argv[3]).convert("RGB").resize((W, H), Image.LANCZOS)
    b = ImageEnhance.Contrast(b).enhance(1.06).convert("RGBA")
    return [("案1_棒で痛みを吸い出す版画", t.ichigyou(hanga(sys.argv[2]), MOJI, width=1200)), ("案2_光る脳", t.ichigyou(b, MOJI, width=1200)),
            ("案3_空っぽのカプセル", t.ichigyou(capsule(), MOJI, width=1200))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "giyakuG")
