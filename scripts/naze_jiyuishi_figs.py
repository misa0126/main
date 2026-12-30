"""自由意志の回の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_jiyuishi_figs.py scripts/naze_jiyuishi_scenes.txt <作業フォルダ>
色: 黄=「決めた」・意識、水色=脳の波と坂、薄赤=止める・ちがった答え。部品は naze_myouji_figs.py、書き出しは naze_osu_figs.py"""
import importlib.util, math, random
from pathlib import Path

spec = importlib.util.spec_from_file_location("my", Path(__file__).with_name("naze_myouji_figs.py"))
my = importlib.util.module_from_spec(spec)
my.lines_only = True
spec.loader.exec_module(my)
os_, P, L, CI, g, T, R, INK = my.os_, my.P, my.L, my.CI, my.g, my.T, my.R, my.INK
YE, PK, BL, NAVY = "#FFE45C", "#FF8082", "#7FE0FF", "#142060"
W2 = 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round"'
W3 = 'stroke="#fff" stroke-width="4" stroke-linejoin="round"'
K2 = 'stroke="#2B2B33" stroke-width="2.5" stroke-linejoin="round"'
rnd = random.Random
box = lambda w, h, c=NAVY: R(0, 0, w, h, c, 10, W3)
flip = lambda s, w: f'<g transform="translate({w} 0) scale(-1 1)">{s}</g>'


def poly(pts, c, w=5):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return L(d, "#1A1A22", w + 4) + L(d, c, w)


def brain(spots=()):
    """横から見た脳(左が前)"""
    s = P("M96 104Q98 124 88 136H104Q110 120 112 104Z", "#E08C9C", W2) + P("M108 98Q150 92 152 108Q146 126 118 120Q106 112 108 98Z", "#E08C9C", W2)
    s += P("M12 74Q4 50 24 36Q34 10 66 12Q92 -2 116 14Q148 16 152 46Q170 66 154 88Q142 106 112 100Q92 112 70 102Q48 112 36 94Q14 94 12 74Z", "#FFB3BE", W2)
    s += "".join(L(d, "#D9788A", 4) for d in ("M36 40Q52 46 48 62", "M66 14Q74 32 62 44Q56 56 68 66", "M92 12Q88 34 100 44Q108 58 94 72", "M126 20Q114 36 128 50Q140 60 130 76", "M28 72Q46 82 62 78Q82 84 96 90"))
    for x, y, c in spots:
        s += CI(x, y, 20, c, 'opacity=".45"') + CI(x, y, 11, c, 'stroke="#2B2B33" stroke-width="2"')
    return ("-2 -4 172 146", s)


def slope(flat=False, w=230):
    """右の端で動く。準備電位の坂"""
    q = rnd(5)
    s = box(w, 120) + L(f"M{w-26} 12V108", "#fff", 3)
    pts = []
    for i in range(41):
        t = i / 40
        y = 92 + q.uniform(-2.5, 2.5) - (0 if flat else 66 * max(0, (t - .38) / .62) ** 1.7)
        pts.append((14 + t * (w - 40), y))
    s += poly(pts, "#B9BEC7" if flat else BL)
    return ("-4 -4 %d 128" % (w + 8), s)


def garden():
    s = P("M20 40Q100 -16 180 40Z", "#E8604F", W2) + "".join(P(f"M{52+i*48} {20-(i==0 or i==1)*3}L{36+i*54} 40H{66+i*54}Z", "#FFF3DC", "") for i in (0, 1)) + L("M100 14V110", "#fff", 6)
    s += R(48, 86, 104, 9, "#A9713F", 3, W2) + L("M62 95V128M138 95V128", "#A9713F", 7) + R(68, 76, 26, 8, "#fff", 4, K2) + R(108, 76, 26, 8, "#fff", 4, K2) + CI(81, 73, 7, "#D9A24B", "") + CI(121, 73, 7, "#7BB661", "")
    f = lambda x, c: CI(x, 58, 15, "#fff", K2) + CI(x - 4, 57, 2, INK, "") + CI(x + 6, 57, 2, INK, "") + P(f"M{x-17} 128V92Q{x} 70 {x+17} 92V128Z", c, K2)
    return ("-10 -4 220 138", f(22, "#7C93B8") + f(178, "#9AB58A") + s)


def reel(x):
    s = CI(x, 50, 40, "#4A4F5E", 'stroke="#fff" stroke-width="4"') + CI(x, 50, 9, "#fff", "")
    return s + "".join(CI(x + 22 * math.cos(a), 50 + 22 * math.sin(a), 8, "#C9CDD6", "") for a in (.5, 2.6, 4.7))


def tape():
    s = L("M50 91H190", "#A9713F", 6) + reel(50) + reel(190)
    s += L("M160 14Q120 -14 82 12M82 12l4 -16M82 12l17 2", YE, 7)
    return ("0 -16 240 116", s)


def noise():
    q = rnd(8)
    s = box(230, 120)
    return ("-4 -4 238 128", s + poly([(12 + i * 4.2, 60 + q.uniform(-44, 44)) for i in range(50)], "#B9BEC7", 3))


def sheets():
    s = ""
    for k in range(4):
        q = rnd(k)
        s += g(k * 14, 42 - k * 14, R(0, 0, 170, 84, NAVY, 8, W2) + poly([(10 + i * 5, 46 + q.uniform(-24, 24)) for i in range(31)], "#B9BEC7", 2.5))
    return ("-4 -4 222 134", s)


def dotclock(a=None, c=YE):
    s = CI(80, 80, 74, NAVY, 'stroke="#fff" stroke-width="6"')
    s += "".join(L(f"M{80+62*math.sin(i*math.pi/6):.0f} {80-62*math.cos(i*math.pi/6):.0f}L{80+(50 if i%3 else 44)*math.sin(i*math.pi/6):.0f} {80-(50 if i%3 else 44)*math.cos(i*math.pi/6):.0f}", "#fff", 4) for i in range(12))
    if a is None:
        s += "".join(CI(80 + 56 * math.sin(t), 80 - 56 * math.cos(t), r, YE, f'opacity="{o}"') for t, r, o in ((.2, 5, .3), (.45, 6, .5), (.7, 7, .7), (.98, 11, 1)))
        s += L("M52 96Q80 120 108 96M108 96l-17 1M108 96l-1 16", YE, 6)
    else:
        s += L(f"M80 80L{80+46*math.sin(a):.0f} {80-46*math.cos(a):.0f}", c, 5) + CI(80 + 56 * math.sin(a), 80 - 56 * math.cos(a), 12, c, 'stroke="#2B2B33" stroke-width="2"')
    return ("0 0 160 160", s)


def marks(ok, n=10):
    """当たり○・外れ×を並べる"""
    s = ""
    for i in range(n):
        x, y = 24 + (i % 5) * 46, 24 + (i // 5) * 46
        s += CI(x, y, 16, "none", f'stroke="{YE}" stroke-width="8"') if i < ok else L(f"M{x-13} {y-13}L{x+13} {y+13}M{x+13} {y-13}L{x-13} {y+13}", PK, 8)
    return ("0 0 232 %d" % (48 + 46 * ((n - 1) // 5)), s)


def neurons():
    q, s = rnd(1), box(260, 136)
    for i in range(256):
        x, y = 13 + (i % 32) * 7.55, 14 + (i // 32) * 15.4
        s += CI(x, y, 3.1, BL if q.random() < .75 else "#4C5C94", "")
    return ("-4 -4 268 144", s)


def game(c, press):
    s = R(30, 0, 130, 84, "#22262F", 8, W3) + CI(95, 42, 28, c, 'stroke="#fff" stroke-width="3"') + R(86, 84, 18, 14, "#8D94A1", 0, "") + R(66, 96, 58, 7, "#8D94A1", 3, "")
    y = 6 if press else 0
    s += P("M172 132H262L250 118H184Z", "#8D94A1", W2) + g(196, 60 + y, P("M4 0H26V34Q52 38 52 54H4Z", "#5B7FB8", W2))
    if not press:
        s += L("M262 70V104M262 70l-9 11M262 70l9 11", PK, 6)
    return ("24 -6 252 144", s)


def thirds(n):
    s = "".join(CI(30 + i * 62, 30, 25, YE if i < n else "#5C6274", 'stroke="#fff" stroke-width="4"') + T(30 + i * 62, 40, "1点" if i < n else "0点", 21, INK if i < n else "#fff") for i in range(3))
    return ("0 0 184 60", s)


def domino():
    s = "".join(g(x, 100, R(-9, -72, 18, 72, "#fff", 3, K2) + CI(0, -52, 3.5, INK, "") + L("M-7 -36H7", INK, 2) + CI(0, -18, 3.5, INK, ""), 1, r) for x, r in ((20, 52), (52, 40), (86, 24)))
    s += g(140, 100, R(-9, -72, 18, 72, YE, 3, K2)) + g(172, 100, R(-9, -72, 18, 72, "#fff", 3, K2)) + g(204, 100, R(-9, -72, 18, 72, "#fff", 3, K2))
    return ("4 18 216 90", s + L("M4 104H218", "#fff", 5))


def runner(x, y, go):
    leg = "M0 26L14 42L28 36M0 26L-12 42L-26 38" if go else "M0 26L-7 50M0 26L7 50"
    arm = "M0 8L16 16L26 6M0 8L-14 18L-22 8" if go else "M0 8L-11 24M0 8L11 24"
    return g(x, y, L(leg + arm + "M0 4V26", "#2B2B33", 13) + L(leg + arm + "M0 4V26", "#fff", 9) + CI(0, -9, 13, "#fff", K2) + CI(3, -10, 1.8, INK, "") + CI(9, -10, 1.8, INK, ""))


def beach(high):
    s = '<defs><clipPath id="be"><rect width="280" height="150" rx="10"/></clipPath></defs><g clip-path="url(#be)">' + R(0, 0, 280, 150, "#BFE6F5", 0, "") + P("M0 150V118Q140 112 280 70V150Z", "#F0D79A", "")
    if high:
        s += P("M0 150V74Q22 56 44 74Q66 92 88 72Q112 50 134 70Q152 88 172 100Q120 128 60 150Z", "#3E8FD0", "") + L("M0 74Q22 56 44 74Q66 92 88 72Q112 50 134 70Q152 88 172 100", "#fff", 6)
    else:
        s += P("M0 150V106Q18 94 36 106Q54 118 72 106Q86 98 100 116Q60 140 40 150Z", "#3E8FD0", "") + L("M0 106Q18 94 36 106Q54 118 72 106Q86 98 100 116", "#fff", 6)
    s += L("M150 94L172 124", PK, 7) + runner(222, 48, high) + "</g>"
    return ("-4 -4 288 158", s + R(0, 0, 280, 150, "none", 10, W3))


def wavegraph(cross=True):
    q, y, pts = rnd(4), 0, []
    for i in range(70):
        y = math.sin(i * .55) * 15 + math.sin(i * .23 + 1) * 13 + q.uniform(-4, 4)
        if cross and i > 58:
            y = 8 + (i - 58) * 4.4
        pts.append((12 + i * 4.6, 82 - min(y, 34 if not cross or i < 58 else 60)))
    s = box(344, 130)
    if cross:
        s += f'<path d="M10 34H334" stroke="{PK}" stroke-width="4" stroke-dasharray="10 7"/>'
    s += poly(pts, BL)
    if cross:
        s += CI(pts[-1][0], pts[-1][1], 9, YE, K2)
    return ("-4 -4 352 138", s)


def overlay(clean=False):
    s = box(230, 130) + f'<path d="M10 30H220" stroke="{PK}" stroke-width="3.5" stroke-dasharray="8 6"/>'
    N = 34
    tot = [0] * N
    for k in range(7):
        q = rnd(k + 20)
        a, b, c = q.uniform(0, 6), q.uniform(.3, .6), q.uniform(10, 20)
        ys = [min(math.sin(i * b + a) * c + q.uniform(-5, 5), 40) for i in range(N)]
        for j in range(9):
            ys[N - 1 - j] = ys[N - 10] + (60 - ys[N - 10]) * (1 - j / 9) ** 1.2
        tot = [t + v for t, v in zip(tot, ys)]
        if not clean:
            s += L("M" + "L".join(f"{12+i*6.1:.1f} {90-v:.1f}" for i, v in enumerate(ys)), "#7FE0FF", 2.6)
    if clean:
        s += poly([(12 + i * 6.1, 90 - 60 * max(0, (i - 12) / (N - 13)) ** 1.9 + math.sin(i) * 1.5) for i in range(N)], BL, 6)
    return ("-4 -4 238 138", s)


def fast(up):
    """「カチッ」の前の波"""
    pts = [(12 + i * 5, 96 - (52 * (i / 30) ** 1.8 if up else 4 * math.sin(i * .7))) for i in range(31)]
    s = box(230, 126) + f'<path d="M168 12V114" stroke="{YE}" stroke-width="4"/>' + poly(pts, BL if up else "#B9BEC7") + T(198, 74, "♪", 38, YE)
    return ("-4 -4 238 134", s)


def screen(a, b, hot):
    s = R(0, 0, 250, 120, "#22262F", 10, W3)
    for x, t in ((14, a), (130, b)):
        s += R(x, 16, 106, 88, "#FFFDF4", 8, "") + P(f"M{x+53} 58Q{x+22} 38 {x+36} 26Q{x+48} 20 {x+53} 32Q{x+58} 20 {x+70} 26Q{x+84} 38 {x+53} 58Z", "#E86A78" if x == 14 else "#5FA06A", "") + T(x + 53, 92, t, 25, INK)
    if hot:
        s += R(12, 14, 110, 92, "none", 9, f'stroke="{YE}" stroke-width="8"')
    return ("-4 -4 258 128", s)


def beep(late):
    """上: 本当の動き、下: 本人が答える「決めた」"""
    x = 218 if late else 176
    s = L("M10 56H330", "#fff", 5) + CI(200, 56, 12, "#fff", K2) + T(200, 92, "押した", 24, "#fff")
    s += CI(x - 76, 56, 12, YE, K2) + T(x - 82, 26, "決めた", 25, YE)
    if late:
        s += L("M106 56H124M124 56l-8 -7M124 56l-8 7", PK, 5) + CI(282, 56, 12, PK, K2) + T(286, 26, "ピッ", 25, PK)
    return ("0 0 340 100", s)


def diary():
    s = P("M0 14Q50 -4 100 14V120Q50 102 0 120Z", "#FFFDF4", K2) + P("M100 14Q150 -4 200 14V120Q150 102 100 120Z", "#FFFDF4", K2)
    s += "".join(L(f"M{14+k*100} {34+i*18-(k==0)*0}Q{50+k*100} {24+i*18} {88+k*100} {34+i*18}", "#A7AFC0", 4) for k in (0, 1) for i in range(4 if k == 0 else 2))
    return ("-4 -6 236 134", s + g(172, 60, P("M0 40L8 22L44 -14L58 0L22 36Z", "#F2B63C", K2) + P("M0 40L8 22L22 36Z", "#F6DDB8", K2)))


def pull():
    s = L("M10 70H310", "#fff", 5) + CI(70, 70, 14, "none", 'stroke="#ffffff88" stroke-width="4"') + CI(250, 70, 14, "none", 'stroke="#ffffff88" stroke-width="4"')
    s += L("M88 70H112M112 70l-9 -8M112 70l-9 8M232 70H208M208 70l9 -8M208 70l9 8", YE, 6) + CI(132, 70, 14, "#fff", K2) + CI(188, 70, 14, PK, K2) + T(112, 38, "押した", 27, "#fff") + T(214, 38, "音", 27, PK)
    return ("0 10 320 84", s)


def lips():
    return ("0 0 150 90", P("M6 40Q40 2 62 12Q75 20 88 12Q110 2 144 40Q110 86 75 86Q40 86 6 40Z", "#E0566A", W3) + P("M24 40Q74 30 126 40Q104 54 75 54Q46 54 24 40Z", "#5A1F2A", "") + P("M66 46Q98 40 112 52Q108 74 88 72Q70 68 66 46Z", "#FF9AAA", K2))


def split():
    """前から見た左右の脳。本人の左の脳は、見る人の右"""
    h = lambda c: P("M86 8Q40 0 20 30Q-4 52 10 84Q14 120 50 124Q78 128 86 116Z", c, W3) + "".join(L(d, "#00000030", 5) for d in ("M30 34Q50 40 46 58", "M66 14Q58 32 72 46", "M16 78Q36 74 50 88", "M80 70Q60 74 66 100"))
    s = h("#9AB8E8") + flip(h("#FFB3BE"), 220) + f'<path d="M110 -6V136" stroke="{YE}" stroke-width="6" stroke-dasharray="10 8"/>'
    return ("-6 -10 232 150", s)


def foot():
    s = L("M50 0V56M50 56L14 104M50 56L50 112M50 56L86 104", "#2B2B33", 19) + L("M50 0V56M50 56L14 104M50 56L50 112M50 56L86 104", "#F2A53C", 13)
    return ("0 -10 100 134", s)


def snow():
    s = R(0, 0, 190, 120, "#8FC3E8", 8, "") + P("M0 78Q60 56 110 74Q150 84 190 66V120H0Z", "#fff", "") + P("M34 52L70 24L106 52V92H34Z", "#B5734A", K2) + P("M24 56L70 14L116 56L106 60L70 28L34 60Z", "#fff", K2) + R(60, 66, 20, 26, "#5A3A28", 1, "")
    s += CI(150, 84, 15, "#fff", K2) + CI(150, 60, 10, "#fff", K2)
    q = rnd(3)
    return ("-4 -4 198 128", s + "".join(CI(q.uniform(6, 184), q.uniform(6, 60), 3, "#fff", "") for _ in range(22)) + R(0, 0, 190, 120, "none", 8, W3))


def shovel():
    return ("-6 -4 92 144", P("M30 0H50V10H30Z", "#8D94A1", K2) + R(36, 8, 8, 66, "#C98B4F", 2, K2) + P("M10 72H70V116Q40 142 10 116Z", "#5AA0D8", K2) + L("M26 82V112M40 82V120M54 82V112", "#2F6FA8", 4))


def jar(c, d, k=0):
    return g(k, 0, R(8, 0, 64, 18, "#C9A24B", 4, K2) + R(0, 18, 80, 86, c, 14, K2) + R(10, 44, 60, 36, "#FFFDF4", 4, "") + CI(40, 62, 13, d, ""))


JA, JB = ("#C8324A", "#E0475E"), ("#F29A2E", "#FFB648")


def jams(swap):
    s = jar(*JA, 0) + jar(*JB, 150)
    s += L("M92 26Q115 2 138 26M138 26l-15 -3M138 26l1 -15M138 84Q115 108 92 84M92 84l15 3M92 84l-1 15", YE, 6) if swap else ""
    return ("-4 -4 238 116", s)


def picks():
    f = lambda x, h, c: g(x, 0, R(0, 0, 84, 106, "#fff", 4, K2) + R(7, 7, 70, 78, c, 2, "") + P("M20 85Q20 66 42 66Q64 66 64 85Z", "#5B7FB8", "") + CI(42, 46, 19, "#F4CDA6", "") + P("M22 46Q20 22 42 22Q64 22 62 46Q54 32 42 34Q30 32 22 46Z", h, "") + CI(35, 48, 2.2, INK, "") + CI(49, 48, 2.2, INK, ""))
    return ("-4 -10 246 124", f(0, "#3B2B22", "#CFE3D2") + f(154, "#D9A24B", "#F0D8D8") + L("M94 53H142M142 53l-15 -11M142 53l-15 11", YE, 7))


def anchor():
    s = R(0, 0, 220, 130, "#27407A", 8, W3) + R(14, 14, 74, 48, "#7FE0FF", 3, W2) + T(51, 47, "NEWS", 22, NAVY)
    s += P("M112 104Q112 66 144 66Q176 66 176 104Z", "#39485F", K2) + P("M136 66L144 86L152 66Z", "#fff", "") + CI(144, 44, 20, "#F4CDA6", K2) + P("M123 42Q124 20 144 20Q164 20 165 42Q154 32 144 33Q132 32 123 42Z", "#2B2B33", "") + CI(137, 46, 2.3, INK, "") + CI(151, 46, 2.3, INK, "") + L("M139 54Q144 58 149 54", INK, 2.4)
    return ("-4 -4 228 138", s + P("M0 130V102H220V130Z", "#C9CDD6", "") + R(124, 92, 40, 12, "#fff", 2, K2) + R(0, 0, 220, 130, "none", 8, W3))


def clips(join):
    q, s = rnd(2), ""
    pos = [(4 + i * 62, 34, 0) for i in range(4)] if join else [(4, 4, -12), (74, 40, 9), (140, 0, 14), (196, 46, -10)]
    for (x, y, r), c in zip(pos, ("#E8908A", "#8FC3E8", "#9AB58A", "#F2C46B")):
        s += g(x, y, R(0, 0, 58, 44, c, 3, W2) + P("M22 12L40 22L22 32Z", "#fff", ""), 1, r)
    if join:
        s += L("M4 92H248M248 92l-12 -9M248 92l-12 9", YE, 7)
    return ("-6 -10 270 116", s)


def housebrain():
    s = P("M0 60L110 0L220 60V150H0Z", "#6C7A99", W3) + "".join(R(18 + i * 40, 62 + j * 42, 26, 28, "#2A3350", 2, "") for i in range(5) for j in range(2) if (i, j) != (2, 0))
    return ("-6 -6 232 162", s + CI(111, 76, 30, YE, 'opacity=".35"') + R(98, 62, 26, 28, YE, 2, W2))


def walkpath():
    s = L("M10 60H330", "#fff", 7) + CI(24, 60, 15, YE, K2) + CI(306, 60, 9, BL, K2)
    return ("0 0 340 112", s + T(60, 32, "いいわよ", 28, YE) + T(300, 100, "今だ", 26, BL))


def fridge():
    s = R(0, 0, 80, 140, "#E4E9F0", 8, K2) + L("M0 50H80", INK, 3) + L("M12 18V36M12 64V96", "#8D94A1", 7)
    return ("-4 -4 88 148", s)


# ---- 組み直し(2026年12月30日)で足した、1画面に1つの大きな図 ----
def ic(name, x, y, k, turn=False, op=1):
    from material_collector.flat_icon import icons
    t = f"translate({x+32*k} {y}) scale({-k} {k})" if turn else f"translate({x} {y}) scale({k})"
    return f'<g transform="{t}" opacity="{op}">{icons()[name]["body"]}</g>'


def tip(x, y, a, c, w=6):
    return L("".join(f"M{x} {y}L{x-14*math.cos(a+d):.1f} {y-14*math.sin(a+d):.1f}" for d in (.6, -.6)), c, w)


def man(x, y, k=1, leg="M0 26L-10 58M0 26L10 58", arm="M0 6L-18 22M0 6L18 22", face="M-4 -5Q0 -1 4 -5"):
    """まるい頭の白い人"""
    d = leg + arm + "M0 4V28"
    return g(x, y, L(d, "#2B2B33", 17) + L(d, "#fff", 12) + CI(0, -14, 20, "#fff", K2) + CI(-7, -16, 2.4, INK, "") + CI(7, -16, 2.4, INK, "") + L(face, INK, 2.5), k)


def puppet():
    s = "".join(L(d, "#fff", 3) for d in ("M62 26L62 122", "M100 22V66", "M138 26L138 122", "M80 24L88 158", "M120 24L112 158"))
    s += R(48, 14, 104, 11, "#A9713F", 4, W2) + R(94, 0, 12, 34, "#A9713F", 4, W2)
    return ("0 -6 200 186", s + man(100, 88, 1, "M0 28L-14 66M0 28L14 66", "M0 6L-24 20L-38 34M0 6L24 20L38 34".replace("L-38 34", "L-38 30").replace("L38 34", "L38 30"), "M-5 -4H5"))


def meeting():
    b = lambda x, y, c: g(x, y, brain()[1] + CI(56, 60, 5, INK, "") + CI(92, 60, 5, INK, "") + L("M66 76Q74 84 82 76", INK, 4) + (f'<rect x="4" y="112" width="140" height="10" rx="5" fill="{c}"/>'), .52)
    s = b(8, 40, BL) + b(108, 18, BL) + b(208, 40, BL) + P("M20 122Q150 88 280 122L296 160H4Z", "#A9713F", W2)
    return ("-4 6 308 160", s + "".join(R(x, y, 34, 20, "#fff", 2, K2) for x, y in ((62, 126), (133, 120), (204, 126))))


def lrbuttons():
    b = lambda x, t, c: R(x, 30, 120, 84, "#4A5164", 14, W3) + CI(x + 60, 66, 34, "#22262F", "") + CI(x + 60, 60, 34, c, W2) + T(x + 60, 74, t, 38, INK)
    return ("-4 20 288 100", b(0, "左", BL) + b(160, "右", YE))


def brain_in():
    v, s = brain()
    for x, y, a, b in ((60, -14, 66, 40), (96, -18, 94, 46), (130, -10, 120, 54)):
        s += L(f"M{x} {y}L{a} {b}", "#2B2B33", 6) + L(f"M{x} {y}L{a} {b}", "#DDE3EC", 3) + CI(a, b, 6, YE, K2)
    return ("-6 -22 176 168", s + L("M60 -14Q96 -30 130 -10", "#DDE3EC", 3))


def spy():
    s = g(0, 0, slope()[1]) + ic("robot", 262, 14, 3)
    s += f'<path d="M262 56L186 44M262 66L186 80" stroke="{PK}" stroke-width="4" stroke-dasharray="8 6"/>' + CI(178, 62, 24, "none", f'stroke="{PK}" stroke-width="6"')
    return ("-4 -4 370 128", s)


def slope_stop():
    q, s = rnd(5), box(230, 120)
    pts = [(14 + i / 40 * 190, 92 + q.uniform(-2.5, 2.5) - 66 * max(0, (i / 40 - .38) / .62) ** 1.7) for i in range(31)]
    x, y = pts[-1]
    s += poly(pts, BL) + poly([(x, y), (x + 20, 84), (x + 60, 92)], "#B9BEC7", 4) + L(f"M{x+14} 14V106", PK, 6) + CI(x, y, 8, PK, K2)
    return ("-4 -4 238 128", s)


def even():
    s = R(144, 20, 12, 130, "#C9CDD6", 4, K2) + P("M108 160Q150 132 192 160Z", "#C9CDD6", K2) + L("M40 40H260", "#2B2B33", 13) + L("M40 40H260", "#C9CDD6", 8) + CI(150, 38, 11, YE, K2)
    for x, t in ((46, "今"), (254, "3秒後")):
        s += L(f"M{x} 42L{x-36} 104M{x} 42L{x+36} 104", "#fff", 3) + P(f"M{x-46} 104H{x+46}Q{x+38} 128 {x} 128Q{x-38} 128 {x-46} 104Z", "#fff", K2) + T(x, 98, t, 25, YE if t == "今" else BL, extra='stroke="#1A1A22" stroke-width="5" paint-order="stroke"')
    return ("-6 14 312 150", s)


def push():
    s = P("M0 150V84Q24 40 70 46Q112 56 104 92Q92 72 76 80Q66 104 104 130Q150 142 270 142V150Z", "#3E8FD0", 'stroke="#fff" stroke-width="4" stroke-linejoin="round"') + L("M18 104Q36 66 70 66", "#BFE6F5", 5)
    s += man(160, 78, 1, "M0 26L20 40L14 60M0 26L-14 42L-32 40", "M0 6L22 12L36 0M0 6L-16 18L-28 6", "M-3 -6Q3 1 9 -6")
    return ("-4 34 274 120", s + L("M206 88H250", YE, 7) + tip(250, 88, 0, YE, 7))


def shelf():
    s = R(0, 0, 260, 140, "#3A4152", 8, W3) + R(8, 112, 244, 12, "#C9CDD6", 3, "") + ic("rice-ball", 28, 24, 2.7) + ic("rice-ball", 146, 24, 2.7)
    return ("-4 -4 268 148", s + "".join(R(x, 114, 44, 20, "#fff", 2, K2) + T(x + 22, 130, "おにぎり", 10, INK) for x in (49, 167)))


def donkey(go):
    s = L("M0 132H320", "#C9A56B", 6) + ic("sheaf-of-rice", 0, 52, 2.5) + ic("sheaf-of-rice", 240, 52, 2.5)
    s += ic("donkey", 142 if go else 112, 30, 3.1, turn=go)
    if go:
        s += L("M112 22Q130 6 148 22Q166 38 184 14Q196 0 212 6", BL, 7) + tip(212, 6, .1, BL, 7)
    else:
        s += T(160, 28, "？", 32, "#fff", extra='stroke="#1A1A22" stroke-width="6" paint-order="stroke"')
    return ("-4 -10 328 148", s)


def tvhand():
    s = R(0, 0, 176, 116, "#22262F", 10, W3) + R(10, 10, 156, 96, "#DCEBF5", 4, "") + ic("raised-hand", 46, 14, 2.7, op=.55) + R(78, 116, 20, 14, "#8D94A1", 0, "") + R(48, 130, 80, 8, "#8D94A1", 4, "")
    s += ic("raised-hand", 222, 22, 3) + f'<path d="M216 66H186" stroke="{PK}" stroke-width="7"/>' + tip(184, 66, math.pi, PK, 7)
    return ("-4 -4 326 148", s)


def robofinger():
    s = R(0, 0, 74, 60, "#8D94A1", 8, W2) + CI(22, 22, 7, PK, "") + CI(48, 22, 7, BL, "") + L("M74 30H124L142 58", "#C9CDD6", 15) + L("M142 58L128 78M142 58L162 72", "#C9CDD6", 11)
    return ("-4 -4 254 152", s + ic("backhand-index-pointing-up", 116, 56, 2.7) + L("M206 74V40M206 40l-10 12M206 40l10 12", PK, 6))


def cal():
    s = R(0, 14, 170, 126, "#FFFDF4", 8, K2) + R(0, 14, 170, 28, "#E0566A", 8, K2) + "".join(L(f"M{x} 4V24", "#C9CDD6", 7) for x in (36, 134))
    s += "".join(R(12 + i * 31, 52 + j * 28, 22, 20, YE if (i, j) == (3, 1) else "#E3E6EC", 3, "") for i in range(5) for j in range(3)) + CI(116, 90, 20, "none", f'stroke="{PK}" stroke-width="6"')
    s += f'<path d="M140 90Q190 84 206 104" stroke="{YE}" stroke-width="6" stroke-dasharray="9 7" fill="none"/>'
    return ("-4 -2 290 148", s + man(238, 84, .9, "M0 26L16 40L12 58M0 26L-12 42L-26 42", "M0 6L18 18M0 6L-16 20"))


def drive():
    s = L("M0 128H340", "#8D94A1", 12) + "".join(L(f"M{x} 128h24", "#fff", 3) for x in range(10, 330, 48))
    s += P("M232 122V70L282 30L332 70V122Z", "#F3E3C3", K2) + P("M222 74L282 24L342 74L332 82L282 42L232 82Z", "#C8553D", K2) + R(266, 84, 30, 38, "#8A5A3C", 2, K2) + R(244, 76, 0, 0, YE, 0, "")
    s += ic("automobile", 40, 42, 2.8, turn=True) + "".join(L(f"M{4} {y}h26", "#ffffffbb", 5) for y in (70, 88, 106))
    return ("-4 14 352 124", s)


def clocks():
    return ("0 0 230 104", ic("alarm-clock", 2, 2, 3.1) + ic("alarm-clock", 128, 2, 3.1))


def promise():
    s = P("M0 0H130L150 20V140H0Z", "#FFFDF4", K2) + P("M130 0V20H150Z", "#D8D2C0", K2) + T(72, 38, "約束", 28, INK) + "".join(L(f"M18 {y}H{x}", "#A7AFC0", 5) for y, x in ((60, 130), (80, 130), (100, 90)))
    s += CI(116, 116, 15, "none", f'stroke="{PK}" stroke-width="5"')
    s += L("M168 70H196", YE, 8) + tip(198, 70, 0, YE, 8)
    s += P("M214 140V104Q234 82 254 104Q274 128 294 104Q312 84 330 100V140Z", "#3E8FD0", W2)
    return ("-4 -4 340 150", s + man(272, 52, 1, "M0 26L-14 54M0 26L14 54", "M0 6L-22 -14M0 6L22 -14", "M-5 -7Q0 1 5 -7"))


def cakes():
    return ("0 0 220 100", ic("shortcake", 0, 0, 3.1) + ic("shortcake", 118, 0, 3.1))


def fridge3():
    s = g(200, 0, fridge()[1], 1.05) + "".join(L(f"M44 {y}H176", YE if i % 2 == 0 else BL, 6) + (tip(178, y, 0, YE, 6) if i % 2 == 0 else tip(42, y, math.pi, BL, 6)) for i, y in enumerate((8, 32, 56, 80, 104, 128)))
    return ("-34 -6 326 160", s + g(4, 60, man(0, 0, .95, "M0 26L14 42L10 60M0 26L-12 42L-26 42")))


F = os_.FIG
F.clear()
F.update({
    "brain": brain(), "brain_on": brain(((60, 34, BL),)), "brain_lr": brain(((30, 62, BL),)), "brain_back": brain(((112, 52, YE),)), "brain_front": brain(((74, 40, PK),)),
    "slope": slope(), "flat": slope(flat=True), "garden": garden(), "tape": tape(), "noise": noise(), "sheets": sheets(),
    "dotclock": dotclock(), "clock_stop": dotclock(2.3), "marks6": marks(6), "marks5": marks(5), "neurons": neurons(),
    "game_g": game("#5FD07A", True), "game_r": game("#F0444E", False), "third2": thirds(2), "third1": thirds(1), "domino": domino(),
    "beach0": beach(False), "beach1": beach(True), "wave": wavegraph(False), "wave_x": wavegraph(True), "over": overlay(), "over_mean": overlay(True),
    "fast_up": fast(True), "fast_no": fast(False), "give1000": screen("$1000", "0", True), "give500": screen("$500", "$500", False),
    "beep0": beep(False), "beep1": beep(True), "diary": diary(), "pull": pull(), "lips": lips(), "split": split(), "foot": foot(), "snow": snow(), "shovel": shovel(),
    "jam0": jams(False), "jam1": jams(True), "photos": picks(), "anchor": anchor(), "clips0": clips(False), "clips1": clips(True), "house": housebrain(),
    "path": walkpath(), "fridge": fridge(),
    "puppet": puppet(), "meeting": meeting(), "lr": lrbuttons(), "brain_in": brain_in(), "spy": spy(), "slope_stop": slope_stop(), "even": even(), "push": push(),
    "shelf": shelf(), "donkey_mid": donkey(False), "donkey_go": donkey(True), "tvhand": tvhand(), "robofinger": robofinger(), "cal": cal(), "drive": drive(),
    "clocks": clocks(), "promise": promise(), "cakes": cakes(), "fridge3": fridge3(),
})
if __name__ == "__main__":
    os_.main()
