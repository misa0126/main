"""企画台帳 No.1〜7 のサムネの背景。その回の話に合わせて1枚ずつ描いた(ユーザーの希望。2026年12月22日「7本とも描き直す」)。
どれも SVG の平らな絵を thumb_haikei.egaku に渡して、絵の具のむらとざらつきを付ける。

次の回では、同じ背景を使い回さず、その回の話に合う物を新しく描く。描き方の手本として使う。
"""
from __future__ import annotations

import math

import numpy as np
from PIL import Image

from material_collector.thumb_haikei import H, W, egaku, finish, noise


# ---------- 描く部品 ----------
def lin(i, *stops, horizontal=False):
    x, y = (1, 0) if horizontal else (0, 1)
    n = len(stops) - 1
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x}" y2="{y}">' + "".join(f'<stop offset="{j / n:.2f}" stop-color="{c}"/>' for j, c in enumerate(stops)) + "</linearGradient>"


def rad(i, *stops, cx=.5, cy=.5, r=.6):
    n = len(stops) - 1
    return (f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">' + "".join(
        f'<stop offset="{j / n:.2f}" stop-color="{c[0]}" stop-opacity="{c[1]}"/>' if isinstance(c, tuple) else f'<stop offset="{j / n:.2f}" stop-color="{c}"/>'
        for j, c in enumerate(stops)) + "</radialGradient>")


def rect(x, y, w, h, fill, more=""):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{fill}" {more}/>'


def circ(x, y, r, fill, more=""):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{fill}" {more}/>'


def path(d, fill="none", more=""):
    return f'<path d="{d}" fill="{fill}" {more}/>'


def base(defs, fill="url(#b)"):
    return f"<defs>{defs}</defs>" + rect(0, 0, W, H, fill)


def ridge(rnd, y, amp, fill, n=9, more=""):
    """なだらかな丘・山"""
    ys = [y - amp * rnd.random() for _ in range(n + 1)]
    d, s = f"M0 {H}L0 {ys[0]:.0f}", W / n
    for i in range(n):
        d += f"C{s * (i + .5):.0f} {ys[i]:.0f} {s * (i + .5):.0f} {ys[i + 1]:.0f} {s * (i + 1):.0f} {ys[i + 1]:.0f}"
    return path(d + f"L{W} {H}Z", fill, more)


def acacia(x, y, h, col):
    """サバンナの平たい木"""
    s = path(f"M{x - h * .03} {y}C{x} {y - h * .4} {x - h * .02} {y - h * .5} {x - h * .28} {y - h * .78}M{x} {y - h * .42}C{x + h * .05} {y - h * .6} {x + h * .15} {y - h * .66} {x + h * .3} {y - h * .8}M{x} {y - h * .45}L{x + h * .02} {y - h * .85}",
             more=f'stroke="{col}" stroke-width="{h * .055:.1f}" stroke-linecap="round"')
    for dx, dy, rx, ry in ((-.3, .8, .34, .075), (.3, .83, .36, .08), (0, .92, .42, .085), (-.1, .87, .5, .06)):
        s += f'<ellipse cx="{x + h * dx:.0f}" cy="{y - h * dy:.0f}" rx="{h * rx:.0f}" ry="{h * ry:.0f}" fill="{col}"/>'
    return s


def grass(rnd, y, col, n=260, h=40):
    d = ""
    for _ in range(n):
        x, q = rnd.uniform(0, W), rnd.uniform(.4, 1) * h
        d += f"M{x:.0f} {y + 6}q{rnd.uniform(-5, 5):.0f} {-q * .6:.0f} {rnd.uniform(-14, 14):.0f} {-q:.0f}"
    return path(d, more=f'stroke="{col}" stroke-width="3" stroke-linecap="round"')


def cloud(x, y, w, fill="#fff", op=.8):
    return f'<g opacity="{op}">' + "".join(circ(x + w * a, y - w * b, w * r, fill) for a, b, r in ((-.32, 0, .13), (-.14, .08, .19), (.1, .1, .22), (.32, .01, .14))) + \
        rect(x - w * .33, y - w * .02, w * .66, w * .15, fill, f'rx="{w * .07:.0f}"') + "</g>"


def stars(rnd, n, bottom):
    return "".join(circ(rnd.uniform(0, W), rnd.uniform(0, bottom), rnd.uniform(.8, 2.4), "#FFF6D8", f'opacity="{rnd.uniform(.35, .95):.2f}"') for _ in range(n))


def town(rnd, y, hmin, hmax, fill, lit="", wmin=50, wmax=120):
    s, x = "", -10
    while x < W:
        w, h = rnd.uniform(wmin, wmax), rnd.uniform(hmin, hmax)
        s += rect(x, y - h, w + 1, H - y + h, fill)
        if rnd.random() < .45:
            s += path(f"M{x - 5:.0f} {y - h:.0f}L{x + w / 2:.0f} {y - h - 26:.0f}L{x + w + 5:.0f} {y - h:.0f}Z", fill)
        if lit:
            for wx in np.arange(x + 12, x + w - 16, 24):
                for wy in np.arange(y - h + 14, y - 8, 30):
                    if rnd.random() < .4:
                        s += rect(wx, wy, 11, 15, lit, 'opacity=".8"')
        x += w
    return s


# ---------- No.1 白目 ----------
def jungle():
    """案1: 森の葉のあいだから光がさす(チンパンジーのすむ森)"""
    rnd = np.random.default_rng(3)
    s = base(rad("b", "#D9F29A", "#6FB25A", "#1E5B3C", "#08291F", cy=.4, r=.7))
    for x in (150, 330, 960, 1120):
        s += path(f"M{x - 16} 0L{x + 16} 0L{x + 28} 720L{x - 28} 720Z", "#0E3B2B", 'opacity=".45"')
    for k, (col, line, n, reach) in enumerate((("#17553A", "#0C3626", 46, 1.05), ("#1F7146", "#0F452D", 40, .92), ("#0C3A2A", "#061F18", 34, .72))):
        for i in range(n):                                # ふちから内側へ向く大きな葉
            a = 2 * math.pi * (i + rnd.random()) / n
            x, y = 640 + 760 * math.cos(a), 360 + 450 * math.sin(a)
            L = rnd.uniform(190, 290) * reach
            r = math.degrees(a) + 180 + rnd.uniform(-38, 38)
            s += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})">' + path(f"M0 0C{L * .3:.0f} {-L * .24:.0f} {L * .75:.0f} {-L * .16:.0f} {L:.0f} 0C{L * .75:.0f} {L * .16:.0f} {L * .3:.0f} {L * .24:.0f} 0 0Z", col, f'stroke="{line}" stroke-width="3"') + \
                path(f"M0 0H{L * .92:.0f}", more=f'stroke="{line}" stroke-width="4"') + "</g>"
    return egaku(s, 3, dark=.3)


def takibi():
    """案2: 夜のたき火(昔の人が顔を見合わせた夜)"""
    rnd = np.random.default_rng(5)
    s = base(lin("b", "#0B1030", "#26204F", "#6B2F3C", "#A84E22") + rad("g", ("#FFC55A", .95), ("#F0772A", .5), ("#C23A1E", 0), cx=.5, cy=1, r=.62))
    s += stars(rnd, 150, 330) + ridge(rnd, 520, 90, "#1B1634")
    for x, h in ((60, 420), (165, 330), (255, 260), (1030, 270), (1120, 350), (1230, 430)):
        s += "".join(path(f"M{x - h * w:.0f} {560 - h * a:.0f}L{x} {560 - h * b:.0f}L{x + h * w:.0f} {560 - h * a:.0f}Z", "#110E26") for a, b, w in ((0, .55, .2), (.28, .8, .16), (.55, 1, .11)))
    s += rect(0, 555, W, 165, "#2A1520") + rect(0, 0, W, H, "url(#g)")
    for q, col in ((1, "#E4501E"), (.72, "#FF9A2E"), (.42, "#FFE07A")):
        s += path(f"M{640 - 190 * q:.0f} 720C{640 - 230 * q:.0f} {720 - 150 * q:.0f} {640 - 110 * q:.0f} {720 - 160 * q:.0f} {640 - 90 * q:.0f} {720 - 270 * q:.0f}C{640 - 30 * q:.0f} {720 - 210 * q:.0f} {640 - 20 * q:.0f} {720 - 260 * q:.0f} {640 + 10 * q:.0f} {720 - 330 * q:.0f}C{640 + 60 * q:.0f} {720 - 230 * q:.0f} {640 + 90 * q:.0f} {720 - 220 * q:.0f} {640 + 110 * q:.0f} {720 - 250 * q:.0f}C{640 + 140 * q:.0f} {720 - 140 * q:.0f} {640 + 220 * q:.0f} {720 - 130 * q:.0f} {640 + 190 * q:.0f} 720Z", col, 'opacity=".85"')
    for _ in range(60):
        s += circ(640 + rnd.normal(0, 260), rnd.uniform(60, 600), rnd.uniform(1.5, 4.5), "#FFB84A", f'opacity="{rnd.uniform(.4, .95):.2f}"')
    return egaku(s, 5, dark=.3)


def savanna_yuu():
    """案3: 夕日のサバンナ(人間が森を出て暮らした草原)"""
    rnd = np.random.default_rng(8)
    s = base(lin("b", "#4B1F5C", "#C4455A", "#FF9247", "#FFD36B"))
    s += circ(640, 400, 210, "#FFE9A0", 'opacity=".35"') + circ(640, 400, 150, "#FFE58A", 'opacity=".9"')
    s += ridge(rnd, 470, 50, "#9A4152") + ridge(rnd, 515, 30, "#6E2C46")
    s += acacia(120, 540, 330, "#34162F") + acacia(1165, 545, 360, "#34162F") + acacia(900, 512, 110, "#5A2340") + acacia(400, 512, 90, "#5A2340")
    s += rect(0, 535, W, 185, "#34162F") + grass(rnd, 540, "#34162F")
    return egaku(s, 8, dark=.25)


# ---------- No.2 キリンの首 ----------
def savanna_hiru():
    """案1: 昼の草原とアカシア"""
    rnd = np.random.default_rng(2)
    s = base(lin("b", "#1F7FC4", "#7CC4E8", "#E6F1D2", "#F2DF9A"))
    s += cloud(250, 130, 300) + cloud(1010, 110, 330) + cloud(660, 215, 200, op=.6)
    s += ridge(rnd, 440, 90, "#8FB0A8") + ridge(rnd, 470, 40, "#B9A85A")
    s += acacia(560, 478, 120, "#5F7A35") + acacia(790, 476, 100, "#5F7A35") + acacia(60, 500, 270, "#3F6B2E") + acacia(1245, 505, 300, "#3F6B2E")
    s += rect(0, 470, W, 250, "#D8A93E") + ridge(rnd, 560, 40, "#C08B2C") + grass(rnd, 480, "#C99A34", 220, 34) + grass(rnd, 575, "#8F651D", 240, 46)
    return egaku(s, 2, dark=.3)


def kirin_moyou():
    """案2: キリンの体のもよう(ひび割れのような形)。絵がまぎれないよう暗めにする"""
    rnd = np.random.default_rng(11)
    pts = np.array([(x * 190 + (95 if y % 2 else 0) + rnd.uniform(-45, 45), y * 150 + rnd.uniform(-36, 36)) for y in range(-1, 7) for x in range(-1, 9)], np.float32)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    x, y = x + (noise(4, 7, 3) - .5) * 60, y + (noise(5, 7, 3) - .5) * 60
    d = np.sort(np.stack([np.hypot(x - a, y - b) for a, b in pts]), axis=0)[:2]
    m = np.clip((d[1] - d[0] - 15) / 7, 0, 1)[..., None]
    patch = np.array((126, 66, 26), np.float32) * (1.12 - .35 * np.clip(1 - (d[1] - d[0]) / 110, 0, 1))[..., None]
    a = np.array((214, 172, 106), np.float32) * (1 - m) + patch * m
    fur = (np.random.default_rng(1).random((H, W)) - .5) * 14
    return finish(a * (.72 + .3 * noise(9, 5, 6))[..., None] + fur[..., None], .45)


def hakubutsukan():
    """案3: 骨の標本が並ぶ夜の博物館"""
    s = base(lin("b", "#0E2A3A", "#1D4C5A", "#16323F") + lin("l", "#FFEFB0", "#FFEFB0") + rad("s", ("#FFF1BC", .5), ("#FFF1BC", 0)))
    for x in range(-20, 1300, 188):                        # 壁のアーチ
        s += path(f"M{x + 14} 560V210A80 90 0 0 1 {x + 174} 210V560Z", "#0B2230", 'stroke="#3B7280" stroke-width="5" opacity=".75"')
    bone = 'stroke="#CFE0D4" stroke-linecap="round" opacity=".34"'
    s += path("M60 330C300 250 760 240 1010 300C1120 326 1200 400 1290 420", more=bone + ' stroke-width="24"')     # 大きな骨格の背骨とあばら
    for i in range(11):
        x = 330 + i * 56
        L = 190 - abs(i - 5) * 13
        s += path(f"M{x} 275C{x - 62} {300 + L * .3:.0f} {x - 50} {300 + L * .8:.0f} {x + 14} {300 + L:.0f}", more=bone + ' stroke-width="12"')
    s += rect(0, 556, W, 164, "#0A1B27") + path("M0 556H1280", more='stroke="#4F8A92" stroke-width="5"')
    for x in (190, 640, 1090):
        s += path(f"M{x - 14} 0L{x - 170} 560H{x + 170}L{x + 14} 0Z", "#FFEFB0", 'opacity=".13"') + f'<ellipse cx="{x}" cy="572" rx="190" ry="26" fill="url(#s)"/>'
    return egaku(s, 7, dark=.4)


# ---------- No.3 盲腸 ----------
def onaka():
    """案1: おなかの中のひだ(奥へつづく管)"""
    s = base(rad("b", "#4A0B16", "#7D1B2B", "#B23C48"))
    rnd = np.random.default_rng(4)
    for i in range(9, 0, -1):
        rx, ry = 95 * i + 40, 60 * i + 26
        ph, pts = rnd.uniform(0, 6), []
        for j in range(72):
            a = 2 * math.pi * j / 72
            q = 1 + .035 * math.sin(5 * a + ph) + .02 * math.sin(9 * a + ph * 2)
            pts.append(f"{640 + rx * q * math.cos(a):.0f} {330 + ry * q * math.sin(a):.0f}")
        t = i / 9
        col = tuple(int(a + (b - a) * t) for a, b in zip((38, 5, 14), (150, 44, 58)))
        s += path("M" + "L".join(pts) + "Z", "rgb%s" % (col,), f'stroke="rgb({min(255, col[0] + 48)},{col[1] + 34},{col[2] + 38})" stroke-width="{6 + 10 * t:.0f}" stroke-linejoin="round"')
    return egaku(s, 4, dark=.45, blur=1.6)


def shujutsu():
    """案2: 手術室の丸いライト"""
    s = base(lin("b", "#0F4A50", "#1A6C70", "#0A3338") + rad("g", ("#F4FFF4", .75), ("#BDF0E4", .28), ("#BDF0E4", 0), cy=.3, r=.7))
    s += path("".join(f"M{x} 0V720" for x in range(0, 1281, 80)) + "".join(f"M0 {y}H1280" for y in range(0, 721, 80)), more='stroke="#0A3A40" stroke-width="4" opacity=".55"')
    s += path("M560 60L250 720H1030L720 60Z", "#EFFFF6", 'opacity=".16"') + path("M640 -20V60", more='stroke="#8FA9AE" stroke-width="26"')
    for cx, r in ((640, 215), (150, 120), (1130, 120)):
        cy = 250 if r > 200 else 90
        s += circ(cx, cy, r, "#33565E", 'stroke="#9DB9BD" stroke-width="7" opacity=".9"')
        for i in range(7):
            a, q = math.radians(60 * i), 0 if i == 6 else r * .6
            s += circ(cx + q * math.cos(a), cy + q * math.sin(a), r * .24, "#EAFBEF", 'stroke="#7FA0A3" stroke-width="4" opacity=".9"')
    s += rect(0, 0, W, H, "url(#g)")
    return egaku(s, 3, dark=.45, blur=2.4)


def jintaizu():
    """案3: 古い人体図の紙(体の輪郭と線。字は読めないかすれた線だけ)"""
    rnd = np.random.default_rng(9)
    s = base(rad("b", "#EED9A8", "#D9BC82", "#A98148", r=.75))
    ink = 'stroke="#6B4522" stroke-linecap="round" stroke-linejoin="round"'
    s += rect(24, 22, 1232, 676, "none", ink + ' stroke-width="5" opacity=".55"') + rect(36, 34, 1208, 652, "none", ink + ' stroke-width="2" opacity=".5"')
    for cx, k in ((640, 1), (110, .52), (1170, .52)):
        g = f'<g transform="translate({cx} 90) scale({k})" opacity="{.3 if k == 1 else .42}">'
        g += circ(0, 0, 62, "none", ink + ' stroke-width="5"')
        g += path("M-26 58V92C-120 104 -170 130 -184 210L-214 470M26 58V92C120 104 170 130 184 210L214 470M-120 220C-104 330 -118 420 -128 620M120 220C104 330 118 420 128 620", more=ink + ' stroke-width="5"')
        g += "".join(path(f"M-8 {150 + i * 30}C-60 {140 + i * 30} -104 {166 + i * 30} -96 {196 + i * 30}M8 {150 + i * 30}C60 {140 + i * 30} 104 {166 + i * 30} 96 {196 + i * 30}", more=ink + ' stroke-width="4"') for i in range(5))
        s += g + path("M0 96V330", more=ink + ' stroke-width="7"') + "</g>"
    for x, y in ((250, 90), (250, 470), (930, 90), (930, 470)):
        for r in range(4):
            s += path(f"M{x} {y + r * 17}h{rnd.uniform(60, 120):.0f}", more=ink + ' stroke-width="5" opacity=".28"')
    return egaku(s, 9, wash=.36, dark=.5)


# ---------- No.4 死海(案1の空と海は、もう話に合っているのでそのまま) ----------
def shio_no_kishi():
    """案2: 夕方の死海と、塩のかたまりの岸"""
    rnd = np.random.default_rng(6)
    s = base(lin("b", "#5B4A9C", "#C77A9E", "#F6B98C", "#F6B98C") + lin("w", "#E59A8E", "#3F9AA6", "#1E6F86"))
    s += ridge(rnd, 330, 120, "#8E5F8B", 14) + ridge(rnd, 350, 60, "#6E4A7E", 11) + rect(0, 346, W, 260, "url(#w)")
    for _ in range(46):
        x, y = rnd.uniform(0, W), rnd.uniform(356, 520)
        s += path(f"M{x:.0f} {y:.0f}h{rnd.uniform(40, 150):.0f}", more='stroke="#FFE3CC" stroke-width="3" opacity=".4" stroke-linecap="round"')
    s += ridge(rnd, 545, 40, "#DCE6EE", 8)
    for _ in range(170):                                   # 塩の結晶(四角い粒)
        y = rnd.uniform(520, 730)
        q, x = rnd.uniform(14, 30) * (.6 + (y - 520) / 170), rnd.uniform(-10, W)
        s += (f'<g transform="translate({x:.0f} {y:.0f}) rotate({rnd.uniform(-22, 22):.0f})">' + path(f"M0 {-q}L{q} {-q * .5}L0 0L{-q} {-q * .5}Z", "#FFFFFF") +
              path(f"M{-q} {-q * .5}L0 0V{q}L{-q} {q * .5}Z", "#BFD2E2") + path(f"M{q} {-q * .5}L0 0V{q}L{q} {q * .5}Z", "#8FA9C2") + "</g>")
    return egaku(s, 6, dark=.35)


def chisou(size):
    """案3: 砂漠の高さの線(等高線)。地図の陸と海にかけ合わせる明るい紙"""
    f = noise(12, 2, 2) * 13
    line = np.clip(1 - np.abs(f - np.round(f)) / .06, 0, 1)
    band = np.floor(f) / 13
    a = np.array((255, 226, 176), np.float32) * (.72 + .34 * band)[..., None] * (1 - .4 * line)[..., None]
    return finish(a + ((noise(3, 40, 3) - .5) * 26)[..., None], .35).convert("RGB").resize(size, Image.LANCZOS)


# ---------- No.5 鳥と電線 ----------
def tettou(x, y, h, col, op=1):
    """送電塔"""
    w = h * .17
    s = f'<g stroke="{col}" fill="none" stroke-width="{max(2, h * .016):.1f}" stroke-linecap="round" opacity="{op}">'
    s += path(f"M{x - w} {y}L{x - w * .22} {y - h * .62}L{x} {y - h}L{x + w * .22} {y - h * .62}L{x + w} {y}")
    for i in range(6):
        a, b = i / 6 * .62, (i + 1) / 6 * .62
        wa, wb = w * (1 - .78 * a / .62), w * (1 - .78 * b / .62)
        s += path(f"M{x - wa:.0f} {y - h * a:.0f}L{x + wb:.0f} {y - h * b:.0f}M{x + wa:.0f} {y - h * a:.0f}L{x - wb:.0f} {y - h * b:.0f}")
    for q, r in ((.62, .26), (.74, .21), (.86, .15)):
        s += path(f"M{x - h * r:.0f} {y - h * q:.0f}H{x + h * r:.0f}L{x} {y - h * (q + .06):.0f}Z")
    return s + "</g>"


def aozora_tettou():
    """案1: 青空と、山の上につづく送電塔"""
    rnd = np.random.default_rng(3)
    s = base(lin("b", "#1669B8", "#5FB2E6", "#CDEBF2", "#CDEBF2"))
    s += cloud(180, 330, 330, op=.75) + cloud(640, 150, 300, op=.7) + cloud(1090, 370, 360, op=.75)
    s += ridge(rnd, 500, 90, "#7FA9B8") + tettou(420, 470, 170, "#4D7792", .6) + tettou(860, 470, 170, "#4D7792", .6)
    s += tettou(40, 560, 470, "#274A66", .8) + tettou(1240, 560, 470, "#274A66", .8)
    return egaku(s + ridge(rnd, 545, 50, "#4E8C5B") + ridge(rnd, 610, 40, "#33693F"), 3, dark=.3)


def yuuyake_machi():
    """案2: 夕焼けの町と電柱"""
    rnd = np.random.default_rng(12)
    s = base(lin("b", "#3B2A78", "#C04E7A", "#FF8D4E", "#FFD27A") + rad("g", ("#FFF0B0", .9), ("#FFC466", 0)))
    s += circ(640, 470, 330, "url(#g)") + circ(640, 480, 90, "#FFF2BE", 'opacity=".9"')
    s += town(rnd, 520, 20, 90, "#8C3F62") + town(rnd, 570, 20, 100, "#4A2350", "#FFD37A")
    for x, h, w in ((120, 470, 15), (1160, 470, 15), (335, 330, 10), (945, 330, 10)):     # 電柱
        s += rect(x - w / 2, 570 - h, w, h + 150, "#2C1838") + "".join(rect(x - w * 5, 570 - h + d, w * 10, w * .7, "#2C1838") + "".join(rect(x + w * o - 4, 570 - h + d - 13, 8, 13, "#2C1838") for o in (-4.4, -2.4, 2.4, 4.4)) for d in (30, 70))
        s += rect(x + w * .6, 570 - h + 105, w * 1.6, w * 3.2, "#2C1838", 'rx="5"')
    return egaku(s, 12, dark=.25)


def kaminari():
    """案3: 雷の夜の町"""
    rnd = np.random.default_rng(14)
    s = base(lin("b", "#0B1238", "#263A7C", "#5468A8", "#5468A8") + rad("g", ("#DCE6FF", .75), ("#8FA6FF", 0)))
    s += circ(1075, 280, 330, "url(#g)") + circ(400, 420, 170, "url(#g)", 'opacity=".6"')
    for x, y, w, c in ((150, 120, 460, "#1A2656"), (560, 80, 520, "#22316A"), (1000, 100, 520, "#1A2656"), (330, 50, 420, "#121B45"), (830, 40, 480, "#121B45")):
        s += cloud(x, y, w, c, .85)
    s += path("M1080 165L1040 262L1074 257L1040 385L1108 288L1078 292L1116 210L1088 215L1106 165Z", "#FFF3A6", 'stroke="#FFD84A" stroke-width="5" stroke-linejoin="round"')
    s += town(rnd, 535, 30, 150, "#141A3C", "#FFD37A")
    rain = "".join(f"M{x:.0f} {y:.0f}l-9 34" for x, y in zip(rnd.uniform(0, W, 170), rnd.uniform(0, 560, 170)))
    return egaku(s + path(rain, more='stroke="#C8D6FF" stroke-width="2" opacity=".35"'), 14, dark=.35)


# ---------- No.6 タコの心臓(案1の水中は、もう話に合っているのでそのまま) ----------
def coral(rnd, x, y, h, col, depth=5, a=-90.0):
    s = ""
    x2, y2 = x + h * math.cos(math.radians(a)), y + h * math.sin(math.radians(a))
    s += path(f"M{x:.0f} {y:.0f}L{x2:.0f} {y2:.0f}", more=f'stroke="{col}" stroke-width="{h * .34 + 5:.0f}" stroke-linecap="round"')
    if depth:
        for d in (-26, 22):
            s += coral(rnd, x2, y2, h * rnd.uniform(.68, .82), col, depth - 1, a + d + rnd.uniform(-10, 10))
    return s


def kaitei():
    """案2: 岩とサンゴの明るい海底"""
    rnd = np.random.default_rng(6)
    s = base(lin("b", "#7FE3D6", "#27A9A8", "#0E6E7C", "#0A4F62"))
    for i in range(7):
        x = 60 + i * 200
        s += path(f"M{x} -10L{x - 130} 620H{x + 10}L{x + 70} -10Z", "#E8FFF6", 'opacity=".13"')
    s += ridge(rnd, 500, 110, "#0F7280", 10) + ridge(rnd, 560, 60, "#C9A76A", 8) + ridge(rnd, 640, 40, "#A98450", 7)
    for x, y, q in ((40, 560, 120), (1245, 560, 130)):
        s += path(f"M{x - q * 1.5} {y + 90}C{x - q * 1.4} {y - q} {x - q * .3} {y - q * 1.5} {x + q * .2} {y - q}C{x + q} {y - q * .9} {x + q * 1.4} {y} {x + q * 1.5} {y + 90}Z", "#3E5B66", 'stroke="#2A434E" stroke-width="4"')
    for x, y, h, c in ((60, 470, 62, "#F0708A"), (1225, 470, 62, "#F59A4B"), (185, 590, 40, "#B66BD0"), (1090, 595, 40, "#F0708A"), (700, 590, 24, "#F2C14E")):
        s += coral(rnd, x, y, h, c)
    for _ in range(40):
        s += circ(rnd.uniform(0, W), rnd.uniform(60, 520), rnd.uniform(3, 11), "none", 'stroke="#E9FFFB" stroke-width="2.5" opacity=".55"')
    return egaku(s, 6, dark=.3)


def takotsubo():
    """案3: 夜の海につるしたタコつぼ"""
    rnd = np.random.default_rng(10)
    s = base(lin("b", "#3A5BB0", "#20307E", "#141A52", "#0C0E33") + lin("t", "#6E3524", "#D07A4C", "#5A2A1E", horizontal=True))
    s += path("M0 34C160 14 320 54 480 34S800 14 960 34S1180 54 1280 34V0H0Z", "#A9C6F2", 'opacity=".5"')
    for i in range(6):
        s += path(f"M{120 + i * 215} 30L{20 + i * 215} 600H{150 + i * 215}L{180 + i * 215} 30Z", "#B9D0FF", 'opacity=".08"')
    s += path("M-10 74C300 104 980 104 1290 74", more='stroke="#D9BE86" stroke-width="8"')
    for x, y, q in ((66, 290, 1.05), (640, 345, 1.05), (1216, 290, 1.05)):
        s += path(f"M{x} 90V{y - 78 * q:.0f}", more='stroke="#D9BE86" stroke-width="5" opacity=".9"')
        s += f'<g transform="translate({x} {y}) scale({q})">' + path("M-38 -66C-34 -40 -66 -26 -62 22C-58 66 -30 82 0 82S58 66 62 22C66 -26 34 -40 38 -66Z", "url(#t)", 'stroke="#35160F" stroke-width="5"') + \
            '<ellipse cx="0" cy="-68" rx="43" ry="14" fill="#2A100C" stroke="#D98B5E" stroke-width="7"/></g>'
    for _ in range(50):
        s += circ(rnd.uniform(0, W), rnd.uniform(60, 700), rnd.uniform(2, 6), "#CFE0FF", 'opacity=".4"')
    return egaku(s, 10, dark=.35)


# ---------- No.7 行列 ----------
def shoutengai():
    """案1: 夕方の商店街(店と行列の話)"""
    rnd = np.random.default_rng(7)
    s = base(lin("b", "#2B3C86", "#8B6BB0", "#FFB27A", "#FFD9A0") + rad("g", ("#FFF3C4", .9), ("#FFD58A", 0)))
    s += circ(640, 420, 260, "url(#g)") + path("M0 720L0 600L560 440H720L1280 600V720Z", "#8A7288") + path("M430 720L616 440H664L850 720Z", "#A88E9A", 'opacity=".7"')
    cols = ("#C95A4E", "#3F8F8A", "#D99A3B", "#6A63B0")
    for side in (0, 1):                                    # 奥へつづく店(左右)
        s += '<g transform="translate(1280 0) scale(-1 1)">' if side else "<g>"
        xs = (0, 210, 370, 480, 560)
        for i in range(4):
            a, b = xs[i], xs[i + 1]
            top = lambda x: 40 + x * .64                    # noqa: E731
            bot = lambda x: 600 - x * .286                  # noqa: E731
            m = lambda x, t: top(x) + (bot(x) - top(x)) * t  # noqa: E731
            quad = lambda t0, t1, c, more="": path(f"M{a} {m(a, t0):.0f}L{b} {m(b, t0):.0f}L{b} {m(b, t1):.0f}L{a} {m(a, t1):.0f}Z", c, more)  # noqa: E731
            s += quad(0, 1, ("#5B4668", "#6C5270")[i % 2], 'stroke="#352840" stroke-width="3"') + quad(.56, .97, "#FFDF9A") + quad(.44, .58, cols[(i + side * 2) % 4], 'stroke="#352840" stroke-width="3"') + quad(.16, .3, "#FFE9B8", 'opacity=".75"')
        s += "</g>"
    for t in range(4):                                     # 道の上のちょうちん
        y, w, q = 96 + t * 74, 470 - t * 100, 1 - t * .2
        s += path(f"M{640 - w} {y - 30}Q640 {y + 40} {640 + w} {y - 30}", more='stroke="#3A2A44" stroke-width="3"')
        for j in range(-3, 4):
            x = 640 + w * j / 3.6
            yy = y - 30 + 35 * (1 - (j / 3.6) ** 2) + 18 * q
            s += f'<ellipse cx="{x:.0f}" cy="{yy:.0f}" rx="{15 * q:.0f}" ry="{19 * q:.0f}" fill="#F0603E" stroke="#FFD58A" stroke-width="3"/>'
    return egaku(s, 7, dark=.3, blur=1.6)


def kaisatsu():
    """案2: 駅の改札(人が並んで通る所)"""
    s = base(lin("b", "#DCEBE6", "#A9CCC6", "#7FAAA8") + lin("f", "#B9C7C2", "#6F8B8B") + lin("m", "#7E979C", "#E9F2F1", "#6E878D", horizontal=True))
    s += path("".join(f"M{x} 0V470" for x in range(0, 1281, 64)) + "".join(f"M0 {y}H1280" for y in range(22, 471, 64)), more='stroke="#86AFAA" stroke-width="3" opacity=".55"')
    s += rect(0, 118, W, 46, "#2F6E78") + "".join(circ(100 + i * 216, 141, 13, "#CFF3E0") + rect(124 + i * 216, 134, 90, 13, "#CFF3E0", 'rx="6" opacity=".7"') for i in range(6))
    s += path("M0 470H1280V720H0Z", "url(#f)") + "".join(path(f"M640 300L{x} 720", more='stroke="#5F7C7E" stroke-width="3" opacity=".35"') for x in range(-400, 1700, 150))
    s = s.replace("M640 300L", "M640 470L") + rect(0, 560, W, 16, "#F0C63A") + "".join(circ(x, 568, 4, "#C79A1C") for x in range(12, 1280, 24))
    for i in range(6):                                     # 客と客のあいだの改札機
        x = 20 + 248 * i
        s += rect(x - 26, 330, 52, 215, "url(#m)", 'rx="12" stroke="#4C666C" stroke-width="4"') + rect(x - 20, 338, 40, 24, "#2C89C8", 'rx="6"') + rect(x - 14, 385, 28, 28, "#49C07A" if i != 5 else "#E05A4A", 'rx="6"')
        s += rect(x + 24, 420, 44, 58, "#F2A23A", 'rx="8" opacity=".9"') + rect(x - 68, 420, 44, 58, "#F2A23A", 'rx="8" opacity=".9"')
    return egaku(s, 6, dark=.5, blur=1.4)


def yuuenchi(night):
    """案3: 遊園地。朝(まだ人が少ない)と夜(にぎやか)。型7で真ん中の半分だけ使うので、観覧車は真ん中"""
    rnd = np.random.default_rng(3)
    if night:
        s = base(lin("b", "#1A1348", "#5B2A86", "#D24E86", "#D24E86")) + stars(rnd, 160, 330)
        ink, gondola, ground = "#FFC95A", ("#FF6B6B", "#FFD84A", "#5AD1FF", "#8CF07A"), "#2A1444"
    else:
        s = base(lin("b", "#4FA9DE", "#B9E3EE", "#F6EBC6", "#F6EBC6")) + cloud(480, 110, 230) + cloud(820, 170, 240)
        ink, gondola, ground = "#6D93A8", ("#E98A86", "#EBC777", "#86B7DA", "#9CCB93"), "#7FB27A"
    s += "".join(path(f"M{x} 520L{x + 70} {520 - h}L{x + 140} 520Z", "#3A1C5C" if night else "#A9CBB4") for x, h in ((300, 190), (400, 120), (740, 130), (850, 200)))
    cx, cy, r = 640, 275, 215
    s += path(f"M{cx} {cy}L{cx - 130} 540M{cx} {cy}L{cx + 130} 540", more=f'stroke="{ink}" stroke-width="12"') + circ(cx, cy, r, "none", f'stroke="{ink}" stroke-width="9"') + circ(cx, cy, r - 26, "none", f'stroke="{ink}" stroke-width="4"')
    for i in range(16):
        a = 2 * math.pi * i / 16
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        s += path(f"M{cx} {cy}L{x:.0f} {y:.0f}", more=f'stroke="{ink}" stroke-width="3" opacity=".7"') + rect(x - 15, y - 4, 30, 32, gondola[i % 4], f'rx="10" stroke="{ink}" stroke-width="3"')
    s += rect(0, 515, W, 205, ground)
    for i in range(27):                                    # 旗の列
        x = 300 + i * 26
        s += path(f"M{x} 506h22l-11 26Z", gondola[i % 4])
    return egaku(s, 4 + night, dark=.2, blur=1.2)
