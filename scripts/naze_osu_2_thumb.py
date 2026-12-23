"""オスの回(台帳ニッチ版 No.1)のサムネの作り直し。伸びているゆっくり解説の字と作り(material_collector/thumb_sekai.py)。
文字は台帳のまま(オスは ／ なぜいる？、赤: オス)。
  案1 型4: 寝てばかりの白いライオン(まねした見本: 象の4足 83万)
  案2 型1: メスだけ40匹とオスあり20匹(まねした見本: 4足⇔6足 83万)
  案3 型3: オスなしで増える生き物を並べる(まねした見本: るーい 麻薬 66万)
PYTHONPATH=. python scripts/naze_osu_2_thumb.py <出力フォルダ> <fluent-emoji-flat の icons.json>"""
from __future__ import annotations

import sys

from material_collector import thumb_kata as k, thumb_sekai as s
from material_collector.thumb_haikei import egaku
from scripts.naze_osu_figs import rotifer
from scripts.naze_osu_thumb import ICONS, lion, own
from scripts.tako_shinzou_thumb import fit, svg


def icon(n, h):
    return fit(svg((0, 0, 32, 32), ICONS[n]["body"], 900), h)


def yuugure():
    """案1: 日が沈んだサバンナ"""
    b = ('<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#1A1416"/><stop offset=".45" stop-color="#6A4030"/><stop offset=".66" stop-color="#C98A4E"/><stop offset=".7" stop-color="#3A2418"/><stop offset="1" stop-color="#0C0706"/></linearGradient></defs>'
         '<rect width="1280" height="720" fill="url(#s)"/><g fill="#1C100C">')
    for x, y, z in ((130, 500, 1.25), (1130, 495, 1.5), (930, 485, .6), (330, 487, .5)):
        b += (f'<g transform="translate({x} {y}) scale({z})"><path d="M-7 0Q-2 -70 -34 -118L-28 -122Q-6 -90 0 -74Q10 -100 34 -126L40 -122Q12 -76 9 0Z"/>'
              '<ellipse cx="-34" cy="-128" rx="62" ry="17"/><ellipse cx="42" cy="-134" rx="66" ry="19"/><ellipse cx="4" cy="-146" rx="60" ry="17"/></g>')
    return egaku(b + '</g>', 11, wash=.75, grain=14, dark=.6, blur=1.2)


def kiri():
    """案2: 青緑の霧(アイコンの色)に、うすい細胞の分かれめ"""
    b = ('<defs><radialGradient id="g" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#2F7C88"/><stop offset=".5" stop-color="#124650"/><stop offset="1" stop-color="#04171D"/></radialGradient></defs><rect width="1280" height="720" fill="url(#g)"/>')
    for x, y, r in ((110, 180, 120), (1190, 520, 150), (640, 660, 130), (60, 600, 90), (1210, 130, 90)):
        b += f'<g fill="#9FE0E0" fill-opacity=".10" stroke="#BFF2EE" stroke-opacity=".22" stroke-width="5"><circle cx="{x}" cy="{y}" r="{r}"/><circle cx="{x}" cy="{y}" r="{r*.36:.0f}"/></g>'
    return egaku(b, 5, wash=.9, grain=14, dark=.55, blur=4)


def numa():
    """案3: 夜の水辺(水草の影)"""
    b = ('<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#241B4A"/><stop offset=".5" stop-color="#4A2F6E"/><stop offset="1" stop-color="#0B0820"/></linearGradient></defs><rect width="1280" height="720" fill="url(#s)"/><g stroke="#0C0A1E" stroke-width="13" fill="none" stroke-linecap="round" opacity=".75">')
    for i, x in enumerate(list(range(-10, 200, 38)) + list(range(1090, 1300, 38))):
        b += f'<path d="M{x} 740Q{x+(30 if i%2 else -26)} 520 {x+(8 if i%3 else -34)} {250+(i*67)%190}"/>'
    return egaku(b + "</g>", 9, wash=.95, grain=14, dark=.5, blur=3)


def words(ps, x=640, y=96, osu=205, main_y=622, naze=118, iru=190):
    k.put(ps, "上の文字", s.text([("オス", osu, "赤"), ("は", int(osu * .55), "白")]), x, y, "オスは")
    k.put(ps, "文字", s.text([("なぜ", naze, "白"), ("いる？", iru, "白")]), 640, main_y, "なぜいる？")
    return ps


def kigou(kinds, h):
    """♀・♂ の白い太い記号を横に並べる"""
    b = ""
    for i, c in enumerate(kinds):
        x = 70 + i * 150
        b += (f'<g transform="translate({x} 0)" fill="none" stroke="#fff" stroke-width="25" stroke-linecap="square"><circle cx="0" cy="{72 if c == "♀" else 128}" r="50"/>'
              + ('<path d="M0 134V210M-36 174H36"/>' if c == "♀" else '<path d="M36 92L74 40M36 30H80V76"/>') + "</g>")
    return fit(svg((0, 0, 70 + 150 * (len(kinds) - 1) + 100, 230), b, 900), h)


def plans():
    a = k.bg_layers(yuugure(), 60, 90)
    s.lit(a, "絵_ライオン", s.white(lion(262)), 590, 366, strength=1.2)
    k.put(a, "ラベル", s.text([("寝", 118, "黄"), ("てばかり", 86, "黄")]), 990, 168, "寝てばかり")
    words(a, x=350, y=100, osu=185, iru=176, naze=112, main_y=628)

    b = k.bg_layers(kiri(), 40, 70)
    s.lit(b, "絵_左", kigou("♀♀", 188), 300, 284)
    s.lit(b, "絵_右", kigou("♀♂", 188), 980, 284, (255, 225, 80))
    k.put(b, "比べの記号", s.text([("⇔", 120, "白")], tall=1), 640, 290)
    k.put(b, "名前_左", s.text([("メスだけ ", 58, "水色"), ("40匹", 88, "水色")]), 300, 456, "メスだけ 40匹")
    k.put(b, "名前_右", s.text([("オスあり ", 58, "黄"), ("20匹", 88, "黄")]), 980, 456, "オスあり 20匹")
    words(b, y=86, osu=166, main_y=632, iru=176, naze=112)

    c = k.bg_layers(numa(), 40, 80)
    for i, (im, n) in enumerate(((icon("lobster", 166), "ザリガニ"), (icon("lizard", 166), "トカゲ"), (own(rotifer(), 172), "ワムシ"), (icon("lion", 166), "ライオン"))):
        x = 170 + i * 313
        s.lit(c, "絵_" + n, s.white(im), x, 284, (255, 215, 60) if i == 3 else (255, 255, 255), strength=2.2 if i == 3 else 1)
        k.put(c, "名前_" + n, s.text([(n, 50, "白")]), x, 416, n)
        k.put(c, "ラベル_" + n, s.text([("オスあり" if i == 3 else "オスなし", 50, "黄" if i == 3 else "水色")]), x, 480, "オスあり" if i == 3 else "オスなし")
    words(c, y=84, osu=160, main_y=634, iru=172, naze=110)
    return [("案1_型4_寝てばかりのオス", k.corners(a, h=165)), ("案2_型1_メスだけとオスあり", k.corners(b, h=150)), ("案3_型3_オスなしで増える", k.corners(c, h=150))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "osuB")
