"""筋肉痛の回(台帳No.8)のサムネ。文字は台帳の「筋肉痛が／次の日に来る理由」。赤は「次の日」。
記録のいちばん新しい回(パンダと笹)の型3・4・7を外し、残りから選んだ。
  案1 型5 目盛りと境目: 運動した日は平気 / 次の日は痛い(台本のオープニング)
  案2 型2 主役1つ: 痛みの出た力こぶ
  案3 型6 ○×: 乳酸は× / 敏感になった神経が○(台本の第1・4章)
背景はこの回の話に合わせて新しく描いた: 案1 昼の競技場と次の日の朝やけの空 / 案2 次の日の朝の寝室 / 案3 緑の山の下り階段

    npm i --prefix <フォルダ> @iconify-json/fluent-emoji-flat
    PYTHONPATH=. python scripts/naze_kinnikutsu_thumb.py <出力フォルダ> <フォルダ>/node_modules/@iconify-json/fluent-emoji-flat/icons.json
"""
from __future__ import annotations

import json
import sys

import numpy as np
from PIL import Image

from material_collector import thumb_kata as k
from material_collector.thumb_haikei import egaku
from scripts.naze_kinnikutsu_figs import FIG
from scripts.tako_shinzou_thumb import fit, svg

TOP, MAIN, CORE = "筋肉痛が", "次の日に来る理由", "次の日"
ICONS = json.load(open(sys.argv[2], encoding="utf-8"))["icons"]


# 肌の色を少しこくして、背景から浮かせる
BICEPS = ICONS["flexed-biceps-light"]["body"].replace("#ffd7c2", "#FFC49A").replace("#f1b99b", "#D4845A")


MOYA = "もやなし" not in sys.argv      # 最後に「もやなし」と書くと、絵の具のむら・ざらつきなし(ふちの暗さだけ)の版になる


def haikei(s, seed, dark):
    return egaku(s, seed, dark=dark) if MOYA else egaku(s, seed, wash=0, grain=0, dark=0.25, blur=0.4)


def fig(name, h, r=5):
    vb, body = FIG[name]
    return k.outlined(fit(svg(tuple(map(float, vb.split())), body, 900), h), r)


def arm(h, pain=0.0, r=6):
    """力こぶ。pain は痛みの印の大きさ(腕の高さに対する割合)"""
    a = fit(svg((0, 0, 32, 32), BICEPS, 1000), h)
    a = k.outlined(k.outlined(a, max(2, r - 3), (110, 52, 30)), r)   # 肌色がうすく見えないように、こげ茶の線 → 白いふち
    if not pain:
        return a
    p = fig("pain", int(h * pain), max(3, r - 2))
    pad = int(h * .22)
    out = Image.new("RGBA", (a.width + pad, a.height + pad), (0, 0, 0, 0))
    out.alpha_composite(a, (0, pad))
    out.alpha_composite(p, (min(out.width - p.width, int(a.width * .86 - p.width * .5)), max(0, int(pad + a.height * .36 - p.height * .62))))
    return out.crop(out.getchannel("A").getbbox())


def nerve_disc(d):
    """赤い○の上でも神経が見えるように、こい紺の丸にのせる"""
    s = f'<circle cx="50" cy="50" r="48" fill="#152550"/><svg x="6" y="9" width="88" height="80" viewBox="{FIG["nerve_alert"][0]}">{FIG["nerve_alert"][1]}</svg>'
    return k.outlined(fit(svg((0, 0, 100, 100), s, 800), d), 4)


def hiru_yoru():
    """案1: 上は昼の競技場、下は次の日の朝やけの空(境目は y=300)"""
    rnd = np.random.default_rng(4)
    s = ('<defs><linearGradient id="d" x2="0" y2="1"><stop offset="0" stop-color="#2C8FD6"/><stop offset="1" stop-color="#BDE8F7"/></linearGradient>'
         '<linearGradient id="n" x2="0" y2="1"><stop offset="0" stop-color="#6A3A86"/><stop offset="1" stop-color="#E8785A"/></linearGradient></defs>'
         '<rect width="1280" height="300" fill="url(#d)"/><circle cx="1130" cy="60" r="150" fill="#FFF3B0" opacity=".45"/>'
         '<path d="M0 206Q640 176 1280 206V300H0Z" fill="#5FAE57"/><path d="M0 236Q640 204 1280 236V300H0Z" fill="#C8583A"/>')
    for i in range(1, 5):
        s += f'<path d="M0 {236 + i * 14}Q640 {204 + i * 17} 1280 {236 + i * 14}" stroke="#fff" stroke-width="3" fill="none" opacity=".6"/>'
    s += '<rect y="300" width="1280" height="420" fill="url(#n)"/><circle cx="1090" cy="560" r="330" fill="#FFD98A" opacity=".25"/><circle cx="1090" cy="560" r="210" fill="#FFE7A8" opacity=".35"/><circle cx="1090" cy="560" r="105" fill="#FFF3C4"/>'
    for y, x0, w in ((345, 760, 300), (392, 60, 260), (430, 930, 240)):
        s += f'<path d="M{x0} {y}q{w / 2} -16 {w} 0q{-w / 2} 12 {-w} 0Z" fill="#FFD0B0" opacity=".55"/>'
    return haikei(s, 21, 0.3)


def asa():
    """案2: 次の日の朝。窓から朝日がさす寝室"""
    s = ('<defs><linearGradient id="w" x2="0" y2="1"><stop offset="0" stop-color="#1F6F78"/><stop offset="1" stop-color="#134650"/></linearGradient>'
         '<radialGradient id="s" cx=".5" cy=".62" r=".75"><stop offset="0" stop-color="#FFF6C8"/><stop offset=".45" stop-color="#FFC36B"/><stop offset="1" stop-color="#E88A6A"/></radialGradient></defs>'
         '<rect width="1280" height="720" fill="url(#w)"/><rect x="290" y="20" width="700" height="500" fill="#F3E3C4"/><rect x="312" y="42" width="656" height="456" fill="url(#s)"/>')
    for a in range(-5, 6):
        s += f'<path d="M640 330L{640 + a * 100 - 22} 42H{640 + a * 100 + 22}Z" fill="#fff" opacity=".22"/>'
    s += ('<path d="M312 420Q470 360 640 410T968 390V498H312Z" fill="#B9764F" opacity=".7"/>'
          '<path d="M640 42V498M312 270H968" stroke="#F3E3C4" stroke-width="14"/>')
    for x0, sg in ((150, 1), (1130, -1)):
        s += f'<path d="M{x0} 0H{x0 + sg * 215}Q{x0 + sg * 200} 300 {x0 + sg * 90} 545H{x0}Z" fill="#D9695C"/>'
        for i in range(1, 5):
            s += f'<path d="M{x0 + sg * i * 43} 0Q{x0 + sg * i * 41} 300 {x0 + sg * i * 19} 540" stroke="#93382F" stroke-width="6" fill="none" opacity=".5"/>'
    s += '<rect x="110" width="1060" height="16" fill="#6B3E22"/><path d="M0 590Q640 510 1280 590V720H0Z" fill="#2F8FA0"/><path d="M0 632Q640 560 1280 632" stroke="#8FD6DE" stroke-width="10" fill="none" opacity=".6"/>'
    return haikei(s, 23, 0.35)


def yama():
    """案3: 緑の山を下りていく階段(真ん中は明るい谷、階段は左から右下へ)"""
    s = ('<defs><linearGradient id="k" x2="0" y2="1"><stop offset="0" stop-color="#7CCBE0"/><stop offset="1" stop-color="#F2F6CF"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="url(#k)"/>'
         '<path d="M0 330L180 190L360 300L560 170L760 310L980 180L1280 330V720H0Z" fill="#8FC5B0"/>'
         '<path d="M0 420Q240 300 520 410T1280 360V720H0Z" fill="#6DB07A"/>'
         '<path d="M0 330Q420 420 720 540T1280 640V720H0Z" fill="#3D8450"/>')
    for i in range(11):
        x, y = 20 + i * 112, 372 + i * 29
        s += f'<path d="M{x} {y}h108l22 26h-108Z" fill="#C89B62"/><path d="M{x + 22} {y + 26}h108v12h-108Z" fill="#7A5228"/>'
    rnd = np.random.default_rng(8)
    for x in (30, 95, 1185, 1255):
        y = rnd.uniform(150, 200)
        s += f'<rect x="{x - 9}" y="{y:.0f}" width="18" height="330" fill="#4B3320"/>'
        for j in range(4):
            s += f'<path d="M{x} {y - 90 + j * 62:.0f}L{x - 52 - j * 9} {y + 14 + j * 62:.0f}H{x + 52 + j * 9}Z" fill="{("#1F6B42", "#2A7D4D")[j % 2]}"/>'
    return haikei(s, 25, 0.35)


def plans():
    a1 = k.scale_line(hiru_yoru(), [(195, "その日"), (420, "次の日")], 300,
                      [(arm(150), "平気", 560, 208, True), (arm(170, .62), "痛い", 560, 415, True)], TOP, MAIN, CORE, font=k.SANS)
    a1 = [p for p in a1 if p[4] not in ("平気", "痛い")]      # 答えの「痛い」だけ黄色、「平気」は白。小さい表示でも読める大きさにする
    k.put(a1, "名前_平気", k.text("平気", 92), 775, 212, "平気")
    k.put(a1, "名前_痛い", k.text("痛い", 112, red="痛い", color="黄"), 800, 418, "痛い")
    a2 = k.one_hero(asa(), arm(350, .55, 7), TOP, MAIN, CORE, art_y=325)
    a3 = k.maru_batsu(yama(), (fig("lactate", 204), "乳酸のせい"), (nerve_disc(214), "神経が敏感に"), "右", TOP, MAIN, CORE, art_y=268, mark_size=300, xs=(320, 940))
    return [("案1_型5_その日は平気で次の日に痛い", a1), ("案2_型2_痛む力こぶ", k.corners(a2)), ("案3_型6_乳酸はちがう", k.corners(a3))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "kinniku" if MOYA else "kinniku_moyanashi")
