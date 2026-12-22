"""パンダと笹の回(台帳No.9)のサムネ。文字は台帳の「肉食なのに／笹しか食べない」。赤は「笹」。
記録のいちばん新しい回(宗教の食タブー)の型2・5・8を外し、残りから選んだ。どの案にもパンダを出す(文字に「パンダ」がないため)。
  案1 型3 並べる: ライオン・オオカミ・クマ・パンダを食べ物つきで並べ、パンダだけ黄色い枠 ← いちばんのおすすめ
  案2 型4 絵と矢印: 笹をくわえたパンダの顔に「鋭い牙がある」(台本のオープニングと第1章)
  案3 型7 昔→今: 肉も木の実も食べた祖先 → 笹99％の今(台本の第1・3章)
背景はこの回の話に合わせて新しく描いた: 案1 食べ放題の店の木の台とのれん / 案2 霧と光の竹林 / 案3 大昔の夕暮れの森と、四川の雪山

    npm i --prefix <フォルダ> @iconify-json/fluent-emoji-flat
    PYTHONPATH=. python scripts/naze_panda_sasa_thumb.py <出力フォルダ> <フォルダ>/node_modules/@iconify-json/fluent-emoji-flat/icons.json
"""
from __future__ import annotations

import json
import sys

import numpy as np
from PIL import Image

from material_collector import thumb_kata as k
from material_collector.thumb_haikei import egaku
from scripts.naze_panda_sasa_figs import FIG
from scripts.tako_shinzou_thumb import fit, svg

TOP, MAIN, CORE = "肉食なのに", "笹しか食べない", "笹"
ICONS = json.load(open(sys.argv[2], encoding="utf-8"))["icons"]
PANDA = (ICONS["panda"]["body"].replace("#433b6b", "#25252d").replace("#635994", "#3b3a46")
         + '<circle cx="12.3" cy="16.1" r=".5" fill="#fff"/><circle cx="20.3" cy="16.1" r=".5" fill="#fff"/>')


def icon(name, h, r=5):
    im = fit(svg((0, 0, 32, 32), PANDA if name == "panda" else ICONS[name]["body"], 1000), h)
    return k.outlined(im, r) if r else im


def sasa(h, r=4):
    vb, body = FIG["sasa"]
    return k.outlined(fit(svg(tuple(map(float, vb.split())), body, 900), h), r)


def with_food(face, food, h=192, fh=104):
    """顔の右下のかどに、食べ物を重ねる"""
    a = icon(face, h)
    b = sasa(fh + 26) if food == "sasa" else icon(food, fh)
    out = Image.new("RGBA", (a.width + 42, a.height + 34), (0, 0, 0, 0))
    out.alpha_composite(a, (0, 0))
    out.alpha_composite(b, (out.width - b.width, out.height - b.height))
    return out


def panda_sasa(h):
    """笹をくわえたパンダの顔"""
    a = icon("panda", h, 6)
    s = sasa(int(h * .5)).rotate(-62, expand=True, resample=Image.BICUBIC)
    s = s.crop(s.getchannel("A").getbbox())
    out = Image.new("RGBA", (a.width + int(h * .16), a.height + 16), (0, 0, 0, 0))
    out.alpha_composite(a, (0, 0))
    out.alpha_composite(s, (int(a.width * .5), int(a.height * .77 - s.height * .5)))
    return out


def dai():
    """案1: 食べ放題の店。のれんと、木の台"""
    s = ('<defs><linearGradient id="w" x2="0" y2="1"><stop offset="0" stop-color="#F6D79A"/><stop offset="1" stop-color="#C98A46"/></linearGradient>'
         '<linearGradient id="t" x2="0" y2="1"><stop offset="0" stop-color="#A5642C"/><stop offset="1" stop-color="#4A2612"/></linearGradient>'
         '<linearGradient id="n" x2="0" y2="1"><stop offset="0" stop-color="#175E59"/><stop offset="1" stop-color="#2B8B80"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="url(#w)"/>')
    for x in range(0, 1281, 64):
        s += f'<rect x="{x}" y="120" width="9" height="380" fill="#9A622E" opacity=".4"/>'
    for y in (225, 345):
        s += f'<rect y="{y}" width="1280" height="8" fill="#9A622E" opacity=".35"/>'
    for i in range(8):
        x = i * 160
        s += f'<path d="M{x + 3} 0H{x + 157}V128Q{x + 80} 146 {x + 3} 128Z" fill="url(#n)"/><path d="M{x + 45} 0V134M{x + 115} 0V134" stroke="#0D4744" stroke-width="4" opacity=".35"/>'
    s += '<rect y="490" width="1280" height="230" fill="url(#t)"/><rect y="484" width="1280" height="16" fill="#E0A660"/>'
    rnd = np.random.default_rng(3)
    for _ in range(34):
        x, y, w = rnd.uniform(-100, 1200), rnd.uniform(512, 715), rnd.uniform(120, 420)
        s += f'<path d="M{x:.0f} {y:.0f}q{w / 2:.0f} {rnd.uniform(-9, 9):.0f} {w:.0f} 0" stroke="#2E160A" stroke-width="2.5" fill="none" opacity=".4"/>'
    return egaku(s, 11, dark=0.35)


def chikurin():
    """案2: 霧に光がさす竹林(真ん中は明るい霧、竹は左右のはしほど太く濃い)"""
    s = ('<defs><radialGradient id="g" cx=".5" cy=".42" r=".7"><stop offset="0" stop-color="#EAF7C4"/><stop offset=".45" stop-color="#7FBF72"/><stop offset="1" stop-color="#0E3B2C"/></radialGradient></defs>'
         '<rect width="1280" height="720" fill="url(#g)"/>')
    rnd = np.random.default_rng(5)
    for a in range(7):
        x = 330 + a * 105
        s += f'<path d="M{x} 0L{x + 60} 0L{x - 160} 720L{x - 330} 720Z" fill="#FFFFE0" opacity=".10"/>'
    for layer, (n, w, col, op) in enumerate(((26, 13, "#8CC284", .55), (18, 24, "#3E8A52", .75), (10, 46, "#1C5B3A", 1))):
        for i in range(n):
            u = (i + rnd.uniform(.2, .8)) / n
            if layer and abs(u - .5) < (.24 if layer == 1 else .36):
                continue
            x, tilt = u * 1280, rnd.uniform(-14, 14)
            s += f'<g opacity="{op}" transform="rotate({tilt / 6:.1f} {x:.0f} 720)"><rect x="{x - w / 2:.0f}" y="-30" width="{w}" height="780" fill="{col}"/><rect x="{x - w * .28:.0f}" y="-30" width="{w * .16:.0f}" height="780" fill="#D8F0A8" opacity=".35"/>'
            for y in range(int(rnd.uniform(0, 90)), 720, 128 - layer * 8):
                s += f'<rect x="{x - w * .58:.0f}" y="{y}" width="{w * 1.16:.0f}" height="{max(3, w * .13):.0f}" fill="#0C3322" opacity=".6"/>'
            s += '</g>'
    return egaku(s, 13, dark=0.4)


def mukashi():
    """案3の左: 大昔の夕暮れの森(シダと丸い木)"""
    s = ('<defs><linearGradient id="k" x2="0" y2="1"><stop offset="0" stop-color="#5B2A4E"/><stop offset=".6" stop-color="#D9743C"/><stop offset="1" stop-color="#F0B45A"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="url(#k)"/><circle cx="640" cy="330" r="130" fill="#FFE09A" opacity=".55"/>')
    for x, r, y in ((350, 90, 330), (470, 60, 390), (820, 70, 380), (930, 95, 330)):
        s += f'<rect x="{x - 10}" y="{y}" width="20" height="260" fill="#3A1D22"/><g fill="#4A2A30"><circle cx="{x}" cy="{y}" r="{r}"/><circle cx="{x - r * .7}" cy="{y + 34}" r="{r * .7}"/><circle cx="{x + r * .7}" cy="{y + 30}" r="{r * .7}"/></g>'
    s += '<path d="M0 520Q300 440 640 510T1280 490V720H0Z" fill="#3B1F1B"/>'
    for x in range(330, 980, 58):
        for i in range(-3, 4):
            s += f'<path d="M{x} 560Q{x + i * 14} 500 {x + i * 26} {506 + abs(i) * 14}" stroke="#22100F" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return egaku(s, 17, dark=0.3)


def yukiyama():
    """案3の右: 四川の雪山と、手前の竹やぶ"""
    s = ('<defs><linearGradient id="k" x2="0" y2="1"><stop offset="0" stop-color="#1F6FB8"/><stop offset="1" stop-color="#CDEBF5"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="url(#k)"/>')
    for x, y, w, c in ((420, 190, 260, "#5C86AE"), (880, 170, 280, "#5C86AE"), (650, 130, 270, "#41678F")):
        s += (f'<path d="M{x - w} 520L{x} {y}L{x + w} 520Z" fill="{c}"/>'
              f'<path d="M{x} {y}L{x + w * .42:.0f} {y + 142}L{x + w * .2:.0f} {y + 118}L{x + w * .06:.0f} {y + 168}L{x - w * .14:.0f} {y + 116}L{x - w * .38:.0f} {y + 150}Z" fill="#F7FCFF"/>')
    s += '<path d="M0 470Q320 410 640 460T1280 440V720H0Z" fill="#2E7D55"/><path d="M0 560Q320 500 640 550T1280 530V720H0Z" fill="#17553A"/>'
    return egaku(s, 19, dark=0.3)


def plans():
    items = [(with_food("lion", "cut-of-meat"), "ライオン"), (with_food("wolf", "cut-of-meat"), "オオカミ"), (with_food("bear", "fish"), "クマ"), (with_food("panda", "sasa"), "パンダ")]
    a1 = k.lineup(dai(), items, 3, TOP, MAIN, CORE, art_y=276, name_size=46)

    a2 = k.photo_arrow(chikurin(), "鋭い牙がある", (1000, 300), (822, 372), (1040, 232), art=(panda_sasa(370), 560, 322), top=TOP, main=MAIN, red=CORE, note_size=70)

    old = Image.new("RGBA", (420, 250), (0, 0, 0, 0))
    old.alpha_composite(icon("bear", 225), (0, 10))
    old.alpha_composite(icon("cut-of-meat", 112), (238, 8))
    old.alpha_composite(icon("chestnut", 100), (246, 126))
    old = old.crop(old.getchannel("A").getbbox())
    a3 = k.before_after(mukashi(), yukiyama(), "大昔 肉も食べた", "今 笹99％", TOP, MAIN, CORE, lart=old, rart=panda_sasa(235), art_y=268)
    return [("案1_型3_肉食の仲間でパンダだけ笹", k.corners(a1)), ("案2_型4_笹をくわえたパンダ", k.corners(a2)), ("案3_型7_肉も食べた祖先から笹へ", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "panda")
