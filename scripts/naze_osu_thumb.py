"""オスの回(企画台帳ニッチ版 No.1)のサムネ。文字は台帳の「サムネ案」のまま(オスは ／ なぜいる？、赤: オス)。
記録のいちばん新しい回(筋肉痛)の型5・2・6を外し、残りから選んだ。
  案1 型4 絵と矢印: 寝てばかりのオスのライオン(台本の始まりの、動物園の話) ← いちばんのおすすめ
  案2 型1 比べ: メスだけなら子ども40匹、オスがいると20匹(台本の1章の計算の例)
  案3 型3 並べる: オスなしで増えるザリガニ・トカゲ・ワムシと、オスのいるライオン(台本の2章・6章)
背景はこの回の話に合わせて新しく描いた: 案1 動物園のおり / 案2 遺伝子のらせん / 案3 バナナの畑

    npm i --prefix <フォルダ> @iconify-json/fluent-emoji-flat
    PYTHONPATH=. python scripts/naze_osu_thumb.py <出力フォルダ> <フォルダ>/node_modules/@iconify-json/fluent-emoji-flat/icons.json
"""
from __future__ import annotations

import json
import math
import sys

from PIL import Image, ImageDraw

from material_collector import thumb_kata as k
from material_collector.thumb_haikei import egaku
from scripts.naze_osu_figs import B, O, crowd, rotifer
from scripts.tako_shinzou_thumb import fit, svg

TOP, MAIN, CORE = "オスは", "なぜいる？", "オス"
ICONS = json.load(open(sys.argv[2], encoding="utf-8"))["icons"]


def icon(name, h, r=5):
    return k.outlined(fit(svg((0, 0, 32, 32), ICONS[name]["body"], 900), h), r)


def own(fig, h):
    box, body = fig
    return fit(svg(tuple(map(float, box.split())), body, 1200), h)


def words(ps, x=k.W // 2, y=94, size=165, main_y=k.MAIN_Y, main=200):
    k.put(ps, "上の文字", k.text(TOP, size, red=CORE, kana=0.8), x, y, TOP)
    k.put(ps, "文字", k.text(MAIN, main, k.MAIN_W), k.W // 2, main_y, MAIN)
    return ps


def lion(h):
    """寝そべって目を閉じたオスのライオン(顔は平らなアイコン、体はつるっとした形)"""
    fur, dark = 'fill="#FFB02E"', 'stroke="#6D4534" stroke-linecap="round" stroke-linejoin="round"'
    s = (f'<path d="M570 244Q650 262 672 196" {dark} stroke-width="17" fill="none"/><path d="M670 206Q642 172 680 138Q710 176 670 206Z" fill="#6D4534"/>'
         f'<path d="M150 246Q160 96 330 92Q470 74 550 130Q606 176 590 256Z" {fur}/>'
         f'<path d="M400 256Q388 150 482 142Q578 146 582 256Z" fill="#F59A1C"/>'
         f'<rect x="400" y="222" width="200" height="42" rx="21" {fur}/><rect x="60" y="222" width="290" height="42" rx="21" {fur}/>'
         f'<path d="M84 232v18M100 230v22M418 232v18M434 230v22" {dark} stroke-width="5"/>'
         f'<g transform="translate(66 4) scale(7.6) rotate(-7 16 16)">{ICONS["lion"]["body"]}'
         '<g id="lid"><path d="M7.6 12.2h6v5h-6zM18.4 12.2h6v5h-6z" fill="#FFB02E"/>'
         '<path d="M8.6 14.4Q10.6 16.6 12.6 14.4M19.4 14.4Q21.4 16.6 23.4 14.4" stroke="#3B2218" stroke-width="1" fill="none" stroke-linecap="round"/></g></g>')
    return k.outlined(fit(svg((0, 0, 730, 280), s, 1600), h), 6)


def ori():
    """案1: 動物園のおり。岩山・木・手前のさく"""
    s = ('<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2E8FB8"/><stop offset="1" stop-color="#CDEBDD"/></linearGradient>'
         '<linearGradient id="r" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#C9A277"/><stop offset="1" stop-color="#7A573C"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="url(#s)"/><path d="M0 330Q200 250 420 300T900 280T1280 320V720H0Z" fill="#3E8C5C"/>')
    for x, w, h in ((-40, 330, 330), (150, 230, 220), (1000, 360, 360), (890, 210, 210)):
        s += f'<path d="M{x} 500V{500-h*.6:.0f}L{x+w*.2:.0f} {500-h:.0f}H{x+w*.62:.0f}L{x+w*.75:.0f} {500-h*.7:.0f}H{x+w*.95:.0f}L{x+w} 500Z" fill="url(#r)" stroke="#5A3E2A" stroke-width="4"/>'
        s += f'<path d="M{x+w*.2:.0f} {500-h:.0f}L{x+w*.3:.0f} {500-h*.5:.0f}L{x+w*.22:.0f} 500M{x+w*.75:.0f} {500-h*.7:.0f}L{x+w*.68:.0f} 500" stroke="#5A3E2A" stroke-width="4" fill="none" opacity=".6"/>'
    s += '<path d="M0 480Q640 420 1280 480V720H0Z" fill="#D9B06A"/><path d="M0 560Q640 520 1280 560V720H0Z" fill="#B98745"/>'
    for x in range(-10, 1290, 62):
        s += f'<rect x="{x}" y="520" width="15" height="200" rx="6" fill="#35505C"/>'
    return egaku(s + '<rect y="545" width="1280" height="15" fill="#35505C"/><rect y="672" width="1280" height="15" fill="#35505C"/>', 3, dark=0.35)


def rasen():
    """案2: 遺伝子のらせんが左右を通る"""
    s = ('<defs><radialGradient id="g"><stop offset="0" stop-color="#8C62C8"/><stop offset=".6" stop-color="#4B2C86"/><stop offset="1" stop-color="#22134A"/></radialGradient></defs>'
         '<rect width="1280" height="720" fill="#22134A"/><ellipse cx="640" cy="330" rx="860" ry="560" fill="url(#g)"/>')
    for cx, amp, ph, op in ((90, 80, 0, .6), (1190, 80, 1.6, .6), (640, 60, .8, .2)):
        a = [(cx + amp * math.sin(y / 78 + ph), y) for y in range(-20, 745, 6)]
        b = [(2 * cx - x, y) for x, y in a]
        s += f'<g opacity="{op}">'
        for (x0, y), (x1, _) in list(zip(a, b))[::5]:
            s += f'<path d="M{x0:.0f} {y}H{x1:.0f}" stroke="#D9C2FF" stroke-width="7"/>'
        for p, c in ((a, "#64C6F0"), (b, "#FFB45A")):
            s += '<path d="M' + "L".join(f"{x:.0f} {y}" for x, y in p) + f'" fill="none" stroke="{c}" stroke-width="15" stroke-linejoin="round"/>'
        s += "</g>"
    return egaku(s, 8, dark=0.4)


def hatake():
    """案3: 同じ木が並ぶバナナの畑"""
    s = ('<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0F6B5B"/><stop offset=".6" stop-color="#9CCB6B"/><stop offset="1" stop-color="#E5E08A"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="url(#s)"/><path d="M0 470H1280V720H0Z" fill="#4E7A34"/>')
    for i in range(-7, 8):
        s += f'<path d="M640 470L{640+i*230-60} 720H{640+i*230+30}Z" fill="#35592A" opacity=".7"/>'

    def tree(x, y, z):
        t = f'<g transform="translate({x} {y}) scale({z})"><path d="M-9 0Q-4 -90 -5 -170H9Q10 -90 14 0Z" fill="#8C7B3E"/>'
        for a in (-150, -118, -84, -52, -22, 6, -178):
            r = math.radians(a)
            ex, ey = 130 * math.cos(r), 105 * math.sin(r) + 30
            mx, my = 80 * math.cos(r), 110 * math.sin(r) - 12
            t += (f'<path d="M2 -168Q{mx-14:.0f} {my-190:.0f} {ex:.0f} {ey-168:.0f}Q{mx+16:.0f} {my-146:.0f} 2 -168Z" fill="#2C8A45" stroke="#17532B" stroke-width="3"/>')
        return t + "</g>"
    for y, z, xs in ((476, .55, range(40, 1280, 120)), (540, 1.0, (60, 250, 1030, 1220)), (650, 1.75, (-10, 1290))):
        s += "".join(tree(x, y, z) for x in xs)
    return egaku(s, 5, dark=0.45)


def plans():
    a1 = k.bg_layers(ori())
    im = lion(300)
    k.named(a1, im, "", 560, 356, answer=True)
    a1.append(("矢印", *k.arrow((1000, 262), (800, 318)), ""))
    k.put(a1, "ラベル", k.text("寝てばかり", 92, red="寝てばかり", color="黄"), 1040, 196, "寝てばかり")
    words(a1, x=440, main=182)

    a2 = k.bg_layers(rasen())
    left, right = own(crowd([O] * 40, 8), 278), own(crowd([O, B] * 10, 4), 278)
    k.named(a2, left, "", 340, 310)
    k.named(a2, right, "", 950, 310, answer=True)
    k.put(a2, "比べの記号", k.text("⇔", 110), 715, 312)
    k.put(a2, "名前_左", k.text("メスだけ 40匹", 68), 340, 506, "メスだけ 40匹")
    k.put(a2, "名前_右", k.text("オスあり 20匹", 68, red="オスあり 20匹", color="黄"), 950, 506, "オスあり 20匹")
    words(a2, size=150, y=80, main_y=630, main=185)

    a3 = k.bg_layers(hatake())
    for i, (im, n) in enumerate(((icon("lobster", 180), "ザリガニ"), (icon("lizard", 180), "トカゲ"), (own(rotifer(), 190), "ワムシ"))):
        k.named(a3, im, n, 165 + i * 270, 262, 50, gap=34)
    fr = Image.new("RGBA", (300, 330), (0, 0, 0, 0))
    ImageDraw.Draw(fr).rounded_rectangle((4, 4, 295, 325), radius=18, fill=(0, 0, 0, 70), outline=k.YELLOW + (255,), width=9)
    a3.append(("枠", fr, 942, 158, ""))
    k.named(a3, icon("lion", 190), "オスあり", 1092, 276, 58, answer=True, gap=40)
    k.put(a3, "ラベル", k.text("オスなしで増える", 72), 435, 476, "オスなしで増える")
    words(a3, size=145, y=78, main_y=628, main=182)
    return [("案1_型4_寝てばかりのオス", k.corners(a1, "下")), ("案2_型1_メスだけとオスあり", k.corners(a2, "上", 160)), ("案3_型3_オスなしで増える", k.corners(a3, "下"))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "osu")
