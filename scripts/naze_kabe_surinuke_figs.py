"""スカスカの体の回(台帳No.5)の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_kabe_surinuke_figs.py scripts/naze_kabe_surinuke_scenes.txt <作業フォルダ> [一覧]
色: 水色=電子、オレンジ=原子核(プラス)、黄=席(ベンチ)、薄赤=押し返す・だめ、緑=空いた席。書き出しは naze_osu_figs.py を使う"""
import importlib.util, math, random, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu_figs", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
g, INK, W = os_.g, os_.INK, os_.W
E, N, Y, RD, GN, GY, GOLD, WOOD, SK = "#5CC8F2", "#FF9A4D", "#FFE066", "#FF8082", "#7BD67B", "#B9BEC7", "#F2C14E", "#B98555", "#FFD9B8"
DEF = (f'<defs><radialGradient id="c"><stop offset="0" stop-color="{E}" stop-opacity=".95"/><stop offset=".55" stop-color="{E}" stop-opacity=".6"/><stop offset="1" stop-color="{E}" stop-opacity="0"/></radialGradient>'
       f'<radialGradient id="r"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="{RD}"/><stop offset="1" stop-color="{RD}" stop-opacity="0"/></radialGradient></defs>')
circ = lambda x, y, r, c, e="": f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {e or W}/>'
sign = lambda x, y, s, k=6: f'<path d="M{x-k} {y}H{x+k}' + (f'M{x} {y-k}V{y+k}' if s == "+" else "") + f'" stroke="{INK}" stroke-width="{k*.55:.1f}" stroke-linecap="round"/>'
el = lambda x, y, r=13, c=E: circ(x, y, r, c) + sign(x, y, "-", r * .45)
nuc = lambda x, y, r=13: circ(x, y, r, N) + sign(x, y, "+", r * .45)
cloud = lambda x, y, r, o=1: f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#c)" opacity="{o}"/>'


def arrow(x1, y1, x2, y2, c="#fff", w=6, dash=""):
    a = math.atan2(y2 - y1, x2 - x1)
    h = w * 2.6
    p = lambda d: f"{x2-h*math.cos(a+d):.1f} {y2-h*math.sin(a+d):.1f}"
    d = f'<path d="M{x1} {y1}L{x2} {y2}M{p(.55)}L{x2} {y2}L{p(-.55)}" fill="none" stroke-linecap="round" stroke-linejoin="round" '
    return d + f'stroke="{INK}" stroke-width="{w+4}"/>' + d + f'stroke="{c}" stroke-width="{w}" {dash}/>'


def bench(n=2, spin=False, third=False):
    """2人がけの席(100×62)。空いた席は緑の点線"""
    s = f'<path d="M12 46V60M88 46V60" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M12 46V60M88 46V60" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/><rect x="2" y="38" width="96" height="11" rx="4" fill="{Y}" {W}/>'
    for i in range(2):
        x = 28 + 44 * i
        if i >= n:
            s += f'<circle cx="{x}" cy="21" r="14" fill="none" stroke="{GN}" stroke-width="3.5" stroke-dasharray="6 5"/>'
        elif spin:
            y1, y2 = (30, 12) if i == 0 else (12, 30)
            s += circ(x, 21, 15, E) + f'<path d="M{x} {y1}V{y2}M{x-6} {y2+(6 if y1>y2 else -6)}L{x} {y2}L{x+6} {y2+(6 if y1>y2 else -6)}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        else:
            s += el(x, 21, 15)
    return s


def stands(fill, vb=None):
    """客席。下(内側)から 1・4・9 台のベンチ"""
    s = ""
    for r, (cnt, e) in enumerate(zip((1, 4, 9), fill)):
        y = 170 - r * 78
        x0 = 470 - cnt * 52
        for i in range(cnt):
            s += g(x0 + i * 104, y, bench(max(0, min(2, e - 2 * i))))
    return s


def levels(low, up, arr=False, high=False):
    """下の段と上の段"""
    s = '<path d="M0 214H60M240 214H300M0 84H60M240 84H300" stroke="#fff" stroke-width="3" stroke-dasharray="8 7"/>'
    s += g(82, 150, bench(low), 1.36) + (g(82, 20, bench(up), 1.36) if up is not None else "")
    if arr:
        s += arrow(265, 196, 265, 104, RD, 8)
    return s


def atom(ne=0, r=60, solar=False, k=1):
    if solar:
        s = "".join(f'<ellipse cx="0" cy="0" rx="{r}" ry="{r*.36:.0f}" fill="none" stroke="#fff" stroke-width="3" transform="rotate({a})"/>' for a in (0, 60, 120))
        return s + nuc(0, 0, 12) + el(r, 0, 9) + el(-r / 2, r * .866, 9) + el(-r / 2, -r * .866, 9)
    return cloud(0, 0, r) + nuc(0, 0, 9) + "".join(el(r * .5 * math.cos(a), r * .5 * math.sin(a), 9) for a in [math.pi * 2 * i / max(1, ne) + .5 for i in range(ne)])


def foil(back=False):
    s = "".join(circ(150 + c * 26, 20 + 30 * r + (c % 2) * 15, 12, GOLD, 'opacity=".45" stroke="#fff" stroke-width="1.5"') + circ(150 + c * 26, 20 + 30 * r + (c % 2) * 15, 2.6, N, "") for c in range(3) for r in range(6))
    for y in (33, 93, 153):
        s += arrow(20, y, 340, y, "#fff", 5) if not (back and y == 93) else ""
    if back:
        s += f'<path d="M20 78H164L30 128" stroke="{INK}" stroke-width="10" fill="none" stroke-linejoin="round"/>' + arrow(164, 78, 30, 128, RD, 6) + f'<path d="M20 78H164" stroke="{RD}" stroke-width="6" stroke-linecap="round"/>' + circ(166, 78, 6, N)
    return s


def stadium(full=False, ball=True):
    s = f'<path d="M10 130Q20 20 200 14Q380 20 390 130Z" fill="#2E4058" {W}/>'
    if full:
        s += '<ellipse cx="200" cy="96" rx="180" ry="78" fill="url(#c)"/>'
        for r in range(4):
            n = 9 + r * 2
            for i in range(n):
                a = math.pi * (i + .5) / n
                s += circ(200 - (78 + r * 27) * math.cos(a), 126 - (38 + r * 18) * math.sin(a), 7, E, f'stroke="{INK}" stroke-width="1.5"')
    s += f'<path d="M4 128H396" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
    return s + (circ(200, 121, 5, N, 'stroke="#fff" stroke-width="1.5"') if ball else "")


def cube(people=False):
    s = f'<path d="M10 45L70 15L130 45L70 75Z" fill="#fff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M10 45V110L70 142V75Z" fill="#DDE4EE" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M130 45V110L70 142V75Z" fill="#BFC9D8" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    if people:
        for i in range(4):
            for x, y0, k in ((18, 62, 1), (78, 84, -1)):
                x1 = x + i * 14
                y1 = y0 + (i * 7 if k > 0 else -i * 7)
                for d in (0, 28):
                    s += circ(x1, y1 + d, 4.5, "#4A5A78", "") + f'<path d="M{x1-5} {y1+d+16}Q{x1} {y1+d+1} {x1+5} {y1+d+16}Z" fill="#4A5A78"/>'
    return s


def fog(gap=False, person=False):
    rnd, s = random.Random(3), ""
    for _ in range(46):
        x, y = rnd.uniform(5, 235), rnd.uniform(5, 175)
        if gap and abs(x - 120) < 42:
            x += 60 if x > 120 else -60
        s += circ(x, y, 5, "#BFE8FF", "opacity='.9'")
    return s


def lattice(push=False):
    s, P = "", [[(20 + c * 38, 20 + r * 38) for r in range(5)] for c in range(4)]
    for c in range(4):
        for r in range(5):
            x, y = P[c][r]
            for a, b in ((c + 1, r), (c, r + 1)):
                if a < 4 and b < 5:
                    s += f'<path d="M{x} {y}L{P[a][b][0]} {P[a][b][1]}" stroke="#fff" stroke-width="7"/>'
    s += "".join(circ(x, y, 13, GY) for c in P for x, y in c)
    return s


def finger(x=0, y=0):
    return g(x, y, f'<path d="M0 0V62Q0 82 14 82Q28 82 28 62V0Z" fill="{SK}" {W}/><path d="M6 66Q14 76 22 66V60H6Z" fill="#fff" opacity=".8"/>')


def tofu(mode):
    s = f'<path d="M10 70L40 50H190L160 70Z" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M160 70L190 50V120L160 142Z" fill="#CFCBBB" stroke="{INK}" stroke-width="2"/><rect x="10" y="70" width="150" height="72" fill="#F6F1E0" stroke="{INK}" stroke-width="2"/>'
    if mode == "in":
        s += '<path d="M66 70L72 112Q86 126 100 112L106 70Z" fill="#B9B4A2"/>' + finger(72, 24)
    else:
        s += '<path d="M66 70L72 112Q86 126 100 112L106 70Z" fill="#6E6A5C"/>'
    return s


def ghost():
    """壁に無傷のまま重なる手"""
    return lattice() + g(-70, 62, hand(), 1, 0)


def hand():
    f = "".join(f'<rect x="{70}" y="{y}" width="{w}" height="15" rx="7.5" fill="{SK}" {W}/>' for y, w in ((2, 48), (18, 56), (34, 54), (50, 42)))
    return f'<rect x="-30" y="12" width="40" height="44" fill="#E8505B" {W}/>' + f + f'<path d="M6 10Q40 -4 80 2V65Q40 70 6 58Z" fill="{SK}" {W}/><path d="M36 4Q50 -20 66 -14Q70 -4 60 6Z" fill="{SK}" {W}/>'


def neutral():
    s = cloud(80, 80, 78) + nuc(80, 80, 20)
    return s + "".join(el(80 + 48 * math.cos(a), 80 + 48 * math.sin(a), 12) for a in (.5, 2.6, 4.7)) 


def attract():
    f = lambda x: cloud(x + 14, 60, 62) + nuc(x - 14, 60, 12) + el(x + 30, 42, 10) + el(x + 32, 76, 10)
    return f(60) + f(210) + arrow(120, 134, 152, 134, GN, 6) + arrow(210 - 18, 134, 160, 134, GN, 6)


def repel():
    return el(70, 50, 34) + el(190, 50, 34) + arrow(30, 50, -20, 50, RD, 8) + arrow(230, 50, 280, 50, RD, 8)


def wallpull():
    s = "".join(f'<rect x="{150+(r%2)*-0+c*46-(r%2)*23}" y="{r*30}" width="44" height="28" fill="#C46A4A" stroke="#F3D9C8" stroke-width="2.5"/>' for r in range(6) for c in range(3))
    s = f'<svg x="150" y="0" width="100" height="180" viewBox="150 0 100 180">{s}</svg>'
    return s + "".join(arrow(28, y, 132, y, GN, 8) for y in (50, 90, 130))


def stone(atoms=False):
    p = "M14 96Q0 60 34 34Q74 2 122 22Q172 34 170 84Q168 118 120 122H50Q22 122 14 96Z"
    s = f'<path d="{p}" fill="#8C919C" {W}/>'
    if atoms:
        s += f'<clipPath id="s"><path d="{p}"/></clipPath><g clip-path="url(#s)">' + "".join(circ(8 + c * 21 + (r % 2) * 10.5, 10 + r * 18.5, 10, "#7FA6C4", 'stroke="#fff" stroke-width="1.6"') + circ(8 + c * 21 + (r % 2) * 10.5, 10 + r * 18.5, 2, N, "") for r in range(7) for c in range(9)) + f'</g><path d="{p}" fill="none" stroke="#fff" stroke-width="4"/>'
    else:
        s += '<path d="M48 48Q70 30 96 36M60 92Q90 100 120 88" stroke="#C9CDD6" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return s


def lead(tight):
    if tight:
        rnd = random.Random(1)
        return "".join(el(100 + r * math.cos(a), 100 + r * math.sin(a), 6) for r, n in ((44, 20), (32, 14), (24, 9)) for a in [2 * math.pi * i / n for i in range(n)]) + nuc(100, 100, 18)
    s = cloud(100, 100, 104, .7)
    for r, n in ((26, 2), (42, 8), (60, 18), (78, 32), (92, 18), (103, 4)):
        s += f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#fff" stroke-width="1" opacity=".5"/>' + "".join(el(100 + r * math.cos(a), 100 + r * math.sin(a), 4.6) for a in [2 * math.pi * i / n + r for i in range(n)])
    return s + nuc(100, 100, 13)


def pair(d, r=60, col=RD, ar=True, ne=2):
    s = cloud(-d, 0, r) + cloud(d, 0, r)
    if d < r * .9:
        s += f'<ellipse cx="0" cy="0" rx="{r*.9-d:.0f}" ry="{math.sqrt(max(1,r*r-d*d))*.8:.0f}" fill="{col}" opacity=".55"/>'
    for sx in (-1, 1):
        s += nuc(sx * d, 0, 10) + "".join(el(sx * d + sx * 6, y, 9) for y in ((-30, 30) if ne == 2 else (-30,)))
    if ar:
        a, b = (d + r + 4, d + r + 54)
        s += arrow(a, 0, b, 0, col, 8) + arrow(-a, 0, -b, 0, col, 8)
    return s


def touchfig(over=True):
    """手の電子の雲と、壁の電子の雲(はしだけ重なる)"""
    s = ""
    for r in range(4):
        y = 28 + r * 46
        for c in range(2):
            s += circ(18 + c * 46, y, 27, SK, 'opacity=".55"') + cloud(18 + c * 46, y, 30, .8) + nuc(18 + c * 46, y, 6)
            x = 124 + c * 46 + (0 if over else 40)
            s += circ(x, y, 27, "#C46A4A", 'opacity=".55"') + cloud(x, y, 30, .8) + nuc(x, y, 6)
        if over:
            s += f'<ellipse cx="94" cy="{y}" rx="9" ry="17" fill="{RD}" stroke="#fff" stroke-width="2"/>'
    return s


def futon(press):
    k = .55 if press else 1
    s = ""
    for i in range(6):
        y = 100 - i * 17 * k
        s += f'<path d="M8 {y}' + "".join(f'q14 {-13*k:.1f} 28 0t28 0' for _ in range(4)) + f'" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>' + f'<path d="M8 {y}' + "".join(f'q14 {-13*k:.1f} 28 0t28 0' for _ in range(4)) + '" stroke="#F3C6D3" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
    return s + (arrow(120, -10, 120, 30, "#fff", 8) if press else "")


def wires(joined):
    s = ""
    d = 0 if joined else 16
    for sx in (-1, 1):
        for c in range(6):
            for r in range(3):
                x = sx * (12 + d + c * 23)
                s += circ(x, 20 + r * 22, 11.5, GOLD, 'stroke="#8A6420" stroke-width="2"')
    return s


def rust():
    return "".join(circ(20 + c * 23, y, 11.5, "#C98A5A", 'stroke="#7A4A28" stroke-width="2"') for y in (20, 42, 98, 120) for c in range(8)) + f'<rect x="4" y="54" width="184" height="14" rx="4" fill="#5E7F6A" {W}/><rect x="4" y="72" width="184" height="14" rx="4" fill="#5E7F6A" {W}/>'


def light(glass):
    """低い席・高い席と、光が持ち上げる高さ"""
    h = 20 if glass else 100
    s = g(40, 190, bench(2), 1.1) + g(40, h, bench(0), 1.1)
    top = 128 if glass else h + 62
    s += f'<path d="M190 212V{top}" stroke="#fff" stroke-width="17" stroke-linecap="round"/><path d="M190 212V{top}" stroke="{Y}" stroke-width="11" stroke-linecap="round"/><path d="M174 {top+8}L190 {top-12}L206 {top+8}Z" fill="{Y}" {W}/>'
    return s


def pn():
    return nuc(30, 40, 24) + f'<path d="M66 40H86M76 30V50" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' + el(112, 40, 13) + arrow(138, 40, 184, 40) + circ(222, 40, 25, "#C9D0DA")


def neutrons(n=5, r=17):
    s = ""
    for q in range(-n // 2, n // 2 + 1):
        for w in range(-n // 2, n // 2 + 1):
            x, y = (q + w / 2) * r * 2, w * r * 1.74
            if math.hypot(x, y) < r * 4.4:
                s += circ(x, y, r, "#C9D0DA", f'stroke="{INK}" stroke-width="2"')
    return s


def tunnel():
    s = f'<rect x="150" y="6" width="26" height="150" fill="#C46A4A" {W}/>'
    s += '<ellipse cx="92" cy="82" rx="82" ry="62" fill="url(#c)"/><ellipse cx="200" cy="82" rx="42" ry="26" fill="url(#c)" opacity=".75"/>'
    return s + el(92, 82, 15) + f'<circle cx="206" cy="82" r="13" fill="none" stroke="{E}" stroke-width="4" stroke-dasharray="6 5"/>'


def nu(wall=True):
    s = f'<svg x="100" y="0" width="70" height="170">' + "".join(f'<rect x="{c*46-(r%2)*23}" y="{r*28}" width="44" height="26" fill="#C46A4A" stroke="#F3D9C8" stroke-width="2.5"/>' for r in range(7) for c in range(3)) + '</svg>'
    for y in (28, 68, 108, 148):
        s += f'<path d="M10 {y}H250" stroke="{Y}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' + circ(262, y, 8, Y)
    return s


def alpha():
    he = cloud(60, 60, 60) + nuc(60, 60, 13) + el(34, 38, 10) + el(88, 80, 10)
    return he + arrow(130, 60, 176, 60) + nuc(222, 60, 17)


def feet():
    return f'<path d="M30 0V70Q30 86 46 88L100 92Q112 94 112 106H8V0Z" fill="#4A78C8" {W}/><path d="M4 106H116V118H4Z" fill="#fff" {W}/><rect x="-40" y="122" width="220" height="16" fill="{WOOD}" {W}/>' + arrow(40, 146, 14, 196, "#fff", 7) + arrow(100, 196, 128, 146, GN, 7)


def tansu():
    return f'<rect x="0" y="0" width="120" height="120" rx="4" fill="{WOOD}" {W}/>' + "".join(f'<rect x="8" y="{8+i*37}" width="104" height="31" rx="3" fill="#D3A070" stroke="{INK}" stroke-width="2"/><circle cx="60" cy="{24+i*37}" r="5" fill="{INK}"/>' for i in range(3)) + f'<path d="M6 120V130M114 120V130" stroke="#fff" stroke-width="10"/><path d="M6 120V130M114 120V130" stroke="{WOOD}" stroke-width="6"/>'


def sign_full():
    return tansu() + g(14, 34, f'<rect width="92" height="46" rx="3" fill="#FFFDF2" stroke="{RD}" stroke-width="4"/><text x="46" y="34" font-family="Noto Sans CJK JP" font-weight="900" font-size="31" text-anchor="middle" fill="#E8303A">満席</text>', 1, -4)


def rings(n):
    """段を輪で見せる(2・8・はみ出した1個)"""
    s = cloud(0, 0, 82 if n == 10 else 116, .6)
    for r, c, m in ((34, 2, 2), (68, 8, 8), (104, 1, n - 10)):
        if m > 0:
            s += f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{Y if m == c and c > 1 else "#fff"}" stroke-width="4" {"" if c > 1 else 'stroke-dasharray="9 8"'}/>'
            s += "".join(el(r * math.cos(a), r * math.sin(a), 12, RD if c == 1 else E) for a in [2 * math.pi * i / c - .8 for i in range(m)])
    return s + nuc(0, 0, 14)


def suit():
    return f'<path d="M40 6L8 24L0 100L18 104L26 60V134H114V60L122 104L140 100L132 24L100 6Z" fill="#2B2A5E" {W}/><path d="M50 6L70 62L90 6Q70 16 50 6Z" fill="#fff"/><path d="M64 14H76L73 24L78 54L70 64L62 54L67 24Z" fill="#1C1B45"/><path d="M50 6L40 34L52 38L70 66M90 6L100 34L88 38L70 66V132" stroke="#7E828F" stroke-width="3" fill="none"/>'


def bricks(w=100, h=180):
    s = "".join(f'<rect x="{c*46-(r%2)*23}" y="{r*30}" width="44" height="28" fill="#C46A4A" stroke="#F3D9C8" stroke-width="2.5"/>' for r in range(h // 30) for c in range(w // 46 + 2))
    return f'<svg x="0" y="0" width="{w}" height="{h}">{s}</svg>'


def row(n):
    """客席の1段だけ(満席)"""
    return "".join(g(i * 104, 0, bench(2)) for i in range(n))


# 新しい形(その2)で足した絵: 壁を押す手・粒を撃つ前の金の膜・バツ・客席の1段ずつ・満席の札
push = g(132, 0, bricks()) + g(4, 56, hand())
foil0 = "".join(circ(150 + c * 26, 20 + 30 * r + (c % 2) * 15, 12, GOLD, 'stroke="#fff" stroke-width="1.5"') for c in range(3) for r in range(6))
batsu = "".join(f'<path d="M8 8L52 52M52 8L8 52" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for c, w in ((INK, 18), (RD, 12)))
plate = f'<rect x="4" y="4" width="152" height="72" rx="6" fill="#FFFDF2" stroke="{RD}" stroke-width="6"/><text x="80" y="58" font-family="Noto Sans CJK JP" font-weight="900" font-size="52" text-anchor="middle" fill="#E8303A">満席</text>'

# 組み直し(2026年12月30日「同じ構図の繰り返しじゃない？」)で足した、画面を広く使う絵
def zoomwall():
    """壁を虫めがねで見ると原子が並んでいる"""
    dots = "".join(circ(214 + c * 30 + (r % 2) * 15, 14 + r * 26, 12, GY, 'stroke="#fff" stroke-width="2"') for r in range(8) for c in range(-1, 8))
    s = g(0, 6, bricks(150, 180)) + f'<path d="M96 96L196 40M96 96L196 150" stroke="#fff" stroke-width="3" stroke-dasharray="7 6"/>' + circ(96, 96, 9, "none", 'stroke="#fff" stroke-width="4"')
    s += f'<clipPath id="z"><circle cx="300" cy="96" r="88"/></clipPath><circle cx="300" cy="96" r="88" fill="#26364C"/><g clip-path="url(#z)">{dots}</g>'
    return s + f'<circle cx="300" cy="96" r="88" fill="none" stroke="{INK}" stroke-width="14"/><circle cx="300" cy="96" r="88" fill="none" stroke="#fff" stroke-width="8"/>'


def hair():
    """髪の毛1本の太さに、原子がずらりと並ぶ"""
    s = f'<rect x="0" y="0" width="640" height="150" fill="#6B4630"/><path d="M0 0V150M640 0V150" stroke="#fff" stroke-width="6"/>'
    s += "".join(f'<path d="M{x} 0V150" stroke="{c}" stroke-width="{w}" opacity=".6"/>' for x, c, w in ((60, "#8A6044", 16), (150, "#4E3020", 8), (250, "#8A6044", 10), (380, "#4E3020", 12), (470, "#8A6044", 18), (585, "#4E3020", 8)))
    return s + "".join(circ(8 + i * 12, 75, 6, Y, f'stroke="{INK}" stroke-width="1.5"') for i in range(53))


def scale():
    """マイナス82個とプラス82個分がつり合う天びん"""
    s = f'<path d="M200 40V196M150 200H250" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M60 40H340" stroke="#fff" stroke-width="10" stroke-linecap="round"/>' + circ(200, 40, 12, Y)
    for x in (60, 340):
        s += f'<path d="M{x} 40L{x-56} 140M{x} 40L{x+56} 140" stroke="#fff" stroke-width="3"/><path d="M{x-62} 140H{x+62}Q{x+50} 172 {x} 172Q{x-50} 172 {x-62} 140Z" fill="#8C919C" {W}/>'
    s += "".join(el(60 + dx, y, 12) for dx, y in ((-36, 127), (-12, 127), (12, 127), (36, 127), (-24, 106), (0, 106), (24, 106), (-12, 85), (12, 85)))
    return s + nuc(340, 104, 34)


def shrink():
    """点線がいまの石、まん中が席の決まりのない石"""
    p = "M14 96Q0 60 34 34Q74 2 122 22Q172 34 170 84Q168 118 120 122H50Q22 122 14 96Z"
    s = f'<path d="{p}" fill="#fff" fill-opacity=".1" stroke="#fff" stroke-width="3" stroke-dasharray="9 7"/>'
    s += "".join(arrow(*a, RD, 5) for a in ((24, 70, 62, 72), (160, 72, 122, 72), (90, 22, 90, 50), (90, 118, 90, 92)))
    return s + g(74, 60, stone(), .19)


def fall():
    """外の席の電子が、いっせいに内側へ落ちる"""
    s = stands((0, 0, 0))
    for x, y in ((60, 60), (200, 50), (330, 62), (610, 62), (740, 50), (880, 60)):
        s += arrow(x, y, 470 + (x - 470) * .24, 176 - abs(x - 470) * .02, RD, 7)
    for x, y in ((60, 60), (200, 50), (330, 62), (610, 62), (740, 50), (880, 60)):
        s += el(x, y - 14, 17)
    return s + "".join(el(470 + dx, y, 15) for dx, y in ((-58, 190), (-29, 190), (0, 190), (29, 190), (58, 190), (-43, 166), (-14, 166), (14, 166), (43, 166)))


# 3枚を重ねてもずれないように、見えない点で大きさをそろえる
FCOR = '<path d="M11 1H14M351 189H354" stroke="#fff" stroke-width="2" opacity=".03"/>'
foil_ar = "".join(arrow(20, y, 340, y, "#fff", 5) for y in (33, 153)) + arrow(20, 78, 340, 78, "#fff", 5)
foil_rd = f'<path d="M20 108H164L34 134" stroke="{INK}" stroke-width="11" fill="none" stroke-linejoin="round"/>' + arrow(164, 108, 34, 134, RD, 7) + f'<path d="M20 108H164" stroke="{RD}" stroke-width="7" stroke-linecap="round"/>'


grid = lambda f, n, dx, dy, per: "".join(g((i % per) * dx, i // per * dy, f) for i in range(n))
FIG = {
    "push": ("-30 -4 268 188", push), "foil0": ("66 0 220 190", foil0), "batsu": ("-4 -4 68 68", batsu), "plate": ("0 0 160 80", plate),
    "row1": ("-2 2 104 64", row(1)), "row2": ("-2 2 416 64", row(4)), "row3": ("-2 2 936 64", row(9)),
    "solar": ("-74 -74 148 148", atom(solar=True)), "cloud": ("-64 -64 128 128", atom(3)), "foil": ("10 0 345 190", foil()), "foil_back": ("10 0 345 190", foil(True)),
    "dome": ("0 4 400 134", stadium()), "dome_full": ("0 4 400 134", stadium(True)), "cube": ("4 8 132 140", cube()), "cube_p": ("4 8 132 140", cube(True)),
    "fog": ("0 0 240 180", fog()), "fog_gap": ("0 0 240 180", fog(True) + g(120, 28, circ(0, 0, 17, "#fff", f'stroke="{INK}" stroke-width="2"') + f'<path d="M0 17V80M0 34L-20 60M0 34L20 60M0 80L-17 130M0 80L17 130" stroke="{INK}" stroke-width="15" stroke-linecap="round"/><path d="M0 17V80M0 34L-20 60M0 34L20 60M0 80L-17 130M0 80L17 130" stroke="#fff" stroke-width="11" stroke-linecap="round"/>')),
    "lattice": ("2 2 150 188", lattice()), "tofu_in": ("0 10 200 140", tofu("in")), "tofu_hole": ("0 10 200 140", tofu("out")), "ghost": ("-104 2 256 188", ghost()),
    "neutral": ("0 0 160 160", neutral()), "attract": ("-4 -4 296 150", attract()), "repel": ("-30 10 320 80", repel()), "pull": ("20 0 232 180", wallpull()),
    "stone": ("0 6 178 122", stone()), "stone_a": ("0 6 178 122", stone(True)), "lead_t": ("-6 -6 212 212", lead(True)), "lead_w": ("-6 -6 212 212", lead(False)),
    "bench0": ("-2 2 104 64", bench(0)), "bench1": ("-2 2 104 64", bench(1)), "bench2": ("-2 2 104 64", bench(2)), "bench_s": ("-2 2 104 64", bench(2, True)),
    "bench3": ("-2 -44 170 110", bench(2) + el(140, -20, 15) + f'<path d="M96 -30L72 0" stroke="{RD}" stroke-width="0"/><path d="M96 -8L118 -30M96 -30L118 -8" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M96 -8L118 -30M96 -30L118 -8" stroke="{RD}" stroke-width="7" stroke-linecap="round"/>'),
    "st0": ("0 10 940 226", stands((0, 0, 0))), "st2": ("0 10 940 226", stands((2, 0, 0))), "st_full": ("0 10 940 226", stands((2, 8, 18))), "st_ne": ("0 10 940 226", stands((2, 8, 0))), "st_na": ("0 10 940 226", stands((2, 8, 1))),
    "he": ("-64 -64 128 128", cloud(0, 0, 62) + nuc(0, 0, 11) + el(-26, -22, 10) + el(26, 22, 10)), "h": ("-64 -64 128 128", cloud(0, 0, 62) + nuc(0, 0, 11) + el(28, -22, 10)),
    "he_far": ("-150 -66 300 132", pair(86, 60, ar=False)), "he_near": ("-160 -66 320 132", pair(40)), "h2": ("-104 -66 208 132", pair(34, 60, GN, False, 1)),
    "lv_e": ("-4 10 308 230", levels(0, 0)), "lv_low": ("-4 10 308 230", levels(2, 0)), "lv_he": ("-4 10 308 230", levels(2, 2, True)), "lv_h": ("-4 10 308 230", levels(2, 0)),
    "touch": ("-14 -4 216 200", touchfig()), "touch_far": ("-14 -4 256 200", touchfig(False)), "futon": ("0 -20 240 134", futon(False)), "futon_p": ("0 -20 240 134", futon(True)),
    "wires": ("-160 2 320 80", wires(False)), "wire": ("-142 2 284 80", wires(True)), "rust": ("2 4 188 132", rust()),
    "lt_wood": ("30 10 190 250", light(False)), "lt_glass": ("30 10 190 250", light(True)), "pn": ("0 8 254 64", pn()), "neutrons": ("-80 -80 160 160", neutrons()),
    "tunnel": ("6 2 240 160", tunnel()), "nu": ("4 0 274 170", nu()), "alpha": ("-4 -4 250 128", alpha()), "feet": ("-44 -4 228 206", feet()),
    "ring10": ("-84 -84 168 168", rings(10)), "ring11": ("-120 -120 240 240", rings(11)), "suit": ("-6 0 152 140", suit()), "tansu": ("-4 -4 128 140", tansu()), "tansu_s": ("-4 -4 128 140", sign_full()), "electron": ("-20 -20 40 40", el(0, 0, 17)), "nucleus": ("-20 -20 40 40", nuc(0, 0, 17)),
}
FIG.update({"zoomwall": ("-4 0 396 194", zoomwall()), "hair": ("-4 0 648 150", hair()), "scale": ("-8 20 416 190", scale()), "shrink": ("0 6 178 122", shrink()),
            "fall": ("0 10 940 226", fall()), "foil_b": ("10 0 345 190", FCOR + foil0), "foil_ar": ("10 0 345 190", FCOR + foil_ar), "foil_rd": ("10 0 345 190", FCOR + foil_rd)})
FIG = {k: (vb, DEF + s) for k, (vb, s) in FIG.items()}

if __name__ == "__main__":
    os_.FIG.clear(), os_.FIG.update(FIG)
    if len(sys.argv) > 3:  # 見本を1枚に並べる
        Path(sys.argv[2]).mkdir(parents=True, exist_ok=True)
        t = Path(sys.argv[2], "t_scenes.txt")
        t.write_text("".join(f"{i+1}: {n} 自作={n} @-\n" for i, n in enumerate(FIG)), encoding="utf-8")
        sys.argv[1:] = [str(t), sys.argv[2]]
    os_.main()
