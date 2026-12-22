"""死海の回(企画台帳 2026年12月版 No.4)のサムネ。文字は台帳の「サムネ案」のまま(なぜ死海では ／ 人が沈まない？、赤: 沈まない)。

前回(盲腸)の型2・1・5と、ユーザーが外した型9・10は使わない。人は顔を描かない、つるっとした白い人の形。
言葉と数字は scripts/naze_shikai.txt から(塩分約30%=3割が塩、プールなら足から沈む、水面は海より約430m低い)。
  案1 型4 絵と矢印: 新聞を読みながら浮く人と「3割が塩」 ← いちばんのおすすめ
  案2 型6 ○×: プールでは沈む × / 死海では浮く ○
  案3 型8 地図でここだけ: 死海だけ光る地図「海より約430m低い」

    PYTHONPATH=. python scripts/shikai_2_thumb.py <出力フォルダ>
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import daicho_haikei as scene  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402
from mouchou_2_thumb import fit, smooth, tube  # noqa: E402

T = dict(top="なぜ死海では", main="人が沈まない？", red="沈まない")
W, H = k.W, k.H
WHITE = ((150, 162, 178), (236, 241, 247), (255, 255, 255))
PAPER, INK = (250, 236, 190, 255), (96, 88, 74, 255)


def head(im, x, y, r):
    tube(im, [(x, y), (x + 1, y)], r * 2, WHITE)


def reader():
    """あお向けで新聞を読む人(1200×620)。水面は y=400 くらい"""
    im = Image.new("RGBA", (1200, 620), (0, 0, 0, 0))
    tube(im, smooth([(470, 440), (700, 445), (880, 400), (1090, 330)]), 78, WHITE)      # おくの足
    tube(im, smooth([(300, 340), (380, 410), (520, 440)]), 132, WHITE)                  # 胴
    tube(im, smooth([(500, 450), (700, 480), (900, 450), (1120, 385)]), 84, WHITE)      # 手前の足
    head(im, 205, 235, 98)
    d = ImageDraw.Draw(im)
    d.polygon([(455, 60), (690, 95), (660, 330), (425, 290)], fill=PAPER, outline=(60, 54, 44, 255), width=7)
    d.polygon([(480, 90), (662, 117), (657, 150), (475, 122)], fill=INK)
    for i in range(5):
        d.line((468 - i * 4, 158 + i * 28, 648 - i * 4, 186 + i * 28), fill=INK, width=8)
    tube(im, smooth([(330, 345), (420, 385), (490, 300)]), 58, WHITE)                   # うで
    return im


def sinker():
    """足から沈む人(立った形で両手を上げる)"""
    im = Image.new("RGBA", (500, 900), (0, 0, 0, 0))
    tube(im, smooth([(200, 300), (100, 220), (70, 80)]), 60, WHITE)
    tube(im, smooth([(300, 300), (400, 220), (430, 80)]), 60, WHITE)
    tube(im, smooth([(225, 540), (205, 700), (215, 850)]), 80, WHITE)
    tube(im, smooth([(275, 540), (300, 700), (285, 850)]), 80, WHITE)
    tube(im, [(250, 350), (250, 520)], 138, WHITE)
    head(im, 250, 170, 88)
    return im


def wave(w, y, amp, length, phase=0.0):
    return [(x, y + amp * math.sin(2 * math.pi * x / length + phase)) for x in range(0, w + 8, 8)]


def water(w, h, y, top, bottom, amp=9, length=230, alpha=255):
    """水面より下の水。水面に白い線"""
    m = Image.new("L", (w, h), 0)
    pts = wave(w, y, amp, length)
    ImageDraw.Draw(m).polygon(pts + [(w, h), (0, h)], fill=alpha)
    g = Image.new("RGBA", (1, h))
    for yy in range(h):
        t = min(1, max(0, (yy - y) / max(1, h - y)))
        g.putpixel((0, yy), tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)) + (255,))
    g = g.resize((w, h))
    g.putalpha(m)
    ImageDraw.Draw(g).line(pts, fill=(255, 255, 255, 235), width=7)
    return g


def tank(person, py, deep=False, w=460, h=270, dx=0):
    """水そうの断面: 後ろに水、その前に人、いちばん前にうすい水"""
    top, bottom = ((90, 200, 235), (20, 100, 175)) if deep else ((60, 200, 190), (10, 110, 120))
    im = Image.new("RGBA", (w, h), (225, 240, 250, 255))
    im.alpha_composite(water(w, h, 100, top, bottom, 5, 150))
    im.alpha_composite(k.outlined(person, 4, (20, 50, 70)), ((w - person.width) // 2 - 4 + dx, py))
    im.alpha_composite(water(w, h, 100, top, bottom, 5, 150, 95))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=255)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), m))
    return k.outlined(im, 6)


def lake_map(west=33.1, south=30.55, span=4.6):
    """死海のまわりの地図(Natural Earth 10m)。国境は描かず、死海だけ光らせる"""
    from cartopy.io import shapereader as sr
    q, S = W / span, 2
    pt = lambda lon, lat: ((lon - west) * q, H - (lat - south) * q)      # noqa: E731
    bg = k.gradient((20, 80, 135), (8, 38, 80)).resize((W * S, H * S))
    spot = Image.new("RGBA", bg.size, (0, 0, 0, 0))

    def poly(im, g, fill, line):
        for one in getattr(g, "geoms", [g]):
            ImageDraw.Draw(im).polygon([tuple(v * S for v in pt(*c[:2])) for c in one.exterior.coords], fill=fill, outline=line, width=4)
    from shapely.geometry import box
    view = box(west - 1, south - 1, west + span + 1, south + span)
    for r in sr.Reader(sr.natural_earth("10m", "physical", "land")).records():
        g = r.geometry.intersection(view)
        if not g.is_empty:
            poly(bg, g, (178, 150, 108, 255), (92, 74, 48, 255))
    for r in sr.Reader(sr.natural_earth("10m", "physical", "lakes")).records():
        if r.geometry.intersects(view) and r.geometry.bounds[3] > 31.35:
            dead = "Dead" in (r.attributes.get("name") or "")
            if dead:        # 南の小さい部分(塩をとる池)は、文字にかかるので出さない
                r_geo = max(getattr(r.geometry, "geoms", [r.geometry]), key=lambda g: g.area)
            poly(spot if dead else bg, r_geo if dead else r.geometry, (60, 235, 255, 255) if dead else (40, 105, 160, 255), (255, 255, 255, 255) if dead else (30, 70, 110, 255))
    paper = scene.chisou(bg.size)          # 地図に高さの線
    rgb = ImageChops.multiply(bg.convert("RGB"), paper.point(lambda v: min(255, int(v * 1.25))))
    bg = Image.blend(bg.convert("RGB"), rgb, 0.8).convert("RGBA")
    return bg.resize((W, H), Image.LANCZOS), spot.resize((W, H), Image.LANCZOS), pt


def plans():
    sea = haikei("風景", "昼", 2).convert("RGBA").crop((0, 0, W, 300)).resize((W, H))
    sea.alpha_composite(water(W, H, 345, (70, 205, 215), (6, 70, 110)))
    man = fit(reader(), w=720)
    a1 = k.photo_arrow(sea, "3割が塩", (1060, 325), (1060, 470), (1060, 250), art=(k.outlined(man, 5, (20, 50, 70)), 430, 282), note_size=92, **T)
    i = next(n for n, p in enumerate(a1) if p[0] == "矢印")
    a1.insert(i, ("手前の水", water(W, H, 372, (70, 205, 215), (6, 70, 110), alpha=120), 0, 0, ""))
    a1 = k.corners(a1)
    a2 = k.corners(k.maru_batsu(scene.shio_no_kishi(), (tank(fit(sinker(), h=185), 80, True), "プール"), (tank(fit(reader(), w=330), 0, dx=50), "死海"),
                                front=True, xs=(330, 950), art_y=272, mark_size=296, **T))
    a3 = k.only_here(None, None, (35.47, 31.79), "海より約430m低い", (985, 455), art=(k.outlined(fit(reader(), w=430), 4, (20, 50, 70)), 985, 295),
                     base=lake_map(), **T)
    k.put(a3, "ラベル_死海", k.text("死海", 60), 545, 440, "死海")
    k.put(a3, "ラベル_地中海", k.text("地中海", 42), 190, 250, "地中海")
    return [("案1_型4_新聞を読みながら浮く人", a1), ("案2_型6_○×_プールと死海", a2), ("案3_型8_地図で死海だけ", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "no4_")
