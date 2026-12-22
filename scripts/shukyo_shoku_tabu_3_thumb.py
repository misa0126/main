"""宗教の食タブーの回のサムネ(型から選んだ版)。文字はユーザーのタイトル「なぜ宗教には食べてはいけないものがある？」を全部使う。
記録のいちばん新しい回(行列)の型1・3・7を外し、残りから選んだ。タコの心臓の回と続けて並ぶので、タコは主役にしない。
  案1 型2 主役1つ: 皿の上の豚と禁止マーク ← いちばんのおすすめ(1秒で「食べてはいけない」が伝わる)
  案2 型5 目盛りと境目: ユダヤ教の線引き。牛・羊・ヤギはOK、豚・ラクダ・ウサギ・タコ・エビはダメ(台本の1章)
  案3 型8 地図でここだけ: インドと牛(台本の3章。インドのヒンドゥー教の人の多くは牛を食べない)
背景はこの回の話に合わせて新しく描いた: 案1 古い神殿の柱と光 / 案2 決まりを書いた古い巻物 / 案3 インドの花もようの海と地図

    pip install cartopy; npm i --prefix <フォルダ> @iconify-json/fluent-emoji-flat
    PYTHONPATH=. python scripts/shukyo_shoku_tabu_3_thumb.py <出力フォルダ> <フォルダ>/node_modules/@iconify-json/fluent-emoji-flat/icons.json
"""
from __future__ import annotations

import json
import math
import sys

import numpy as np
from PIL import Image

from material_collector import thumb_kata as k
from material_collector.thumb_haikei import egaku, noise
from scripts.tako_shinzou_thumb import fit, svg

TOP, MAIN, TAIL, CORE = "なぜ宗教には", "食べてはいけない", ("もの", "がある？"), "いけない"
ICONS = json.load(open(sys.argv[2], encoding="utf-8"))["icons"]


def icon(name, h, r=5):
    im = fit(svg((0, 0, 32, 32), ICONS[name]["body"], 900), h)
    return k.outlined(im, r) if r else im


def main_line(size=158):
    """「食べてはいけない」を大きく、「ものがある？」はその右に小さく2段(字の見える所で高さをそろえる)"""
    solid = lambda im: im.getchannel("A").point(lambda v: 255 if v > 235 else 0).getbbox()
    a = k.text(MAIN, size, 2000, red=CORE, kana=0.93)
    b = [k.text(t, int(size * 0.53), 2000, kana=0.95) for t in TAIL]
    im = Image.new("RGBA", (a.width + max(x.width for x in b), a.height + 80), (0, 0, 0, 0))
    im.alpha_composite(a, (0, 40))
    l, t, r, bt = solid(a)
    mid = 40 + (t + bt) // 2
    for x, up in zip(b, (True, False)):
        xl, xt, _xr, xb = solid(x)
        im.alpha_composite(x, (r + 4 - xl, mid - 1 - xb if up else mid + 1 - xt))
    im = im.crop(im.getchannel("A").getbbox())
    l, _t, r, _b = solid(im)
    if r - l > 1255:
        q = 1255 / (r - l)
        im = im.resize((int(im.width * q), int(im.height * q)), Image.LANCZOS)
    return im


def words(ps, top=True, y=k.MAIN_Y):
    if top:
        k.put(ps, "上の文字", k.text(TOP, 112), k.W // 2, 74, TOP)
    k.put(ps, "文字", main_line(), k.W // 2, y, MAIN + "".join(TAIL))
    return ps


def dish(h):
    """皿・フォーク・ナイフの上の豚に、禁止マーク"""
    s = ('<defs><radialGradient id="p" cx=".42" cy=".34" r=".75"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#C9D3DE"/></radialGradient>'
         '<linearGradient id="m" x1="0" x2="1"><stop offset="0" stop-color="#F4F7FA"/><stop offset="1" stop-color="#97A5B4"/></linearGradient></defs>'
         '<g fill="url(#m)" stroke="#3B4652" stroke-width="2.5" stroke-linejoin="round">'
         '<path d="M22 44V96Q22 112 38 116V252Q38 262 45 262T52 252V116Q68 112 68 96V44H60V90H51V44H39V90H30V44Z"/>'
         '<path d="M432 44Q470 60 470 130V160H450V252Q450 262 441 262T432 252Z"/></g>'
         '<circle cx="250" cy="152" r="146" fill="url(#p)" stroke="#3B4652" stroke-width="3"/>'
         '<circle cx="250" cy="152" r="112" fill="none" stroke="#AEBBC8" stroke-width="3"/>'
         f'<g transform="translate(142 44) scale(6.75)">{ICONS["pig"]["body"]}</g>'
         '<g fill="none" stroke-linecap="butt"><g stroke="#fff" stroke-width="29"><circle cx="250" cy="152" r="128"/><path d="M162 64L338 240"/></g>'
         '<g stroke="#E1191E" stroke-width="20"><circle cx="250" cy="152" r="128"/><path d="M160 62L340 242"/></g></g>')
    return k.outlined(fit(svg((0, 0, 492, 304), s, 1500), h), 5)


def shinden():
    """案1: 古い神殿の中。柱が奥へ並び、真ん中から光がさす"""
    s = ('<defs><radialGradient id="g" cx=".5" cy=".46" r=".6"><stop offset="0" stop-color="#FFE7A6"/><stop offset=".3" stop-color="#E0A04A"/><stop offset=".7" stop-color="#34477F"/><stop offset="1" stop-color="#0F1738"/></radialGradient>'
         '<linearGradient id="c" x1="0" x2="1"><stop offset="0" stop-color="#1C2A56"/><stop offset=".45" stop-color="#7C9BD0"/><stop offset="1" stop-color="#141E44"/></linearGradient>'
         '<linearGradient id="f" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#C9A066"/><stop offset="1" stop-color="#121A3C"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="url(#g)"/><path d="M0 720L0 640L400 520H880L1280 640V720Z" fill="url(#f)"/>')
    for i in range(9):
        a = math.radians(200 + i * 17.5)
        for w in (0.035,):
            s += (f'<path d="M640 330L{640 + 1100 * math.cos(a - w):.0f} {330 + 1100 * math.sin(a - w):.0f}L{640 + 1100 * math.cos(a + w):.0f} {330 + 1100 * math.sin(a + w):.0f}Z" fill="#FFF0C0" opacity=".16"/>')
    for i in range(1, 6):
        s += f'<path d="M{640 + (i - 3) * 90} 520L{640 + (i - 3) * 420} 720" stroke="#0E1530" stroke-width="3" opacity=".5"/>'
    for x, w, top, bot, op in ((372, 54, 96, 540, .75), (246, 84, 62, 588, .9), (62, 134, 10, 668, 1)):
        for cx in (x, 1280 - x):
            s += f'<g opacity="{op}"><rect x="{cx - w / 2}" y="{top}" width="{w}" height="{bot - top}" fill="url(#c)"/>'
            for j in range(1, 6):
                s += f'<path d="M{cx - w / 2 + w * j / 6:.0f} {top + w * .3:.0f}V{bot - w * .2:.0f}" stroke="#0E1530" stroke-width="{max(2, w * .035):.1f}" opacity=".55"/>'
            for y, k1, h in ((top, .78, .2), (top + w * .2, .64, .13), (bot - w * .16, .66, .16), (bot, .8, .18)):
                s += f'<rect x="{cx - w * k1:.0f}" y="{y:.0f}" width="{w * k1 * 2:.0f}" height="{w * h:.0f}" rx="{w * .05:.0f}" fill="url(#c)" stroke="#0E1530" stroke-width="2"/>'
            s += '</g>'
    return egaku(s, 4, dark=0.4)


def makimono():
    """案2: 決まりを書いた古い巻物(左右に巻き軸。字は読めない線だけ)"""
    rnd = np.random.default_rng(7)
    edge = lambda y: [(x, y + rnd.uniform(-7, 7)) for x in range(70, 1211, 38)]
    pts = edge(26) + edge(694)[::-1]
    s = ('<defs><linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="#3A1E10"/><stop offset=".4" stop-color="#B0713A"/><stop offset="1" stop-color="#2E170C"/></linearGradient>'
         '<linearGradient id="r" x1="0" x2="1"><stop offset="0" stop-color="#8C6636"/><stop offset=".45" stop-color="#F0D9A4"/><stop offset="1" stop-color="#7A5528"/></linearGradient>'
         '<linearGradient id="p" x1="0" x2="1"><stop offset="0" stop-color="#8F6A3A"/><stop offset=".1" stop-color="#DDBE86"/><stop offset=".5" stop-color="#EAD2A0"/><stop offset=".9" stop-color="#DDBE86"/><stop offset="1" stop-color="#8F6A3A"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="#2B1A22"/><path d="M' + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + 'Z" fill="url(#p)" stroke="#6B4A24" stroke-width="4"/>')
    for col in range(4):                    # 字に見えるかすれた線
        for row in range(24):
            x, y = 132 + col * 262, 66 + row * 26
            while x < 132 + col * 262 + 215:
                w = rnd.uniform(10, 40)
                s += f'<path d="M{x:.0f} {y + rnd.uniform(-2, 2):.0f}h{w:.0f}" stroke="#7A5226" stroke-width="{rnd.uniform(4, 8):.1f}" stroke-linecap="round" opacity=".2"/>'
                x += w + rnd.uniform(10, 18)
    for x in (44, 1236):
        s += (f'<rect x="{x - 15}" y="-10" width="30" height="740" fill="url(#w)"/><rect x="{x - 42}" y="14" width="84" height="692" rx="12" fill="url(#r)" stroke="#5A3A1A" stroke-width="3"/>'
              f'<path d="M{x - 18} 18V702M{x + 20} 18V702" stroke="#7A5528" stroke-width="3" opacity=".6"/>')
    return egaku(s, 6, wash=0.34, dark=0.5)


def hana_no_umi(cx, cy):
    """案3の海: インドの布のような花もよう(神さまの絵や宗教のしるしは使わない)。cx,cy はインドの真ん中"""
    s = '<defs><radialGradient id="s"><stop offset="0" stop-color="#8E2C78"/><stop offset=".5" stop-color="#4C1C63"/><stop offset="1" stop-color="#1D0E3A"/></radialGradient></defs>'
    s += f'<rect width="1280" height="720" fill="#1D0E3A"/><circle cx="{cx}" cy="{cy}" r="860" fill="url(#s)"/><g transform="translate({cx} {cy})" fill="none" stroke="#F2B84B">'
    for r0, r1, n, op in ((170, 300, 16, .6), (300, 450, 24, .5), (450, 640, 32, .42), (640, 880, 40, .34)):
        w = math.pi * (r0 + r1) / 2 / n * 0.92
        s += f'<circle r="{r0}" stroke-width="4" opacity="{op}"/><circle r="{r0 + 9}" stroke-width="2" opacity="{op}"/>'
        for i in range(n):
            d = lambda q, a, b: f'M0 {-a}C{w * q:.0f} {-(a + (b - a) * .35):.0f} {w * q:.0f} {-(a + (b - a) * .7):.0f} 0 {-b}C{-w * q:.0f} {-(a + (b - a) * .7):.0f} {-w * q:.0f} {-(a + (b - a) * .35):.0f} 0 {-a}Z'
            s += (f'<g transform="rotate({360 * i / n:.2f})" opacity="{op}"><path d="{d(1, r0 + 12, r1 - 6)}" stroke-width="3.5" fill="#D9487F" fill-opacity=".22"/>'
                  f'<path d="{d(.5, r0 + 30, r1 - 42)}" stroke-width="2.5"/><circle cy="{-(r1 - 24)}" r="5" fill="#F2B84B" transform="rotate({180 / n:.2f})"/></g>')
    return egaku(s + '</g>', 5, dark=0.3)


def indo_map(extent):
    """花もようの海の上に、古い紙のような色の陸。(背景, 光るインド, 緯度経度→画素)"""
    flat, spot, pt = k.land_map(extent, ("India",), sea=((0, 0, 0), (0, 0, 0)), land=(255, 255, 255))
    g = np.asarray(flat.convert("L"), np.float32)[..., None] / 255
    m = np.clip(g * 5, 0, 1)
    land = np.array((158, 116, 104), np.float32) * (0.7 + 0.4 * noise(8, 5, 6))[..., None] * np.clip(g + 0.1, 0, 1)
    sea = np.asarray(hana_no_umi(*map(int, pt(79, 21))).convert("RGB"), np.float32)
    return Image.fromarray(np.clip(sea * (1 - m) + land * m, 0, 255).astype(np.uint8)).convert("RGBA"), spot, pt


def plans():
    a1 = words(k.one_hero(shinden(), dish(392), art_y=342))

    a2 = k.bg_layers(makimono())
    line = Image.new("RGBA", (k.W, 16), (255, 255, 255, 255))
    line.paste(k.RED + (255,), (0, 3, k.W, 13))
    a2.append(("境目の線", line, 0, 318, ""))
    for y, t, c in ((225, "OK", "黄"), (428, "ダメ", "赤")):
        k.put(a2, f"目盛り_{t}", k.text(t, 84, red=t, color=c), 118, y, t)
    for i, (n, t) in enumerate((("cow", "牛"), ("ewe", "羊"), ("goat", "ヤギ"))):
        k.named(a2, icon(n, 108), t, 350 + i * 250, 202, 40, gap=32)
    for i, (n, t) in enumerate((("pig", "豚"), ("camel", "ラクダ"), ("rabbit", "ウサギ"), ("octopus", "タコ"), ("shrimp", "エビ"))):
        k.named(a2, icon(n, 116), t, 320 + i * 205, 408, 40, gap=32)
    k.put(a2, "ラベル", k.text("ユダヤ教の線引き", 38), 1115, 278, "ユダヤ教の線引き")
    words(a2, y=630)

    a3 = k.only_here((36, -9, 104), ("India",), (79, 24), "牛を食べない人が多い", (985, 478), top=TOP, base=indo_map((36, -9, 104)), art=(icon("cow", 250, 6), 985, 310))
    k.put(a3, "名前_インド", k.text("インド", 58), 535, 385, "インド")
    words(a3, top=False)
    return [("案1_型2_皿の上の豚", k.corners(a1, "上")), ("案2_型5_食べていい線とダメな線", k.corners(a2, "上", 150)), ("案3_型8_インドと牛", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "tabu")
