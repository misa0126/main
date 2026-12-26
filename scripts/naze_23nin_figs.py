"""23人の誕生日の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_23nin_figs.py scripts/naze_23nin_scenes.txt <作業フォルダ>
色: オレンジ=自分と同じ人(1人対みんな)、水色=誰かと誰か(全部の組)、黄=同じ誕生日・答え、薄赤=ばらばら・外れ"""
import importlib.util, math, random
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu_figs", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
B, O, RD, Y, GN, PU, GY, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GN, os_.PU, os_.GY, os_.INK, os_.W, os_.g
WH, DARK = "#F4F4F0", "#666B7A"


def text(x, y, t, size, c=INK):
    return f'<text x="{x}" y="{y}" font-family="Inter,IPAGothic" font-weight="900" font-size="{size}" text-anchor="middle" fill="{c}">{t}</text>'


def man(c=WH):
    """丸い頭と肩の人(30×40)"""
    return f'<path d="M3 39Q2 21 15 21Q28 21 27 39Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cx="15" cy="12" r="10" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cx="11.6" cy="12" r="1.5" fill="{INK}"/><circle cx="18.4" cy="12" r="1.5" fill="{INK}"/>'


def crowd(n, per, on=()):
    rows, s = math.ceil(n / per), ""
    for r in range(rows):
        k = min(per, n - r * per)
        for i in range(k):
            s += g((per - k) * 17 + i * 34, r * 44, man(O if r * per + i in on else WH))
    return (f"-1 0 {per*34} {rows*44}", s)


def net(n, mode="all", c=B, w=None):
    """n人を円に並べて、組を線で結ぶ。mode=all 全部の組 / self 1人から / new 1人から(ほかの人どうしは薄く)"""
    R = 100
    P = [(R * math.sin(2 * math.pi * i / n), -R * math.cos(2 * math.pi * i / n)) for i in range(n)]
    k = {2: 1.5, 3: 1.5, 4: 1.4, 5: 1.3}.get(n, 1 if n <= 12 else .58 if n <= 23 else .3)
    w = w or (5 if n <= 5 else 3 if n <= 12 else 1.1 if n <= 23 else .45)
    s = ""
    for i in range(n):
        for j in range(i + 1, n):
            if mode == "all" or i == 0:
                s += f'<path d="M{P[i][0]:.1f} {P[i][1]:.1f}L{P[j][0]:.1f} {P[j][1]:.1f}" stroke="{c}" stroke-width="{w if mode=="all" else w*1.8:.2f}"/>'
            elif mode == "new":
                s += f'<path d="M{P[i][0]:.1f} {P[i][1]:.1f}L{P[j][0]:.1f} {P[j][1]:.1f}" stroke="#fff" stroke-width="1.6" opacity=".45"/>'
    for i, (x, y) in enumerate(P):
        s += g(round(x - 15 * k, 1), round(y - 20 * k, 1), man(c if i == 0 and mode != "all" else WH), k)
    m = R + 22 * k
    return (f"{-m:.0f} {-m:.0f} {2*m:.0f} {2*m:.0f}", s)


MONTH = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def cal(marks=None, only=None):
    """1年365マス。marks={日(0〜364): 色}。only=その月だけ明るい"""
    marks, s, d = marks or {}, "", 0
    for m, days in enumerate(MONTH):
        ox, oy = m % 6 * 84, m // 6 * 84
        s += text(ox + 38, oy + 13, f"{m+1}月", 13, WH if only in (None, m) else "#777C88")
        for i in range(days):
            c = marks.get(d, (Y if only == m else DARK) if only is not None else DARK if marks else WH)
            s += f'<rect x="{ox+i%7*11}" y="{oy+18+i//7*11}" width="9.6" height="9.6" rx="1.8" fill="{c}" stroke="{INK}" stroke-width=".6"/>'
            d += 1
    return ("-3 0 505 160", s)


rnd = random.Random(29)
drop = [rnd.randrange(365) for _ in range(182)]          # 1人目のほかに182人を、でたらめな日に置く
C183 = {d: RD if drop.count(d) > 1 else WH for d in drop}
DAYS = rnd.sample(range(365), 22)
DAYS[:4] = [128, 262, 41, 333]
mk = lambda n: {d: RD for d in DAYS[:n]}


def ball(n, c):
    return f'<circle cx="22" cy="22" r="20" fill="{c}" {W}/><circle cx="22" cy="22" r="13" fill="#fff"/>' + text(22, 28, n, 16)


BC = (RD, O, Y, GN, B, PU)
WIN = (4, 15, 23, 24, 35, 42)


def shirt(c):
    return f'<path d="M14 4L2 14L9 24L13 21V44H37V21L41 24L48 14L36 4Q25 12 14 4Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'


def room(c):
    s = f'<rect x="0" y="0" width="92" height="74" rx="7" fill="{c}" stroke="{INK}" stroke-width="2"/><rect x="24" y="7" width="44" height="13" rx="2" fill="#3F7A5A"/>'
    return s + "".join(g(8 + i * 20, 24 + r * 23, man(), .52) for r in range(2) for i in range(4))


def aud():
    s = ""
    for r in range(4):
        for i in range(12):
            x, y = i * 40 + (20 if r % 2 else 0), r * 38
            s += g(x, y, man(O if (r, i) == (2, 5) else "#8E93A0"), 1) + f'<rect x="{x-3}" y="{y+27}" width="36" height="16" rx="5" fill="#8E2F3C"/>'
    return ("-6 -2 510 162", s)


def rope():
    s = f'<path d="M14 70Q250 -70 486 70" stroke="{Y}" stroke-width="5" fill="none"/>'
    s += "".join(g(52 + i * 33.5, 78 + (r * 34) - (i % 2) * 5, man(), 1) for r in range(2) for i in range(12) if r * 12 + i < 23)
    return ("-10 -10 520 166", g(-6, 58, man(B), 1.3) + g(468, 58, man(B), 1.3) + s)


def dna(rows):
    s, same = "", {0, 1, 3, 4, 6, 7, 9, 11, 12}
    for r in range(rows):
        s += g(-46, r * 56 + 2, man())
        for i in range(13):
            c = WH if rows == 1 else Y if i in same else (B, PU)[r]
            s += f'<rect x="{i*34}" y="{r*56}" width="28" height="42" rx="5" fill="{c}" stroke="{INK}" stroke-width="2"/><path d="M{i*34+6} {r*56+13}H{i*34+22}M{i*34+6} {r*56+27}H{i*34+22}" stroke="{INK}" stroke-width="3"/>'
    return (f"-50 -3 492 {rows*56-8}", s)


def turtle(mark=False):
    s = f'<ellipse cx="9" cy="30" rx="6" ry="4" fill="{GN}"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="5" fill="{GN}"/>' for x, y in ((18, 13), (18, 45), (42, 13), (42, 45)))
    s += f'<circle cx="55" cy="29" r="8" fill="{GN}" stroke="{INK}" stroke-width="1.5"/><circle cx="58" cy="26" r="1.7" fill="{INK}"/><ellipse cx="30" cy="29" rx="21" ry="17" fill="#3E8E5A" stroke="{INK}" stroke-width="1.8"/><path d="M22 14L30 29L22 44M38 14L30 29L38 44M30 29H51M30 29H9" stroke="#2C6841" stroke-width="2" fill="none"/>'
    return s + (f'<circle cx="30" cy="29" r="10" fill="{Y}" stroke="{INK}" stroke-width="1.8"/>' if mark else "")


def pond(total, per, on, water=True):
    rows = math.ceil(total / per)
    w, h = per * 74, rows * 62
    s = f'<rect x="-40" y="-30" width="{w+66}" height="{h+54}" rx="70" fill="#2F86A8" stroke="#9BD8EA" stroke-width="5"/>' if water else ""
    s += "".join(g(i % per * 74, i // per * 62 + (i % 2) * 6, turtle(i in on)) for i in range(total))
    return (f"-44 -34 {w+74} {h+62}" if water else f"-2 4 {w} {h}", s)


def doc(c, bad=False):
    s = f'<path d="M4 4H66L92 30V126H4Z" fill="#fff" stroke="{INK}" stroke-width="2.5"/><path d="M66 4V30H92Z" fill="{GY}" stroke="{INK}" stroke-width="2"/>'
    s += "".join(f'<path d="M18 {y}H{x}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for y, x in ((44, 76), (60, 76), (76, 62), (92, 76)))
    return ("0 0 96 130", s + (f'<circle cx="72" cy="106" r="15" fill="{RD}" stroke="{INK}" stroke-width="2"/><path d="M65 99L79 113M79 99L65 113" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' if bad else ""))


def finger():
    s = f'<rect x="4" y="4" width="92" height="122" rx="44" fill="{Y}" stroke="{INK}" stroke-width="2.5"/>'
    for i, r in enumerate((34, 26, 18, 10)):
        s += f'<path d="M{50-r} {92-i*4}V{54}A{r} {r} 0 0 1 {50+r} 54V{100-i*5}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return ("0 0 100 130", s + f'<path d="M50 56V104" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')


os_.FIG.clear()
os_.FIG.update({
    "cal0": cal(), "cal1": cal(mk(1)), "cal2": cal(mk(2)), "cal4": cal(mk(4)), "cal22": cal(mk(22)), "cal183": cal(C183), "caldec": cal(only=11),
    "p7": crowd(7, 4), "p14": crowd(14, 7), "p120": crowd(120, 15), "p23": crowd(23, 12), "p88": crowd(88, 15), "p23self": crowd(23, 12, (5,)), "one": ("0 0 30 41", man(O)),
    "net2": net(2), "net3": net(3), "net4": net(4), "net5": net(5), "net10": net(10), "net23": net(23), "net46": net(46),
    "net23self": net(23, "self", O), "netnew": net(9, "new", Y),
    "class5": ("-3 -3 520 80", "".join(g(i * 105, 0, room(Y if i < 4 else GY)) for i in range(5))),
    "teams32": ("-2 0 432 196", "".join(g(i % 8 * 54, i // 8 * 49, shirt(Y if i < 16 else "#8E93A0")) for i in range(32))),
    "aud": aud(), "rope": rope(),
    "balls": ("-1 0 306 44", "".join(g(i * 52, 0, ball(n, c)) for i, (n, c) in enumerate(zip(WIN, BC)))),
    "balls49": ("-1 0 480 196", "".join(g(i % 10 * 48, i // 10 * 39, ball(i + 1, BC[i % 6]), .88) for i in range(49))),
    "dna1": dna(1), "dna2": dna(2),
    "pond1": pond(24, 8, {1, 3, 6, 8, 12, 13, 15, 18, 21, 23}), "pond2": pond(30, 10, {1, 4, 6, 9, 12, 15, 18, 21, 24, 27}),
    "catch0": pond(15, 5, (), False), "catch1": pond(15, 5, {1, 4, 7, 10, 13}, False),
    "doc1": doc("#7A8296"), "doc2": doc("#C98A8A", True), "finger": finger(),
})

if __name__ == "__main__":
    os_.main()
