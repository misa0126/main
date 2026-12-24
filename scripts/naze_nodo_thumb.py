"""のどの回(台帳ニッチ版 No.16)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「のどの設計ミス」。台帳に比べ図の案はない
  案1 デルタ風: 口を大きく開けておどろく男の版画(ル・ブランの表情の図。Wellcome Collection L0010189、著作権切れ)。口の奥だけ燃える色、まわりは冷たい青
  案2 るーい風: 絵の具の色がはじける、のけぞった横顔とのど(AIの絵。scripts/naze_nodo_bg.py)
  案3: 太古の海で口を開ける魚(AIの絵。同じスクリプト)。のどの作りは魚だったころの名残
前の3案(頭の断面の版画と光の線・平らな鯉・ぶつかる2本の管)は、ユーザーの「気にいる絵がない変えて」で替えた
版画は https://iiif.wellcomecollection.org/image/L0010189/full/2400,/0/default.jpg
PYTHONPATH=. python scripts/naze_nodo_thumb.py <出力フォルダ> <版画.jpg> <横顔.png> <魚.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "のどの設計ミス"
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def boke(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def sakebu(path):
    """案1: 口を開けておどろく男。口の奥だけ燃える色で光る"""
    q, ox, oy = .8, 190, -352                              # 848幅で測った点 → 画面
    im = Image.open(path).convert("RGB")
    z = q * 848 / im.width
    im = im.resize((int(im.width * z), int(im.height * z)), Image.LANCZOS)
    im.paste((255, 255, 255), (0, int(935 * q), im.width, im.height))      # 下の英語の説明
    base = Image.new("RGB", (W, H), (255, 255, 255)); base.paste(im, (ox, oy))
    ink = np.asarray(base.convert("L").filter(ImageFilter.GaussianBlur(.7)), np.float32)[..., None] / 255
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(x * q + ox, y * q + oy) for x, y in OTOKO], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(2.2)), np.float32)[..., None] / 255
    cx, cy = 566 * q + ox, 700 * q + oy
    dist = np.hypot(XX - cx, (YY - cy) * 1.1)[..., None]
    hi = np.exp(-(dist / 260) ** 1.5)                         # 口からの光の届き方
    n = noise(12, 3, 6, .6)[..., None]
    th = np.arctan2(YY - cy, XX - cx)
    suji = np.zeros((H, W), np.float32); rnd = np.random.default_rng(6)
    for a, w, l in zip(rnd.uniform(-np.pi, np.pi, 46), rnd.uniform(.01, .10, 46), rnd.uniform(.25, .9, 46)):
        suji += np.clip(1 - np.abs((th - a + np.pi) % (2 * np.pi) - np.pi) / w, 0, 1) * l
    bg = np.array((4, 14, 34)) + n ** 2 * np.array((14, 62, 112)) + (np.exp(-dist[..., 0] / 620) * (.16 + .95 * np.clip(boke(suji, 2) * 1., 0, 1)))[..., None] * np.array((255, 104, 20)) * 1.15
    light = np.array((120, 172, 208)) * (1 - hi) + np.array((255, 214, 140)) * hi
    dark = np.array((4, 16, 36)) * (1 - hi) + np.array((92, 10, 4)) * hi
    face = dark * (1 - ink) + light * ink * (.82 + .3 * n)
    img = bg * (1 - m) + face * m
    k2 = Image.new("L", (W, H), 0)                            # 口の中
    ImageDraw.Draw(k2).polygon([(x * q + ox, y * q + oy) for x, y in KUCHI], fill=255)
    k2 = boke(np.asarray(k2, np.float32) / 255, 2.5)
    oku = np.array((70, 6, 0)) * (1 - ink) + np.array((255, 176, 44)) * ink      # 歯と舌の線は残す
    img = img * (1 - k2[..., None]) + oku * k2[..., None]
    for r, c, g in ((16, (255, 110, 20), .38), (60, (255, 80, 10), .75)):
        img += (boke(k2, r) * g)[..., None] * np.array(c, np.float32)
    for _ in range(260):                                      # 飛びちる火の粉
        a, l = rnd.uniform(-np.pi, np.pi), rnd.uniform(60, 820); r = rnd.uniform(1, 4)
        x, y = cx + np.cos(a) * l, cy + np.sin(a) * l
        img += (np.clip(r + .6 - np.hypot(XX - x, YY - y), 0, 1) * (1 - l / 1000))[..., None] * np.array((255, 170, 70))
    return Image.fromarray(np.clip(t.zara(img, 8), 0, 255).astype(np.uint8)).convert("RGBA")


OTOKO = [(485, 105), (400, 105), (330, 130), (280, 150), (200, 165), (160, 190), (110, 250), (110, 290), (90, 330), (100, 400), (62, 450), (62, 510), (85, 560), (68, 600), (72, 660), (95, 690), (75, 735), (150, 745), (160, 780), (240, 790),
         (262, 930), (330, 960), (440, 950), (780, 945), (790, 900), (700, 830), (600, 795), (585, 830), (590, 780), (625, 750), (612, 700), (640, 650), (640, 625), (680, 600), (672, 540), (692, 490), (722, 470), (712, 420), (780, 455), (800, 380),
         (795, 330), (740, 320), (762, 280), (735, 215), (670, 168), (620, 170), (560, 120)]
KUCHI = [(535, 672), (560, 655), (590, 655), (612, 660), (618, 680), (590, 705), (585, 740), (565, 745), (545, 730), (533, 700)]


def e(path, up=0):
    """AIの絵。目と口が文字の上に出るように、上へずらす(下のあきは折り返してうめる)"""
    a = np.asarray(Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS))
    if up:
        a = np.concatenate([a[up:], a[-1:-up - 1:-1]])
    return ImageEnhance.Contrast(Image.fromarray(a)).enhance(1.1).convert("RGBA")


def plans():
    return [("案1_おどろく男ののど", t.ichigyou(sakebu(sys.argv[2]), MOJI)), ("案2_絵の具の横顔", t.ichigyou(e(sys.argv[3]), MOJI)), ("案3_太古の魚の口", t.ichigyou(e(sys.argv[4], 45), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "nodoU")
