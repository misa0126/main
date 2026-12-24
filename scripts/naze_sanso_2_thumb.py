"""酸素の回(台帳ニッチ版 No.12)のサムネの作り直し。ユーザー「気にいらないから背景変えて」(前のネオン風の3案 = naze_sanso_thumb.py は不採用)。
絵1枚+白い明朝1行。文字は3案とも「酸素という猛毒」。絵は油絵風(scripts/naze_sanso_2_bg.py。dreamshaper-xl-v2-turbo)。
  案1 青空の草原に立つ、ガスマスクの人 / 案2 荒れた海にそびえる巨大などくろ / 案3 ガラスのおおいの中で激しく燃える火(酸素の実験室)
PYTHONPATH=. python scripts/naze_sanso_2_thumb.py <出力フォルダ> <mask_out.png> <sora1.png> <jikken_out.png>"""
import sys

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t

W, H = 1280, 720
MOJI = "酸素という猛毒"


def iro(im, gain=(1, 1, 1), gam=1.0, sat=1.2, lo=1, hi=99.5):
    """くすんだ絵の明暗を広げ、色を寄せる"""
    a = np.asarray(im.convert("RGB"), np.float32)
    g = a.mean(2)
    p, q = np.percentile(g, (lo, hi))
    a = np.clip((a - p) / (q - p), 0, 1) ** gam * np.array(gain, np.float32)
    a = np.clip(a, 0, 1)
    a = (a * a * (3 - 2 * a) + a) / 2
    return ImageEnhance.Color(Image.fromarray((a * 255).astype(np.uint8))).enhance(sat)


def shime(im, vig=.4):
    """ふちを少し暗くして、くっきりさせる"""
    a = np.asarray(im.filter(ImageFilter.UnsharpMask(2, 35, 3)), np.float32)
    y, x = np.mgrid[0:H, 0:W]
    v = 1 - vig * np.clip(np.hypot((x - W / 2) / (W * .62), (y - H / 2) / (H * .75)) - .45, 0, 1)
    return Image.fromarray(np.clip(a * v[..., None], 0, 255).astype(np.uint8)).convert("RGBA")


def mask(path):
    im = Image.fromarray(cv2.bilateralFilter(np.asarray(Image.open(path).convert("RGB")), 7, 18, 4))
    a = np.asarray(im, np.float32) / 255
    y = np.mgrid[0:H, 0:W][0]
    grass = np.clip((y - 490) / 30, 0, 1)[..., None] * np.array((-.16, .03, .04))   # 草は、黄色より緑に
    sky = np.clip((500 - y) / 40, 0, 1)[..., None]                        # 空だけ、黄色みを抜いて青くする
    a = a * (1 - sky) + np.clip(a * np.array((.86, .97, 1.0)) + np.array((0, .01, .17)) * (.35 + .65 * a[..., 1:2]), 0, 1) * sky
    a = a * (1 + grass)
    return shime(iro(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)), gam=.92, sat=.95))


def dokuro(path):
    im = Image.fromarray(cv2.bilateralFilter(np.asarray(Image.open(path).convert("RGB")), 7, 18, 4))
    q = im.width / 900
    im = im.crop([int(v * q) for v in (140, 78, 900, 506)]).resize((W, H), Image.LANCZOS)      # 目が文字の上に出る位置
    return shime(iro(im, (.80, 1.08, 1.05), .85, 1.15), .5)


def hi(path):
    a = cv2.bilateralFilter(np.asarray(Image.open(path).convert("RGB")), 7, 26, 5).astype(np.float32)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    # つくえの手前: 板の色のまま、やみに溶かす
    e = 482
    board = cv2.GaussianBlur(a[e - 14:e], (0, 0), 14).mean(0)
    n = np.random.default_rng(2).normal(0, 1, (H, W)).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), sigmaX=60, sigmaY=1.2)
    front = board[None] * (1 + n / n.std() * .12)[..., None] * np.exp(-np.clip(y - e, 0, None) / 90)[..., None]
    m = np.clip((y - e + 14) / 14, 0, 1)[..., None]
    a = a * (1 - m) + front * m
    r = np.hypot(x - 628, y - 145)
    a += (np.exp(-r / 60) * .5)[..., None] * np.array((255, 190, 90))
    return shime(iro(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), (1.05, .95, .9), 1.35, 1.05), .5)


def plans():
    return [(n, t.ichigyou(b, MOJI, width=1200)) for n, b in
            (("案1_青空のガスマスク", mask(sys.argv[2])), ("案2_海にそびえるどくろ", dokuro(sys.argv[3])), ("案3_酸素で燃える火", hi(sys.argv[4])))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "sansoH")
