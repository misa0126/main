"""No.3 友達のパラドックスの自作の絵(2027年1月1日に描き直した分)。naze_tomodachi_figs.py に足す。
PYTHONPATH=. python scripts/tomo_b_figs.py scripts/naze_tomodachi_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。人は丸の中の顔だけ。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("tomo", Path(__file__).with_name("naze_tomodachi_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, V, INK, g, R, CI, P, T, head, HAIR = n.os_, dict(n.os_.FIG), n.INK, n.g, n.R, n.CI, n.P, n.T, n.head, n.HAIR
BL, YE, PK, W = "#7FE0FF", "#FFE45C", "#FF8082", "#fff"
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"'
LL = lambda d, c, w=9: (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+8}" stroke-linecap="round" stroke-linejoin="round"/>'
                        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
hd = lambda x, y, i, k=1.0, c="#BFD9EE", m="ok": g(x, y, head(c, HAIR[i % 4], m), k)


def seesaw():
    """自分の友達の数(軽くて上がる)と、友達の友達の数(重くて下がる)"""
    s = P("M300 150L346 240H254Z", "#5B6474", K) + LL("M56 92L544 196", "#C98A4B", 14)
    s += hd(112, 62, 0, 1.2, PK, "sad")
    for x, y, i, c in ((404, 124, 1, "#BFD9EE"), (474, 138, 2, "#BFD9EE"), (440, 72, 1, YE)):
        s += hd(x, y, i, 1.1, c)
    return ("30 16 540 232", s)


def nannin(step):
    """霊夢(3人)と、その友達3人(2・4・9人)の友達の数の棒。step 0=友達の棒だけ、1=平均5の線、2=真ん中の4を黄色"""
    s = ""
    for i, (x, k) in enumerate(((30, 3), (230, 2), (350, 4), (470, 9))):
        c = PK if i == 0 else (YE if step == 2 and k == 4 else "#BFD9EE")
        for j in range(k):
            s += R(x, 250 - (j + 1) * 25, 76, 22, c, 4, f'stroke="{INK}" stroke-width="2"')
        s += T(x + 38, 296, k, 36, c if i == 0 or c == YE else W)
    s += LL("M6 254H566", W, 5)
    if step == 1:
        s += LL("M10 125H566", YE, 6)
    return ("0 18 574 288", s)


def himo():
    """名簿から1人選ぶのではなく、ひもを1本引く。ひもの多い人に当たりやすい"""
    s = ""
    pts = [(70, 40), (70, 110), (70, 180), (70, 250), (330, 20), (330, 270)]
    for i, (x, y) in enumerate(pts):
        s += LL(f"M{x} {y}L230 145", YE if i == 1 else W, 7 if i == 1 else 4)
    s += LL("M330 20L420 80", W, 4)
    for i, (x, y) in enumerate(pts + [(420, 80)]):
        s += hd(x, y, i, .82)
    return ("36 -12 420 310", s + hd(230, 145, 1, 1.6, YE))


def kokuban(step):
    """呼ばれるたびに友達の人数を書く黒板。0=スーの4が4つ、1=ベティの1も、2=全部"""
    s = R(4, 4, 560, 230, "#2F5D4A", 8, 'stroke="#9A6A3C" stroke-width="12"')
    f = lambda x, y, t, c: f'<text x="{x}" y="{y}" font-size="54" font-family="\'Noto Sans JP\',\'Noto Sans CJK JP\'" font-weight="900" text-anchor="middle" fill="{c}">{t}</text>'
    for i in range(8 if step == 2 else 4):
        s += f(56 + i * 65, 76, 4, YE)
    if step == 2:
        s += "".join(f(56 + i * 65, 146, 3, W) for i in range(6)) + "".join(f(56 + i * 65, 216, 2, W) for i in range(4))
    if step:
        s += "".join(f(446 + i * 65, 216, 1, BL) for i in range(2 if step == 2 else 1))
    return ("-4 -4 576 246", s)


def soroi(one):
    """友達の人数の棒。全員そろっているか、1人だけ多いか"""
    s = "".join(R(14 + i * 50, 200 - h, 38, h, YE if h > 90 else "#BFD9EE", 4, K) for i, h in enumerate((80, 80, 80, 190 if one else 80, 80)))
    return ("0 0 270 210", s + LL("M6 203H264", W, 5))


def ma():
    """電車が来た時刻。短いすき間はたくさん、長いすき間は1つ"""
    xs = (30, 74, 118, 176, 220, 640, 684, 742, 786, 830)
    s = R(246, 20, 368, 62, YE, 4, 'opacity=".55"') + LL("M8 88H872", W, 6)
    for x in xs:
        c = PK if x == 640 else BL
        s += R(x - 19, 34, 38, 44, c, 7, K) + R(x - 12, 42, 24, 15, "#FFF6DA", 3, "") + CI(x - 9, 82, 6, "#3A3F4C") + CI(x + 9, 82, 6, "#3A3F4C")
    return ("0 10 880 92", s)


def wa():
    """くり返しの輪の矢印だけ(言葉は区切り表で置く)"""
    a = lambda d, h: LL(d, PK, 10) + LL(h, PK, 10)
    return ("0 0 560 230", a("M396 34Q474 46 492 104", "M472 88L494 108L508 82") + a("M384 200Q280 226 176 200", "M200 188L174 199L192 222") + a("M68 104Q90 46 164 34", "M144 18L166 33L148 54"))


def net(mode):
    """8人の女の子のつながり。name=名前だけ、num=友達の人数、win=勝ち負けの色。名前の字は字幕くらいに読める大きさ"""
    ps = {k: (x * 1.1, y * 1.06, c) for k, (x, y, c) in n.NAMES.items()}
    s = "".join(LL("M%.0f %.0fL%.0f %.0f" % (ps[a][:2] + ps[b][:2]), W, 4) for a, b in n.EDGES)
    for i, (k, (x, y, c)) in enumerate(ps.items()):
        col = {"win": YE if c == 4 else ("#C9CED8" if k == "キャロル" else PK)}.get(mode, YE if c == 4 else "#BFD9EE")
        s += hd(round(x), round(y), i, 1.15, col, "sad" if col == PK else "ok") + T(round(x), round(y) + 62, k, 29, W)
        if mode == "num":
            s += CI(round(x) + 36, round(y) - 24, 21, YE if c == 4 else W, K) + T(round(x) + 36, round(y) - 12, c, 32)
    return ("8 8 572 424", s)


def ie(k):
    """子どもが k 人いる家。窓から顔が見える"""
    s = R(26, 84, 208, 130, "#F6E7CC", 4, K) + P("M6 92L130 6L254 92Z", "#C96A4B" if k > 1 else "#5B8FB8", K)
    for i in range(k):
        x = 130 - (k - 1) * 32 + i * 64
        s += R(x - 28, 108, 56, 60, "#DDF0FA", 4, K) + g(x - 24, 112, n.face() + n.hair("ok", HAIR[(i + k) % 4]), .96)
    return ("0 0 260 222", s)


def nami():
    """インフルエンザの波。友達の集まり(黄)がくじ引きの集まり(白)より先に来る"""
    s = LL("M20 10V220H590M572 206L590 220L572 234", W, 5)
    return ("6 0 600 242", s + LL("M150 212Q250 206 300 110T360 40T430 110T560 210", W) + LL("M30 212Q110 206 160 110T220 40T290 110T420 210", YE))


def tate():
    """通り道の人気者にワクチンが届くと、先のつながりに広がらない"""
    s = ""
    import math
    for i in range(8):
        a = 2 * math.pi * i / 8 + .35
        x, y = 190 * math.cos(a), 104 * math.sin(a)
        s += (f'<path d="M0 0L{x:.0f} {y:.0f}" stroke="#fff" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>' if i != 3 else LL(f"M0 0L{x:.0f} {y:.0f}", PK, 6))
        s += hd(round(x), round(y), i, .72, PK if i == 3 else "#BFD9EE", "sad" if i == 3 else "ok")
    s += hd(0, 0, 1, 1.35, YE)
    s += P("M52 4L88 -10L124 4V34Q122 66 88 82Q54 66 52 34Z", BL, K) + LL("M72 34L84 48L106 20", W, 8)
    return ("-230 -134 460 268", s)


def sumaho():
    """スマホの画面に何度も出てくる人気者。画面の外に、家でのんびりしている人"""
    return n.phone()


V.update({"seesaw": seesaw(), "nan0": nannin(0), "nan1": nannin(1), "nan2": nannin(2), "himo": himo(), "kb0": kokuban(0), "kb1": kokuban(1), "kb2": kokuban(2),
          "soroi": soroi(0), "hitori": soroi(1), "ma": ma(), "wa": wa(), "ie1": ie(1), "ie3": ie(3), "nami": nami(), "tate": tate(), "sumaho": n.phone(),
          "net_a": net("name"), "net_b": net("num"), "net_c": net("win"), "lists": n.lists(), "hub": n.hub(), "meibo": n.meibo(),
          "car1": n.car(True), "car0": n.car(False), "naka": n.clique(), "chira": n.spread(), "kao": ("-38 -38 76 76", head("#BFD9EE", HAIR[0])), "kao_y": ("-38 -38 76 76", head(YE, HAIR[1])),
          "kao_r": ("-38 -38 76 76", head(PK, HAIR[0], "sad"))})
if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
