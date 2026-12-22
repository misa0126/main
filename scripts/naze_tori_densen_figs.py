"""鳥と電線の回の自作の下地と絵(スズメ・ワシ・電線・坂道・地面など)。
PYTHONPATH=. python scripts/naze_tori_densen_figs.py <区切り表> <選んだ画像フォルダ>
SVG で描いて、はじめから入っている Chromium で画像にし、「自作」の番号(検索ワード)の画像として置く。
下地は下地の枠(画面の横11〜89%・縦0〜71.8%)に入るので、X() Y() は画面の%で書ける。"""
import json, subprocess, sys, tempfile
from pathlib import Path

from material_collector.auto_images import numbered_keywords, safe_name

W, H = 1920, 993
X = lambda x: (x - 11) / 78 * W
Y = lambda y: y / 71.8 * H
YEL, RED, BLU = "#ffe27a", "#ff8082", "#80e6ff"


def line(x1, y1, x2, y2, c="#222", w=8, extra=""):
    return f'<line x1="{X(x1):.0f}" y1="{Y(y1):.0f}" x2="{X(x2):.0f}" y2="{Y(y2):.0f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def poly(pts, fill, extra=""):
    return f'<polygon points="{" ".join(f"{X(a):.0f},{Y(b):.0f}" for a, b in pts)}" fill="{fill}" {extra}/>'


def rect(x1, y1, x2, y2, fill, r=0, extra=""):
    return f'<rect x="{X(x1):.0f}" y="{Y(y1):.0f}" width="{X(x2)-X(x1):.0f}" height="{Y(y2)-Y(y1):.0f}" rx="{r}" fill="{fill}" {extra}/>'


def circ(x, y, r, fill, extra=""):
    return f'<circle cx="{X(x):.0f}" cy="{Y(y):.0f}" r="{r}" fill="{fill}" {extra}/>'


def sky(a="#1d3557", b="#4a6f94"):
    return f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#sky)"/>'


def put(sym, x, y, w, box, flip=False):
    """box=(幅,高さ) の絵を、足もとの真ん中が画面の(x,y)% に来るように横幅 w px で置く。"""
    s = w / box[0]
    f = f"translate({X(x):.1f},{Y(y):.1f}) scale({-s if flip else s:.4f},{s:.4f}) translate({-box[0]/2},{-box[1]})"
    return f'<g transform="{f}">{sym}</g>'


SP = (240, 220)
# 丸いスズメ(右向き)。legs=False なら足なし
def sparrow(legs=True, spread=22):
    a = 118
    leg = "".join(f'<path d="M{a+d} 178 V214 M{a+d-10} 217 H{a+d+12}" stroke="#d98a4b" stroke-width="7" stroke-linecap="round" fill="none"/>' for d in (-spread, spread)) if legs else ""
    return leg + '''<path d="M52 128 L2 150 L10 168 L66 158 Z" fill="#7a4a2b"/>
<ellipse cx="118" cy="124" rx="78" ry="62" fill="#f6e7cf"/>
<path d="M42 118 C48 70 96 58 130 70 C140 110 112 150 62 150 C48 144 41 132 42 118 Z" fill="#9a5f37"/>
<path d="M62 104 q26 14 58 0 M58 124 q24 12 48 0" stroke="#6b3f24" stroke-width="7" fill="none" stroke-linecap="round"/>
<circle cx="156" cy="66" r="50" fill="#fff6e6"/>
<path d="M107 60 C108 28 134 12 160 14 C188 16 206 36 206 58 C176 48 140 48 107 60 Z" fill="#8a4b2a"/>
<circle cx="150" cy="82" r="11" fill="#3a2a22"/>
<circle cx="180" cy="62" r="8" fill="#20160f"/><circle cx="183" cy="59" r="2.6" fill="#fff"/>
<path d="M203 64 L228 73 L203 82 Z" fill="#4a3a30"/>'''


EA = (900, 420)
# 翼を広げたオオワシ(正面)。白い肩・白い尾・黄色いくちばし
def eagle(droop=0):
    wing = '''<path d="M430 150 C330 70 180 60 14 128 C40 150 60 152 84 154 C80 176 104 182 128 180 C130 204 156 210 182 204 C190 230 222 236 250 226 C268 256 330 268 400 262 Z" fill="#4d382c"/>
<path d="M420 150 C350 104 270 92 196 104 C240 140 320 172 408 184 Z" fill="#f7f5f0"/>'''
    wing = f'<g transform="rotate({-droop} 430 165)">{wing}</g>'
    return f'''{wing}<g transform="translate(900,0) scale(-1,1)">{wing}</g>
<path d="M396 300 L372 392 L528 392 L504 300 Z" fill="#f7f5f0"/>
<path d="M418 346 v60 M482 346 v60" stroke="#f2b632" stroke-width="18" stroke-linecap="round"/><path d="M398 412 h40 M462 412 h40" stroke="#f2b632" stroke-width="14" stroke-linecap="round"/>
<ellipse cx="450" cy="232" rx="78" ry="118" fill="#5d4535"/>
<circle cx="450" cy="112" r="60" fill="#5d4535"/>
<path d="M412 88 q38 -26 76 0 q-10 -40 -38 -40 q-28 0 -38 40" fill="#f7f5f0"/>
<path d="M426 112 q24 -14 48 0 q2 34 -24 54 q-26 -20 -24 -54 Z" fill="#ffc83d"/>
<circle cx="421" cy="104" r="8" fill="#1a1210"/><circle cx="479" cy="104" r="8" fill="#1a1210"/>'''


def person(hat="#ffcf33", body="#f4f4f4"):
    """座っている作業員(左向き・顔なし)。150x190"""
    return f'''<path d="M88 176 L44 176 L44 188" stroke="{body}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M92 90 V170" stroke="{body}" stroke-width="46" stroke-linecap="round"/><path d="M86 106 L30 112" stroke="{body}" stroke-width="22" stroke-linecap="round"/>
<circle cx="90" cy="42" r="32" fill="#ffe2c4"/><path d="M52 38 a38 36 0 0 1 76 0 Z" fill="{hat}"/><path d="M44 38 h62" stroke="{hat}" stroke-width="9" stroke-linecap="round"/>'''


def insulator(x, y1, y2, n=4):
    out = line(x, y1, x, y2, "#8a8f96", 10)
    for i in range(n):
        yy = y1 + (y2 - y1) * (i + .5) / n
        out += f'<ellipse cx="{X(x):.0f}" cy="{Y(yy):.0f}" rx="26" ry="9" fill="#e9eef2"/>'
    return out


def ground(y, c="#6b5238", top="#7fa65a"):
    return rect(10, y, 90, 73, c) + rect(10, y, 90, y + 1.2, top)


def gradient_ground(y, x0):
    """x0 から輪のように電圧が下がっていく地面(赤→青)。"""
    out = f'<clipPath id="g"><rect x="0" y="{Y(y):.0f}" width="{W}" height="{H}"/></clipPath><rect x="0" y="{Y(y):.0f}" width="{W}" height="{H}" fill="#2d5a7c"/><g clip-path="url(#g)">'
    cols = ["#33688c", "#3f7a94", "#6b7f86", "#977a6c", "#b9705a", "#d5604f", "#ee4d48"]
    for i, c in enumerate(cols):
        r = 1400 * (1 - i / len(cols)) ** 1.15
        out += f'<circle cx="{X(x0):.0f}" cy="{Y(y):.0f}" r="{r:.0f}" fill="{c}" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>'
    return out + "</g>" + line(10, y, 90, y, "#e8e2d2", 6)


def pole(x, top, bottom, w=34):
    return rect(x, top, x, bottom, "none") + f'<rect x="{X(x)-w/2:.0f}" y="{Y(top):.0f}" width="{w}" height="{Y(bottom)-Y(top):.0f}" fill="#a9adb0"/><rect x="{X(x)-w/2:.0f}" y="{Y(top):.0f}" width="{w*0.35:.0f}" height="{Y(bottom)-Y(top):.0f}" fill="#c9cdd0"/>'


def tower(x, top, bottom, half, arms, c="#c3cad1"):
    """鉄塔。half = 足もとの半分の幅(%)、arms = [(高さ, 左の長さ, 右の長さ)]"""
    out = line(x - .9, top, x - half, bottom, c, 11) + line(x + .9, top, x + half, bottom, c, 11)
    n, prev = 7, None
    for i in range(n + 1):
        t = i / n
        yy, h = top + (bottom - top) * t, .9 + (half - .9) * t
        out += line(x - h, yy, x + h, yy, c, 6)
        if prev:
            out += line(x - prev[1], prev[0], x + h, yy, c, 5) + line(x + prev[1], prev[0], x - h, yy, c, 5)
        prev = (yy, h)
    for yy, l, r in arms:
        out += line(x - l, yy, x + r, yy, c, 13) + line(x, yy - 3.4, x + r, yy, c, 6) + line(x, yy - 3.4, x - l, yy, c, 6)
    return out


def heli(x, y, s=1.0):
    """左向きのヘリ。(x,y) は機体の真ん中"""
    return f'''<g transform="translate({X(x):.0f},{Y(y):.0f}) scale({s})">
<path d="M90 -30 L390 -52 L392 -28 L110 40 Z" fill="#d9574f"/><path d="M372 -110 L410 -110 L396 -20 L374 -20 Z" fill="#b9423c"/>
<ellipse cx="0" cy="0" rx="170" ry="92" fill="#ec6a5f"/><path d="M-168 -8 C-160 -66 -90 -92 -30 -90 L-20 4 L-166 12 Z" fill="#bfe9f7"/>
<rect x="4" y="-56" width="70" height="66" rx="10" fill="#bfe9f7"/><rect x="-8" y="-128" width="16" height="44" fill="#555"/>
<rect x="-300" y="-136" width="600" height="12" rx="6" fill="#e8e8e8"/>
<path d="M-70 84 L-80 132 M70 84 L80 132 M-150 132 H150" stroke="#e2e2e2" stroke-width="13" stroke-linecap="round" fill="none"/></g>'''


def tree(x, top, bottom, s=1.0):
    return f'<rect x="{X(x)-24:.0f}" y="{Y(top)+120:.0f}" width="48" height="{Y(bottom)-Y(top)-120:.0f}" fill="#7a5433"/>' + "".join(
        f'<circle cx="{X(x)+dx*s:.0f}" cy="{Y(top)+dy*s:.0f}" r="{r*s:.0f}" fill="{c}"/>' for dx, dy, r, c in [(-90, 140, 80, "#3f7d45"), (90, 140, 80, "#3f7d45"), (0, 160, 96, "#377040"), (0, 74, 78, "#4f9455")]) + f'<path d="M{X(x):.0f} {Y(top)+150*s:.0f} V{Y(top)-20:.0f}" stroke="#7a5433" stroke-width="12" stroke-linecap="round"/>'


def bolt(x1, y1, x2, y2, w=16):
    h = y2 - y1
    pts = [(x1 + 3, y1), (x1 - 2.6, y1 + h * .52), (x1 + .2, y1 + h * .52), (x2, y2), (x1 + 4.4, y1 + h * .40), (x1 + 1.6, y1 + h * .40), (x1 + 6.4, y1)]
    d = " ".join(f"{X(a):.0f},{Y(b):.0f}" for a, b in pts)
    return f'<polygon points="{d}" fill="#ffe96b" stroke="#fff3a8" stroke-opacity=".35" stroke-width="{w * 2}" stroke-linejoin="round" paint-order="stroke"/>'


# ---- 下地 ----
def f_grid():
    o = sky() + ground(56)
    # 発電所
    o += rect(14.5, 42, 24, 56, "#b8bfc7") + poly([(20.5, 42), (21.3, 29), (24.2, 29), (25, 42)], "#d5dade") + "".join(rect(15.5 + i * 2.6, 46, 17 + i * 2.6, 49, "#ffe27a") for i in range(3))
    o += circ(23, 26, 30, "#e6ebef", 'opacity=".6"') + circ(24.6, 23.5, 38, "#e6ebef", 'opacity=".45"')
    # 電線
    for dy in (0, 6):
        o += f'<path d="M{X(24.5):.0f} {Y(42+dy/3):.0f} Q{X(29):.0f} {Y(38+dy):.0f} {X(34.5):.0f} {Y(22.5+dy):.0f} M{X(43.5):.0f} {Y(22.5+dy):.0f} Q{X(49):.0f} {Y(38+dy):.0f} {X(54):.0f} {Y(42):.0f}" fill="none" stroke="#ffe27a" stroke-width="6"/>'
    o += tower(39, 16, 56, 3.6, [(22, 4.5, 4.5), (28, 4.5, 4.5)])
    # 変電所
    o += rect(53, 46, 61, 56, "#9aa3ab", 6) + "".join(insulator(54.5 + i * 2.5, 39.5, 46, 3) for i in range(3))
    o += f'<path d="M{X(59.5):.0f} {Y(40):.0f} Q{X(63):.0f} {Y(34):.0f} {X(66):.0f} {Y(25):.0f} M{X(72):.0f} {Y(25):.0f} Q{X(74):.0f} {Y(38):.0f} {X(76):.0f} {Y(43):.0f}" fill="none" stroke="#ffe27a" stroke-width="6"/>'
    o += pole(69, 22, 56, 30) + rect(65.5, 25, 72.5, 26.4, "#8d9296") + rect(69.8, 30, 72.2, 37, "#b5babd", 10)
    # 家
    o += rect(73.4, 46, 79.4, 56, "#f1e4cf") + poly([(72.4, 46.5), (76.4, 38.5), (80.4, 46.5)], "#b5533f") + rect(75.2, 48.5, 77.6, 52, "#ffe27a")
    return o


def f_slope():
    o = sky("#26384a", "#4a6276")
    o += rect(14, 46, 47.5, 52, "#9a7650") + rect(14, 46, 47.5, 47, "#b48c61") + f'<ellipse cx="{X(31):.0f}" cy="{Y(45.6):.0f}" rx="230" ry="17" fill="#6fd2f5"/>'
    o += poly([(54, 18), (59, 18), (80, 55), (83, 55), (83, 60), (54, 60)], "#9a7650")
    o += f'<path d="M{X(54.6):.0f} {Y(17.2):.0f} L{X(59.2):.0f} {Y(17.2):.0f} L{X(80):.0f} {Y(54):.0f} L{X(82.6):.0f} {Y(54):.0f}" fill="none" stroke="#6fd2f5" stroke-width="26" stroke-linejoin="round" stroke-linecap="round"/>'
    return o


def f_mesa():
    o = sky("#2c4a72", "#86a6c4") + poly([(10, 60), (22, 55), (28, 27), (30, 24), (66, 24), (68, 27), (74, 55), (90, 60), (90, 73), (10, 73)], "#8a6646")
    o += poly([(28, 27), (30, 24), (66, 24), (68, 27)], "#8fb565")
    o += f'<ellipse cx="{X(48):.0f}" cy="{Y(25.6):.0f}" rx="330" ry="17" fill="#6fd2f5"/>'
    for i in range(5):
        o += f'<path d="M{X(26-i*.7):.0f} {Y(33+i*5):.0f} H{X(70+i*.7):.0f}" stroke="#755338" stroke-width="7" opacity=".55"/>'
    return o


def f_battery():
    o = sky("#22303f", "#3d5266")
    for cx, both in ((31, True), (67, False)):
        o += rect(cx - 8, 46, cx + 7, 54, "#2f3a46", 14) + rect(cx + 2, 46, cx + 7, 54, "#d9a441", 14) + rect(cx + 7, 48.4, cx + 8, 51.6, "#cfd4d8")
        o += f'<text x="{X(cx-6):.0f}" y="{Y(51.6):.0f}" font-size="52" font-weight="900" fill="#fff" font-family="sans-serif">−</text><text x="{X(cx+3.6):.0f}" y="{Y(51.6):.0f}" font-size="52" font-weight="900" fill="#fff" font-family="sans-serif">＋</text>'
        w = lambda d: f'<path d="{d}" fill="none" stroke="#e8e2d2" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>'
        o += w(f"M{X(cx-8):.0f} {Y(50):.0f} H{X(cx-11):.0f} V{Y(33):.0f} H{X(cx-1):.0f}")
        if both:
            o += w(f"M{X(cx+8):.0f} {Y(50):.0f} H{X(cx+11):.0f} V{Y(33):.0f} H{X(cx+1):.0f}")
            o += circ(cx, 20, 190, "#ffe27a", 'opacity=".22"') + circ(cx, 20, 140, "#ffe27a", 'opacity=".3"')
        else:
            o += w(f"M{X(cx+1):.0f} {Y(33):.0f} H{X(cx+11):.0f} V{Y(39):.0f}")
        o += circ(cx, 20, 88, "#fff2a8" if both else "#8d98a2") + rect(cx - 1.7, 25.5, cx + 1.7, 34, "#aeb5bb", 8)
        o += f'<path d="M{X(cx)-22:.0f} {Y(25):.0f} L{X(cx)-26:.0f} {Y(19):.0f} l17 14 l9 -14 l9 14 l17 -14 L{X(cx)+22:.0f} {Y(25):.0f}" fill="none" stroke="{"#e58a1f" if both else "#5a636b"}" stroke-width="6"/>'
    return o


def cable(y, w=44, c="#ffd257"):
    return line(8, y, 92, y, "#3a2f12", w + 10) + line(8, y, 92, y, c, w) + line(8, y - .7, 92, y - .7, "#fff0b0", w * .22)


def f_feet():
    return sky("#31577f", "#8fb4d2") + cable(51.5) + put(sparrow(spread=44), 49.5, 50.8, 640, SP)


def pole_front(xs, y=24, mid=50):
    o = pole(mid, y - 4, 73, 58) + rect(xs[0] - 3, y, xs[-1] + 3, y + 2.6, "#8d9296", 6)
    for x in xs:
        o += insulator(x, y - 3.4, y, 2) + circ(x, y - 4.2, 19, "#3a2f12") + circ(x, y - 4.2, 14, "#ffd257")
    return o


def f_pole3():
    return sky() + pole_front((31.5, 44, 68.5), 40)


def f_eagle2():
    return sky("#2b2a4a", "#6b5570") + pole_front((31.5, 44, 68.5), 40) + put(eagle(32), 50, 40.4, 1080, EA) + "".join(circ(x, 35.8, 60, "#ff5a4f", 'opacity=".45"') + circ(x, 35.8, 17, "#ffd257") for x in (31.5, 68.5))


def f_tower():
    o = sky("#2b2a4a", "#6b5570") + ground(56) + tower(42, 3, 57, 7, [(9, 0, 25), (28, 10, 14)])
    o += insulator(66, 9, 18, 5) + f'<path d="M{X(66):.0f} {Y(18.6):.0f} Q{X(78):.0f} {Y(23):.0f} {X(91):.0f} {Y(17):.0f}" fill="none" stroke="#ffd257" stroke-width="13"/>'
    return o + put(eagle(9), 51.5, 28, 760, EA) + circ(66, 18.8, 58, "#ff5a4f", 'opacity=".45"') + circ(66, 18.8, 14, "#ffd257")


def f_space():
    o = sky()
    for xs in ((22, 36), (54, 78)):
        m = sum(xs) / 2
        o += pole(m, 34, 73, 40) + rect(xs[0] - 1.5, 38, xs[1] + 1.5, 40.4, "#8d9296", 6)
        for x in xs:
            o += insulator(x, 34.6, 38, 2) + circ(x, 33.6, 18, "#3a2f12") + circ(x, 33.6, 13, "#ffd257")
        o += put(eagle(), m, 38.4, 372, EA)
    return o + "".join(circ(x, 33, 42, "#ff5a4f", 'opacity=".5"') for x in (22, 36))


def f_wire_sky():
    return sky("#3f78ad", "#b4d5ea") + poly([(10, 67), (24, 62), (40, 66), (58, 61), (74, 66), (90, 62), (90, 73), (10, 73)], "#5f8b63") + cable(14.8, 16)


def f_wire_ground():
    return sky("#33567c", "#8fb0c9") + ground(58.5) + cable(24, 18)


def f_heli(tr=False):
    o = sky("#3a6f9f", "#a9cde4") + ground(62, "#5c7a4a", "#6f9656")
    o += line(20, 23, 33, 20, "#8d9296", 16) + insulator(33, 21, 32, 5) + circ(33, 34, 24, "#3a2f12") + circ(33, 34, 18, "#ffd257")
    if tr:
        o += tree(62, 45.6, 62.5, .55)
    return o + line(53, 43.4, 64, 43.4, "#e2e2e2", 12) + heli(66, 33.5, .95) + put(person(), 55, 43.6, 120, (150, 190))


def f_bolt():
    return sky("#1a1d38", "#3d4568") + gradient_ground(37, 27) + bolt(30, 0, 27, 37, 18)


def f_shovel():
    o = sky("#4a6078", "#93a9b8") + cable(9.5, 14) + gradient_ground(42, 27)
    o += rect(20, 37.5, 31, 41.8, "#3a3f45", 26) + rect(21.5, 28, 29.5, 37.5, "#f0a92e", 12) + rect(26, 29.5, 29, 34, "#bfe9f7", 6)
    o += f'<path d="M{X(29):.0f} {Y(33):.0f} L{X(33):.0f} {Y(11):.0f} L{X(37.5):.0f} {Y(20):.0f}" fill="none" stroke="#f0a92e" stroke-width="32" stroke-linejoin="round" stroke-linecap="round"/>' + poly([(35.6, 20), (39.6, 20), (39.2, 26), (36.4, 25.5)], "#5a5f66")
    return o + circ(33, 10, 66, "#ff5a4f", 'opacity=".45"')


def f_downed():
    o = sky("#2e3b52", "#66788f") + gradient_ground(42, 24) + pole(18.5, 8, 42, 34) + rect(14.5, 11, 22.5, 12.6, "#8d9296")
    o += f'<path d="M{X(21.5):.0f} {Y(10.8):.0f} Q{X(23):.0f} {Y(30):.0f} {X(24):.0f} {Y(42):.0f}" fill="none" stroke="#ffd257" stroke-width="13" stroke-linecap="round"/>'
    return o + circ(24, 42, 52, "#ffe96b", 'opacity=".55"')


def f_washer():
    o = rect(10, 0, 90, 56, "#5c7383") + rect(10, 52, 90, 73, "#6b5238") + rect(10, 50, 90, 52.4, "#b99b74")
    o += rect(28, 14, 46, 50, "#eef2f4", 18) + rect(28, 14, 46, 20.5, "#d3dbe0", 18) + circ(31.5, 17.2, 14, "#8a97a0") + rect(37, 16, 44, 18.5, "#8a97a0", 8)
    o += circ(37, 35, 150, "#aab6be") + circ(37, 35, 122, "#33566b") + f'<path d="M{X(37)-118:.0f} {Y(37):.0f} q60 -34 118 0 t118 0 a122 122 0 0 1 -236 0" fill="#7fd6f2"/>'
    o += rect(67.6, 26, 72.4, 36, "#f7f5ee", 14) + f'<path d="M{X(69.2):.0f} {Y(28):.0f} v30 M{X(70.8):.0f} {Y(28):.0f} v30" stroke="#444" stroke-width="9"/>' + circ(70, 33.6, 13, "#3fae5a")
    o += f'<path d="M{X(46):.0f} {Y(24):.0f} C{X(54):.0f} {Y(24):.0f} {X(58):.0f} {Y(34):.0f} {X(70):.0f} {Y(33.6):.0f}" fill="none" stroke="#3fcf66" stroke-width="13" stroke-linecap="round"/>'
    o += line(70, 36, 70, 61, "#3fcf66", 9, 'stroke-dasharray="4 20"') + line(70, 54, 70, 66, "#d9dde0", 18)
    return o


def hanger():
    return (420, 210), '<path d="M210 74 V58 C250 50 244 8 208 12 C190 14 184 28 188 40" fill="none" stroke="#dfe6ec" stroke-width="15" stroke-linecap="round"/><path d="M210 74 L398 176 Q408 196 386 196 H34 Q12 196 22 176 Z" fill="none" stroke="#dfe6ec" stroke-width="15" stroke-linejoin="round"/>'


def cable_icon():
    return (700, 420), '''<path d="M60 150 H430 V290 H60 Z" fill="#2f3a46"/><ellipse cx="60" cy="220" rx="26" ry="70" fill="#26303a"/><rect x="60" y="164" width="370" height="24" fill="#566675"/>
<ellipse cx="430" cy="220" rx="26" ry="70" fill="#43515f"/><path d="M430 180 H640 V260 H430 Z" fill="#e59a4a"/><rect x="430" y="188" width="210" height="14" fill="#ffd29a"/><ellipse cx="640" cy="220" rx="15" ry="40" fill="#ffbe78"/><ellipse cx="430" cy="220" rx="15" ry="40" fill="#e59a4a"/>'''


FIGS = {
    "下地 電気の通り道 自作": f_grid, "下地 平らな床と坂道 自作": f_slope, "下地 高い山の上の平ら 自作": f_mesa,
    "下地 乾電池と豆電球 自作": f_battery, "下地 電線をつかむスズメ 自作": f_feet, "下地 電柱の3本の線 自作": f_pole3,
    "下地 2本の線に触れるワシ 自作": f_eagle2, "下地 鉄塔と電線とワシ 自作": f_tower, "下地 線の間のせまさと広さ 自作": f_space,
    "下地 空と1本の電線 自作": f_wire_sky, "下地 地面と電線 自作": f_wire_ground, "下地 送電線の横のヘリ 自作": f_heli,
    "下地 ヘリと木の枝 自作": lambda: f_heli(True), "下地 雷が落ちた地面 自作": f_bolt, "下地 電線に触れたショベルカー 自作": f_shovel,
    "下地 切れた電線と地面 自作": f_downed, "下地 洗濯機とアース線 自作": f_washer,
}

if __name__ == "__main__":
    table, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for r in numbered_keywords(table.read_text(encoding="utf-8")):
        ja = r["ja"]
        if "自作" not in ja:
            continue
        if ja in FIGS:
            size, body, ext = (W, H), FIGS[ja](), "jpg"
        else:
            size, body = (SP, sparrow()) if "スズメ" in ja else (EA, eagle()) if "ワシ" in ja else hanger() if "ハンガー" in ja else cable_icon()
            ext = "png"
        k = 1 if ext == "jpg" else 900 / max(size)
        for old in out.glob(f"{r['no']:03d}_*"):
            old.unlink()
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{size[0]*k:.0f}" height="{size[1]*k:.0f}" viewBox="0 0 {size[0]} {size[1]}">{body}</svg>'
        jobs.append({"svg": svg, "w": round(size[0] * k), "h": round(size[1] * k), "path": str(out.resolve() / f"{r['no']:03d}_{safe_name(ja)}.{ext}"), "jpg": ext == "jpg"})
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "j.json").write_text(json.dumps(jobs), encoding="utf-8")
        (Path(d) / "r.js").write_text('''const {chromium}=require('playwright');const jobs=JSON.parse(require('fs').readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();const p=await b.newPage();for(const j of jobs){await p.setViewportSize({width:j.w,height:j.h});
await p.setContent('<style>*{margin:0}svg{display:block}</style>'+j.svg);await p.screenshot(j.jpg?{path:j.path,type:'jpeg',quality:95}:{path:j.path,omitBackground:true});}await b.close();})();''', encoding="utf-8")
        subprocess.run(["node", str(Path(d) / "r.js"), str(Path(d) / "j.json")], check=True)
    print(len(jobs), "枚の自作の絵")
