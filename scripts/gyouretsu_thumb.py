"""行列の回(企画台帳 2026年12月版 No.7)のサムネ。文字は台帳の「サムネ案」のまま(なぜ人は ／ 行列に並ぶ？、赤: 行列)。
記録のいちばん新しい回(タコの心臓)の型2・4・6を外し、この話に合う3つを選んだ。
  案1 型1 比べ: 空いている店 ＜ 行列の店(台帳の比べ図の案) ← いちばんのおすすめ
  案2 型3 並べる: 客・客・客・アルバイト(第2章・第5章のサクラの話)
  案3 型7 移り変わり: 最初の数人 → 大行列(第4章の、行列が行列を呼ぶ話)

    PYTHONPATH=. python scripts/gyouretsu_thumb.py <出力フォルダ>
人は顔を描かず、つるっとした丸い形だけにする。
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from material_collector import thumb_kata as k

sys.path.insert(0, str(Path(__file__).parent))
import daicho_haikei as bg  # noqa: E402

T = dict(top="なぜ人は", main="行列に並ぶ？", red="行列")
BLUE, GREEN, ORANGE, PURPLE, PINK, TEAL = (70, 140, 225), (70, 175, 95), (245, 150, 50), (150, 105, 210), (235, 105, 140), (45, 170, 175)
YEL = (255, 205, 40)
WEAR = [BLUE, GREEN, ORANGE, PURPLE, PINK, TEAL]


def shade(c, q):
    return tuple(max(0, min(255, int(v * q if q <= 1 else v + (255 - v) * (q - 1)))) for v in c)


def fill(mask, c):
    """形を、上が明るく下が暗い、つるっとした塗りにする"""
    w, h = mask.size
    l, t, r, b = mask.getbbox()
    g = Image.new("RGB", (1, h))
    for y in range(h):
        q = min(1, max(0, (y - t) / (b - t)))
        g.putpixel((0, y), tuple(int(a + (z - a) * q) for a, z in zip(shade(c, 1.35), shade(c, .72))))
    out = g.resize((w, h)).convert("RGBA")
    out.putalpha(mask)
    return out


def person(h, c, ring=5):
    """顔のない丸い人"""
    im = Image.new("RGBA", (440, 800), (0, 0, 0, 0))
    legs, body, head = (Image.new("L", im.size, 0) for _ in range(3))
    d = ImageDraw.Draw(legs)
    for x in (140, 230):
        d.rounded_rectangle((x, 560, x + 70, 780), 34, fill=255)
    ImageDraw.Draw(body).rounded_rectangle((80, 285, 360, 690), 130, fill=255)
    ImageDraw.Draw(head).ellipse((95, 20, 345, 270), fill=255)
    im.alpha_composite(fill(legs, shade(c, .6)))
    im.alpha_composite(fill(body, c))
    im.alpha_composite(fill(head, shade(c, 1.15)))
    shine = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(shine).ellipse((140, 52, 215, 105), fill=(255, 255, 255, 150))
    im.alpha_composite(shine.filter(ImageFilter.GaussianBlur(10)))
    im = im.crop(im.getchannel("A").getbbox())
    return k.outlined(im.resize((int(im.width * h / im.height), h), Image.LANCZOS), ring)


def shop(h, awning):
    """ラーメン屋の正面"""
    im = Image.new("RGBA", (900, 900), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((60, 60, 840, 890), 24, fill=(206, 164, 116))
    d.rectangle((60, 760, 840, 890), fill=(150, 104, 66))
    d.rounded_rectangle((90, 20, 810, 230), 26, fill=(255, 248, 230), outline=(110, 70, 44), width=14)
    d.text((450, 122), "ラーメン", font=ImageFont.truetype(k.SANS, 148), fill=(40, 28, 22), anchor="mm")
    n, w = 8, 880 / 8
    for i in range(n):
        c = awning if i % 2 == 0 else (255, 255, 255)
        x = 10 + i * w
        d.rectangle((x, 265, x + w, 380), fill=c)
        d.ellipse((x, 325, x + w, 435), fill=c)
    d.rounded_rectangle((120, 480, 520, 730), 18, fill=(255, 232, 150), outline=(110, 70, 44), width=16)
    d.rounded_rectangle((580, 470, 790, 890), 18, fill=(120, 74, 46))
    d.rounded_rectangle((615, 510, 755, 660), 12, fill=(255, 232, 150))
    im = im.crop(im.getchannel("A").getbbox())
    return k.outlined(im.resize((int(im.width * h / im.height), h), Image.LANCZOS), 5)


def group(items, w, h):
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for im, x, bottom in items:
        out.alpha_composite(im, (int(x), int(bottom - im.height)))
    return out.crop(out.getchannel("A").getbbox())


def row(n, h, step, x, bottom, start=0):
    return [(person(h, WEAR[(i + start) % 6], 4), x + i * step, bottom) for i in range(n)]


def plans():
    s = shop(250, (225, 60, 55))
    crowd = group([(s, 20, 280)] + row(3, 140, 56, 285, 292) + row(8, 140, 54, 0, 318, 2), 600, 322)
    empty = group([(shop(250, (60, 125, 215)), 0, 290)], 400, 300)
    a1 = k.versus(bg.shoutengai(), (empty, "空いている店"), (crowd, "行列の店"), sign="＜", **T, art_y=282)
    a2 = k.lineup(bg.kaisatsu(),
                  [(person(225, c), "客") for c in (BLUE, GREEN, PURPLE, PINK)] + [(person(225, ORANGE), "アルバイト")],
                  4, **T, art_y=266, name_size=44)
    few = group(row(2, 230, 120, 0, 240), 400, 250)
    many = group(row(6, 150, 60, 25, 180, 3) + row(7, 150, 60, 0, 240, 1) + row(6, 150, 60, 25, 300), 640, 305)
    a3 = k.before_after(bg.yuuenchi(False), bg.yuuenchi(True), "最初の数人", "大行列", **T, lart=few.resize((int(few.width * .9), int(few.height * .9)), Image.LANCZOS), rart=many, art_y=290)
    a3 = [(n, im, x + 48, y, w) if im is many or (n == "光" and x > k.W // 2 - 90) else (n, im, x, y, w) for n, im, x, y, w in a3]
    return [("案1_型1_空いた店＜行列の店", k.corners(a1)), ("案2_型3_1人だけアルバイト", k.corners(a2)), ("案3_型7_数人→大行列", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "no7_")
