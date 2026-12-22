"""盲腸の回(企画台帳 2026年12月版 No.3)のサムネ。文字は台帳の「サムネ案」のまま(いらないはずの ／ 盲腸の正体、赤: 盲腸)。

前回(キリンの首)の型4・6・7と、ユーザーが外した型9・10は使わない。絵はつるっとした大腸と虫垂を自分で描く。
  案1 型2 主役1つ: 大腸の中で、虫垂だけ光る ← いちばんのおすすめ
  案2 型1 比べ: いらない？ ⇔ 菌の避難所(答えのヒント)
  案3 型5 目盛りと境目: 生まれた32回以上 / 消えた7回未満(台本の数字)

    PYTHONPATH=. python scripts/mouchou_2_thumb.py <出力フォルダ>
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402
from naze_mouchou_thumb import smooth  # noqa: E402

T = dict(top="いらないはずの", main="盲腸の正体", red="盲腸")
PINK = ((150, 62, 66), (232, 128, 122), (255, 196, 184))     # ふち・まん中・つや
GOLD = ((176, 104, 10), (255, 200, 50), (255, 244, 190))
GRAY = ((74, 76, 86), (142, 146, 158), (206, 210, 220))


def mix(a, b, t):
    return tuple(int(x + (y - x) * t) for x, y in zip(a, b))


def tube(im, pts, width, cols, bulge=0.0, step=0.8, taper=0.0):
    """つるっとした管。ふちからまん中へ少しずつ明るく重ねて、左上につやを付ける。bulge で大腸のふくらみ"""
    d = ImageDraw.Draw(im)
    dense, dist = [], 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        for i in range(max(1, int(L / 3))):
            t = i / max(1, int(L / 3))
            dense.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, dist + L * t))
        dist += L
    for n in range(17):
        t = n / 16
        col = mix(cols[0], cols[1], min(1, t * 2)) if t < 0.5 else mix(cols[1], cols[2], (t - 0.5) * 2)
        for x, y, s in dense:
            r = width / 2 * (1 - bulge + bulge * abs(math.sin(math.pi * s / (width * step)))) * (1 - taper * s / dist)
            q, o = r * (1 - 0.86 * t), r * 0.3 * t
            d.ellipse((x - o - q, y - o - q, x - o + q, y - o + q), fill=col + (255,))


def germ(d, x, y, r, col):
    """丸いお腹の菌(顔は描かない)"""
    d.ellipse((x - r, y - r, x + r, y + r), fill=mix(col, (0, 0, 0), 0.45) + (255,))
    d.ellipse((x - r * .84, y - r * .84, x + r * .84, y + r * .84), fill=col + (255,))
    d.ellipse((x - r * .5, y - r * .55, x - r * .05, y - r * .1), fill=(255, 255, 255, 220))


def fit(im, w=0, h=0):
    im = im.crop(im.getchannel("A").getbbox())
    q = w / im.width if w else h / im.height
    return im.resize((int(im.width * q), int(im.height * q)), Image.LANCZOS)


def colon(w):
    """大腸。盲腸の先の虫垂だけ金色。(全体, 虫垂だけ) を同じ大きさで返す"""
    im = Image.new("RGBA", (1800, 1240), (0, 0, 0, 0))
    ap = im.copy()
    tube(ap, smooth([(330, 830), (300, 960), (350, 1080), (490, 1110), (610, 1020)]), 118, GOLD, taper=0.25)
    gut = im.copy()
    tube(gut, smooth([(1140, 1090), (1270, 1040), (1420, 930), (1490, 760), (1500, 480), (1450, 250), (1240, 200), (900, 270),
                     (560, 200), (370, 250), (320, 480), (325, 800)]), 250, PINK, bulge=0.24)
    ap.putalpha(ImageChops.subtract(ap.getchannel("A"), gut.getchannel("A")))     # 盲腸に重なる所は、うしろにかくす
    im.alpha_composite(ap)
    im.alpha_composite(gut)
    box = im.getchannel("A").getbbox()
    size = (w, (box[3] - box[1]) * w // (box[2] - box[0]))
    return im.crop(box).resize(size, Image.LANCZOS), ap.crop(box).resize(size, Image.LANCZOS)


def appendix(h, cols, base=PINK, germs=False):
    """盲腸のはしと、そこから出た虫垂"""
    im = Image.new("RGBA", (1100, 1000), (0, 0, 0, 0))
    pts = smooth([(330, 330), (300, 520), (350, 720), (540, 800), (740, 720), (790, 560)])
    tube(im, pts, 230 if germs else 190, cols, taper=0.12)
    tube(im, [(330, 150), (330, 300)], 400, base, bulge=0.1, step=1.4)
    if germs:
        d = ImageDraw.Draw(im)
        for i, q in enumerate((0.24, 0.36, 0.48, 0.60, 0.72, 0.84, 0.96)):
            x, y = pts[int((len(pts) - 1) * q)]
            germ(d, x, y, 50, [(90, 205, 120), (80, 190, 240), (240, 130, 190)][i % 3])
    return fit(im, h=h)


def mini(h, cols):
    im = Image.new("RGBA", (700, 700), (0, 0, 0, 0))
    tube(im, smooth([(200, 120), (170, 300), (230, 460), (400, 500), (500, 400)]), 170, cols, taper=0.15)
    return fit(im, h=h)


def rows(n, per, h, cols, gap=10):
    m = k.outlined(mini(h, cols), 3)
    r = math.ceil(n / per)
    out = Image.new("RGBA", (per * (m.width + gap), r * (m.height + 6)), (0, 0, 0, 0))
    for i in range(n):
        out.alpha_composite(m, (i % per * (m.width + gap), i // per * (m.height + 6)))
    return out.crop(out.getchannel("A").getbbox())


def plans():
    whole, ap = colon(455)
    a1 = k.one_hero(haikei("波線", "赤", 4), k.outlined(whole, 5), **T, art_y=318, font=k.MINCHO)
    x, y = 640 - whole.width // 2, 318 - whole.height // 2
    k.glow(a1, ap, x, y, (255, 215, 80), 30, 2.2)
    a1.append(("虫垂", ap, x, y, ""))
    k.put(a1, "ラベル_虫垂", k.text("虫垂", 78, red="虫垂", color="黄"), 255, 435, "虫垂")
    a1 = k.corners(a1)      # ユーザー「左右に配置がバランスいい」
    a2 = k.corners(k.versus(haikei("もや", "青緑"), (k.outlined(appendix(262, GRAY, GRAY), 5), "いらない？"),
                            (k.outlined(appendix(262, GOLD, germs=True), 5), "菌の避難所"), **T))
    a3 = k.scale_line(haikei("斑点紙", "生成り", 3), [(222, "生まれた"), (398, "消えた")], 336,
                      [(rows(32, 11, 50, GOLD, 5), "", 625, 222, False), (rows(6, 11, 50, GRAY, 5), "", 472, 398, False)], font=k.SANS, **T)
    k.put(a3, "ラベル_32回", k.text("32回", 96, red="32回", color="黄"), 1125, 222, "32回")
    k.put(a3, "ラベル_7回未満", k.text("7回もない", 66), 850, 398, "7回もない")
    a3 = k.corners(a3)
    return [("案1_型2_光る虫垂", a1), ("案2_型1_いらない⇔菌の避難所", a2), ("案3_型5_生まれた32回と消えた回数", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "mouchou2_")
