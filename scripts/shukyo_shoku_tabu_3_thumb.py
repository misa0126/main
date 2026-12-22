"""宗教の食タブーの回のサムネ(型から選んだ版)。文字はユーザーのタイトル「なぜ宗教には食べてはいけないものがある？」を全部使う。
記録のいちばん新しい回(行列)の型1・3・7を外し、残りから選んだ。タコの心臓の回と続けて並ぶので、タコは主役にしない。
  案1 型2 主役1つ: 皿の上の豚と禁止マーク ← いちばんのおすすめ(1秒で「食べてはいけない」が伝わる)
  案2 型5 目盛りと境目: ユダヤ教の線引き。牛・羊・ヤギはOK、豚・ラクダ・ウサギ・タコ・エビはダメ(台本の1章)
  案3 型8 地図でここだけ: インドと牛(台本の3章。インドのヒンドゥー教の人の多くは牛を食べない)

    pip install cartopy; npm i --prefix <フォルダ> @iconify-json/fluent-emoji-flat
    PYTHONPATH=. python scripts/shukyo_shoku_tabu_3_thumb.py <出力フォルダ> <フォルダ>/node_modules/@iconify-json/fluent-emoji-flat/icons.json
"""
from __future__ import annotations

import json
import sys

from PIL import Image

from material_collector import thumb_kata as k
from material_collector.thumb_haikei import haikei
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


def plans():
    a1 = words(k.one_hero(haikei("放射", "緑", 4), dish(392), art_y=342))

    a2 = k.bg_layers(haikei("斑点紙", "青緑", 6))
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

    a3 = k.only_here((36, -9, 104), ("India",), (79, 24), "牛を食べない人が多い", (985, 478), top=TOP, art=(icon("cow", 250, 6), 985, 310))
    k.put(a3, "名前_インド", k.text("インド", 58), 535, 385, "インド")
    words(a3, top=False)
    return [("案1_型2_皿の上の豚", k.corners(a1, "上")), ("案2_型5_食べていい線とダメな線", k.corners(a2, "上", 150)), ("案3_型8_インドと牛", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "tabu")
