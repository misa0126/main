"""スカスカの体の回(台帳ニッチ版 No.5)のサムネ・作り直し。前の3案(骨・砂の人・れんがの穴。naze_kabe_surinuke_thumb.py)が「気にいらない」と言われ、背景だけ全部変えた。
  案1 デルタ風: 宇宙の輪の中に立つ人(フラッド『両宇宙誌』1617年。Wellcome Collection V0001948、著作権切れ)。輪が電子の通り道、人が原子の中にいるように見える
  案2 るーい風: 体の中が星空の人(AIの絵。scripts/naze_kabe_surinuke_bg.py の b0_1)
  案3: 夕焼けの中で、体だけが透けて宇宙が見える人(AIの絵 b4_2 を寄せて描き直し、人の形の中に宇宙を描き入れた)
PYTHONPATH=. python scripts/naze_kabe_surinuke_thumb2.py <出力フォルダ> <版画.jpg> <案2の絵.png> <案3の絵.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

from material_collector import thumb_ichigyou as t, thumb_kata as k

W, H = 1280, 720
MOJI = "スカスカの人体"
TOP = 128          # 版画の切り取りの上の端(顔が文字の上に出る位置)


def fludd(path):
    im = Image.open(path).convert("RGB")
    s = W / im.width
    im = im.resize((W, int(im.height * s)), Image.LANCZOS).crop((0, TOP, W, TOP + H))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(x, y - TOP) for x, y in HITO], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.5))
    # まわりは白黒を逆にして、暗い空に輪の線が光って見えるようにする
    a = t.hanga(ImageOps.invert(im.convert("L")).convert("RGB"), (5, 8, 38), (120, 236, 255), (22, 74, 170), contrast=1.5, vig=.35)
    soto = Image.new("L", (W, H), 255)                     # 輪の外の雲は逆にせず、暗い紫にする
    ImageDraw.Draw(soto).ellipse((640 - 512, 474 - TOP - 512, 640 + 512, 474 - TOP + 512), fill=0)
    a.paste(t.hanga(im, (6, 6, 26), (104, 78, 172), (34, 26, 86), contrast=1.3, vig=.45), (0, 0), soto.filter(ImageFilter.GaussianBlur(2)))
    a = np.asarray(a.convert("RGB"), np.float32)
    g = np.clip(a.mean(-1) / 255 - .35, 0, 1) * (1 - np.asarray(m, np.float32) / 255)
    glow = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot(x - 640, y - (465 - TOP))
    a += glow[..., None] * np.array((30, 120, 200), np.float32) + (np.exp(-(r / 210) ** 2) * 95)[..., None] * np.array((1, .55, .25), np.float32)
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    b = t.hanga(im, (88, 14, 24), (255, 244, 190), (246, 146, 48), contrast=1.35, vig=.05).convert("RGB")
    out.paste(b, (0, 0), m)
    return out.convert("RGBA")


HITO = [(604, 172), (622, 166), (645, 165), (668, 172), (674, 190), (673, 215), (664, 240), (658, 256), (690, 270), (715, 285), (735, 302), (775, 335), (810, 342), (860, 362), (900, 364),
        (928, 368), (930, 384), (920, 396), (890, 392), (800, 384), (765, 365), (735, 340), (705, 325), (696, 325), (694, 385), (700, 430), (722, 490), (735, 560), (772, 590), (782, 640), (795, 690), (818, 710),
        (818, 725), (795, 735), (780, 722), (775, 690), (745, 630), (720, 590), (695, 560), (680, 520), (655, 495), (640, 502), (622, 500), (605, 535), (580, 562), (562, 600), (555, 640), (510, 690), (497, 735),
        (478, 728), (440, 705), (438, 692), (478, 697), (490, 660), (510, 605), (528, 575), (548, 510), (565, 470), (585, 430), (590, 395), (578, 350), (572, 325), (540, 338), (500, 362), (420, 382),
        (385, 392), (360, 396), (352, 372), (375, 362), (420, 362), (460, 350), (505, 332), (535, 315), (552, 285), (580, 273), (610, 262), (618, 245), (604, 225), (598, 200)]


def sukeru(path, seed=8):
    """案3: 黒い人影の中に宇宙を描き入れ、空は赤い夕焼けに寄せる"""
    import cv2
    from scipy.ndimage import binary_fill_holes, label
    from material_collector.thumb_haikei import noise
    r = np.random.default_rng(seed)
    a = np.asarray(Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS))
    lab, _ = label(a.max(-1) < 62)
    m = binary_fill_holes(lab == lab[250, 645]).astype(np.uint8) * 255
    m = np.asarray(Image.fromarray(m).filter(ImageFilter.GaussianBlur(3)).point(lambda p: max(0, min(255, (p - 96) * 4))), np.float32) / 255
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    # 空: 右の白い粒を消し、青い所を赤紫に
    sky = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23)))
    sky = cv2.GaussianBlur(sky, (0, 0), 3).astype(np.float32)
    w = np.clip((x - 560) / 160, 0, 1)[..., None]
    sky = a * (1 - w) + sky * w
    g = (y / H)[..., None]
    warm = np.array((150, 26, 60), np.float32) * (1 - g) + np.array((255, 140, 40), np.float32) * g
    blue = np.clip((sky[..., 2] - sky[..., 0] + 70) / 110, 0, 1)[..., None]
    sky = sky * (1 - blue) + (warm * (.75 + .5 * noise(31, 3, 6, .6)[..., None])) * blue
    sky *= (1.1 - .45 * np.clip(np.hypot((x - 640) / 860, (y - 380) / 520), 0, 1.2) ** 2)[..., None]
    # 体の中の宇宙
    n1, n2 = noise(41, 5, 6, .62), noise(42, 4, 6, .6)
    v = np.array((8, 10, 44), np.float32) + (np.clip(n1 * 1.7 - .55, 0, 1) ** 1.5)[..., None] * np.array((40, 170, 255), np.float32) \
        + (np.clip(n2 * 1.8 - .75, 0, 1) ** 1.6)[..., None] * np.array((190, 60, 235), np.float32)
    st = np.zeros((H, W), np.float32)
    for _ in range(3200):
        st[r.integers(0, H), r.integers(0, W)] = r.uniform(.2, 1)
    big = np.zeros((H, W), np.float32)
    for _ in range(260):
        cv2.circle(big, (int(r.integers(0, W)), int(r.integers(0, H))), int(r.integers(1, 3)), float(r.uniform(.6, 1)), -1, cv2.LINE_AA)
    big = np.clip(cv2.GaussianBlur(big, (0, 0), 1.1) * 1.3, 0, 1)
    v += (cv2.GaussianBlur(st, (0, 0), .8) * 900 + big * 255)[..., None] + cv2.GaussianBlur(big, (0, 0), 6)[..., None] * np.array((220, 420, 650), np.float32)
    blur = lambda q, s: cv2.GaussianBlur(q, (0, 0), s)
    rim = np.clip(blur(m, 2.2) * (1 - blur(m, 2.2)) * 4, 0, 1)
    out = sky * (1 - m[..., None]) + v * m[..., None]
    out += (blur(m, 22) * (1 - m) * 95)[..., None] * np.array((1, .82, .45), np.float32) + (rim * 170)[..., None] * np.array((.75, .95, 1), np.float32)
    return Image.fromarray(np.clip(t.zara(out, 6), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    ps = [("案1_" + MOJI, t.ichigyou(fludd(sys.argv[2]), MOJI))]
    if len(sys.argv) > 4:
        b = Image.open(sys.argv[3]).convert("RGB").resize((W, H), Image.LANCZOS)
        ps += [("案2_" + MOJI, t.ichigyou(ImageEnhance.Contrast(b).enhance(1.08).convert("RGBA"), MOJI)), ("案3_" + MOJI, t.ichigyou(sukeru(sys.argv[4]), MOJI))]
    return ps


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "sukaH")
