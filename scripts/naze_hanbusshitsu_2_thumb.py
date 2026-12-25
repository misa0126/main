"""なぜ宇宙には物質だけが残ったのか(台帳ニッチ版 No.19)のサムネの2回目。文字は台帳の「消えた反物質」のまま、背景だけ全部変えた(ユーザー「気にいらないから背景変えて」)。
  案1 デルタ風: 空の境目から頭を出して、宇宙の外をのぞく人(フラマリオンの版画、1888年、著作権切れ)
  案2 自分が映らない鏡 / 案3 るーい風: 巨大な銀河の下に1人だけ残った人(どちらもAIの絵。scripts/naze_hanbusshitsu_2_bg.py)
PYTHONPATH=.:scripts python scripts/naze_hanbusshitsu_2_thumb.py <出力フォルダ> <版画.jpg> <鏡.png> <銀河.png>
版画は Wikimedia Commons の Flammarion.jpg(幅1280)"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from naze_hanbusshitsu_thumb import W, H, bl, xx, yy

MOJI = "消えた反物質"


def hate(path):
    """空の外がわ(青緑に光る)・夜空(紺と金の星)・人と地面(オレンジ)で色を変える。座標は幅1280の版画で測った"""
    im = Image.open(path).convert("RGB").resize((1280, 1072), Image.LANCZOS)
    x0, y0, w = 84, 250, 1112
    q = W / w
    im = im.crop((x0, y0, x0 + w, int(y0 + w * 9 / 16))).resize((W, H), Image.LANCZOS)

    def men(pts, b=2):
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).polygon([((x - x0) * q, (y - y0) * q) for x, y in pts], fill=255)
        return np.asarray(m.filter(ImageFilter.GaussianBlur(b)), np.float32)[..., None] / 255
    f = lambda d, m_, l, c=1.1: np.asarray(t.hanga(im, d, l, m_, contrast=c, vig=0).convert("RGB"), np.float32)
    ko = [(690, 80), (560, 225), (440, 360), (360, 480), (290, 610), (232, 705), (195, 775), (150, 880), (118, 985)]        # 空の境目
    soto = men(ko + [(0, 985), (0, 80)], 1.5)
    hito = men([(155, 690), (165, 665), (195, 662), (182, 635), (190, 595), (235, 600), (246, 640), (232, 700), (250, 760), (318, 718), (355, 728), (420, 775), (500, 838), (600, 845), (625, 838), (672, 888), (560, 900),
                (470, 900), (478, 960), (300, 985), (120, 985), (150, 870), (215, 760), (165, 742)], 2)
    tsuchi = men([(195, 790), (320, 716), (440, 706), (560, 712), (1200, 704), (1200, 985), (118, 985)], 7)
    ki = men([(752, 890), (752, 690), (690, 690), (632, 640), (640, 585), (670, 520), (720, 480), (780, 452), (835, 480), (862, 560), (845, 640), (838, 720), (780, 760), (778, 890)], 3)
    a = f((3, 5, 28), (26, 38, 118), (255, 226, 150))
    a = a * (1 - tsuchi) + f((14, 6, 20), (120, 36, 30), (246, 150, 70)) * tsuchi * 1.0
    a = a * (1 - ki) + f((8, 6, 20), (96, 44, 60), (236, 150, 90)) * ki
    r = np.hypot(xx - (1136 - x0) * q, yy - (562 - y0) * q)
    a += (np.exp(-r / 210) * 120)[..., None] * np.array((1, .6, .15))                                     # 太陽の光
    d = np.hypot(xx - 60, yy - 330)
    a = a * (1 - soto) + (f((0, 30, 52), (8, 150, 170), (226, 255, 246)) * (.72 + .5 * np.exp(-d / 330))[..., None]) * soto
    a += (bl(soto[..., 0], 40) * (1 - soto[..., 0]) * 105)[..., None] * np.array((.15, .9, 1))                      # 境目からもれる光
    a = a * (1 - hito) + f((40, 6, 8), (232, 84, 24), (255, 236, 170)) * hito
    v = 1 - .4 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H / 2) / (H * .75)) - .5, 0, 1)
    return Image.fromarray(np.clip(a * v[..., None], 0, 255).astype(np.uint8)).convert("RGBA")


def ai(path, akarusa=1.0):
    im = ImageEnhance.Brightness(Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS)).enhance(akarusa)
    return ImageEnhance.Contrast(im).enhance(1.06).convert("RGBA")


def plans():
    return [("案1_宇宙の外をのぞく人", t.ichigyou(hate(sys.argv[2]), MOJI, width=1120)), ("案2_映らない鏡", t.ichigyou(ai(sys.argv[3], 1.35), MOJI, width=1120)),
            ("案3_銀河に残った1人", t.ichigyou(ai(sys.argv[4]), MOJI, width=1120))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "hanC")
