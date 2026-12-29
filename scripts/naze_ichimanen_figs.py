"""1万円札の回の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_ichimanen_figs.py scripts/naze_ichimanen_scenes.txt <作業フォルダ> <国の形 geo.json>
色: 黄=値打ち、薄赤=使えない、水色=国。部品は naze_jiyuishi_figs.py、書き出しは naze_osu_figs.py
geo.json は npm の world-atlas(countries-50m)から Iraq・Philippines・Palau・Micronesia の geometry を抜いたもの"""
import importlib.util, json, math, random, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("ji", Path(__file__).with_name("naze_jiyuishi_figs.py"))
ji = importlib.util.module_from_spec(spec)
ji.lines_only = True
spec.loader.exec_module(ji)
os_, P, L, CI, g, T, R, INK = ji.os_, ji.P, ji.L, ji.CI, ji.g, ji.T, ji.R, ji.INK
YE, PK, BL, NAVY, W2, W3, K2 = ji.YE, ji.PK, ji.BL, ji.NAVY, ji.W2, ji.W3, ji.K2
EL = lambda x, y, a, b, c, e="": f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {e}/>'


def bill(c, big, line="#6B5A3A", w=200, h=92, sub=""):
    """平らなお札。本物に似せず、数字と丸い人の形だけ"""
    s = R(0, 0, w, h, c, 5, K2) + R(7, 7, w - 14, h - 14, "none", 3, f'stroke="{line}" stroke-width="2.5"')
    s += EL(w - 42, h / 2, 24, 30, "#ffffff88", f'stroke="{line}" stroke-width="2.5"') + CI(w - 42, h / 2 - 7, 9, line, "") + P(f"M{w-58} {h/2+20}Q{w-58} {h/2+5} {w-42} {h/2+5}Q{w-26} {h/2+5} {w-26} {h/2+20}Z", line, "")
    return s + T((w - 66) / 2 + 4, h / 2 + (4 if sub else 11), big, 30, line) + (T((w - 66) / 2 + 4, h / 2 + 28, sub, 15, line) if sub else "")


V = "-4 -4 208 100"
note = lambda: bill("#EADFC0", "壱万円")
old = lambda: bill("#C9B48E", "25", "#5B4327", sub="古いお札")
new = lambda: bill("#BFE3D0", "新札", "#2F6B54")
o100 = lambda seal=False: bill("#D5C9A6", "百円", "#5A5B3C") + (R(12, 12, 26, 34, BL, 2, K2) + T(25, 36, "証", 18) if seal else "")


def ironcoins():
    s = ""
    for col, n in ((0, 4), (1, 6), (2, 5), (3, 3)):
        for i in range(n):
            y = 104 - i * 15
            s += EL(30 + col * 46, y, 25, 10, "#7E858F", K2) + EL(30 + col * 46, y - 4, 25, 10, "#A9B0BA", K2) + R(25 + col * 46, y - 7, 10, 6, INK, 0, "")
    return ("0 8 200 112", s)


def receipt():
    s = R(0, 0, 104, 130, "#F6EFD9", 4, K2) + T(52, 34, "預かり証", 21) + L("M16 50H88M16 66H88M16 82H60", "#A8997A", 4) + R(62, 88, 30, 30, "none", 3, 'stroke="#D9303F" stroke-width="4"') + T(77, 111, "店", 20, "#D9303F")
    return ("-4 -4 112 138", s)


def ticket():
    return ("-4 -4 158 108", P("M0 14Q0 0 14 0H136Q150 0 150 14V86Q150 100 136 100H14Q0 100 0 86Z", YE, K2) + CI(22, 50, 10, "#5A6072", K2) + T(88, 70, "38", 54))


def coat(there=True):
    s = R(0, 0, 150, 12, "#A9713F", 4, K2) + L("M75 12V26", "#C9CDD6", 6)
    if there:
        s += P("M75 24L112 40L132 104L112 110L104 82V160H46V82L38 110L18 104L38 40Z", "#C0563E", K2) + L("M75 40V160", INK, 3) + "".join(CI(84, y, 4, YE, "") for y in (70, 95, 120)) + P("M58 32L75 58L92 32L75 24Z", "#E9A27F", K2)
    else:
        s += L("M75 26Q92 26 90 40Q86 50 75 52L30 78H120L75 52", "#C9CDD6", 6) + P("M46 74H104V160H46Z", "none", 'stroke="#fff" stroke-width="4" stroke-dasharray="9 9" opacity=".75"')
    return ("-4 -4 158 170", s)


def stamp():
    s = R(0, 100, 130, 24, "#8A5A34", 5, K2) + P("M42 100Q54 70 44 44Q36 12 65 8Q94 12 86 44Q76 70 88 100Z", "#A9713F", K2)
    s += g(150, 28, CI(48, 48, 46, "#ffffffee", f'stroke="#D9303F" stroke-width="7"') + T(48, 69, "国", 58, "#D9303F"))
    return ("-4 0 254 130", s)


def seal():
    n = "".join(CI(x, y, 4, "#333a55", "") for x in range(0, 81, 10) for y in (0, 104)) + "".join(CI(x, y, 4, "#333a55", "") for y in range(0, 105, 10) for x in (0, 80))
    return ("-4 -4 88 112", R(0, 0, 80, 104, BL, 0, W2) + T(40, 50, "証紙", 27) + T(40, 82, "百円", 23) + n.replace("#333a55", "#ffffff"))


def many(n=26):
    q = random.Random(3)
    s = ""
    for i in range(n):
        s += f'<g transform="translate({q.uniform(0,190):.0f} {q.uniform(0,92):.0f}) rotate({q.uniform(-24,24):.0f} 30 14) scale(.36)">{bill("#BFE3D0", "新札", "#2F6B54")}</g>'
    return ("-16 -18 290 166", s)


def geo(name):
    d = json.loads(Path(sys.argv[3]).read_text())[name]
    return [r[0] for r in ([d["coordinates"]] if d["type"] == "Polygon" else d["coordinates"])]


def iraq():
    pt = lambda p: ((p[0] - 38.5) * 26, (37.6 - p[1]) * 31)
    r = max(geo("Iraq"), key=len)
    d = "M" + "L".join("%.1f %.1f" % pt(p) for p in r) + "Z"
    y = (37.6 - 35.3) * 31
    s = f'<defs><clipPath id="q"><path d="{d}"/></clipPath></defs>' + P(d, "#8D97B5", "") + f'<g clip-path="url(#q)"><path d="M110 -5H230V{y+14:.0f}L196 {y+12:.0f}L165 {y-14:.0f}L128 {y-34:.0f}Z" fill="{YE}"/></g>' + P(d, "none", W3)
    return ("-6 -6 284 272", s + T(163, 40, "北", 30) + T(166, 150, "南", 40, "#fff", extra='stroke="#1A1A22" stroke-width="6" paint-order="stroke"'))


def yapmap():
    """フィリピンの東の海。ヤップ(138.1,9.5) と パラオ(134.5,7.4)"""
    pt = lambda x, y: ((x - 117) * 15, (19 - y) * 15)
    s = R(0, 0, 380, 220, "#1D5C86", 10, W3) + '<defs><clipPath id="m"><rect x="2" y="2" width="376" height="216" rx="9"/></clipPath></defs><g clip-path="url(#m)">'
    s += "".join(P("M" + "L".join("%.1f %.1f" % pt(*p[:2]) for p in r) + "Z", "#8FB58A", 'stroke="#fff" stroke-width="1"') for r in geo("Philippines")) + "</g>"
    (ax, ay), (bx, by) = pt(138.1, 9.5), pt(134.5, 7.4)
    s += f'<path d="M{ax:.0f} {ay:.0f}L{bx:.0f} {by:.0f}" stroke="#fff" stroke-width="4" stroke-dasharray="7 6"/>' + CI(ax, ay, 8, YE, K2) + CI(bx, by, 7, "#fff", K2)
    t = lambda x, y, m, z, c="#fff", a="middle": T(x, y, m, z, c, a, 'stroke="#1A1A22" stroke-width="5" paint-order="stroke"')
    return ("-4 -4 388 228", s + t(ax, ay - 16, "ヤップ島", 25, YE) + t(bx - 14, by + 6, "パラオ", 20, a="end") + t(66, 212, "フィリピン", 17) + t(ax + 8, by + 22, "400キロ以上", 16))


def stone_body(x=False):
    s = EL(80, 82, 80, 76, "#8E8B80", K2) + EL(76, 78, 74, 70, "#B9B5A6", "") + EL(78, 80, 17, 16, "#3B3E4B", K2)
    s += "".join(L(d, "#98947F", 4) for d in ("M24 58Q40 44 56 48", "M104 30Q120 38 128 52", "M36 118Q56 132 74 128", "M112 112Q128 104 134 90"))
    return s + (L("M34 38L124 124M124 38L34 124", INK, 15) if x else "")


stone = lambda x=False: ("-14 0 188 170", EL(80, 158, 88, 10, "#5E8E4E", "") + stone_body(x))
wave = lambda y, w, c: P("M0 %d" % y + "".join(f"q{w/16:.1f} -9 {w/8:.1f} 0t{w/8:.1f} 0" for _ in range(4)) + "V178H0Z", c, "")


def sunk():
    s = R(0, 0, 290, 178, "#BFE6F5", 10, "") + wave(34, 290, "#2E86B5") + R(0, 90, 290, 88, "#1C5F8C", 0, "") + P("M0 156Q70 140 150 152T290 148V178H0Z", "#C9AE7A", "")
    s += g(112, 82, stone_body(), .46) if False else f'<g transform="translate(108 84) scale(.46) rotate(-12 80 80)">{stone_body()}</g>'
    s += "".join(CI(x, y, r, "none", 'stroke="#fff" stroke-width="2.5" opacity=".7"') for x, y, r in ((200, 74, 6), (210, 56, 4), (92, 70, 5))) + P("M40 112Q54 100 70 112L82 102V122L70 112Q54 124 40 112Z", "#F2A65A", K2)
    return ("-4 -4 298 186", s + R(0, 0, 290, 178, "none", 10, W3))


def raft():
    s = "".join(R(20, 104 + i * 11, 200, 11, "#A9713F", 5, K2) for i in range(2)) + f'<g transform="translate(66 14) scale(.58)">{stone_body()}</g>'
    s += L("M206 104V10", "#7A4E2B", 6) + P("M202 14Q150 40 200 92Z", "#F4EBD2", K2) + L("M0 130q15 -9 30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0", BL, 7)
    return ("-4 4 248 136", s)


def road(ok):
    s = R(0, 0, 230, 130, "#5E8E4E", 8, "") + P("M86 0H144L212 130H18Z", "#D8C9A4" if ok else "#8B6B45", K2)
    s += L("M115 12V30M115 48V72M115 90V120", "#fff", 7) if ok else "".join(EL(*a, "#4F3A24", "") for a in ((104, 26, 12, 6), (134, 52, 14, 7), (80, 76, 18, 9), (150, 98, 20, 9), (102, 114, 14, 7))) + "".join(CI(*a, "#B9B5A6", K2) for a in ((122, 82, 8), (60, 104, 9), (128, 18, 5)))
    return ("-4 -4 238 138", s + R(0, 0, 230, 130, "none", 8, W3))


def parcel():
    s = R(0, 30, 160, 100, "#D9B27C", 4, K2) + P("M0 30L18 6H142L160 30Z", "#EBCB9A", K2) + R(66, 6, 28, 124, "#C79A5E", 0, "") + CI(80, 82, 27, "#fff", K2) + R(74, 64, 12, 36, "#D9303F", 0, "") + R(62, 76, 36, 12, "#D9303F", 0, "")
    return ("-4 0 168 136", s)


def jar(c, txt):
    s = R(6, 26, 98, 104, "#ffffff55", 14, W3) + R(12, 44, 86, 80, c, 10, "") + R(0, 0, 110, 28, "#E8604F" if txt == "ジャム" else "#C9CDD6", 6, K2) + R(14, 66, 82, 36, "#FFF6DD", 3, K2) + T(55, 92, txt, 24 if len(txt) < 4 else 19)
    return ("-4 -4 118 140", s)


CIG = R(0, 0, 66, 12, "#fff", 3, K2) + R(0, 0, 18, 12, "#E0A25C", 3, K2)
cigs = lambda pts: ("-4 -4 226 116", "".join(g(x, y, CIG) for x, y in pts) + R(0, 0, 218, 108, "none", 0, ""))


def flour():
    return ("-4 -4 128 142", P("M10 24Q-6 80 6 132H114Q126 80 110 24Z", "#F1E6CC", K2) + P("M10 24Q20 0 60 4Q100 0 110 24Q60 36 10 24Z", "#DCCBA2", K2) + T(60, 92, "小麦粉", 28))


def person(a, x, y, c, fall=False):
    s = CI(0, -30, 13, "#fff", K2) + P("M-11 -16Q0 -22 11 -16L13 8H-11Z", c, K2) + L("M0 8H24V30" if not fall else "M0 6L18 20M4 4L24 8", INK, 11) + L("M0 8H24V30" if not fall else "M0 6L18 20M4 4L24 8", "#fff", 7) + CI(3, -32, 1.8, INK, "") + CI(8, -32, 1.8, INK, "")
    s += L("M2 -25Q6 -21 9 -25" if not fall else "M3 -23Q6 -27 9 -23", INK, 2)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">{s}</g>'


def ring(down=False):
    """後ろの人のひざに座る輪(上から順に並べた輪。中心を向く足もと)"""
    n, s = 12, ""
    cs = [YE, "#7FB6E8", "#9AD6A0", "#F2A65A"]
    q = random.Random(6)
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 104 if not down else 104 + q.uniform(-26, 22)
        a = math.degrees(t) + (0 if not down else q.uniform(-95, 95))
        s += person(a, 150 + r * 1.28 * math.sin(t), 140 - r * math.cos(t), cs[i % 4] if not down else "#A7AFC0", down)
    c = "次の人が" if not down else "次の人は？"
    st = 'stroke="#1A1A22" stroke-width="6" paint-order="stroke"'
    return ("-40 -14 380 308", s + T(150, 136 if not down else 150, c, 28, YE if not down else PK, extra=st) + (T(150, 170, "受け取る", 28, YE, extra=st) if not down else ""))


def pile():
    b = lambda x, y: R(x, y, 40, 17, "#EADFC0", 2, K2) + R(x + 15, y, 10, 17, "#fff", 0, 'stroke="#9A8A60" stroke-width="1"')
    s = "".join(b(i * 41, 92 - r * 18) for r in range(6) for i in range(9))
    s += L("M0 122H368M0 114V130M368 114V130", "#fff", 5) + L("M382 2V110M374 2H390M374 110H390", "#fff", 5)
    return ("-6 -4 400 140", s)


def ledger():
    s = R(0, 0, 330, 190, "#F4F6FA", 10, K2) + R(0, 0, 330, 40, "#2F6DA8", 10, K2) + T(165, 29, "銀行の記録", 23, "#fff")
    for i, (a, b, c) in enumerate((("給料", "＋", "#2F8F5B"), ("カード", "−", "#D9303F"), ("家賃", "−", "#D9303F"))):
        y = 78 + i * 44
        s += T(26, y, a, 26, INK, "start") + T(196, y, b, 30, c) + R(218, y - 20, 86, 22, c, 4, 'opacity=".75"') + (L(f"M16 {y+14}H314", "#C9CDD6", 2) if i < 2 else "")
    return ("-4 -4 338 198", s)


def goldtag():
    bar = P("M8 0H72L84 30H-4Z", "#F2C230", K2) + P("M16 6H64L68 14H12Z", "#FFE98A", "")
    s = "".join(g(x, y, bar) for x, y in ((0, 104), (92, 104), (184, 104), (46, 72), (138, 72), (92, 40)))
    s += L("M134 44L196 22", "#fff", 4) + R(188, 0, 116, 44, "#fff", 5, K2) + T(246, 31, "フランス", 25)
    return ("-8 -4 320 142", s)


def btc():
    return ("-4 -4 138 138", CI(65, 65, 62, "#F2A33A", K2) + CI(65, 65, 50, "none", 'stroke="#fff" stroke-width="4"') + f'<g transform="rotate(12 65 65)">{L("M52 32V98M70 24V34M58 24V34M70 96V106M58 96V106", "#fff", 8)}{L("M46 36H72Q88 36 88 50Q88 64 72 64H52M72 64Q92 64 92 80Q92 95 74 95H46", "#fff", 9)}</g>')


def torn(k):
    w = 200 * k
    e = "".join(f"L{w + (7 if i % 2 else -7):.0f} {i*11.5:.1f}" for i in range(9))
    s = f'<defs><clipPath id="t"><path d="M-4 -4H{w:.0f}{e}V96H-4Z"/></clipPath></defs>' + R(0, 0, 200, 92, "none", 5, 'stroke="#fff" stroke-width="3" stroke-dasharray="8 8" opacity=".8"')
    return (V, s + f'<g clip-path="url(#t)">{note()}</g>' + L("M%.0f 0" % w + e, INK, 3))


def ash():
    s = P("M0 92Q20 62 52 66Q74 36 104 52Q140 44 152 70Q186 70 200 92Z", "#6B6E78", K2) + P("M36 90Q60 70 92 76Q130 62 160 90Z", "#4A4C55", "")
    s += f'<g transform="translate(70 22) rotate(-14) scale(.3)">{torn(.4)[1].split("</defs>")[1].replace("url(#t)", "url(#t9)")}</g>' if False else ""
    s += "".join(P(f"M{x} {y}l18 -8l7 12l-16 9Z", "#8E8B80", K2) for x, y in ((60, 60), (106, 44), (138, 70))) + "".join(L(f"M{x} 36q-9 -11 0 -20t0 -18", "#C9CDD6", 5) for x in (74, 104, 134))
    return ("-4 -8 208 106", s)


def shred():
    q = random.Random(2)
    s = ""
    for i in range(70):
        x = q.gauss(100, 44)
        y = 104 - abs(q.gauss(0, 1)) * 36 * max(.15, 1 - abs(x - 100) / 110)
        s += f'<g transform="translate({x:.0f} {y:.0f}) rotate({q.uniform(-70,70):.0f})">{R(-17, -3.5, 34, 7, q.choice(["#EADFC0", "#D8C79A", "#F4ECD6", "#C3AD7C"]), 1, "stroke=" + chr(34) + "#6B5A3A" + chr(34) + " stroke-width=" + chr(34) + "1.5" + chr(34))}</g>'
    return ("-20 -2 240 128", s)


F = os_.FIG
F.clear()
F.update({
    "note": (V, note()), "note_old": (V, old()), "note_new": (V, new()), "old100": (V, o100()), "old100s": (V, o100(True)),
    "ironcoins": ironcoins(), "receipt": receipt(), "ticket": ticket(), "coat": coat(), "nocoat": coat(False), "stamp": stamp(), "seal": seal(),
    "manynotes": many(), "iraq": iraq(), "yapmap": yapmap(), "stone": stone(), "stone_x": stone(True), "sunk": sunk(), "raft": raft(),
    "road_bad": road(False), "road_ok": road(True), "parcel": parcel(), "jam": jar("#C2334A", "ジャム"), "syrup": jar("#7A3E1C", "糖みつ"),
    "cig_many": cigs([(x * 74, y * 18) for x in range(3) for y in range(6)]), "cig_few": cigs([(74, 46), (40, 66)]), "flour": flour(),
    "ring": ring(), "ring_down": ring(True), "pile": pile(), "ledger": ledger(), "goldtag": goldtag(), "btc": btc(),
    "torn23": torn(.68), "torn25": torn(.44), "ash": ash(), "shred": shred(),
})
if __name__ == "__main__":
    os_.main()
