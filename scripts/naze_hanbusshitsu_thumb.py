"""なぜ宇宙には物質だけが残ったのか(台帳ニッチ版 No.19)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。
文字は3案とも、企画台帳の「消えた反物質」。背景だけ変える
  案1 デルタ風: 向かい合うさかさまの双子(アポロンの銅版画。Wellcome Collection V0036047、著作権切れ)。青い1人は残り、赤い1人はちりになって消えていく
  案2 るーい風: 青と赤の絵の具の波がぶつかって光る(下絵を描き、AIで油絵にした。scripts/naze_hanbusshitsu_bg.py)
  案3: 光の粒になって消えていく、反物質のリンゴ(同じ作り方)
PYTHONPATH=. python scripts/naze_hanbusshitsu_thumb.py <出力フォルダ> <版画.jpg> <案2の絵.png> <リンゴ.png>
版画は https://iiif.wellcomecollection.org/image/V0036047/full/1600,/0/default.jpg"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "消えた反物質"
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# 幅732に縮めた版画で測った、アポロンの形
KAO = [(530, 55), (575, 33), (622, 52), (638, 90), (632, 135), (655, 150), (662, 185), (650, 222), (650, 260), (655, 300), (662, 340), (669, 385), (675, 420), (671, 436), (655, 445), (636, 446), (632, 458),
       (640, 467), (631, 478), (627, 492), (618, 505), (621, 530), (605, 558), (575, 571), (545, 573), (512, 575), (512, 592), (560, 605), (588, 632), (640, 645), (700, 700), (740, 960), (240, 960), (225, 770), (150, 740),
       (148, 690), (38, 680), (60, 635), (130, 595), (200, 550), (235, 550), (228, 515), (245, 500), (224, 480), (222, 455), (245, 420), (244, 370), (262, 352), (242, 310), (243, 240), (252, 190), (272, 148), (300, 117), (335, 97), (372, 83),
       (450, 74), (510, 84)]


def bl(m, b):
    return np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(b)), np.float32) / 255


def chiru(img, m, usu, muki, seed, tobi=230, iro=(255, 210, 150)):
    """形 m の中を、usu(0=残る〜1=消える)の所ほど細かいちりにして、muki の向きへ飛ばす。(絵, 残った形, ちりの絵) """
    rnd = np.random.default_rng(seed)
    n = noise(seed, 40, 4, .7)
    n = (n - n.min()) / (n.max() - n.min())
    keep = np.clip((n * .8 + .1 - usu) * 9 + .5, 0, 1) * m                          # ふちがぎざぎざに欠けていく
    dust = np.zeros((H, W, 3), np.float32)
    al = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(al)
    for _ in range(34000):
        x, y = rnd.integers(0, W), rnd.integers(0, H)
        u = usu[y, x]
        if m[y, x] < .5 or rnd.random() > u * 1.1 + .02:
            continue
        r = rnd.random() ** 1.8 * tobi * min(1, u * 1.3)
        a = muki + rnd.normal(0, .42)
        nx, ny = x + np.cos(a) * r, y + np.sin(a) * r + np.sin(x / 47 + y / 60) * r * .12
        s = rnd.uniform(1.0, 4.6) * (1 - .6 * r / tobi)
        c = img[y, x] * 1.25 + 25
        f = np.clip(r / tobi, 0, 1) * .7
        c = np.clip(c * (1 - f) + np.array(iro) * f, 0, 255).astype(int)
        q = rnd.uniform(0, 6.3)
        d.polygon([((nx + np.cos(q + j * 1.571) * s * w) * 2, (ny + np.sin(q + j * 1.571) * s * w) * 2) for j, w in enumerate((1, .7, 1, .6))], fill=(*c, int(255 * (1 - .55 * r / tobi))))
    al = np.asarray(al.resize((W, H), Image.LANCZOS), np.float32)
    return keep, al


def noseru(img, al, glow=.5):
    a = al[..., 3:] / 255
    img = img * (1 - a) + al[..., :3] * a
    g = np.dstack([bl(al[..., c] * a[..., 0] / 255, 7) for c in range(3)])
    return img + g * 255 * glow


def futago(path):
    im = Image.open(path).convert("RGB")
    q = im.width / 732
    s, x0, y0 = .99, -72, -134                                # 目が文字の上に出る大きさと位置
    big = im.crop((int(-x0 / s * q), int(-y0 / s * q), int((W - x0) / s * q), int((H - y0) / s * q))).resize((W, H), Image.LANCZOS)
    m = Image.new("L", (W * 2, H * 2), 0)
    ImageDraw.Draw(m).polygon([((x * s + x0) * 2, (y * s + y0) * 2) for x, y in KAO], fill=255)
    m = np.asarray(m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.1)), np.float32) / 255
    g = np.asarray(big.convert("L").filter(ImageFilter.GaussianBlur(.7)).filter(ImageFilter.UnsharpMask(12, 90, 0)), np.float32)
    v = np.clip((g - 40) / 175, 0, 1) ** 1.35

    def iro(u, c0, c1, c2):
        u = u[..., None]
        return np.where(u < .5, np.array(c0) * (1 - 2 * u) + np.array(c1) * 2 * u, np.array(c1) * (2 - 2 * u) + np.array(c2) * (2 * u - 1)).astype(np.float32)
    hikari = np.exp(-(((xx - 640) / 330) ** 2 + ((yy - 206) / 330) ** 2))         # 2人の間の光
    ao = iro(v * (.62 + .5 * hikari), (2, 8, 30), (22, 96, 190), (206, 240, 255))
    aka = iro((v * (.62 + .5 * hikari[:, ::-1])), (34, 2, 8), (214, 34, 44), (255, 226, 196))[:, ::-1]
    mr = m[:, ::-1]
    n1, n2 = noise(4, 4, 6, .6), noise(9, 7, 6, .6)
    bg = np.array((5, 7, 20), np.float32) + (n1 ** 2 * 60)[..., None] * np.array((.3, .55, 1)) * np.clip(1.2 - xx / W, 0, 1)[..., None] + (n2 ** 2 * 70)[..., None] * np.array((1, .3, .3)) * np.clip(xx / W + .1, 0, 1)[..., None]
    r = np.hypot(xx - 640, (yy - 206))
    ang = np.arctan2(yy - 206, xx - 640)
    ray = .75 + .25 * np.sin(ang * 23) * np.sin(ang * 9 + 1)
    bg += (np.exp(-r / 95) * 330 * ray)[..., None] * np.array((1, .84, .5)) + (np.exp(-r / 26) * 260)[..., None]
    img = bg * (1 - m[..., None]) + ao * m[..., None]
    usu = np.clip((xx - 760) / 330 + (330 - yy) / 1500, 0, 1) ** .9
    keep, al = chiru(aka, mr, usu, -.35, 21)
    img = img * (1 - keep[..., None]) + aka * keep[..., None]
    img = noseru(img, al, .55)
    w = 1 - .45 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H * .4) / (H * .75)) - .5, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * w[..., None], 13), 0, 255).astype(np.uint8)).convert("RGBA")


def ringo(path):
    im = ImageEnhance.Color(Image.open(path).convert("RGB")).enhance(1.15)
    pic = np.asarray(im.resize((W, H), Image.LANCZOS), np.float32)
    m = np.clip((pic.max(-1) - 34) / 22, 0, 1)                 # 黒い背景を抜く
    m0 = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.MinFilter(27))   # 暗い影の穴をうめる
    m = np.asarray(m0.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    n1, n2 = noise(14, 3, 6, .6), noise(33, 5, 6, .6)
    img = np.array((10, 40, 58), np.float32) + (n1 ** 1.6)[..., None] * np.array((20, 150, 150), np.float32) + (n2 ** 2)[..., None] * np.array((60, 70, 150), np.float32)
    img += (np.exp(-np.hypot((xx - 700) / 1.4, yy - 300) / 210) * 120)[..., None] * np.array((1, .85, .5))
    usu = np.clip((xx - 600) / 330 + (330 - yy) / 1100, 0, 1)
    keep, al = chiru(pic, m, usu, -.3, 8, tobi=420, iro=(255, 226, 130))
    img = img * (1 - keep[..., None]) + pic * 1.12 * keep[..., None]
    img = noseru(img, al, .8)
    w = 1 - .5 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H / 2) / (H * .75)) - .45, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * w[..., None], 7), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    b = ImageEnhance.Contrast(Image.open(sys.argv[3]).convert("RGB")).enhance(1.05).convert("RGBA")
    return [("案1_消えていく双子", t.ichigyou(futago(sys.argv[2]), MOJI, width=1120)), ("案2_ぶつかる2つの宇宙", t.ichigyou(b, MOJI, width=1120)),
            ("案3_消えるリンゴ", t.ichigyou(ringo(sys.argv[4]), MOJI, width=1120))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "hanB")
