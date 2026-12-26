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
os_.MAPS = {}
if __name__ == "__main__":
    os_.main()
