"""夜空の回の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_yozora_figs.py scripts/naze_yozora_scenes.txt <作業フォルダ>
色: 黄=星の光、薄赤=熱い、水色=目に見えない始まりの光。部品は naze_myouji_figs.py、書き出しは naze_osu_figs.py、日本の形は Natural Earth"""
import importlib.util, json, math, random, urllib.request
from pathlib import Path

spec = importlib.util.spec_from_file_location("my", Path(__file__).with_name("naze_myouji_figs.py"))
my = importlib.util.module_from_spec(spec)
my.lines_only = True
spec.loader.exec_module(my)
os_, P, L, CI, g, T, R, INK = my.os_, my.P, my.L, my.CI, my.g, my.T, my.R, my.INK
YE, PK, BL, OR = "#FFE45C", "#FF8082", "#7FE0FF", "#FFB04D"
NAVY = "#142060"
W2 = 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round"'
W3 = 'stroke="#fff" stroke-width="4" stroke-linejoin="round"'
DEFS = ('<defs><radialGradient id="sun"><stop offset="0" stop-color="#FFFBE0"/><stop offset=".55" stop-color="#FFE45C"/><stop offset="1" stop-color="#FFB04D"/></radialGradient>'
        '<radialGradient id="hot"><stop offset="0" stop-color="#FFE9A8"/><stop offset=".6" stop-color="#FF9A5C"/><stop offset="1" stop-color="#E8504A"/></radialGradient>'
        '<radialGradient id="halo"><stop offset="0" stop-color="#FFE45C" stop-opacity=".9"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>')
rnd = random.Random


def sun(x, y, r, halo=True):
    return (CI(x, y, r * 1.8, "url(#halo)", "") if halo else "") + CI(x, y, r, "url(#sun)", "")


def star(x, y, r, c=YE):
    p = [(x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return P("M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in p) + "Z", c, "")


def earth(x, y, r, hot=False):
    a, b = ("#C8402F", "#FF9A4D") if hot else ("#4E9BD8", "#77C17B")
    s = CI(x, y, r, a, W2)
    k = r / 40
    return s + g(x - r, y - r, P("M14 22Q26 8 42 12Q46 22 36 30Q30 42 20 38Q10 34 14 22ZM46 44Q60 38 68 46Q66 62 54 68Q44 60 46 44Z", b, ""), k)


def sky(kind):
    q, s = rnd(4), ""
    if kind == "full":
        s = R(0, 0, 200, 130, "#FFE88A", 10)
        for j in range(8):
            for i in range(12):
                s += CI(i * 18 + (j % 2) * 9 - 2, j * 18 + 2, 10.8, "url(#sun)", "")
        s = '<g clip-path="url(#sk)">' + s + "</g>"
    else:
        s = R(0, 0, 200, 130, NAVY, 10, "")
        for _ in range(42):
            s += CI(q.uniform(8, 192), q.uniform(8, 122), q.choice((1.2, 1.6, 2.4)), "#FFF6CF", "")
        if kind == "far":
            s += "".join(L(f"M{x} 65H{x+9}", BL, 3) for x in (56, 74, 92)) + P("M50 65L62 57V73Z", BL, "") + CI(150, 65, 22, "none", f'stroke="{BL}" stroke-width="3" stroke-dasharray="6 5"') + star(150, 65, 12)
    return ("-4 -4 208 138", DEFS + '<defs><clipPath id="sk"><rect width="200" height="130" rx="10"/></clipPath></defs>' + s + R(0, 0, 200, 130, "none", 10, W3))


def trunk(x, w, base, c, top=0):
    return P(f"M{x-w/2} {top}H{x+w/2}L{x+w*.62} {base}H{x-w*.62}Z", c, "") + L(f"M{x-w*.1} {top+8}V{base-14}", "#00000033", max(1, w * .1))


def forest(mode):
    q = rnd(11)
    s = R(0, 0, 220, 140, {"few": "#CFE8F2", "full": "#2A2A22", "fire": "#FF7A3D"}[mode], 8, "")
    if mode == "fire":
        s += "".join(CI(q.uniform(0, 220), q.uniform(10, 110), q.uniform(14, 30), c, 'opacity=".55"') for c in ("#FFB04D", "#FFE45C", "#FF5A45") * 6)
    s += R(0, 108, 220, 32, "#5E7D3E" if mode != "full" else "#33442A", 0, "")
    if mode == "full":
        for n, w, base, c in ((44, 8, 104, "#3F3628"), (24, 13, 110, "#57462F")):
            s += "".join(trunk((i + .5) * 220 / n + q.uniform(-1.5, 1.5), w, base, c) for i in range(n))
    if mode == "fire":
        s += "".join(trunk(x, 9, 110, "#4A3524") for x in (14, 52, 88, 122, 150, 186, 210))
    s += "".join(trunk(x, 20, 130, "#8A5E3B") for x in (32, 78, 132, 176))
    return ("-4 -4 228 148", '<defs><clipPath id="fo"><rect width="220" height="140" rx="8"/></clipPath></defs><g clip-path="url(#fo)">' + s + "</g>" + R(0, 0, 220, 140, "none", 8, W3))


def eye(x, y, k=1, iris="#4E8FB3"):
    return g(x, y, P("M0 20Q30 -12 60 20Q30 52 0 20Z", "#fff", 'stroke="#2B2B33" stroke-width="2.5"') + CI(30, 20, 14, iris, "") + CI(30, 20, 6.5, INK, "") + CI(26, 15, 3.4, "#fff", ""), k)


def sight():
    s = R(0, 0, 520, 116, NAVY, 10, W3) + L("M80 58H452", YE, 5) + P("M86 58L104 46V70Z", YE, "")
    q = rnd(2)
    s += "".join(CI(x + q.uniform(-14, 14), y, r, "#FFF6CF", "") for x, y, r in ((130, 28, 6), (170, 92, 6), (215, 20, 5), (250, 88, 5), (290, 32, 4), (330, 86, 4), (365, 26, 3), (395, 92, 3), (430, 20, 3), (440, 96, 3)))
    return ("-4 -4 528 124", DEFS + s + eye(14, 36, 1.05) + sun(468, 58, 13))


def shells(n):
    rs = {2: (50, 96), 3: (40, 70, 100), 6: (24, 40, 56, 72, 88, 104)}[n]
    s = CI(0, 0, 112, NAVY, W3)
    for k, r in enumerate(rs, 1):
        s += CI(0, 0, r, "none", 'stroke="#8FA3C7" stroke-width="2" stroke-dasharray="5 4"')
        m = 4 * k * k if n < 6 else 6 * k
        m = {2: (4, 16), 3: (4, 16, 36)}.get(n, (6, 12, 18, 24, 30, 36))[k - 1]
        size = {2: (13, 7), 3: (12, 6.5, 4.4)}.get(n, (6, 5.5, 5, 4.6, 4.2, 4))[k - 1]
        s += "".join(CI(r * math.cos(2 * math.pi * i / m + k), r * math.sin(2 * math.pi * i / m + k), size, "url(#sun)", "") for i in range(m))
    return ("-116 -116 232 232", DEFS + s + earth(0, 0, 15 if n < 6 else 11))


def suns():
    s = R(0, 0, 220, 130, "#FFD24A", 10) + "".join(CI(8 + i * 12 + (j % 2) * 6, 7 + j * 11.4, 6.4, "url(#sun)", 'stroke="#F08A24" stroke-width=".8"') for j in range(11) for i in range(18))
    return ("-4 -4 228 138", DEFS + '<defs><clipPath id="su"><rect width="220" height="130" rx="10"/></clipPath></defs><g clip-path="url(#su)">' + s + "</g>" + R(0, 0, 220, 130, "none", 10, W3))


def earth_hot():
    s = "".join(L(f"M{60*math.cos(a)+80:.0f} {60*math.sin(a)+70:.0f}L{46*math.cos(a)+80:.0f} {46*math.sin(a)+70:.0f}", YE, 6) for a in [i * math.pi / 6 for i in range(12)])
    s += "".join(sun(80 + 74 * math.cos(a), 70 + 74 * math.sin(a), 8) for a in [i * math.pi / 6 for i in range(12)])
    return ("-12 -22 184 184", DEFS + s + earth(80, 70, 40, True))


def earth_cool():
    s = sun(18, 74, 20) + L("M44 74H66M66 74l-9 -7M66 74l-9 7", YE, 6)
    s += "".join(L(f"M{150+18*math.cos(a):.0f} {74+44*math.sin(a):.0f}q12 {10*math.sin(a)-6:.0f} 20 {12*math.sin(a):.0f}t20 {12*math.sin(a):.0f}", BL, 6) for a in (-1.1, -.4, .4, 1.1))
    return ("-18 10 230 128", DEFS + s + earth(112, 74, 40))


def dome():
    s = P("M10 110Q14 8 110 8Q206 8 210 110Z", NAVY, W3) + L("M2 110H218", "#fff", 5)
    s += "".join(star(110 + 88 * math.cos(a), 110 - 90 * math.sin(a), 8) for a in (.35, .8, 1.25, 1.75, 2.25, 2.75))
    return ("-4 0 228 116", s + g(94, 70, P("M0 40V18L16 4L32 18V40Z", "#E3DDCB", W2), 1))


def nodome():
    q, s = rnd(6), ""
    for _ in range(34):
        x, y = q.uniform(4, 216), q.uniform(4, 96)
        s += star(x, y, q.choice((4, 6, 8)))
    return ("-6 -4 232 120", s + L("M2 112H218", "#fff", 5) + g(94, 72, P("M0 40V18L16 4L32 18V40Z", "#E3DDCB", W2), 1))


def edge(on):
    q = rnd(3)
    s = "".join(star(x, y, 6) for x, y in ((40, 24), (66, 14), (84, 34), (56, 44), (34, 46), (72, 54)))
    if on:
        return ("-6 -4 132 76", R(2, 0, 116, 68, NAVY, 34, 'stroke="#fff" stroke-width="4"') + s)
    s += "".join(star(x, y, 6) for x, y in ((8, 14), (12, 56), (110, 20), (106, 50)))
    return ("-26 -4 172 76", s + "".join(L(d, "#fff", 5) for d in ("M-4 34H-20M-20 34l8 -7M-20 34l8 7", "M124 34H140M140 34l-8 -7M140 34l-8 7")))


def lenarea():
    s = R(0, 44, 92, 24, YE, 3, W2) + "".join(L(f"M{8+i*11} 44v{12 if i%2 else 8}", INK, 2.5) for i in range(8)) + T(46, 104, "長さ", 28, "#fff")
    s += T(118, 70, "≠", 40, PK) + R(146, 14, 74, 60, BL, 3, W2) + "".join(L(f"M{146+i*18.5} 14V74", "#ffffffaa", 2) for i in (1, 2, 3)) + "".join(L(f"M146 {14+i*20}H220", "#ffffffaa", 2) for i in (1, 2)) + T(183, 104, "面積", 28, "#fff")
    return ("-4 6 232 106", s)


def cloud(x, y, k, c="#7A6A5C", extra='stroke="#C9B9A6" stroke-width="3"'):
    return g(x, y, P("M10 60Q-8 52 4 36Q-2 16 22 18Q32 0 50 12Q74 4 74 28Q92 40 74 56Q60 72 42 62Q24 72 10 60Z", c, extra), k)


def dust():
    s = R(0, 0, 640, 122, NAVY, 10, W3) + sun(70, 60, 24) + L("M112 60H268", YE, 8) + L("M396 60H520", "#ffffff66", 4)
    s = s.replace(L("M396 60H520", "#ffffff66", 4), f'<path d="M396 60H520" stroke="#8FA3C7" stroke-width="4" stroke-dasharray="4 12" fill="none"/>')
    return ("-4 -4 648 130", DEFS + s + cloud(272, 10, 1.4) + earth(572, 60, 32))


def cloth():
    s = sun(196, 30, 20) + "".join(L(f"M{180-i*16} {52+i*4}l-14 20", YE, 5) for i in range(3)) + P("M0 122Q60 104 230 122V146H0Z", "#E8CF96", W2)
    s += P("M24 116L62 92L150 96L128 124Z", "#1E1E26", W2) + "".join(L(f"M{58+i*26} 86q-7 -8 0 -16t0 -16", PK, 5) for i in range(3))
    return ("-4 -10 240 160", DEFS + s)


def grain(n):
    c, e = (("#7A6A5C", 'stroke="#C9B9A6" stroke-width="3"'), ("#D9573F", 'stroke="#FFC2A8" stroke-width="3"'), ("url(#sun)", 'stroke="#fff" stroke-width="3"'))[n - 1]
    s = (CI(60, 56, 74, "url(#halo)", "") if n == 3 else "") + cloud(12, 8, 1.15, c, e)
    if n > 1:
        s += "".join(L(f"M{40+i*20} -2q-6 -7 0 -14", PK if n == 2 else YE, 5) for i in range(3))
    return ("-14 -20 148 152", DEFS + s)


def hid_sun():
    return ("-6 -4 172 130", DEFS + sun(80, 56, 40, False) + cloud(-6, 16, 1.15, "#5C5048") + cloud(66, 2, 1.15, "#6B5D53") + cloud(36, 40, 1.1, "#4C423B"))


def podium():
    s = CI(64, 26, 17, "#fff", 'stroke="#2B2B33" stroke-width="2.5"') + P("M36 92Q36 48 64 48Q92 48 92 92Z", "#4B5570", W2) + R(30, 72, 68, 14, "#A0703F", 3, W2) + P("M38 86H90L84 136H44Z", "#8A5A36", W2)
    s += CI(58, 24, 2.2, INK, "") + CI(70, 24, 2.2, INK, "") + L("M58 32Q64 38 70 32", INK, 2.6) + star(112, 26, 10) + star(16, 34, 8) + star(108, 58, 6)
    return ("-2 0 132 140", s)


def crowd60():
    s = "".join(g((i % 12) * 17, (i // 12) * 24, CI(8, 6, 6, "#fff", 'stroke="#2B2B33" stroke-width="1.4"') + P("M-1 24Q-1 13 8 13Q17 13 17 24Z", ("#8FA3C7", "#C9A27A", "#9AB58A")[i * 7 % 3], 'stroke="#2B2B33" stroke-width="1.4"')) for i in range(60))
    return ("-4 -4 212 128", s)


def earth7():
    s = earth(80, 70, 38)
    s += "".join(f'<ellipse cx="80" cy="{70+(i-3)*8}" rx="{62-abs(i-3)*2}" ry="16" fill="none" stroke="{YE}" stroke-width="3.6" stroke-dasharray="104 220" stroke-dashoffset="0"/>' for i in range(7))
    s = "".join(f'<path d="M{18+abs(i-3)*2} {70+(i-3)*9}A{62-abs(i-3)*2} 15 0 0 0 {142-abs(i-3)*2} {70+(i-3)*9}" fill="none" stroke="{YE}" stroke-width="4" stroke-linecap="round"/>' for i in range(7))
    return ("6 22 148 114", earth(80, 70, 40) + s + P("M146 58L132 50L134 66Z", YE, ""))


def horizon():
    q, s = rnd(8), ""
    pts = []
    while len(pts) < 90:
        x, y = q.uniform(-128, 128), q.uniform(-112, 112)
        if math.hypot(x, y) > 22 and abs(math.hypot(x, y) - 78) > 7:
            pts.append((x, y))
    s = R(-134, -118, 268, 236, "#121C54", 12, 'stroke="#ffffff88" stroke-width="2"') + CI(0, 0, 78, "#1B2A5C", f'stroke="{YE}" stroke-width="5" stroke-dasharray="11 7"')
    s += "".join(CI(x, y, 3.6, YE if math.hypot(x, y) < 78 else "#6C7280", "") for x, y in pts)
    return ("-138 -122 276 244", s + earth(0, 0, 13))


def manystars():
    q = rnd(1)
    s = R(0, 0, 200, 120, NAVY, 10, W3) + "".join(CI(q.gauss(100, 48) % 196 + 2, q.gauss(60, 26) % 116 + 2, q.choice((.9, 1.3, 1.8, 2.4)), q.choice(("#fff", YE, "#FFF6CF", "#BFD9FF")), "") for _ in range(620))
    return ("-4 -4 208 128", s)


def japan(folder, kobe):
    f = folder / "ne_10m_land.geojson"
    if not f.exists():
        urllib.request.urlretrieve("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_land.geojson", f)
    X, Y = lambda x: (x - 133.6) * 41, lambda y: (37.1 - y) * 50
    d = ""
    for ft in json.loads(f.read_text(encoding="utf-8"))["features"]:
        ge = ft["geometry"]
        for po in ([ge["coordinates"]] if ge["type"] == "Polygon" else ge["coordinates"]):
            if min(x for x, _ in po[0]) > 128 and max(x for x, _ in po[0]) < 147 and min(y for _, y in po[0]) > 30 and max(y for _, y in po[0]) < 46:
                d += "M" + "L".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in po[0]) + "Z"
    tx, ty, kx, ky = X(139.69), Y(35.68), X(135.19), Y(34.69)
    s = R(0, 0, 310, 194, "#2C4A6E", 10, "") + P(d, "#8FB58A", 'stroke="#2B2B33" stroke-width="1.2"')
    if kobe:
        s += f'<path d="M{tx} {ty}L{kx} {ky}" stroke="#fff" stroke-width="4" stroke-dasharray="9 7" fill="none"/>' + CI(kx, ky, 9, "url(#sun)", 'stroke="#2B2B33" stroke-width="2"') + T(kx - 4, ky + 38, "神戸", 25, "#fff", extra='stroke="#2B2B33" stroke-width="5" paint-order="stroke"')
    s += CI(tx, ty, 9, "url(#sun)", 'stroke="#2B2B33" stroke-width="2"') + T(tx + 2, ty - 18, "東京", 25, "#fff", extra='stroke="#2B2B33" stroke-width="5" paint-order="stroke"')
    return ("-4 -4 318 202", DEFS + '<defs><clipPath id="jp"><rect width="310" height="194" rx="10"/></clipPath></defs><g clip-path="url(#jp)">' + s + "</g>" + R(0, 0, 310, 194, "none", 10, W3))


def galaxy(x, y, k, rot=-20, c="#BFD9FF"):
    s = f'<ellipse rx="40" ry="15" fill="{c}" opacity=".35"/><ellipse rx="28" ry="10" fill="{c}" opacity=".6"/>' + CI(0, 0, 8, "#FFF3C4", "")
    s += L("M-36 4Q-20 -14 4 -8M36 -4Q20 14 -4 8", "#fff", 2.6)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">{s}</g>'


def field():
    s = R(0, 0, 220, 130, "#BFE0F0", 10, "") + P("M0 84Q110 66 220 84V130H0Z", "#86AE5C", "") + P("M0 104Q110 90 220 108V130H0Z", "#6E9A4B", "")
    s += R(150, 58, 6, 26, "#7A5230", 0, "") + CI(153, 50, 15, "#3F7A45", "")
    return ("-4 -4 228 138", '<defs><clipPath id="fi"><rect width="220" height="130" rx="10"/></clipPath></defs><g clip-path="url(#fi)">' + s + "</g>" + R(0, 0, 220, 130, "none", 10, W3))


def tap(on, wide=1.0):
    w = 190 * wide
    s = P(f"M4 78V140H{w}V78", "#ffffff18", 'stroke="#fff" stroke-width="6" stroke-linejoin="round"')
    s += R(8, 133 if not on else 126, w - 12, 5 if not on else 12, YE, 0, "")
    t = R(0, 14, 40, 16, "#C9CDD6", 3, W2) + P("M34 12H62Q78 12 78 30V44H60V34Q60 30 54 30H34Z", "#C9CDD6", W2) + R(40, 0, 8, 14, "#9AA3B2", 1, "") + R(28, -7, 32, 9, PK if not on else YE, 4, W2)
    s += g(w * .36 - 40, 6, t)
    if on:
        s += L(f"M{w*.36+29} 54V122", YE, 13)
    else:
        s += CI(w * .36 + 29, 66, 4.5, YE, "")
    return (f"-3 -6 {w+10:.0f} 152", s)


def speck():
    return ("-4 -4 168 168", CI(80, 80, 78, "#121C54", W3) + CI(98, 62, 2.2, YE, "") + CI(98, 62, 13, "none", f'stroke="{YE}" stroke-width="3"'))


def mount():
    s = P("M0 140L78 20L108 62L130 38L200 140Z", "#6C7E8C", W2) + P("M78 20L56 54L70 48L80 60L92 46L98 48Z", "#fff", "")
    s += L("M78 22V-26", "#fff", 5) + P("M80 -26L122 -14L80 0Z", YE, W2)
    return ("-4 -32 208 178", s)


def burn():
    f = P("M100 -4Q150 30 138 74Q170 62 160 34Q206 84 160 124Q100 152 42 124Q-4 86 40 36Q36 62 62 70Q52 28 100 -4Z", "#FF6A45", "") + P("M100 34Q132 60 124 92Q100 120 74 92Q70 62 100 34Z", YE, "")
    return ("-2 -10 206 158", f + galaxy(100, 92, 1.2))


def expand():
    s = R(0, 0, 420, 100, NAVY, 10, W3) + galaxy(140, 50, 1) + galaxy(280, 50, 1, 25)
    return ("-4 -4 428 108", s + L("M84 50H28M28 50l14 -12M28 50l14 12", "#fff", 7) + L("M336 50H392M392 50l-14 -12M392 50l-14 12", "#fff", 7))


def wave(n, c, w=230):
    h, st = 30, w / n / 4
    d = f"M0 40" + "".join(f"q{st:.2f} {-h if i % 2 == 0 else h} {2*st:.2f} 0" for i in range(n * 2))
    return ("-6 0 %d 80" % (w + 12), L(d, "#1A1A22", 13) + L(d, c, 8))


def coupon():
    s = P("M4 4H196V34Q184 46 196 58V88H4V58Q16 46 4 34Z", "#FFF6DC", 'stroke="#2B2B33" stroke-width="3"') + f'<path d="M52 8V84" stroke="{PK}" stroke-width="3" stroke-dasharray="6 5"/>'
    return ("0 0 200 92", s + T(28, 60, "券", 30, PK) + T(124, 62, "半額", 46, "#E8303A"))


def zoomgap(cmb=False):
    q = rnd(4)
    s = R(0, 0, 320, 170, NAVY, 10, W3) + "".join(CI(q.uniform(8, 312), q.uniform(8, 162), q.choice((1.3, 1.8, 2.8)), "#FFF6CF", "") for _ in range(70))
    s += L("M230 122L276 164", "#8A5A36", 15)
    if cmb:
        s += CI(180, 78, 62, "#C8472F", "") + '<g clip-path="url(#zg)">' + "".join(CI(q.uniform(118, 242), q.uniform(16, 140), q.uniform(5, 13), c, 'opacity=".8"') for c in ("#FF9A5C", "#FFD27A", "#E8504A", "#FFB04D") * 22) + "</g>" + CI(180, 78, 62, "none", 'stroke="#fff" stroke-width="9"')
    else:
        s += CI(180, 78, 62, "#02030A", 'stroke="#fff" stroke-width="9"') + T(180, 100, "?", 62, BL)
    return ("-4 -4 328 178", '<defs><clipPath id="zg"><circle cx="180" cy="78" r="60"/></clipPath></defs>' + s)


def fog():
    q = rnd(9)
    s = CI(75, 75, 72, "url(#hot)", W3) + '<g clip-path="url(#fg)">' + "".join(CI(q.uniform(0, 150), q.uniform(0, 150), q.uniform(10, 24), c, 'opacity=".45"') for c in ("#FFD27A", "#FF7A4D", "#FFF1C4") * 12) + "</g>"
    return ("-1 -1 152 152", DEFS + '<defs><clipPath id="fg"><circle cx="75" cy="75" r="70"/></clipPath></defs>' + s)


def clear():
    s = CI(75, 75, 72, NAVY, W3) + "".join(L(d, YE, 6) for d in ("M20 48H122M122 48l-12 -9M122 48l-12 9", "M20 75H132M132 75l-12 -9M132 75l-12 9", "M20 102H122M122 102l-12 -9M122 102l-12 9"))
    return ("-1 -1 152 152", s)


def oven():
    s = R(0, 0, 170, 104, "#D9DEE7", 9, 'stroke="#2B2B33" stroke-width="3"') + R(12, 14, 104, 76, "#2B3340", 5, W2) + "".join(L(f"M{30+i*26} 30q-9 11 0 22t0 22", BL, 5) for i in range(3))
    s += CI(142, 32, 11, "#8D94A1", W2) + L("M142 32V24", INK, 3) + R(128, 56, 28, 8, "#8D94A1", 3, "") + R(128, 72, 28, 8, "#8D94A1", 3, "") + R(16, 104, 18, 7, "#8D94A1", 0, "") + R(136, 104, 18, 7, "#8D94A1", 0, "")
    return ("-3 -3 176 117", s)


def dice400():
    q = rnd(5)
    s = P("M0 40L60 8L160 22L160 122L98 160L0 134Z", "#ffffff20", W3) + L("M0 40L98 58L160 22M98 58V160", "#fff", 4)
    s += "".join(CI(q.uniform(8, 150), q.uniform(50, 122), 2.6, BL, "") for _ in range(170))
    return ("-4 2 168 164", s)


def wall_earth():
    q = rnd(7)
    s = R(0, 0, 330, 170, "#E8603F", 10, "") + "".join(CI(q.uniform(0, 330), q.uniform(0, 170), q.uniform(14, 34), c, 'opacity=".5"') for c in ("#FFB04D", "#FFE08A", "#FF5A45") * 18)
    return ("-4 -4 338 178", '<defs><clipPath id="we"><rect width="330" height="170" rx="10"/></clipPath></defs><g clip-path="url(#we)">' + s + "</g>" + R(0, 0, 330, 170, "none", 10, W3) + earth(165, 85, 46, True))


def eye_x():
    return ("-6 -14 152 118", eye(0, 0, 2.3) + L("M8 98L132 -6", PK, 11))


def noise():
    q = rnd(3)
    d = "M100 60" + "".join(f"L{104+i*5} {60+q.uniform(-34, 34):.0f}" for i in range(22)) + "L216 60"
    s = P("M4 42H28L58 16V104L28 78H4Z", "#fff", 'stroke="#2B2B33" stroke-width="3"') + L("M70 42Q80 60 70 78M80 32Q96 60 80 88", "#fff", 5)
    return ("0 10 224 100", s + L(d, "#1A1A22", 9) + L(d, PK, 5))


def zodi():
    q = rnd(12)
    s = R(0, 0, 240, 130, NAVY, 10, W3) + sun(30, 65, 20)
    for _ in range(90):
        x, y = q.uniform(62, 230), q.uniform(12, 118)
        s += CI(x, y, q.choice((1.6, 2.2, 3)), "#FFE9A8", 'opacity=".85"')
    return ("-4 -4 248 138", DEFS + s + earth(170, 65, 19))


def probe():
    s = P("M24 58L58 34L82 62L48 88Z", "#E0A93A", W2) + P("M52 22Q88 10 102 46Q82 50 70 40Q58 34 52 22Z", "#fff", 'stroke="#2B2B33" stroke-width="3"') + L("M82 34L104 14", "#fff", 5) + CI(106, 12, 5, PK, "")
    return ("-4 2 120 108", s + R(-2, 78, 40, 13, "#8D94A1", 3, W2 + ' transform="rotate(-36 18 84)"'))


def coin():
    s = CI(60, 60, 56, "#C9CDD6", 'stroke="#fff" stroke-width="4"') + CI(60, 60, 47, "none", 'stroke="#8D94A1" stroke-width="3"')
    return ("0 0 120 120", s + T(60, 84, "1", 66, "#6C7280"))


def sofa():
    c, d = "#A8566A", "#8A3F55"
    s = R(20, 40, 200, 76, d, 18, W2) + R(8, 74, 40, 62, c, 14, W2) + R(192, 74, 40, 62, c, 14, W2) + R(40, 94, 160, 40, c, 8, W2) + R(24, 134, 14, 14, "#5A3A28", 2, "") + R(202, 134, 14, 14, "#5A3A28", 2, "")
    s += galaxy(120, 66, 1.75, -8) + L("M98 66Q105 72 112 66M126 64Q133 70 140 64", INK, 4) + L("M114 78Q120 83 126 77", INK, 3.4)
    s += P("M50 88Q120 74 194 88V126Q120 138 50 126Z", "#7FB0D8", W2) + "".join(L(f"M{70+i*28} 85V129", "#ffffff88", 4) for i in range(5))
    return ("2 -8 236 160", s + T(196, 30, "Z", 30, "#fff") + T(220, 10, "Z", 20, "#fff"))


def curtain():
    q = rnd(4)
    s = R(0, 0, 220, 130, NAVY, 4, "") + "".join(CI(q.uniform(50, 170), q.uniform(24, 122), q.choice((1.6, 2.4, 3)), "#FFF6CF", "") for _ in range(30))
    c = P("M0 0H76Q70 74 34 92Q46 112 44 130H0Z", "#C8404A", W2) + "".join(L(f"M{12+i*17} 14Q{12+i*14} 66 {8+i*8} 92", "#8E2A35", 3) for i in range(4))
    s += c + f'<g transform="translate(220 0) scale(-1 1)">{c}</g>' + R(-6, -8, 232, 20, "#A8323E", 4, W2)
    return ("-10 -12 240 146", s)


def star_dead():
    return ("-4 -4 128 128", CI(60, 60, 50, "#5C5F6B", 'stroke="#fff" stroke-width="4"') + "".join(L(d, "#FF8A5C", 4) for d in ("M34 40L52 56L46 74", "M74 34L70 56L88 66", "M52 88L66 78L78 90")))


F = os_.FIG
F.clear()
F.update({
    "sky_full": sky("full"), "sky_real": sky("real"), "farstar": sky("far"), "forest1": forest("few"), "forest2": forest("full"), "forest_fire": forest("fire"),
    "sight": sight(), "shell2": shells(2), "shell3": shells(3), "shell6": shells(6), "suns": suns(), "earth_hot": earth_hot(), "earth_cool": earth_cool(),
    "dome": dome(), "nodome": nodome(), "edge": edge(True), "noedge": edge(False), "lenarea": lenarea(), "dust": dust(), "cloth": cloth(),
    "grain1": grain(1), "grain2": grain(2), "grain3": grain(3), "hid_sun": hid_sun(), "podium": podium(), "crowd60": crowd60(), "earth7": earth7(), "horizon": horizon(),
    "manystars": manystars(), "galx": ("-4 -4 228 138", R(0, 0, 220, 130, "#121C54", 10, W3) + galaxy(46, 34, .7) + galaxy(170, 46, .8, 30) + galaxy(92, 102, .65, 5)), "field": field(),
    "tap_on": tap(True), "tap_off": tap(False), "pool_wet": tap(False, 2.2), "speck": speck(), "mount": mount(), "burn": burn(), "expand": expand(),
    "wave_b": wave(8, "#6FA8FF"), "wave_r": wave(3, "#FF6A5C"), "wave_s": wave(12, PK), "wave_m": wave(1, BL), "coupon": coupon(), "zoomgap": zoomgap(), "gap_cmb": zoomgap(True),
    "fog": fog(), "clear": clear(), "oven": oven(), "dice400": dice400(), "wall_earth": wall_earth(), "eye_x": eye_x(), "noise": noise(), "zodi": zodi(), "probe": probe(), "coin": coin(),
    "sofa": sofa(), "curtain": curtain(), "star_dead": star_dead(),
})
# ---- 2026年12月30日の組み直しで足した大きな図 ----
cor = lambda w, h: f'<path d="M0 0h1v1H0ZM{w-1} {h-1}h1v1h-1Z" fill="#fff" fill-opacity=".02"/>'
box = lambda w, h, s: (f"-3 -3 {w+6} {h+6}", DEFS + cor(w, h) + s)
tip = lambda x, y, a, c="#fff", w=6: L("".join(f"M{x} {y}L{x-14*math.cos(a+d):.1f} {y-14*math.sin(a+d):.1f}" for d in (.6, -.6)), c, w)
AR = lambda x1, y1, x2, y2, c="#fff", w=6: L(f"M{x1} {y1}L{x2} {y2}", c, w) + tip(x2, y2, math.atan2(y2 - y1, x2 - x1), c, w)
in_ = lambda n, x, y, k: g(x, y, F[n][1], k)


def split():
    """左半分=星でうまった空、右半分=本物の夜空"""
    q = rnd(4)
    s = '<clipPath id="sp"><rect width="380" height="200" rx="12"/></clipPath><g clip-path="url(#sp)">' + R(0, 0, 190, 200, "#FFE88A", 0, "")
    s += "".join(CI(i * 22 + (j % 2) * 11 - 2, j * 21 + 2, 13, "url(#sun)", "") for j in range(11) for i in range(9)) + R(190, 0, 190, 200, NAVY, 0, "")
    s += "".join(CI(q.uniform(200, 372), q.uniform(8, 192), q.choice((1.6, 2.2, 3.2)), "#FFF6CF", "") for _ in range(34))
    return box(380, 200, s + "</g>" + R(0, 0, 380, 200, "none", 12, W3) + L("M190 0V200", "#fff", 6))


def mailway():
    """手紙。近所は着いた、外国はまだ途中"""
    ev = lambda x, y: g(x, y, R(0, 0, 34, 24, "#FFFDF4", 3, 'stroke="#2B2B33" stroke-width="2.5"') + L("M2 3L17 14L32 3", INK, 2.5), 1)
    hs = lambda x, y, c: g(x, y, R(4, 22, 40, 30, "#F4E3C6", 0, 'stroke="#2B2B33" stroke-width="2.5"') + P("M-2 24L24 2L50 24Z", c, 'stroke="#2B2B33" stroke-width="2.5"') + R(18, 34, 12, 18, "#8A5A36", 0, ""))
    s = g(0, 74, R(26, 44, 12, 40, "#8A5A36", 0, "") + R(0, 0, 64, 46, "#5C8FE6", 10, W2) + R(8, 20, 48, 5, INK, 2, "") + R(60, -10, 6, 30, "#C9CDD6", 0, "") + R(60, -14, 24, 14, "#F0424E", 2, ""))
    s += L("M92 40H330M92 104H330M92 168H330", "#ffffff55", 3)
    s += hs(140, 14, "#E8504A") + ev(94, 28) + hs(256, 78, "#4E8FB3") + ev(164, 92) + hs(334, 142, "#6E9A55") + ev(268, 156)
    s += AR(136, 40, 134, 40, YE) if False else ""
    return box(388, 200, s + AR(160, 104, 142, 104, YE) + AR(264, 168, 246, 168, YE) + L("M100 62l7 8l14 -18", "#7CE08A", 6))


def cells1000():
    s = ""
    for i in range(1000):
        x, y = i % 50 * 7.6, i // 50 * 9.6
        s += R(round(x, 1), round(y, 1), 5.6, 7.4, "#6C7280" if i != 524 else YE, 1, "")
    return box(380, 192, s + CI(24 * 7.6 + 2.8, 10 * 9.6 + 3.7, 15, "none", f'stroke="{YE}" stroke-width="4"'))


def siren():
    """遠ざかる救急車。うしろへのびる波は間が広い"""
    s = "".join(f'<path d="M{128+i*22} 44Q{146+i*22} 78 {128+i*22} 112" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>' for i, c in ()) 
    car = R(30, 44, 92, 52, "#fff", 6, 'stroke="#2B2B33" stroke-width="2.5"') + P("M30 60H10Q0 72 0 96H30Z", "#fff", 'stroke="#2B2B33" stroke-width="2.5"') + R(8, 66, 18, 14, "#8FD0F2", 2, "") + R(66, 54, 10, 32, "#F0424E", 0, "") + R(55, 65, 32, 10, "#F0424E", 0, "") + R(56, 34, 22, 10, "#F0424E", 3, "") + CI(28, 98, 12, INK, W2) + CI(96, 98, 12, INK, W2)
    s += g(20, 20, car)
    s += "".join(f'<path d="M{x} {76-h}Q{x+h*.55} 76 {x} {76+h}" stroke="#FF8A7A" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, h in ((158, 20), (192, 32), (230, 44), (272, 56)))
    ear = g(330, 40, P("M22 0Q50 0 48 26Q46 40 36 48Q32 66 18 66Q6 62 6 48V24Q6 4 22 0Z", "#F2C9A4", W2) + L("M16 26Q16 12 26 12Q36 14 34 26Q30 36 22 36", "#C98A6A", 4))
    return box(384, 136, s + ear + L("M4 134H380", "#fff", 5))


def lookback():
    """目から遠くへ。星、銀河、そして始まりの光の壁"""
    q = rnd(6)
    s = R(0, 0, 384, 150, NAVY, 12, W3) + '<clipPath id="lb"><rect width="384" height="150" rx="12"/></clipPath><g clip-path="url(#lb)">'
    s += "".join(CI(q.uniform(330, 384), q.uniform(0, 150), q.uniform(10, 24), c, 'opacity=".85"') for c in ("#FF9A5C", "#FFD27A", "#E8504A") * 14) + "</g>"
    s += f'<path d="M70 75H322" stroke="{YE}" stroke-width="5" stroke-dasharray="12 8" fill="none"/>' + eye(8, 56, .95) + sun(140, 75, 11) + galaxy(240, 75, .8)
    return box(384, 150, s)


def far80():
    s = L("M30 70H350", "#ffffff66", 4) + sun(26, 70, 20) + earth(92, 70, 16) + g(306, 24, probe()[1], .8)
    q = rnd(9)
    s += "".join(CI(q.uniform(50, 170), q.uniform(24, 116), q.choice((1.6, 2.4)), "#FFE9A8", 'opacity=".9"') for _ in range(60))
    return box(400, 140, s)


def coin23():
    """23m先の1円玉"""
    man = CI(20, 14, 13, "#F2C9A4", W2) + P("M4 78Q2 32 20 32Q38 32 36 78Z", "#4F7FB0", W2) + R(8, 76, 10, 36, "#33405E", 2, W2) + R(22, 76, 10, 36, "#33405E", 2, W2)
    s = g(0, 6, man) + L("M0 124H380", "#fff", 5) + f'<path d="M52 24H336" stroke="{YE}" stroke-width="4" stroke-dasharray="10 8" fill="none"/>'
    return box(384, 130, s + g(346, 8, coin()[1], .27) + CI(362, 24, 24, "none", f'stroke="{YE}" stroke-width="4"'))


def pool3(step):
    return tap(step == 0, 1.75)


def sum2():
    """2つの理由が合わさって夜は暗い"""
    s = g(10, 0, tap(False)[1], .74) + g(236, 6, eye_x()[1], .94) + L("M80 122Q80 150 180 164M300 122Q300 150 200 164", "#fff", 6) + tip(190, 172, math.pi / 2, "#fff", 6) + L("M190 156V172", "#fff", 6)
    return box(384, 176, s)


def dirty():
    """アンテナの中のハト"""
    s = P("M70 30L210 0V150L70 118Z", "#C9CDD6", W2) + P("M210 0H232V150H210Z", "#9AA3B2", W2) + R(20, 52, 52, 46, "#8D94A1", 4, W2) + L("M100 122V186M176 144V186M80 188H200", "#8D94A1", 9)
    d = lambda x, y, k: g(x, y, P("M0 26Q14 -4 40 6Q52 -4 60 8L70 14L58 18Q56 44 30 46L4 52Q10 40 0 26Z", "#fff", 'stroke="#2B2B33" stroke-width="2.5"') + CI(53, 10, 2.4, INK, ""), k)
    q = rnd(5)
    return box(250, 194, s + d(96, 58, .8) + d(146, 78, .8) + "".join(CI(q.uniform(90, 200), q.uniform(100, 120), 4, "#F3EEDC", "") for _ in range(12)))


F.update({"split": split(), "mailway": mailway(), "cells1000": cells1000(), "siren": siren(), "lookback": lookback(), "far80": far80(), "coin23": coin23(), "pool0": pool3(0), "pool1": pool3(1), "sum2": sum2(), "dirty": dirty()})
if __name__ == "__main__":
    import sys
    F["japan1"], F["japan2"] = japan(Path(sys.argv[2]), False), japan(Path(sys.argv[2]), True)
    os_.main()
