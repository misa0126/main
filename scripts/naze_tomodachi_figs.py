"""友達のパラドックスの回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_tomodachi_figs.py scripts/naze_tomodachi_scenes.txt <作業フォルダ>
色: 黄=人気者(何度も数えられる)・答え、薄赤=負け・混む、水色=ふつうに数えた・すいている。部品は naze_myouji_figs.py(人)を使う"""
import importlib.util, math
from pathlib import Path

spec = importlib.util.spec_from_file_location("naze_myouji_figs", Path(__file__).with_name("naze_myouji_figs.py"))
my = importlib.util.module_from_spec(spec)
my.lines_only = True
spec.loader.exec_module(my)
os_, P, L, CI, g, T, R, guy, lady, face, hair = my.os_, my.P, my.L, my.CI, my.g, my.T, my.R, my.guy, my.lady, my.face, my.hair
B, RD, Y, GN, GY, INK, CL = my.B, my.RD, my.Y, my.GN, my.GY, my.INK, my.CL
HAIR = ("#4B3527", "#2B2B33", "#8A5A34", "#C9A25A")


def head(c, h, m="ok", ring="#fff"):
    """丸の中の女の子の顔(中心が0,0・半径30)"""
    s = CI(0, 0, 30, c, f'stroke="{ring}" stroke-width="4"')
    return s + g(-25, -17, P("M10 14Q4 30 10 38H16V14ZM40 14Q46 30 40 38H34V14Z", h) + face(m) + hair(m, h))


NAMES = {"ベティ": (55, 70, 1), "スー": (175, 110, 4), "アリス": (300, 60, 4), "ジェーン": (430, 90, 2), "デール": (330, 200, 3),
         "パム": (190, 255, 3), "キャロル": (330, 330, 2), "ティナ": (470, 300, 1)}
EDGES = [("ベティ", "スー"), ("スー", "アリス"), ("スー", "パム"), ("スー", "デール"), ("アリス", "パム"), ("アリス", "ジェーン"), ("アリス", "デール"),
         ("ジェーン", "デール"), ("パム", "キャロル"), ("キャロル", "ティナ")]


def net(mode):
    """8人の女の子のつながり。mode: name=名前だけ、num=友達の人数、win=勝ち負けの色"""
    s = "".join(L("M%d %dL%d %d" % (NAMES[a][:2] + NAMES[b][:2]), "#fff", 4) for a, b in EDGES)
    for i, (n, (x, y, k)) in enumerate(NAMES.items()):
        c = {"win": Y if k == 4 else ("#C9CED8" if n == "キャロル" else RD)}.get(mode, Y if k == 4 else "#BFD9EE")
        s += g(x, y, head(c, HAIR[i % 4], "sad" if mode == "win" and c == RD else "ok"), 1.12)
        w = len(n) * 19 + 14
        s += R(x - w / 2, y + 30, w, 27, "#1E2430", 8, 'opacity=".88"') + T(x, y + 50, n, 19, "#fff")
        if mode == "num":
            s += CI(x + 30, y - 26, 17, Y if k == 4 else "#fff", f'stroke="{INK}" stroke-width="2"') + T(x + 30, y - 18, k, 23)
    return ("10 5 510 385", s)


def badge(s, n, c="#fff", x=42, y=2):
    return s + CI(x, y, 14, c, f'stroke="{INK}" stroke-width="2"') + T(x, y + 7, n, 20)


def many(items, step=62, top=-14, h=122):
    return (f"-4 {top} {len(items) * step} {h}", "".join(g(i * step, 0, s) for i, s in enumerate(items)))


ppl = lambda i, m="ok": (guy if i % 2 else lady)(CL[i % 5], HAIR[i % 4], m)
sue = lambda m="ok": lady("#E8B93A", "#2B2B33", m)
ME = lady("#D9435A", "#4B3527")


def lists():
    """4人の友達リスト。どれにもスーが入っている"""
    s = ""
    for i, (n, o) in enumerate((("ベティ", ""), ("アリス", "パム"), ("パム", "アリス"), ("デール", "アリス"))):
        t = R(0, 0, 112, 128, "#FFFDF4", 8) + R(0, 0, 112, 30, "#8FB6D6", 8, "") + T(56, 22, n, 20)
        t += R(10, 40, 92, 34, Y, 6, "") + T(56, 65, "スー", 24) + (T(56, 102, o, 20, "#7A808C") if o else L("M24 98H88", "#D8D2C0", 3))
        s += g(i * 126, 0, t)
    return ("-3 -3 496 134", s)


def board(fours, rest=False, one=False):
    s = R(0, 0, 620, 290, "#8A5A34", 10) + R(13, 13, 594, 264, "#2F5D4A", 4, "")
    put = lambda n, k, x, y, c: "".join(T(x + i * 70, y, n, 62, c) for i in range(k))
    s += put(4, fours, 65, 88, Y)
    if rest:
        s += put(3, 6, 65, 172, "#fff") + put(2, 4, 65, 254, "#fff") + put(1, 2, 65 + 5 * 70, 254, "#9ADCF5")
    elif one:
        s += put(1, 1, 65 + 5 * 70, 254, "#9ADCF5")
    return ("-3 -3 626 296", s)


def meibo():
    s = R(0, 0, 150, 170, "#FFFDF4", 8) + R(0, 0, 150, 30, "#8FB6D6", 8, "") + T(75, 23, "名簿", 21)
    for i in range(4):
        hot = i == 2
        s += (R(8, 38 + i * 32, 134, 29, B, 6, "") if hot else "") + CI(26, 52 + i * 32, 9, "#9AA3B2", "") + L(f"M46 {52+i*32}H{(128, 112, 122, 104)[i]}", INK if hot else "#C6CAD3", 5)
    return ("-3 -3 156 176", s)


def hub(n=9, r=100, bold=None):
    """まん中の人気者から線がのびる"""
    pts = [(r * 1.35 * math.cos(2 * math.pi * i / n - 1.2), r * math.sin(2 * math.pi * i / n - 1.2)) for i in range(n)]
    s = "".join(L(f"M0 0L{x:.0f} {y:.0f}", Y if i == bold else "#fff", 7 if i == bold else 4) for i, (x, y) in enumerate(pts))
    s += "".join(g(x, y, head("#BFD9EE", HAIR[i % 4]), .62) for i, (x, y) in enumerate(pts)) + g(0, 0, head(Y, "#2B2B33"), 1.35)
    return ("-160 -125 320 250", s)


def car(full):
    """路面電車。full=ぎゅうぎゅう"""
    c = RD if full else B
    s = L("M120 -2L100 -26H150", "#fff", 5) + R(0, 0, 250, 112, c, 14) + R(0, 72, 250, 9, "#fff", 0, "") + R(10, 14, 230, 50, "#FFF6DA", 6, "")
    if full:
        s += '<clipPath id="cw"><rect x="10" y="14" width="230" height="50" rx="6"/></clipPath><g clip-path="url(#cw)">'
        s += "".join(g(4 + i * 21, 26 + (i % 2) * 9, face("sad") + hair("ok", HAIR[i % 4]), .8) for i in range(11)) + "</g>"
    else:
        s += g(92, 26, face() + hair("ok", HAIR[0]), .8)
    s += "".join(L(f"M{x} 14V64", c, 5) for x in (67, 125, 183))
    return ("-4 -30 258 166", s + "".join(CI(x, 114, 15, "#3A3F4C") + CI(x, 114, 5, GY, "") for x in (52, 198)))


def crowd110():
    s = "".join(g(i % 22 * 24, i // 22 * 30, CI(10, 6, 6, B if i >= 100 else RD, "") + P("M1 24Q1 13 10 13Q19 13 19 24Z", B if i >= 100 else RD, "")) for i in range(110))
    return ("-3 -3 532 154", s)


def gaps(people=False):
    """電車が通った時刻の線。短い間隔が多く、1つだけ長い"""
    xs = (40, 90, 130, 185, 225, 640, 685, 735, 775, 830, 870)
    s = P("M225 74H640V104H225Z", Y, 'opacity=".55"') + L("M20 104H890", "#fff", 5)
    s += "".join(g(x - 21, 52, "" + R(0, 0, 42, 32, RD if x == 640 else B, 6) + R(6, 6, 30, 11, "#FFF6DA", 2, "") + CI(11, 34, 5, "#3A3F4C", "") + CI(31, 34, 5, "#3A3F4C", "")) for x in xs)
    s += L("M250 126H615M264 116L250 126L264 136M601 116L615 126L601 136", Y, 5) + T(432, 164, "長い間隔", 30, Y)
    if people:
        s += "".join(g(248 + i * 40, 28, ppl(i), .7) for i in range(9)) + g(140, -26, ppl(2), .7)
    return ("0 -30 900 204", s)


def home(n):
    s = my.g(0, 0, P("M4 62L110 0L216 62V150H4Z", "#F6E7CC") + L("M0 64L110 0L220 64", "#8A6A55", 11))
    return ("-6 -8 232 162", s + "".join(g(110 - n * 27 + i * 54, 50, ppl(i + (n > 1))) if n > 1 else g(85, 50, ppl(0)) for i in range(n)))


def kids4():
    s = ""
    for i, k in enumerate((1, 3, 3, 3)):
        s += g(i * 120, 0, ppl(i) + P("M58 40L46 30L58 20Z", "#fff", "") + R(56, 0, 50, 50, "#fff", 12, "") + T(81, 38, k, 36, "#C23B3B" if k == 3 else "#2676A8"))
    return ("-4 -4 472 112", s)


def even():
    return ("0 0 230 130", "".join(R(8 + i * 37, 128 - h, 26, h, GY if h < 200 else Y, 4) for i, h in enumerate((108, 114, 104, 110, 114, 106))))


def pick():
    """くじ引きで選ぶ(水色の丸が当たり)"""
    return ("-6 -8 330 122", "".join((R(i * 62 - 5, -6, 60, 116, B, 14, 'opacity=".75"') if i in (1, 3) else "") + g(i * 62, 0, ppl(i)) for i in range(5)))


def dots(edges, pts, hot):
    s = "".join(L("M%d %dL%d %d" % (pts[a] + pts[b]), "#fff", 4) for a, b in edges)
    return s + "".join(g(x, y, head(Y if i in hot else "#BFD9EE", HAIR[i % 4]), .8) for i, (x, y) in enumerate(pts))


def clique():
    pts = [(120, 60), (200, 60), (120, 140), (200, 140), (40, 30), (290, 30), (40, 180), (290, 180)]
    e = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 4), (1, 5), (2, 6), (3, 7)]
    return ("5 -5 320 218", R(84, 22, 152, 156, Y, 40, 'opacity=".35"') + dots(e, pts, (0, 1, 2, 3)))


def spread():
    pts = [(50, 45), (120, 95), (200, 40), (285, 90), (60, 165), (170, 170), (285, 180), (265, 20)]
    e = [(0, 1), (1, 2), (1, 4), (1, 5), (2, 7), (3, 7), (3, 6), (5, 6), (2, 3)]
    return ("15 -10 305 222", dots(e, pts, (0, 5, 3)))


def phone():
    s = R(0, 0, 170, 300, INK, 22) + R(10, 22, 150, 256, "#F4F6FA", 6, "")
    for i in range(6):
        x, y = 48 + i % 2 * 74, 66 + i // 2 * 82
        s += R(x - 32, y - 36, 64, 72, "#DDE4EE", 8, "") + g(x, y, head(Y if i not in (3,) else "#BFD9EE", "#2B2B33" if i != 3 else HAIR[2]), .9)
    return ("-4 -4 178 308", s)


def klass():
    s = R(30, 0, 200, 44, "#2F5D4A", 4) + "".join(g(8 + c * 42 + (r % 2) * 14, 52 + r * 24, face() + hair("ok", HAIR[(c + r) % 4]), .8) for r in range(4) for c in range(6))
    return ("-2 -4 270 160", s)


S1 = "-4 -14 66 122"
os_.FIG.clear()
os_.FIG.update({
    "me": (S1, ME), "friends3": many([ppl(1), ppl(2), ppl(3)]), "me3": (S1, badge(ME, 3)),
    "f249": many([badge(ppl(1), 2), badge(ppl(2), 4), badge(sue(), 9, Y)]), "f249m": many([badge(ppl(1), 2), R(-6, -10, 62, 118, B, 14, 'opacity=".8"') + badge(ppl(2), 4), badge(sue(), 9)]),
    "net8": net("name"), "net8n": net("num"), "net8r": net("win"), "lists": lists(), "betty": (S1, badge(lady("#7FA3D0", "#4B3527"), 1)),
    "b0": board(0), "b4": board(4), "b41": board(4, one=True), "b8": board(8, one=True), "bf": board(8, True),
    "zero": (S1, badge(ppl(3, "sad"), 0, B)), "meibo": meibo(), "link": hub(7, 100, 1), "hub": hub(),
    "car_full": car(True), "car_empty": car(False), "crowd110": crowd110(), "gaps": gaps(), "gaps_p": gaps(True),
    "home1": home(1), "home3": home(3), "kids4": kids4(), "even": even(), "students": many([ppl(i) for i in range(4)]), "pick": pick(), "friends5": many([sue(), ppl(1), ppl(2), sue(), ppl(3)]),
    "clique": clique(), "spread": spread(), "phone": phone(), "klass": klass(), "homeme": home(1), "pair": many([ME, sue()]),
})
# ---- 組み直し(2026年12月31日): 人は全部ふつうの棒人間、よその絵柄を混ぜない。色=黄は人気者 ----
import sys
sys.path.insert(0, str(Path(__file__).parent))
import zukai_e
W4 = f'stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"'
PK = RD
SAD, OK, UP = "M-5 -2Q0 -8 5 -2", "M-5 -6Q0 0 5 -6", "M0 6L-20 -14M0 6L20 -14"


def bo(x, y, k=1, c="#fff", face=OK, arm="M0 6L-17 22M0 6L17 22", op=1):
    """棒人間(頭のまん中が (x, y-14*k)、足もとが y+58*k)"""
    d = "M0 26L-10 56M0 26L10 56" + arm + "M0 4V28"
    return f'<g opacity="{op}">' + g(x, y, L(d, INK, 16) + L(d, c, 11) + CI(0, -14, 20, c, W4) + (CI(-7, -16, 2.6, INK, "") + CI(7, -16, 2.6, INK, "") + L(face, INK, 2.8) if face else ""), k) + "</g>"


def num(x, y, n, c="#fff", r=19):
    return CI(x, y, r, c, W4) + T(x, y + r * .48, n, r * 1.4, INK)


def rib(x, y, k=1):
    """人気者のスーの目印(赤いリボン)。(x, y) は頭のまん中、k=1 で頭の半径20"""
    return g(x - 13 * k, y - 17 * k, P("M0 0L-15 -9V9ZM0 0L15 -9V9Z", "#E8303A", W4) + CI(0, 0, 5, "#E8303A", W4), k * 1.05)


sbo = lambda x, y, k=1, **q: bo(x, y, k, Y, **q) + rib(x, y - 14 * k, k)
crown = lambda x, y, k=1: g(x, y, P("M-18 0L-22 -24L-9 -12L0 -28L9 -12L22 -24L18 0Z", Y, W4), k)
GH = lambda x, y, k=1: g(x, y, f'<path d="M-20 -14a20 20 0 1 1 40 0a20 20 0 1 1 -40 0M0 6V28M0 28L-10 56M0 28L10 56M0 8L-17 22M0 8L17 22" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="7 7" stroke-linecap="round"/>', k)


def kachi(k):
    """負けた5人と、その上の勝った人。0: 5人とも「？」 1: 5人とも同じ顔(黄色い王冠) 2: 本当は1人だけ"""
    xs = [60 + i * 135 for i in range(5)]
    s = "".join(L(f"M{x} 214L{x if k < 2 else 330} 142", PK if k < 2 else Y, 6) for x in xs) + "".join(bo(x, 251, 1, RD, SAD) for x in xs)
    for i, x in enumerate(xs):
        if k == 0:
            s += bo(x, 72, 1, "#5F6B8C", "") + T(x, 72, "？", 34, Y)
        elif k == 1 or i == 2:
            s += sbo(x, 72)
        else:
            s += GH(x, 72)
        s += crown(x, 38) if k == 1 or (k == 2 and i == 2) else ""
    return ("-6 4 672 318", s + L("M0 316H660", "#fff", 5) + L("M0 8H1", "#ffffff10", 4))


N2 = {"ベティ": (50, 70, 1), "スー": (190, 130, 4), "アリス": (360, 52, 4), "ジェーン": (520, 80, 2), "デール": (400, 190, 3), "パム": (180, 262, 3), "キャロル": (360, 290, 2), "ティナ": (530, 256, 1)}


def net2(mode):
    """8人のつながり。名前は台本で言う3人だけ。name / num=友達の人数 / win=勝ち負け"""
    s = "".join(L("M%d %dL%d %d" % (N2[a][:2] + N2[b][:2]), "#fff", 5) for a, b in EDGES)
    for n, (x, y, k) in N2.items():
        c = {"win": Y if k == 4 else ("#C9CED8" if n == "キャロル" else RD)}.get(mode, Y if k == 4 and mode == "num" else "#fff")
        s += CI(x, y, 28, c, W4) + CI(x - 9, y - 4, 3.4, INK, "") + CI(x + 9, y - 4, 3.4, INK, "") + L(f"M{x-7} {y+13}Q{x} {y+5} {x+7} {y+13}" if c == RD else f"M{x-7} {y+8}Q{x} {y+16} {x+7} {y+8}", INK, 3.4)
    for n, (x, y, k) in N2.items():
        s += rib(x, y, 1.4) if n == "スー" else ""
        s += num(x + 30, y - 24, k, Y if k == 4 else "#fff", 19) if mode == "num" else ""
        if n in ("ベティ", "スー", "アリス"):
            dx, dy = {"ベティ": (6, 62), "スー": (-66, 44), "アリス": (-94, 6)}[n]
            s += T(x + dx, y + dy, n, 38, Y if k == 4 else "#fff", "middle", f'stroke="{INK}" stroke-width="7" paint-order="stroke"')
    return ("-14 -12 588 336", s)


def san(k):
    """友達3人の友達の数。k=1: 真ん中の人に印"""
    s = R(98, 6, 84, 176, B, 16, 'opacity=".55"') if k else ""
    return ("0 0 280 186", s + "".join(bo(x, 98, 1.3, Y if n == 9 and not k else "#fff") + num(x + 30, 46, n, Y if n == 9 and not k else "#fff") for x, n in ((44, 2), (134, 4), (224, 9))))


def cards():
    """4人の友達リスト。どれにもスーがいる"""
    s = ""
    for i in range(4):
        t = R(0, 0, 140, 132, "#FFFDF4", 10, W4) + CI(28, 26, 13, "#C6CAD3", W4) + L("M52 26H118", "#C6CAD3", 9)
        s += g(i * 160, 0, t + R(12, 50, 116, 48, "#FFF1B0", 8, "") + CI(36, 76, 17, Y, W4) + CI(30, 74, 2.4, INK, "") + CI(42, 74, 2.4, INK, "") + L("M31 81Q36 86 41 81", INK, 2.4) + rib(36, 76, .8) + T(90, 87, "スー", 34, INK) + (L("M24 114H104", "#D8D2C0", 7) if i else ""))
    return ("-4 -4 628 140", s)


def card1():
    return ("-4 -4 148 140", R(0, 0, 140, 132, "#FFFDF4", 10, W4) + CI(28, 26, 13, "#C6CAD3", W4) + L("M52 26H118", "#C6CAD3", 9) + R(12, 50, 116, 48, B, 8, "") + T(70, 84, "ベティ", 32, INK))


def link2():
    """線を1本えらぶと、その先に人気者"""
    pts = [(math.cos(a) * 150, math.sin(a) * 96) for a in (-2.6, -1.9, -1.2, -.4, .5, 1.3, 2.0, 2.8)]
    s = "".join(L(f"M0 0L{x:.0f} {y:.0f}", Y if i == 3 else "#fff", 10 if i == 3 else 4) for i, (x, y) in enumerate(pts)) + "".join(CI(x, y, 20, "#fff", W4) + CI(x - 6, y - 3, 2.6, INK, "") + CI(x + 6, y - 3, 2.6, INK, "") + L(f"M{x-5:.0f} {y+6:.0f}Q{x:.0f} {y+11:.0f} {x+5:.0f} {y+6:.0f}", INK, 2.6) for x, y in pts)
    return ("-176 -124 352 248", s + CI(0, 0, 36, Y, W4) + CI(-11, -5, 4, INK, "") + CI(11, -5, 4, INK, "") + L("M-9 10Q0 20 9 10", INK, 4) + rib(0, 0, 1.8))


def meibo2():
    s = R(0, 0, 210, 236, "#FFFDF4", 10, W4) + T(105, 44, "名簿", 36, INK)
    for i in range(4):
        y = 62 + i * 42
        s += (R(10, y, 190, 38, B, 8, "") if i == 2 else "") + CI(34, y + 19, 12, "#9AA3B2", "") + L(f"M60 {y+19}H{(178, 150, 168, 140)[i]}", INK if i == 2 else "#C6CAD3", 7)
    return ("-4 -4 218 244", s)


def sue1():
    s = '<defs><radialGradient id="hs"><stop offset="0" stop-color="#FFF3A8" stop-opacity=".6"/><stop offset=".5" stop-color="#FFE45C" stop-opacity=".2"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>' + CI(150, 150, 150, "url(#hs)", "")
    return ("0 0 300 300", s + sbo(150, 144, 1.9) + crown(150, 80, 1.5))


def omoi():
    """自分のほうが友達が多いと思っている人"""
    s = P("M120 60Q112 10 172 14Q196 -14 244 6Q300 0 304 46Q328 88 280 104Q250 128 206 112Q148 124 140 92Q116 86 120 60Z", "#fff", W4) + CI(116, 112, 10, "#fff", W4) + CI(98, 130, 6, "#fff", W4)
    s += bo(184, 66, .78, Y) + crown(184, 40, .8) + "".join(bo(x, 76, .56, "#C9CED8") for x in (232, 268))
    return ("0 -12 326 262", s + bo(62, 164, 1.45))


def bars(big=False):
    h = (40, 48, 36, 44, 150, 42) if big else (92, 98, 90, 96, 98, 92)
    return ("0 0 262 160", "".join(R(8 + i * 42, 152 - v, 30, v, Y if v > 120 else "#C9CED8", 4, W4) for i, v in enumerate(h)) + L("M2 154H260", "#fff", 5))


def crowd():
    """降りてきた110人。10人だけ水色"""
    s = "".join(g(i % 22 * 26, i // 22 * 34, CI(11, 8, 8, B if i >= 100 else RD, "") + P("M1 31Q1 18 11 18Q21 18 21 31Z", B if i >= 100 else RD, "")) for i in range(110))
    return ("-2 -2 574 174", s)


def car2(full):
    c = RD if full else B
    s = L("M120 -2L100 -26H150", "#fff", 5) + R(0, 0, 250, 112, c, 14, W4) + R(0, 78, 250, 8, "#fff", 0, "") + R(10, 14, 230, 56, "#FFF6DA", 6, "")
    col = lambda x: (Y if x == 99 else "#fff") if full else B
    ppl_ = [(24 + i * 25, 40 + (i % 2) * 8) for i in range(9)] if full else [(104, 44)]
    s += "".join(CI(x, y, 14, col(x), W4) + CI(x - 5, y - 2, 2, INK, "") + CI(x + 5, y - 2, 2, INK, "") + L(f"M{x-4} {y+(7 if full else 4)}Q{x} {y+(3 if full else 8)} {x+4} {y+(7 if full else 4)}", INK, 2.2) + R(x - 14, y + 13, 28, max(1, 57 - y), col(x), 4, "") for x, y in ppl_)
    s += rib(99, 46, .7) if full else ""
    s += "".join(L(f"M{x} 14V70", c, 5) for x in (67, 125, 183))
    return ("-4 -30 258 166", s + "".join(CI(x, 114, 15, "#3A3F4C", W4) + CI(x, 114, 5, GY, "") for x in (52, 198)))


def gaps2(people=False):
    """通った時刻の線。短い間隔が多く、1つだけ長い"""
    xs = (30, 76, 120, 170, 214, 640, 686, 732, 776, 824)
    s = P("M236 78H619V108H236Z", Y, 'opacity=".5"') + L("M4 110H850", "#fff", 5)
    s += "".join(g(x - 20, 56, R(0, 0, 40, 34, RD if x == 640 else B, 6, W4) + R(6, 6, 28, 12, "#FFF6DA", 2, "") + CI(11, 38, 6, "#3A3F4C", W4) + CI(29, 38, 6, "#3A3F4C", W4)) for x in xs)
    s += L("M242 132H612M256 122L242 132L256 142M598 122L612 132L598 142", Y, 5) + L("M170 124V140M214 124V140M170 132H214", B, 5) + T(427, 180, "11分", 44, Y) + T(192, 180, "12秒", 44, B)
    if people:
        s += "".join((sbo if i == 4 else bo)(262 + i * 42, 66, .72) for i in range(9)) + bo(192, 20, .55)
    return ("0 -12 854 202", s)


def home2(n):  # 1人の家の子は、最後に明かす「画面の端にずっといた子」と同じ水色
    s = P("M12 74V170H224V74L118 10Z", "#F6E7CC", W4) + L("M4 80L118 8L232 80", INK, 17) + L("M4 80L118 8L232 80", "#A9713F", 12)
    return ("-6 -4 248 180", s + "".join(bo(118 - (n - 1) * 32 + i * 64, 114, .92, "#fff" if n > 1 else B) for i in range(n)))


def kids():
    s = ""
    for i, k in enumerate((1, 3, 3, 3)):
        s += bo(34 + i * 142, 60, 1.05) + P(f"M{66+i*142} 44l-12 10l14 4Z", "#fff", W4) + R(64 + i * 142, 6, 56, 56, "#fff", 12, W4) + T(92 + i * 142, 50, k, 44, "#D9303F" if k == 3 else "#1F7FB0")
    return ("4 0 560 126", s)


def hub2(n=9):
    pts = [(math.cos(2 * math.pi * i / n - 1.2) * 170, math.sin(2 * math.pi * i / n - 1.2) * 108) for i in range(n)]
    s = "".join(L(f"M0 0L{x:.0f} {y:.0f}", Y, 5) for x, y in pts)
    for i, (x, y) in enumerate(pts):
        ill = i in (1, 4, 7)
        s += CI(x, y, 24, "#8FE07A" if ill else "#fff", W4) + CI(x - 7, y - 3, 3, INK, "") + CI(x + 7, y - 3, 3, INK, "") + L(f"M{x-6:.0f} {y+(11 if ill else 7):.0f}Q{x:.0f} {y+(5 if ill else 13):.0f} {x+6:.0f} {y+(11 if ill else 7):.0f}", INK, 3)
    return ("-200 -138 400 276", s + CI(0, 0, 44, Y, W4) + CI(-13, -6, 5, INK, "") + CI(13, -6, 5, INK, "") + L("M-11 12Q0 24 11 12", INK, 5) + rib(0, 0, 2.2))


def gyo(cs, on=()):
    n = len(cs)
    return (f"0 0 {n*56+4} 116", "".join((R(i * 56 + 2, 2, 54, 112, B, 12, 'opacity=".5"') if i in on else "") + bo(30 + i * 56, 48, .98, c) for i, c in enumerate(cs)))


def waku(on):
    """20人のうち、ワクチンを打つ人だけ色"""
    s = "".join(bo(28 + i % 7 * 48, 40 + i // 7 * 88, .72, (RD if len(on) > 6 else Y) if i in on else "#7C8494") for i in range(20) )
    return ("4 4 340 260", s)


def ten(e, pts, hot, lit=()):
    s = "".join(L("M%d %dL%d %d" % (pts[a] + pts[b]), Y if (a, b) in lit else "#fff", 8 if (a, b) in lit else 4) for a, b in e)
    return s + "".join(CI(x, y, 21, Y if i in hot else "#fff", W4) + CI(x - 6, y - 3, 2.8, INK, "") + CI(x + 6, y - 3, 2.8, INK, "") + L(f"M{x-5} {y+6}Q{x} {y+11} {x+5} {y+6}", INK, 2.8) for i, (x, y) in enumerate(pts))


def clique2():
    pts = [(120, 60), (200, 60), (120, 140), (200, 140), (40, 30), (290, 30), (40, 180), (290, 180)]
    e = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 4), (1, 5), (2, 6), (3, 7)]
    return ("10 0 310 210", ten(e, pts, (0, 1, 2, 3), e[:6]) + rib(120, 60, 1.05))


def spread2():
    pts = [(50, 45), (120, 95), (200, 40), (285, 90), (60, 165), (170, 170), (285, 180), (285, 24)]
    e = [(0, 1), (1, 2), (1, 4), (1, 5), (2, 7), (3, 7), (3, 6), (5, 6), (2, 3)]
    return ("20 0 296 208", ten(e, pts, (0, 5, 3), ((0, 1), (3, 7), (3, 6), (5, 6), (2, 3), (1, 5))))


def phone2():
    s = R(0, 0, 200, 300, INK, 24, 'stroke="#fff" stroke-width="5"') + R(14, 26, 172, 248, "#3A4154", 8, "")
    for i in range(6):
        x, y = 57 + i % 2 * 86, 70 + i // 2 * 80
        s += R(x - 37, y - 36, 74, 72, "#DDE4EE", 8, "") + (CI(x, y, 26, Y, W4) + CI(x - 8, y - 4, 3.4, INK, "") + CI(x + 8, y - 4, 3.4, INK, "") + L(f"M{x-7} {y+8}Q{x} {y+16} {x+7} {y+8}", INK, 3.4))
    return ("-5 -5 210 310", s)


def futari():
    return ("0 0 250 220", bo(74, 84, 1.7, "#fff", OK, "M0 6L-17 22M0 6L26 12") + bo(170, 84, 1.7, B, OK, "M0 6L17 22M0 6L-26 12"))


def yobu(k):
    """文字なしのオチ: 1人が4回呼ぶ → 数えてみると友達は1人"""
    s = bo(70, 130, 1.8, "#fff", "M-6 -8Q0 6 6 -8Z", UP) + bo(470, 130, 1.8, Y, OK if not k else "M-5 -4H5", "M0 6L-17 22M0 6L17 22" if not k else UP)
    for i in range(4):
        x, y = 158 + (i % 2) * 118, 26 + (i // 2) * 84
        s += P(f"M{x} {y+44}l-22 18l34 -12Z", "#fff", W4) + R(x - 6, y, 102, 56, "#fff", 18, W4) + g(x + 45, y + 32, CI(0, -6, 13, Y, W4) + P("M-17 20Q-17 7 0 7Q17 7 17 20Z", Y, W4))
    return ("8 0 566 240", s + (crown(470, 72, 1.5) if not k else num(532, 74, 1, "#fff", 28) + f'<g transform="rotate(28 420 214)">{crown(420, 222, 1.2)}</g>') + L("M12 236H568", "#fff", 5) + L("M568 4H569", "#ffffff10", 2))


F = os_.FIG
F.update({f"kachi{k}": kachi(k) for k in range(3)} | {"net_a": net2("name"), "net_n": net2("num"), "net_r": net2("win"), "san0": san(0), "san1": san(1), "cards": cards(), "card1": card1(),
    "link2": link2(), "meibo2": meibo2(), "sue1": sue1(), "omoi": omoi(), "even2": bars(), "big2": bars(True), "crowd": crowd(), "full2": car2(True), "empty2": car2(False), "gaps_a": gaps2(), "gaps_b": gaps2(True),
    "iek1": home2(1), "iek3": home2(3), "kids": kids(), "hub2": hub2(), "pick2": gyo(["#fff"] * 5, (1, 3)), "yobareta": (lambda a: (a[0], a[1] + rib(142, 34, .98)))(gyo([Y, "#fff", Y, "#fff", Y])), "waku20": waku(range(20)), "waku5": waku((3, 5, 8, 12, 17)),
    "clique2": clique2(), "spread2": spread2(), "phone2": phone2(), "futari": futari(), "yobu0": yobu(0), "yobu1": yobu(1),
    "me1": ("0 0 90 170", bo(42, 60, 1.6)), "me3n": ("0 0 104 170", bo(42, 60, 1.6) + num(80, 24, 3)), "san": ("0 0 300 170", "".join(bo(44 + i * 100, 60, 1.6) for i in range(3))),
    "zero2": ("0 0 104 170", bo(42, 60, 1.6, B, SAD) + num(80, 24, 0))})
os_.MAPS = {}

def kokuban0():
    """4・3・2・1 は並ぶが、0 の段は空っぽの黒板"""
    s = R(0, 0, 300, 176, "#2F6B4F", 8, 'stroke="#A9743F" stroke-width="9"')
    for i, (n, c) in enumerate(((4, 8), (3, 6), (2, 4), (1, 2))):
        s += "".join(T(26 + j * 24, 36 + i * 30, n, 26, (Y, "#fff", "#fff", B)[i]) for j in range(c))
    return ("-8 -8 316 192", s + f'<rect x="12" y="138" width="276" height="28" rx="6" fill="none" stroke="{RD}" stroke-width="4" stroke-dasharray="9 7"/>')


def mienai():
    """光の当たる所の人気者2人と、まわりの見えない人たち"""
    s = '<defs><radialGradient id="mg"><stop offset="0" stop-color="#FFF3A8" stop-opacity=".6"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>' + E_(270, 60, 120, 84)
    s += "".join(bo(x, 60, 1.05, Y) + crown(x, 24, .8) for x in (240, 300))
    return ("0 -20 540 150", s + "".join(GH(x, 60, 1.05) for x in (30, 90, 150, 390, 450, 510)))


E_ = lambda x, y, a, b: f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="url(#mg)"/>'
_v, _b = omoi()
F.update({"kokuban0": kokuban0(), "mienai": mienai(), "omoi3": ("0 -12 1010 262", "".join(g(i * 340, 0, _b) for i in range(3)))})
def chikyu():
    """世界じゅうの人がつながっている地球"""
    ps = ((96, 34), (170, 26), (214, 84), (196, 158), (120, 186), (46, 148), (36, 78), (126, 104))
    e = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0), (7, 0), (7, 2), (7, 4), (7, 6), (7, 3), (1, 7), (5, 7))
    b = CI(126, 106, 98, "#3E8FD0", W4) + P("M60 58Q92 20 136 40Q146 66 116 82Q100 112 72 106Q44 92 60 58Z", "#6CBF6A", "") + P("M140 112Q184 94 212 124Q200 168 164 178Q136 156 140 112Z", "#6CBF6A", "")
    b += "".join(L(f"M{ps[x][0]} {ps[x][1]}L{ps[y][0]} {ps[y][1]}", "#fff", 3.5) for x, y in e)
    return ("0 0 252 214", b + "".join(CI(x, y, 19, Y if k == 7 else "#fff", W4) + CI(x - 6, y - 3, 2.6, INK, "") + CI(x + 6, y - 3, 2.6, INK, "") + L(f"M{x-6} {y+5}Q{x} {y+10} {x+6} {y+5}", INK, 2.6) for k, (x, y) in enumerate(ps)) + rib(126, 104, .95))


def narabu(n, c):
    """教室のn人(1列8人。下の段からうまる)。同じ大きさの人なので、人数の差がかたまりの大きさで分かる"""
    s = "".join(g(i % 8 * 34, 216 - i // 8 * 36, CI(14, 9, 9, c, "") + P("M2 33Q2 19 14 19Q26 19 26 33Z", c, "")) for i in range(n))
    return ("-6 -4 276 262", s + L("M0 256H264", "#C98A4B", 7) + L("M0 -2H1", "#ffffff10", 2))


def ken():
    """ビタミン剤の引きかえ券"""
    return ("-4 -4 158 84", P("M0 0H150V26A12 12 0 0 0 150 50V76H0V50A12 12 0 0 0 0 26Z", "#FFF6DA", W4) + L("M104 8V68", "#C9A25A", 4, 'stroke-dasharray="7 7"') + f'<g transform="rotate(-35 54 38)">{R(22, 24, 64, 28, RD, 14, W4)}{P("M54 24H72a14 14 0 0 1 0 28H54Z", "#fff", "")}</g>')


L = lambda d, c="#fff", w=5, x="": f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" {x}/>'
F.update({"chikyu": chikyu(), "hito31": narabu(31, B), "hito56": narabu(56, Y), "ken": ken()})
# ---- 体験の仕掛け(2026年12月31日): 見ている人にも「同じ人気者を何度も数える」をやってもらう ----
# リボンのスーは、ここまでの13の図(16・17・26・55・65・88・105・146・172・176・209・219・251行)に出ている。
# 水色の子は、画面の端や空いた電車・1人っ子の家にずっといる(3・13・112・137・146・180・198・209・218行)。261行と281行で明かす
def hyaku():
    """100人のうち93人が負け(赤)、7人だけ勝ち(黄)"""
    s = "".join(g(i % 20 * 34, i // 20 * 43, CI(14, 10, 10, c, W4) + P("M1 38Q1 22 14 22Q27 22 27 38Z", c, W4)) for i in range(100) for c in (Y if i in (8, 31, 47, 55, 72, 86, 93) else RD,))
    return ("-4 -4 682 222", s)


F.update({"hyaku": hyaku(), "ao": ("16 8 52 100", bo(42, 48, 1, B, "M-5 -4H5"))})


def scr(n, items, rings, on, c, bg, zoom=2.2, at=(.5, .5)):
    """この動画の画面から、その子のまわりを切り取った1コマ(300×154)。items=(絵, 横%, 縦%, 高さ%)、rings=(何番目の絵, 絵の中のx, y, 半径)。
    1つ目の丸のまん中が、コマの at(横, 縦の割合)に来る"""
    pos = []
    for k, x, y, h in items:
        vx, vy, vw, vh = map(float, F[k][0].split())
        z = h / 71 * 154 / vh * zoom
        pos.append([(x - 11) / 78 * 300 * zoom - vw * z / 2 - vx * z, y / 71 * 154 * zoom - vh * z / 2 - vy * z, z])
    i, x, y, _ = rings[0]
    dx, dy = 300 * at[0] - pos[i][0] - x * pos[i][2], 154 * at[1] - pos[i][1] - y * pos[i][2]
    s = f'<clipPath id="scr{n}"><rect width="300" height="154" rx="8"/></clipPath><g clip-path="url(#scr{n})">' + R(0, 0, 300, 154, bg, 8, "")
    s += "".join(f'<g transform="translate({q[0]+dx:.2f} {q[1]+dy:.2f}) scale({q[2]:.4f})">{F[it[0]][1]}</g>' for it, q in zip(items, pos))
    for i, x, y, r in rings if on else ():
        X, Y_, r = round(pos[i][0] + dx + x * pos[i][2], 1), round(pos[i][1] + dy + y * pos[i][2], 1), r * pos[i][2]
        s += CI(X, Y_, round(r, 1), "none", f'stroke="{INK}" stroke-width="13"') + CI(X, Y_, round(r, 1), "none", f'stroke="{c}" stroke-width="7"')
    return s + "</g>"


def wall(ps, on, c, bg):  # 暗い色が多い絵は自動で白く塗られるので、地は明るめにする
    """スマホの横画面に、この動画の6つの場面"""
    s = R(-34, -14, 1000, 352, "#E3E9F2", 34, W4)
    return ("-40 -20 1012 364", s + "".join(g(i % 3 * 316, i // 3 * 170, scr(i, a, b, on, c, bg, *z)) for i, (a, b, *z) in enumerate(ps)))


SUE = [([("full2", 30, 18, 20)], [(0, 99, 44, 34)], 2.7, (.42, .52)), ([("chikyu", 50, 24, 38)], [(0, 126, 100, 44)], 1.7, (.5, .5)),
       ([("net_n", 39.5, 27.5, 41)], [(0, 192, 124, 58)], 2, (.45, .5)), ([("card1", 28, 40, 16), ("cards", 59, 40, 16)], [(1, 36 + i * 160, 74, 34) for i in range(4)], 1.75, (.14, .5)),
       ([("gaps_b", 50, 32, 29)], [(0, 430, 62, 44)], 2.6, (.5, .5)), ([("hub2", 50, 26, 40)], [(0, 0, 0, 62)], 1.7, (.5, .52))]
AO = [([("me1", 30, 26, 24), ("san", 68, 26, 24), ("ao", 86, 33, 10)], [(2, 42, 60, 56)], 2.2, (.84, .62)), ([("kachi0", 50, 27, 42), ("ao", 77, 43.5, 9)], [(1, 42, 60, 56)], 2.2, (.82, .7)),
      ([("omoi", 50, 27, 40), ("ao", 26, 42.5, 9)], [(1, 42, 60, 56)], 2.1, (.16, .72)), ([("full2", 36, 18, 20), ("empty2", 70, 18, 20)], [(1, 104, 46, 38)], 2.3, (.6, .5)),
      ([("iek1", 30, 18, 22), ("iek3", 70, 18, 22)], [(0, 118, 122, 50)], 1.9, (.3, .62)), ([("hub2", 50, 26, 40), ("ao", 24, 41.5, 9)], [(1, 42, 60, 56)], 2, (.16, .72))]
F.update({"kabe_s0": wall(SUE, 0, Y, "#3F7294"), "kabe_s1": wall(SUE, 1, "#FF6B6B", "#3F7294"), "kabe_a0": wall(AO, 0, B, "#8A5E4C"), "kabe_a1": wall(AO, 1, "#5CD6FF", "#8A5E4C")})
if __name__ == "__main__":
    os_.RITTAI = True
    os_.main()
