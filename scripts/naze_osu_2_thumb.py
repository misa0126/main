"""オスの回(台帳ニッチ版 No.1)のサムネの作り直し。チャンネルのアイコンに合わせた色と字(material_collector/thumb_sekai.py)。
文字・型・話は scripts/naze_osu_thumb.py と同じ。案1 型4 / 案2 型1 / 案3 型3
PYTHONPATH=. python scripts/naze_osu_2_thumb.py <出力フォルダ> <fluent-emoji-flat の icons.json>"""
from __future__ import annotations

import sys

from material_collector import thumb_kata as k, thumb_sekai as s
from scripts.naze_osu_figs import crowd, rotifer
from scripts.naze_osu_thumb import CORE, MAIN, TOP, ICONS, lion, own
from scripts.tako_shinzou_thumb import fit, svg


def words(ps, x=640, y=84, size=165, main=195, main_y=622, **c):
    k.put(ps, "上の文字", s.text(TOP, size, hot=CORE, **c), x, y, TOP)
    k.put(ps, "文字", s.text(MAIN, main, **c), 640, main_y, MAIN)
    return ps


def art(ps, name, im, cx, cy):
    ps.append((name, im, int(cx - im.width / 2), int(cy - im.height / 2), ""))


def icon(n, h):
    return fit(svg((0, 0, 32, 32), ICONS[n]["body"], 900), h)


def plans():
    # 案1: 眠るライオンのまわりを、アイコンの輪が回る
    a = k.bg_layers(s.bg())
    back, front, _ = s.ring(505, 128, tilt=-9, width=13, ball=27, ball_at=-32, edge=s.TEAL)
    art(a, "手前の輪_うしろ", back, 610, 350)
    art(a, "絵_ライオン", lion(272), 600, 352)
    art(a, "手前の輪", front, 610, 350)
    k.put(a, "ラベル", s.text("寝てばかり", 84), 985, 138, "寝てばかり")
    words(a, x=430, main=182)

    # 案2: 白い紙に、メスだけ(青緑)とオスあり(オレンジまじり)
    on = dict(color=s.DEEP, edge=s.CREAM)
    b = k.bg_layers(s.bg(s.CREAM, seed=4))
    # 命の輪(うすく)
    big, big2, _ = s.ring(600, 215, tilt=-8, width=7, color="#EBC9A6", ball=20, ball_at=-28)
    art(b, "手前の輪_うしろ", big, 640, 318); art(b, "手前の輪", big2, 640, 318)
    T = "#1D7F90"
    art(b, "絵_左", own(crowd([T] * 40, 8), 272), 330, 312)
    art(b, "絵_右", own(crowd([T, s.ORANGE] * 10, 4), 272), 950, 312)
    k.put(b, "比べの記号", s.text("⇔", 110, **on), 705, 312)
    k.put(b, "名前_左", s.text("メスだけ 40匹", 68, **on), 330, 500, "メスだけ 40匹")
    k.put(b, "名前_右", s.text("オスあり 20匹", 68, hot="オスあり 20匹", hot_color="#D2661A", edge=s.CREAM), 950, 500, "オスあり 20匹")
    words(b, size=150, y=78, main=180, main_y=630, hot_color="#D2661A", **on)

    # 案3: アイコンと同じ丸の中に並べる。答えだけオレンジの丸
    c = k.bg_layers(s.bg(s.DEEP, '<g fill="none" stroke="#1C6474" stroke-width="3">' + "".join(f'<ellipse cx="640" cy="300" rx="{r}" ry="{r*.42:.0f}" transform="rotate(-10 640 300)"/>' for r in (420, 560, 700, 840)) + "</g>", 6))
    for i, (im, n) in enumerate(((icon("lobster", 150), "ザリガニ"), (icon("lizard", 150), "トカゲ"), (own(rotifer(), 158), "ワムシ"))):
        x = 170 + i * 258
        art(c, "丸", s.disc(214, s.CREAM), x, 268)
        art(c, "絵_" + n, im, x, 268)
        k.put(c, "名前_" + n, s.text(n, 50), x, 408, n)
    art(c, "丸", s.disc(262, s.ORANGE, s.CREAM), 1085, 282)
    art(c, "絵_ライオン", icon("lion", 178), 1085, 282)
    k.put(c, "名前_答え", s.text("オスあり", 62, hot="オスあり"), 1085, 456, "オスあり")
    k.put(c, "ラベル", s.text("オスなしで増える", 66), 428, 482, "オスなしで増える")
    words(c, size=145, y=76, main=180, main_y=630)
    return [("案1_型4_寝てばかりのオス", k.corners(a)), ("案2_型1_メスだけとオスあり", k.corners(b, "上", 155)), ("案3_型3_オスなしで増える", k.corners(c))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "sekai")
