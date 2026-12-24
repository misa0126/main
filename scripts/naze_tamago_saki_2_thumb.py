"""卵が先の回(台帳ニッチ版 No.100)のサムネの作り直し。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「卵が先という答え」。
1回目(naze_tamago_saki_thumb.py)は「気にいらない」と言われた。今度は、文字の上にニワトリ、文字の下に卵が見えるようにする
  案1: 1個の卵の後ろに、ニワトリの大きな影(影の形は Wellcome Collection V0022136 の版画から)
  案2 るーい風: 絵の具の羽が広がるオンドリの顔と、光る卵(AIの絵。scripts/naze_tamago_saki_2_bg.py)
  案3 デルタ風: 金色のメンドリの版画(Wellcome Collection V0021614、著作権切れ)と、足もとの光る卵
PYTHONPATH=. python scripts/naze_tamago_saki_2_thumb.py <出力フォルダ> <V0022136.jpg> <AIの絵.png> <V0021614.jpg>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from scipy import ndimage as nd

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "卵が先という答え"
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
C = lambda *v: np.array(v, np.float32)


def glow(cx, cy, rx, ry, p=1.0):
    return np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2) ** p)[..., None]


def tamago(img, cx, cy, b, iro=(255, 236, 205), kage=(150, 70, 30), hikari=(-.35, -.62), glo=None):
    """つるっとした卵を1つ置く。b=縦の半径"""
    a = b * .77
    if glo is not None:
        img = img + (glow(cx, cy, b * 1.7, b * 1.5) * .75 + glow(cx, cy, b * 3.6, b * 2.6) * .4) * C(*glo)
    img = img * (1 - .8 * glow(cx, cy + b * .97, a * 1.15, b * .13, 1.2))            # 足もとの影
    v = (yy - cy) / b
    u = (xx - cx) / (a * (1 + .13 * np.clip(v, -1, 1)))
    d = np.hypot(u, v)
    m = np.clip((1 - d) * b, 0, 1)[..., None]
    z = np.sqrt(np.clip(1 - d * d, 0, 1))
    li = np.clip(u * hikari[0] + v * hikari[1] + z * .70, 0, 1)[..., None]
    tex = (noise(77, 60, 3, .6)[..., None] - .5) * .03
    col = C(*kage) * (1 - li) + C(*iro) * li
    col = col * (1 + tex) + C(255, 255, 255) * (li ** 14) * .22
    col += (np.clip(v, 0, 1) * (1 - z))[..., None] * C(*kage) * .55                  # 下からの照り返し
    return img * (1 - m) + np.clip(col, 0, 255) * m


def ondori_no_kage(src):
    g = np.asarray(src.convert("L"), np.float32)
    s = src.width / 2212
    g = g[int(150 * s):int(1440 * s), int(400 * s):int(1780 * s)]
    m = nd.gaussian_filter(g, 5 * s) < 168
    m = nd.binary_closing(m, iterations=int(9 * s))
    lab, n = nd.label(m)
    m = lab == 1 + np.argmax(nd.sum(m, lab, range(1, n + 1)))
    m = nd.binary_opening(nd.binary_fill_holes(m), iterations=int(3 * s))
    y, x = np.mgrid[0:m.shape[0], 0:m.shape[1]] / s
    m &= ~(((y > 985) & (x > 1090) | (y > 860) & (x < 480) | (y > 985) & (x < 760)))                                    # 足もとの地面と小鳥は入れない
    m = nd.gaussian_filter(m.astype(np.float32), 5 * s) > .5
    return Image.fromarray((m * 255).astype(np.uint8))


def kage_no_kabe(src):
    sil = ondori_no_kage(src)
    h = 735
    sil = sil.resize((int(sil.width * h / sil.height), h), Image.LANCZOS)
    m = Image.new("L", (W, H), 0)
    m.paste(sil, (225, 14))
    soft = np.asarray(m.filter(ImageFilter.GaussianBlur(3.2)), np.float32)[..., None] / 255
    n = noise(5, 3, 6, .6)[..., None]
    lit = np.clip(glow(660, 330, 800, 520, 1.1), 0, 1)
    kabe = (C(70, 8, 4) * (1 - lit) + C(250, 104, 20) * lit) * (.74 + .5 * n) + glow(690, 250, 420, 260) * C(60, 80, 28)
    img = kabe * (1 - soft * .93) + C(26, 3, 6) * soft * .9
    yuka = np.clip((yy - 610) / 6, 0, 1)[..., None]                                 # 床
    img = img * (1 - yuka) + (C(64, 16, 8) * (.7 + .6 * n) + glow(640, 660, 420, 60) * C(190, 96, 36)) * yuka
    return img_out(tamago(img, 640, 588, 104, glo=(120, 60, 18)), 8)


def img_out(a, z):
    return Image.fromarray(np.clip(t.zara(a, z), 0, 255).astype(np.uint8)).convert("RGBA")


def kao(p):
    im = Image.open(p).convert("RGB")
    im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.1)).enhance(1.12).resize((1536, 864), Image.LANCZOS)
    a = np.zeros((H, W, 3), np.float32)
    dy = 226
    q = np.asarray(im, np.float32)[dy:, 256:256 + W]
    a[:q.shape[0]] = q
    a *= np.clip((q.shape[0] - 8 - yy) / 170, 0, 1)[..., None] ** 1.2
    a += np.clip((yy - 420) / 300, 0, 1)[..., None] * C(10, 14, 40)
    return img_out(tamago(a, 640, 594, 112, glo=(255, 130, 24)), 5)


def mendori(src):
    s = src.width / 2334
    x0, y0, w = 60, 62, 1960
    im = src.convert("RGB").crop([int(v * s) for v in (x0, y0, x0 + w, y0 + w * 9 / 16)]).resize((W, H), Image.LANCZOS)
    q = W / w
    pos = dict(cx=.5, cy=.5, zoom=1.0, contrast=1.3)
    ao = np.asarray(t.hanga(im, (3, 6, 20), (62, 92, 150), (20, 36, 78), vig=.4, **pos).convert("RGB"), np.float32)
    kin = np.asarray(t.hanga(im, (24, 6, 2), (255, 226, 130), (232, 130, 26), vig=.1, **pos).convert("RGB"), np.float32)

    def poly(*ps, r=2.0):
        m = Image.new("L", (W, H), 0)
        for p in ps:
            ImageDraw.Draw(m).polygon([((x - x0) * q, (y - y0) * q) for x, y in p], fill=255)
        m = m.filter(ImageFilter.MinFilter(7))                                       # 紙の色のふちを残さない
        return np.asarray(m.filter(ImageFilter.GaussianBlur(r)), np.float32)[..., None] / 255

    mae, ushiro, migi = poly(MAE), poly(USHIRO), poly(MIGI, r=4)
    sora = np.clip((880 - ((yy / q) + y0)) / 60, 0, 1)[..., None]                   # 空の紙のつぎ目としみを消す
    n = noise(9, 3, 6, .6)[..., None]
    sky = C(10, 18, 48) + n ** 2 * C(26, 46, 96) + glow(700, 200, 620, 330) * C(20, 36, 80)
    keep = np.clip(ushiro + migi, 0, 1)
    ao = ao * (1 - sora * (1 - keep)) + t_z(sky) * sora * (1 - keep)
    img = ao * (1 - mae) + kin * mae
    return img_out(tamago(img, 640, 596, 108, glo=(255, 150, 40)), 5)


def t_z(a):
    return np.clip(t.zara(np.broadcast_to(a, (H, W, 3)), 12, 3), 0, 255)


# 版画(幅2334で測った形)。前のメンドリ・後ろのメンドリ・右のメンドリとヒナ
MAE = [(205, 345), (245, 365), (300, 420), (370, 510), (440, 585), (510, 615), (600, 570), (720, 520), (850, 497), (975, 512), (1010, 440), (1050, 370), (1105, 300), (1180, 255), (1270, 238), (1325, 250), (1322, 190), (1345, 157),
       (1385, 155), (1420, 215), (1450, 235), (1475, 290), (1490, 330), (1484, 380), (1455, 415), (1432, 400), (1448, 440), (1440, 482), (1400, 470), (1335, 440), (1350, 510), (1355, 580), (1320, 602), (1280, 590), (1255, 545), (1254, 640),
       (1230, 740), (1170, 830), (1100, 900), (1035, 950), (990, 1010), (985, 1050), (1050, 1090), (1130, 1150), (1185, 1230), (1160, 1310), (1110, 1310), (1060, 1240), (1040, 1140), (950, 1070), (910, 1020), (830, 1000),
       (760, 1080), (690, 1130), (650, 1320), (780, 1370), (770, 1425), (500, 1375), (500, 1345), (600, 1320), (640, 1130), (655, 1050), (540, 1030), (440, 985), (400, 940), (400, 910), (290, 860), (200, 800), (165, 720), (160, 600),
       (145, 490), (165, 400), (178, 372)]
USHIRO = [(1000, 480), (900, 495), (858, 430), (860, 330), (885, 180), (945, 150), (960, 90), (1030, 45), (1080, 50), (1092, 110), (1115, 125), (1125, 210), (1145, 290), (1260, 560), (1360, 515), (1500, 560), (1600, 640), (1690, 780),
          (1715, 920), (1690, 1040), (1100, 1040), (1140, 860)]
MIGI = [(1600, 620), (1605, 530), (1660, 480), (1740, 540), (1790, 580), (1800, 530), (1850, 535), (1915, 610), (2045, 545), (2090, 500), (2130, 520), (2180, 590), (2140, 630), (2200, 780), (2334, 700), (2334, 1000), (1720, 1000), (1700, 800)]


def plans():
    return [("案1_卵とニワトリの影", t.ichigyou(kage_no_kabe(Image.open(sys.argv[2])), MOJI)), ("案2_羽の広がるオンドリと卵", t.ichigyou(kao(sys.argv[3]), MOJI)),
            ("案3_金色のメンドリと卵", t.ichigyou(mendori(Image.open(sys.argv[4])), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "tamagoT")
