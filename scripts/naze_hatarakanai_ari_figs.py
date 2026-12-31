"""働かないアリの回の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_hatarakanai_ari_figs.py scripts/naze_hatarakanai_ari_scenes.txt <作業フォルダ>
色: 水色=よく働くアリ、黄=腰の重いアリ(予備)、薄赤=ただ乗り・滅び。部品は naze_jiyuishi_figs.py から借りる"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("ji", Path(__file__).with_name("naze_jiyuishi_figs.py"))
ji = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ji)
os_, P, L, CI, g, T, R, INK = ji.os_, ji.P, ji.L, ji.CI, ji.g, ji.T, ji.R, ji.INK
YE, PK, BL, NAVY, W2, W3, K2, rnd, box, flip = ji.YE, ji.PK, ji.BL, ji.NAVY, ji.W2, ji.W3, ji.K2, ji.rnd, ji.box, ji.flip
SOIL, GR = "#8A5E3C", "#9AA0AC"
E = lambda x, y, a, b, c, k=K2: f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {k}/>'
BATSU = lambda x, y, r: L(f"M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}", INK, 19) + L(f"M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}", PK, 13)


def ant(c, m="ok", load="", dots=False):
    """横向きのアリ(右向き、100×64)。m=ok 立つ / rest 座って寝る / tired 疲れてのびる / run 走る"""
    low = m in ("rest", "tired")
    y = 10 if low else 0
    if low:
        legs = "M46 46L38 58H28M52 46L52 59H44M58 46L66 58H74"
    elif m == "run":
        legs = "M46 40L30 48L20 60M52 42L50 52L40 62M58 40L72 48L82 60M50 41L62 50L60 62"
    else:
        legs = "M46 40L36 46L30 62M52 42L51 62M58 40L68 46L72 62M50 41L42 50L42 62M56 41L62 50L62 62"
    s = L(legs, INK, 8.5) + L(legs, "#fff", 4.5)
    an = "M82 22Q88 10 98 12M78 20Q80 6 90 4" if not low else "M84 40Q92 38 97 47M80 36Q90 30 98 36"
    s += L(an, INK, 7.5) + L(an, "#fff", 3.5)
    s += E(24, 32 + y, 22, 16, c) + E(52, 34 + y, 13, 9.5, c) + CI(76, 30 + y, 15, c, K2)
    if dots:
        s += CI(24, 30, 6, "#E8303A", K2) + CI(52, 33, 5, "#6EF56E", K2) + CI(72, 23, 4.5, "#D116B1", K2)
    if m == "rest":
        s += L("M77 40Q81 44 85 40", INK, 3) + T(92, 22, "z", 24, "#fff") + T(106, 8, "z", 18, "#fff")
    elif m == "tired":
        s += L("M77 36L83 41M83 36L77 41", INK, 3) + P("M62 12Q68 20 68 25Q68 31 62 31Q56 31 56 25Q56 20 62 12Z", "#8ED8FF", K2)
    else:
        s += CI(81, 28, 3.6, INK, "") + L("M80 37Q84 40 88 36", INK, 2.5)
    if load:
        s += {"food": E(98, 34, 12, 9, "#FFB347"), "egg": E(98, 40, 8, 12, "#fff")}[load]
    return s


ghost = lambda: f'<g opacity=".8">{E(24,34,22,16,"none","stroke=\"#fff\" stroke-width=\"3\" stroke-dasharray=\"6 5\"")}{E(52,36,13,9.5,"none","stroke=\"#fff\" stroke-width=\"3\" stroke-dasharray=\"6 5\"")}{CI(76,32,15,"none","stroke=\"#fff\" stroke-width=\"3\" stroke-dasharray=\"6 5\"")}</g>'
one = lambda *a, **k: ("-8 -14 134 82", ant(*a, **k))


def row(items, per=5, dx=122, dy=84):
    """アリを並べる。items は 'b' 働く水色 / 'y' 座る黄 / 'Y' 立つ黄 / 't' 疲れた水色 / 'B' 座る水色 / 'r' 座る赤 / 'w' 白 / '-' 空席"""
    A = {"b": lambda: ant(BL, load="food"), "y": lambda: ant(YE, "rest"), "Y": lambda: ant(YE, load="food"), "t": lambda: ant(BL, "tired"),
         "B": lambda: ant(BL, "rest"), "r": lambda: ant(PK, "rest"), "R": lambda: ant(PK), "w": lambda: ant("#fff"), "W": lambda: ant("#fff", load="food"), "-": ghost}
    n = len(items)
    return (f"-8 -16 {min(n, per)*dx+12} {((n-1)//per+1)*dy+8}", "".join(g(i % per * dx, i // per * dy, A[c]()) for i, c in enumerate(items)))


def framed(items, per=5):
    vb, s = row(items, per)
    _, _, w, h = map(float, vb.split())
    return (f"-22 -30 {w+28} {h+32}", R(-18, -26, w + 20, h + 24, NAVY, 14, W3) + s)


def nest():
    """外で働くアリと、巣の中で休むアリの断面"""
    s = R(0, 70, 460, 210, SOIL, 6, W3) + R(0, 64, 460, 12, "#7BB661", 4, "")
    hole = "M300 66V120Q300 150 260 160H200M300 130Q310 190 350 206"
    s += L(hole, "#4A2F1D", 30) + E(130, 168, 108, 46, "#4A2F1D", "") + E(370, 220, 76, 42, "#4A2F1D", "")
    s += g(40, 6, ant(BL, "run", "food"), .92) + g(180, 6, ant(BL, "run", "food"), .92) + g(330, 6, ant(BL, "run"), .92)
    s += g(40, 128, ant(YE, "rest"), .82) + g(132, 146, ant(YE, "rest"), .82) + g(328, 190, ant(YE, "rest"), .82)
    return ("-4 -10 468 294", s)


def hundred():
    s = "".join(R(i % 20 * 20, i // 20 * 20, 16, 16, BL if i in (7, 31, 52, 68, 94) else "#ffffff50", 3, 'stroke="#fff" stroke-width="1"') for i in range(100))
    return ("-3 -3 402 102", s)


def room(k):
    """散らかった部屋。k=ごみの数"""
    q = rnd(4)
    s = R(0, 0, 220, 140, "#F6E7CC", 6, W3) + R(0, 100, 220, 40, "#C99B66", 0, "") + R(140, 18, 56, 44, "#9ED9F5", 3, K2) + L("M168 18V62", INK, 2.5) + R(16, 46, 60, 56, "#A9713F", 4, K2) + L("M16 74H76", INK, 2.5)
    for i in range(k):
        x, y = 24 + q.random() * 172, 106 + q.random() * 24 - (i > 9) * q.random() * 26
        s += g(x, y, P("M-11 8L-13 -4L-4 -10L6 -9L13 -1L9 9Z", ("#fff", "#FF8082", "#B9BEC7", "#7BB661")[i % 4], K2), 1.05, i * 40)
    return ("-4 -4 228 148", s)


def gauge(level, up):
    """仕事のたまりと、立ち上がる境目。up=黄も起きた"""
    s = R(0, 0, 84, 250, NAVY, 10, W3) + R(6, 244 - level, 72, level, "#FFB347", 6, "")
    s += L("M-6 178H150", BL, 5) + L("M-6 62H150", YE, 5)
    on = level > 66
    s += g(160, 146, ant(BL, "ok" if on else "rest", "food" if on else "")) + g(160, 32, ant(YE, "ok" if up else "rest", "food" if up else ""))
    return ("-10 -6 294 262", s)


def sim(cols):
    s = R(0, 0, 250, 170, NAVY, 6, W3) + "".join(L(f"M{i*25} 0V170", "#ffffff30", 1.5) for i in range(1, 10)) + "".join(L(f"M0 {i*24.3:.0f}H250", "#ffffff30", 1.5) for i in range(1, 7))
    A = {"b": ant(BL), "y": ant(YE, "rest"), "Y": ant(YE), "t": ant(BL, "tired")}
    pos = [(12, 16), (92, 20), (172, 14), (24, 68), (104, 72), (180, 66), (14, 122), (94, 124), (174, 120)]
    return ("-4 -4 258 178", s + "".join(g(x, y, A[c], .62) for (x, y), c in zip(pos, cols)))


def eggs(bad=False):
    q = rnd(3)
    s = ""
    for n, y in ((5, 58), (4, 38), (3, 18)):
        for i in range(n):
            x = 100 + (i - (n - 1) / 2) * 34
            s += E(x, y, 18, 13, "#B9AE8E" if bad else "#FFFDF4")
            if bad:
                s += "".join(CI(x + q.uniform(-11, 11), y + q.uniform(-7, 7), 3.6, "#5E7F4B", "") for _ in range(4))
    return s


def care(who):
    """卵の山と、そばのアリ"""
    if who == "blue":
        s = eggs() + g(-88, 8, ant(BL)) + flip(g(-88, 8, ant(BL)), 200)
    elif who == "swap":
        s = eggs() + g(-88, 8, ant(YE)) + g(190, 8, ant(BL, "tired"))
    elif who == "bad":
        s = eggs(True)
        return ("-4 -4 208 80", s)
    elif who == "judge_y":
        s = eggs(True) + g(-88, 8, ant(YE))
        return ("-100 -14 308 92", s)
    elif who == "judge_r":
        s = eggs(True) + g(-100, 8, ant(PK, "rest"))
        return ("-112 -14 320 92", s)
    elif who == "free":
        s = eggs(True) + g(-100, 8, ant(PK, "rest")) + g(196, 8, ant(PK, "rest"))
    else:
        return ("-4 -4 208 80", eggs())
    return ("-112 -14 424 92", s)


def eight():
    s = ""
    for i in range(8):
        x, y = i % 4 * 112, i // 4 * 74
        s += g(x, y, R(0, 0, 100, 62, NAVY, 8, W2) + g(6, 18, ant(BL, "tired"), .42) + g(52, 20, ant(YE), .42))
    return ("-4 -4 444 144", s)


def honeypot():
    s = R(0, 0, 330, 26, SOIL, 6, W3)
    for x in (56, 164, 272):
        s += L(f"M{x-14} 24L{x-6} 42M{x+14} 24L{x+6} 42M{x} 24V42M{x-20} 26L{x-8} 50M{x+20} 26L{x+8} 50", "#fff", 7) + L(f"M{x-14} 24L{x-6} 42M{x+14} 24L{x+6} 42M{x} 24V42M{x-20} 26L{x-8} 50M{x+20} 26L{x+8} 50", INK, 4)
        s += CI(x, 112, 44, "#F2A51F", K2) + CI(x - 14, 96, 10, "#fff", 'opacity=".55"') + L(f"M{x-34} 90Q{x} 78 {x+34} 90", "#7A4A12", 5) + E(x, 60, 9, 11, YE) + CI(x, 44, 12, YE, K2) + CI(x - 4, 44, 2.4, INK, "") + CI(x + 5, 44, 2.4, INK, "")
    return ("-4 -4 338 166", s)


def robot(c="#C9CDD6"):
    return L("M10 44H50", INK, 3) + R(4, 10, 52, 28, c, 7, K2) + CI(15, 42, 8, INK, W2) + CI(45, 42, 8, INK, W2) + CI(44, 21, 4, INK, "") + L("M56 24L70 16M56 24L70 32", "#fff", 7) + L("M56 24L70 16M56 24L70 32", INK, 4)


def tunnel(kind):
    s = R(0, 0, 420, 150, SOIL, 8, W3) + R(0, 40, 330, 72, "#3B2617", 0, "")
    q = rnd(2)
    s += "".join(CI(338 + q.random() * 76, 12 + q.random() * 126, 6, "#B98556", "") for _ in range(26))
    if kind == "ants":
        s += g(180, 48, ant(BL), .62) + g(118, 40, flip(ant(BL, load="food"), 110), .62) if False else g(200, 38, ant(BL), .52) + g(130, 72, flip(ant(BL, load="food"), 110), .52)
    elif kind == "r3":
        s += g(20, 52, robot(BL)) + g(130, 52, robot(BL)) + g(240, 52, robot(BL))
    else:
        s += g(126, 46, robot(PK), 1, -12) + g(186, 60, robot(PK), 1, 10) + g(236, 42, robot(PK), 1, 14) + g(256, 64, robot(PK), 1, -8)
        s += L("M176 12L206 34M206 12L176 34", PK, 9)
    return ("-4 -4 428 158", s)


def rooms(empty):
    s = ""
    for i in range(10):
        x, y = i % 5 * 72, i // 5 * 78
        e = empty and i == 9
        s += R(x, y, 64, 68, YE if e else "#DCE6F2", 5, K2)
        s += "" if e else R(x + 12, y + 38, 40, 9, "#4294F5", 3, K2) + L(f"M{x+20} {y+48}V{y+58}M{x+44} {y+48}V{y+58}", INK, 3.5) + CI(x + 18, y + 31, 6, "#F4CDA6", K2) + R(x + 25, y + 27, 26, 10, "#fff", 4, K2)
    if empty:
        s += T(4 * 72 + 32, 78 + 45, "空", 30, INK)
    return ("-4 -4 360 154", s)


def muscle(all_on):
    s = E(110, 80, 108, 76, "#7A2E3A", W3)
    small = [(48, 62), (62, 104), (100, 34), (110, 126), (160, 46), (178, 88)]
    big = [(94, 78), (142, 92)]
    for x, y in big:
        s += CI(x, y, 24, YE if all_on else "#A8606C", K2) + ("" if all_on else T(x, y + 8, "z", 24, "#fff"))
    for x, y in small:
        s += CI(x, y, 12, BL, K2)
    return ("-2 -2 224 164", s)


def plan(gap):
    s = R(0, 0, 210, 150, "#fff", 8, K2) + R(0, 0, 210, 28, "#E8604F", 8, K2)
    for i in range(15):
        x, y = 8 + i % 5 * 40, 36 + i // 5 * 37
        e = gap and i in (7, 13)
        s += R(x, y, 34, 31, YE if e else "#9FB4D6", 3, 'stroke="#2B2B33" stroke-width="1.5"') + ("" if e else L(f"M{x+6} {y+11}H{x+28}M{x+6} {y+20}H{x+22}", "#fff", 3.5))
    return ("-4 -4 218 158", s)


F = os_.FIG
F.clear()
F.update({
    "ant_b": one(BL, "ok", "food"), "ant_y": one(YE, "rest"), "ant_yup": one(YE, "ok", "food"), "ant_t": one(BL, "tired"), "ant_w": one("#fff"), "ant_r": one(PK, "rest"), "ant_b0": one(BL),
    "ant_dot": ("-8 -4 116 72", ant("#fff", dots=True)), "nest": nest(), "three": row("Byy".replace("B", "b"), 3), "hundred": hundred(), "ten2": row("bbbbbbbbyy"),
    "elite": framed("bbbbb"), "elite2": framed("bbbyy"), "lazy": framed("yyyyy"), "lazy2": framed("YYyyy"),
    "room1": room(3), "room0": room(0), "room3": room(22), "gauge0": gauge(30, False), "gauge1": gauge(100, False), "gauge2": gauge(206, True),
    "simA": sim("bbbbbbbbb"), "simB": sim("bybbyybyb"), "simA2": sim("ttttttttt"), "simB2": sim("tYttYYtYt"),
    "eggs": care("none"), "eggs_blue": care("blue"), "eggs_swap": care("swap"), "eggs_bad": care("bad"), "judge_y": care("judge_y"), "judge_r": care("judge_r"), "free_only": care("free"),
    "eight": eight(), "rm_top": row("--bbbbbbyy", 10), "rm_top2": row("YYbbbbbbyy", 10), "rm_low": row("bbbbbbbb--", 10),
    "honeypot": honeypot(), "tun_ant": tunnel("ants"), "tun3": tunnel("r3"), "tun4": tunnel("r4"), "seven": row("bbbyyyyyyy"),
    "free_mix": row("WWRr", 4), "rooms_full": rooms(False), "rooms_one": rooms(True), "mus_s": muscle(False), "mus_all": muscle(True), "plan": plan(False), "plan2": plan(True),
})
# ---- 組み直し(2026年12月30日)で足した、1画面に1つの大きな図 ----
import sys
sys.path.insert(0, str(Path(__file__).parent))
import zukai_e  # よその絵柄を混ぜないための、自分で描いた小さい絵
ic, man = zukai_e.ic, ji.man
STAND = "M0 26L-12 60M0 26L12 60", "M0 6L-24 22M0 6L24 22"
ARW = lambda x, y, c="#fff", n=40: L(f"M{x} {y}H{x+n}M{x+n} {y}l-12 -10M{x+n} {y}l-12 10", c, 7)


def riddle():
    return ("-10 -40 300 170", g(0, 10, ant(YE, "rest"), 1.7) + T(236, 104, "？", 100, YE))


def team(items):
    """30匹の巣(6匹×5段)"""
    vb, s = row(items, 6)
    _, _, w, h = map(float, vb.split())
    return (f"-26 -34 {w+36} {h+40}", R(-22, -30, w + 28, h + 32, NAVY, 14, W3) + s)


def hundred5():
    return ("-3 -3 402 202", "".join(R(i % 20 * 20, i // 20 * 40, 16, 34, BL if i in (7, 31, 52, 68, 94) else "#ffffff50", 3, 'stroke="#fff" stroke-width="1"') for i in range(100)))


def queen():
    s = g(0, 40, ant("#fff"), 2) + g(134, 6, ic("crown", 0, 0, 1.6)) + P("M250 30H330V84H290L262 108L268 84H250Z", "#fff", K2) + T(290, 68, "命令", 28, INK) + L("M246 22L336 100M336 22L246 100", PK, 8)
    return ("-8 -4 356 178", s)


def match():
    """小さな仕事には少し、大仕事には大勢"""
    s = T(56, 52, "小さな仕事", 24, "#fff") + R(28, 66, 26, 26, "#FFB347", 5, K2) + g(150, 26, ant(BL, load="food"), .8)
    s += T(56, 150, "大仕事", 24, "#fff") + "".join(R(0 + i % 4 * 28, 164 + i // 4 * 28, 26, 26, "#FFB347", 5, K2) for i in range(8))
    s += "".join(g(150 + i % 4 * 100, 120 + i // 4 * 62, ant(BL if i < 4 else YE, load="food"), .8) for i in range(8))
    return ("-12 22 566 214", s)


def care_b():
    return ("-112 -14 424 92", eggs() + g(-88, 8, ant(BL)) + flip(g(-88, 8, ant(BL)), 200))


def care_bad():
    """care_b と同じ大きさで、アリがいなくなってカビた卵"""
    return ("-112 -14 424 92", eggs(True))


def hedge():
    s = ic("shield", 0, 0, 4.6) + g(170, 34, ant(YE, "rest"), 1.5)
    return ("-4 -6 350 160", s)


def fire():
    s = ic("house", 0, 22, 4.6) + ic("fire", 96, 60, 3) + R(230, 20, 118, 150, "#fff", 6, W2) + T(289, 62, "火災", 30, INK) + T(289, 98, "保険", 30, INK) + CI(289, 136, 20, "none", f'stroke="{PK}" stroke-width="5"') + T(289, 144, "済", 22, PK)
    return ("-4 8 360 172", s)


def fat():
    s = g(0, 0, "") + L("M96 86L70 118M106 88L104 122M118 84L144 118", INK, 13) + L("M96 86L70 118M106 88L104 122M118 84L144 118", "#fff", 7) + L("M168 46Q184 20 204 26M162 40Q166 12 188 8", INK, 11) + L("M168 46Q184 20 204 26M162 40Q166 12 188 8", "#fff", 5)
    s += E(46, 66, 62, 52, YE) + CI(28, 46, 13, "#fff", 'opacity=".5"') + E(116, 76, 22, 16, YE) + CI(158, 66, 26, YE, K2) + CI(167, 62, 5, INK, "") + L("M164 78Q172 82 178 76", INK, 4)
    return ("-22 0 236 130", s)


def tunback():
    vb, s = tunnel("r3")
    return (vb, s + "".join(L(f"M{x+44} 20H{x}M{x} 20l12 -10M{x} 20l12 10", YE, 7) for x in (90, 190)))


def layer():
    s = g(0, 0, ant(PK, "rest"), 1.7) + "".join(E(-24 - i % 4 * 40 - (i // 4) * 20, 98 - i // 4 * 26, 18, 13, "#FFFDF4") for i in range(7))
    return ("-172 -14 372 132", s)


def move():
    b = lambda x, c: R(x, 0, 190, 130, NAVY, 14, W3) + "".join(g(x + 16 + i % 2 * 86, 16 + i // 2 * 54, ant(c, "rest" if c == PK else "ok"), .7) for i in range(4))
    return ("-6 -6 540 164", b(0, PK) + b(338, "#fff") + g(222, 30, ant(PK, "run"), .8) + ARW(228, 112, PK, 70))


def label2():
    s = g(70, 90, man(0, 0, 1.5, *STAND)) + g(290, 90, man(0, 0, 1.5, *STAND)) + P("M118 4H242V74H142L112 96L122 74H118Z", "#fff", K2) + T(180, 58, "2割", 48, INK)
    return ("16 -10 330 200", s + BATSU(250, 2, 15))


def engawa():
    s = R(0, 116, 380, 22, "#B9824B", 3, W2) + "".join(L(f"M{x} 118V136", "#8A5A34", 3) for x in range(48, 380, 48)) + R(18, 138, 18, 44, "#8A5A34", 0, K2) + R(344, 138, 18, 44, "#8A5A34", 0, K2) + ic("person-in-bed", 110, -10, 4.2) + T(300, 24, "Z", 44, "#fff") + T(334, -4, "z", 32, "#fff")
    return ("-6 -34 392 222", s)


# ---- 仕掛けと、言葉だけの画面の代わりの絵(2026年12月31日) ----
def wa(k):
    """卵を囲む4つの席。k=0: 働き者が全部うめ、外で2匹が寝ている(何の役に立つ？) 1: 働き者が2匹疲れて席が空く 2: 寝ていた2匹が入って輪が閉じる"""
    s = g(127, 62, eggs(), .62)
    for i, (x, y) in enumerate(((-8, -8), (252, -8), (-8, 100), (252, 100))):
        out = k and i in (1, 2)
        if out and k == 1:
            s += E(x + 64, y + 42, 66, 44, "#ffffff10", 'stroke="#fff" stroke-width="4" stroke-dasharray="10 8"')
        else:
            a = ant(YE if out else BL)
            s += g(x, y, a, 1.28) if i in (0, 2) else flip(g(x, y, a, 1.28), 2 * x + 128)
    s += "".join(g(424, y, ant(*((BL, "tired") if k == 2 else (YE, "rest"))), 1.28) for y in (-8, 100))
    if k == 0:
        s += T(632, 134, "？", 96, YE)
    return ("-20 -20 712 222", s + L("M402 -16V178", "#ffffff", 5) + L("M-12 196H684", "#fff", 6))


def ant1(c, m):
    """答えの1枚: アリ1匹だけ。後ろに淡い光"""
    s = '<defs><radialGradient id="hl"><stop offset="0" stop-color="#CFF4FF" stop-opacity=".6"/><stop offset=".5" stop-color="#7FDFFF" stop-opacity=".2"/><stop offset="1" stop-color="#7FDFFF" stop-opacity="0"/></radialGradient></defs>' + CI(150, 150, 150, "url(#hl)", "")
    return ("0 0 300 300", s + g(68, 108, ant(c, m), 1.6))


def engawa2(bad):
    """文字なしのオチ: 縁側で寝たまま、横の卵がくさっていく"""
    vb, s = engawa()
    return ("-6 -34 620 222", s + g(400, 90, eggs(bad), .92) + (L("M438 74q-10 -12 0 -24q10 -12 0 -24M486 66q-10 -12 0 -24q10 -12 0 -24M534 74q-10 -12 0 -24q10 -12 0 -24", "#A9C27A", 6) if bad else ""))


F.update({"wa0": wa(0), "wa1": wa(1), "wa2": wa(2), "ant1": ant1(BL, "ok"), "ant1t": ant1(BL, "tired"), "engawa1": engawa2(False), "engawa2": engawa2(True)})
F.update({
    "riddle": riddle(), "team_b": team("b" * 30), "team_mix": team("bybbyb" "bbybby" "ybbbyb" "bbybbb" "bybbyb"), "team_y": team("y" * 30), "team_mix2": team("yYyyYy" "YyYyyY" "yyYYyy" "yYyyYy" "YyyYyY"), "team_r": team("r" * 30),
    "hundred5": hundred5(), "queen": queen(), "match": match(), "care_b": care_b(), "care_bad": care_bad(), "care_swap": care("swap"), "hedge": hedge(), "out_top": row("--bbbbbbyy"), "in_top": row("YYbbbbbbyy"), "out_low": row("bbbbbbbb--"),
    "fire": fire(), "fat": fat(), "tunback": tunback(), "layer": layer(), "move": move(), "label2": label2(), "engawa": engawa(),
})
import re
F["match"] = ("-12 22 566 214", re.sub(r"<text.*?</text>", "", F["match"][1], flags=re.S))  # 名前は区切り表の「文字」で置く
# ---- 90点未満だった画面の描き足し(2026年12月31日) ----


def toshi(x=False):
    """つえをつく、ひげのアリ"""
    s = ant(YE) + P("M66 38Q68 60 80 62Q90 56 90 40Q78 48 66 38Z", "#fff", K2) + L("M66 20Q71 15 76 19M80 19Q85 15 90 20", "#fff", 4) + L("M106 62V30Q106 22 98 24", "#C98A4B", 5)
    return ("-18 -18 144 86", s + (BATSU(4, 2, 13) if x else ""))


def umu(x=False):
    """卵を産むアリ"""
    s = ant(YE) + "".join(E(a, b, 8, 6, "#fff") for a, b in ((-14, 58), (4, 58), (-32, 58), (-5, 48), (-23, 48)))
    return ("-46 -18 172 86", s + (BATSU(4, 2, 13) if x else ""))


def ko(c, m="", k=.62):
    return g(0, 0, ant(c, m or "ok"), k)


def ari30():
    """30匹のうち9匹(3割)が働く"""
    return ("-8 -10 1000 136", "".join(g(i % 15 * 66, i // 15 * 62, ko(BL if (i % 15) < 4 or i == 4 else GR)) for i in range(30)))


def tsuchi10():
    """掘った土10かたまりのうち7つ"""
    s = ""
    for i in range(10):
        a, b = ("#C98A4B", "#8A5E3C") if i < 7 else ("#6C727E", "#555B67")
        s += g(i * 98, 0, P("M2 62Q8 22 36 8Q52 0 66 20Q88 34 90 62Z", a, K2) + CI(34, 34, 5, b, "") + CI(56, 44, 6, b, "") + CI(24, 50, 4, b, "") + CI(70, 52, 4, b, ""))
    return ("-6 -4 990 72", s)


def ko_store():
    """お腹が食料庫になっているかもしれないアリ"""
    s = g(0, 0, F["fat"][1], 1.0)
    return (F["fat"][0], s)


def kura():
    """ふくらんだお腹 → 仲間に口うつしで分ける食料庫?"""
    s = g(0, 0, F["fat"][1]) + L("M262 74H318M302 58L318 74L302 90", "#fff", 7)
    s += R(344, 8, 132, 126, "#A9713F", 6, K2) + R(354, 18, 112, 106, "#5B3B22", 3, "")
    for y in (62, 112):
        s += R(352, y, 116, 7, "#C98F55", 1, K2) + "".join(R(x, y - 30, 26, 30, "#FFB347", 6, K2) + R(x + 3, y - 36, 20, 7, "#F6E7B4", 2, K2) for x in (362, 397, 432))
    return ("-22 -6 506 146", s)


F.update({"toshi": toshi(), "toshi_x": toshi(True), "umu": umu(), "umu_x": umu(True), "ari30": ari30(), "tsuchi10": tsuchi10(), "kura": kura()})
del ko_store
if __name__ == "__main__":
    os_.RITTAI = True
    os_.main()
