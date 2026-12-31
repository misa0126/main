"""ミツバチの回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_mitsubachi_figs.py scripts/naze_mitsubachi_scenes.txt <作業フォルダ>
色: 黄=同じ遺伝子・答え、水色=巣・助かる、薄赤=死ぬ・敵。部品は naze_myouji_figs.py(人)と naze_osu_figs.py(書き出し)を使う"""
import importlib.util, math
from pathlib import Path

spec = importlib.util.spec_from_file_location("naze_myouji_figs", Path(__file__).with_name("naze_myouji_figs.py"))
my = importlib.util.module_from_spec(spec)
spec.loader.exec_module(my)
os_, P, L, CI, g, one, T, R = my.os_, my.P, my.L, my.CI, my.g, my.one, my.T, my.R
B, RD, Y, GN, PU, GY, INK, SKIN = my.B, my.RD, my.Y, my.GN, my.PU, my.GY, my.INK, my.SKIN
CROSS = my.mj.pk.CROSS
STEEL, POISON, HONEY = "#C98A4B", "#B7E36B", "#F2A93B"
W = 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round"'
E = lambda x, y, rx, ry, c, r=0, extra=W: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" transform="rotate({r} {x} {y})" {extra}/>'


def bee(c="#FFC83D", dead=False, queen=False, male=False, old=False, needle=True, torn=False, gray=False, eat=False):
    """横向きのミツバチ(右向き。110×80)"""
    if gray:
        c = "#A9B0BC"
    dk = "#6B7280" if gray else "#4A3524"
    ln = 78 if queen else 60
    x0 = 66 - ln
    cid = f"b{ln}{int(dead)}{int(male)}{c[1:]}"
    wing = "#DDF3FF" if not old else "#C9CFD6"
    s = ""
    if needle and not male and not torn:
        s += P(f"M{x0+4} 46L{x0-11} 50L{x0+4} 53Z", dk, "")
    if torn:
        s += L(f"M{x0+5} 50Q{x0-6} 46 {x0-8} 56Q{x0-14} 60 {x0-20} 54", RD, 4)
    s += E(x0 + ln / 2, 50, ln / 2, 17 if not male else 21, c)
    s += f'<clipPath id="{cid}"><ellipse cx="{x0+ln/2}" cy="50" rx="{ln/2-1}" ry="{16 if not male else 20}"/></clipPath><g clip-path="url(#{cid})">'
    s += "".join(f'<rect x="{x0+8+i*15}" y="25" width="7.5" height="50" fill="{dk}"/>' for i in range(int(ln / 15)))+ "</g>"
    s += E(70, 45, 16, 15, "#8A6A45" if not gray else "#8B93A0") + E(88, 43, 14, 14, c)
    s += E(52, 22, 11, 21, wing, -24, W + ' opacity=".93"') + E(68, 20, 10, 19, wing, 14, W + ' opacity=".93"')
    if old:
        s += P("M40 6L47 13L43 17ZM76 4L73 11L79 12Z", "#5B6472", "")
    s += L("M92 30Q96 20 103 20M86 29Q88 18 95 14", dk, 2.6)
    s += L("M60 62V71M70 60V71M78 57L82 68", dk, 2.6)
    if dead:
        s += L("M88 38L95 45M95 38L88 45", INK, 2.8)
    else:
        s += CI(93, 41, 3 if not male else 5, INK, "") + L("M91 50Q95 53 98 49", INK, 2) + CI(86, 48, 3, "#FF9C8A", "")
    if queen:
        s += P("M76 28L74 13L82 20L88 10L94 20L101 13L99 28Z", Y, 'stroke="#fff" stroke-width="2"')
    return s


BV = "-22 -2 132 80"
QV = "-26 2 136 74"


def dead(**k):
    """ひっくり返ったミツバチ"""
    return g(0, 78, f'<g transform="scale(1 -1)">{bee(dead=True, **k)}</g>')


def crowd(n, per, f=None, dx=92, dy=66, k=.8):
    rows = math.ceil(n / per)
    f = f or (lambda i: bee())
    return (f"-18 -4 {(per-1)*dx+112} {rows*dy+4}", "".join(g(i % per * dx, i // per * dy, f(i), k) for i in range(n)))


def recipe(part=1.0, c=Y, k=1):
    """レシピの紙。part の分だけ黄色(自分と同じ)"""
    s = R(0, 0, 60, 74, "#FFFDF4", 6)
    for i in range(8):
        s += L(f"M10 {11+i*7.6:.1f}H50", c if i < round(part * 8) else "#C3C8D0", 4.4)
    return g(0, 0, s, k)


def with_rec(who, part, gray=False):
    s = who if not gray else f'<g opacity=".38">{who}</g>'
    return s + g(40, 40, recipe(part), .62)


def hive(c=HONEY, face=False, k=1):
    """つりがね形の巣"""
    s = "".join(R(x, y, w, 24, c if i % 2 else "#E09A2E", 12) for i, (x, y, w) in enumerate(((34, 0, 52), (18, 20, 84), (6, 40, 108), (2, 60, 116), (8, 80, 104), (24, 100, 72))))
    s += CI(60, 84, 13, "#5A3B1E")
    if face:
        s += CI(40, 54, 5, INK, "") + CI(80, 54, 5, INK, "") + L("M48 64Q60 72 72 64", INK, 3.5)
    return g(0, 0, s, k)


HV = "-3 -3 126 131"


def comb():
    """ハチミツと幼虫の入った巣"""
    s = ""
    for r in range(3):
        for i in range(5 - r % 2):
            x, y = 24 + i * 42 + (21 if r % 2 else 0), 24 + r * 36
            p = "M" + "L".join(f"{x+23*math.cos(math.radians(60*a+30)):.1f} {y+23*math.sin(math.radians(60*a+30)):.1f}" for a in range(6)) + "Z"
            s += P(p, HONEY if (i + r) % 3 else "#8A5A2B")
            if not (i + r) % 3:
                s += L(f"M{x-8} {y+6}Q{x-8} {y-9} {x+3} {y-8}Q{x+11} {y-4} {x+6} {y+5}", "#FFF8E8", 8)
    return ("0 -2 220 126", s)


def needle(barb=True):
    """縦の針。先が下"""
    s = P("M20 0H44L38 120L32 146L26 120Z", STEEL)
    if barb:
        for i in range(6):
            y = 40 + i * 15
            s += P(f"M{23+i*.7:.1f} {y}L{9+i*1.4:.1f} {y-11}L{22+i*.6:.1f} {y-14}Z", STEEL) + P(f"M{41-i*.7:.1f} {y+7}L{55-i*1.4:.1f} {y-4}L{42-i*.6:.1f} {y-7}Z", STEEL)
    return s


def in_skin():
    s = R(0, 60, 150, 100, "#F2B79B", 10) + R(0, 60, 150, 16, "#E39A7C", 8, "")
    n = g(43, 0, needle())
    pull = "".join(L(f"M{a} {y}Q{b} {y-10} {b} {y-13}", "#A9553C", 4) for a, b, y in ((30, 52, 92), (30, 53, 110), (32, 55, 128), (120, 98, 98), (120, 97, 116), (118, 95, 132)))
    return ("-3 -3 156 166", s + n + pull)


def in_shell():
    s = R(0, 66, 150, 16, "#5A6B3E", 5) + R(0, 82, 150, 78, "#DDE6B8", 8) + E(75, 74, 21, 9, "#2F3823", 0, "")
    return ("-3 -34 156 196", s + g(43, -30, needle(), .92) + L("M122 40V2M122 2l-10 12M122 2l10 12", B, 7))


def sting_full():
    """皮膚に残った針(毒の袋・ポンプ・筋肉・神経)"""
    s = R(0, 150, 260, 110, "#F2B79B", 10) + R(0, 150, 260, 16, "#E39A7C", 8, "") + g(98, 104, needle())
    s += P("M130 66Q80 74 76 104Q80 126 118 112Q126 84 130 66Z", "#E2677A") + P("M130 66Q180 74 184 104Q180 126 142 112Q134 84 130 66Z", "#E2677A")
    s += L("M88 92Q100 104 112 104M172 92Q160 104 148 104", "#fff", 2.5)
    s += E(130, 92, 15, 24, "#F6E3C8") + L("M121 84Q130 92 139 84M121 96Q130 104 139 96", "#B98A5A", 3)
    s += P("M130 72Q96 58 100 28Q106 2 130 2Q154 2 160 28Q164 58 130 72Z", POISON) + CI(118, 26, 6, "#fff", 'opacity=".7"')
    s += L("M184 104Q206 100 204 122Q220 126 216 142", Y, 4) + CI(196, 108, 5, Y) + CI(210, 124, 5, Y)
    return ("-3 -3 266 268", s)


def hornet():
    s = bee("#F08A24", needle=True).replace("#8A6A45", "#5A2E12")
    return ("-22 -2 132 80", s + L("M86 34L97 37", INK, 3) + P("M97 50L108 48L102 58Z", "#5A2E12", ""))


def town(idle):
    """草むしりの町。idle 番の人だけなまける(薄赤)"""
    s = ""
    for i in range(6):
        if i in idle:
            s += g(i * 66, 0, my.guy(RD, "#5A3B28") + L("M12 40Q4 54 14 60M38 40Q46 54 36 60", SKIN, 5) + T(48, 8, "♪", 18, "#fff"))
        else:
            s += g(i * 66, 0, my.guy("#4FA3DD", "#5A3B28") + L("M46 30L54 96", "#A9713C", 4) + P("M47 92L64 90L66 106H48Z", "#D9B54A"))
    return ("-4 -8 398 118", s)


def cow(c="#8A5A3C"):
    s = R(16, 60, 11, 30, c) + R(30, 60, 11, 30, c) + R(70, 60, 11, 30, c) + R(84, 60, 11, 30, c)
    s += R(8, 26, 94, 42, c, 18) + P("M36 28Q50 26 56 40Q46 54 34 44Z", "#F6EBDC", "") + L("M10 36Q-2 44 2 62", c, 5)
    return s + E(110, 28, 19, 17, c) + E(118, 35, 11, 9, "#F3C7B5") + CI(108, 24, 2.8, INK, "") + L("M98 14Q92 6 97 1M116 12Q122 5 118 0", "#EDE3D0", 5) + CI(116, 34, 1.6, INK, "") + CI(122, 34, 1.6, INK, "")


def cows():
    return ("-6 -4 400 96", g(0, 0, cow()) + g(136, 0, cow("#7A4A30")) + g(272, 0, cow("#9A6846")))


def paper():
    s = R(0, 0, 150, 190, "#FFFDF4", 6) + T(75, 40, "1964", 26)
    for i, w in enumerate((112, 96, 116, 70, 104, 88)):
        s += L(f"M18 {66+i*19}H{18+w}", "#A9B0BC", 4)
    return ("-3 -3 156 196", s + T(108, 128, "∑", 30, "#C23B3B") + T(112, 180, "½", 28, "#C23B3B"))


def people(n, per, part, k=1):
    f = lambda i: (my.guy if i % 2 else my.lady)(my.CL[i % 5], "#4B3527")
    rows = math.ceil(n / per)
    return (f"-4 -4 {per*78+2} {rows*114}", "".join(g(i % per * 78, i // per * 114, with_rec(f(i), part)) for i in range(n)))


def ant(c="#7A4030", burst=False, stuck=False):
    s = L("M44 46L34 66M52 46L54 68M60 44L74 64M46 40L36 22M58 38L66 20", "#4A2418", 3.5)
    s += E(22, 40, 22, 15, c) + E(53, 40, 12, 10, c) + E(77, 36, 14, 13, c) + L("M84 26Q90 14 98 16M78 24Q82 10 90 8", "#4A2418", 2.8)
    s += CI(82, 34, 2.8, INK, "") if not (burst or stuck) else L("M78 30L85 37M85 30L78 37", INK, 2.8)
    if burst:
        s = "".join(P(f"M22 40L{22+48*math.cos(a-.17):.0f} {40+42*math.sin(a-.17):.0f}L{22+62*math.cos(a):.0f} {40+54*math.sin(a):.0f}L{22+48*math.cos(a+.17):.0f} {40+42*math.sin(a+.17):.0f}Z", Y, "") + CI(22 + 66 * math.cos(a), 40 + 57 * math.sin(a), 5, Y, "") for a in [i * math.pi / 5 for i in range(10)]) + s
    if stuck:
        s += P("M4 30Q14 8 34 24Q50 6 64 26Q84 18 80 48Q74 70 54 60Q34 76 22 58Q-2 58 4 30Z", Y, 'opacity=".72" stroke="#fff" stroke-width="2"')
    return s


def egg(c="#FFF6E0", mark=None):
    s = P("M30 0Q56 14 54 54Q52 84 28 84Q6 84 6 54Q6 14 30 0Z", c) + P("M20 20Q14 34 15 50", "none", 'stroke="#fff" stroke-width="5" stroke-linecap="round"')
    return s + (CROSS(30, 44, 26) if mark else "")


def eat_egg():
    return ("-20 -4 210 90", bee() + g(112, 14, P("M4 40Q14 34 6 26Q18 22 12 12Q24 10 30 0Q56 14 54 54Q52 84 28 84Q8 82 6 58Q12 50 4 40Z", "#FFF6E0"), .8) + L("M106 52l-6 4M108 62l-4 6", "#fff", 3))


def fathers():
    """お父さんのちがう姉妹。羽の横の色が父ちがい"""
    cs = (B, RD, GN, PU, "#FFB347")
    return crowd(10, 5, lambda i: bee() + CI(24, 16, 12, cs[(i * 3 + i // 5) % 5]))


def drones(n, per, d=False):
    return crowd(n, per, lambda i: dead(c="#D9A24A", male=True) if d else bee("#D9A24A", male=True))


def sac(level):
    s = P("M50 0Q88 6 92 52Q92 96 50 108Q8 96 8 52Q12 6 50 0Z", "#F4F6FA")
    y = 104 - level * 88
    s += f'<clipPath id="s{level}"><path d="M50 5Q83 10 87 52Q87 92 50 103Q13 92 13 52Q17 10 50 5Z"/></clipPath><rect x="0" y="{y}" width="100" height="120" fill="{POISON}" clip-path="url(#s{level})"/>' if level else ""
    return s + g(29, 100, needle(), .36)


def ball(inner=None):
    """ハチの玉。まん中にスズメバチ。inner で内がわの色"""
    s = CI(120, 120, 118, "#7A4A1E", 'opacity=".35"')
    for r, n, c in ((100, 18, "#FFC83D"), (70, 13, inner or "#FFC83D")):
        for i in range(n):
            a = 360 / n * i
            s += f'<g transform="translate(120 120) rotate({a:.1f}) translate({r} 0) rotate(180) scale(.36) translate(-50 -46)">{bee(c, needle=False)}</g>'
    return ("0 0 240 240", s + g(74, 84, hornet()[1], .86))


def two_hives():
    return ("-3 -3 262 131", hive() + g(134, 0, hive()))


def hivebody():
    """巣が1匹の動物のように見える絵"""
    s = L("M8 70Q-26 78 -22 104M112 70Q146 78 142 104", HONEY, 13) + L("M42 120V146M78 120V146", HONEY, 13) + hive(face=True)
    return ("-34 -4 188 158", s)


def hand(web=False):
    s = ""
    if web:
        s += P("M22 60Q18 22 40 18Q62 4 84 18Q106 22 104 60L98 84H30Z", "#F0A58A")
    for x, y, h, r in ((26, 26, 50, -14), (46, 8, 60, -5), (68, 4, 62, 4), (90, 14, 54, 13)):
        s += f'<rect x="{x-9}" y="{y}" width="18" height="{h}" rx="9" fill="{SKIN}" transform="rotate({r} {x} 90)" {W}/>'
    s += f'<rect x="100" y="50" width="18" height="46" rx="9" fill="{SKIN}" transform="rotate(48 108 90)" {W}/>'
    return ("0 -4 150 146", s + R(22, 62, 78, 72, SKIN, 24) + R(26, 58, 70, 20, SKIN, 6, ""))


def wbc(d=False):
    s = P("M46 4Q66 -4 76 14Q98 20 92 44Q98 68 74 74Q60 94 42 80Q16 84 14 60Q-4 42 14 26Q22 4 46 4Z", "#E8ECFF" if not d else "#C3C8D0") + CI(36, 36, 11, "#9A8FD9", "") + CI(56, 34, 11, "#9A8FD9", "") + CI(47, 24, 10, "#9A8FD9", "")
    return s + (L("M32 54L40 62M40 54L32 62M54 54L62 62M62 54L54 62", INK, 3) if d else CI(38, 57, 3.4, INK, "") + CI(58, 57, 3.4, INK, "") + L("M42 65Q48 70 54 65", INK, 2.6))


def pus():
    s = ""
    for x, y in ((0, 20), (60, 0), (122, 18), (30, 62), (94, 66)):
        s += g(x, y, wbc(True), .72)
    for x, y in ((52, 44), (108, 48), (14, 84)):
        s += g(x, y, my.os_.germ("#8FBF5A"), .6)
    return ("-6 -4 206 142", s)


def cells(bad=False, n=12, per=4):
    s = ""
    for i in range(n):
        c = RD if bad and i in (5, 6, 9) else "#F7C7B0"
        s += g(i % per * 54, i // per * 54, R(0, 0, 50, 50, c, 13) + CI(25, 25, 10, "#D9708A" if c != RD else "#8E2430", "") + (L("M14 13L22 17M36 13L28 17", INK, 3) if c == RD else ""))
    return (f"-3 -3 {per*54+2} {n//per*54+2}", s)


def ovum():
    return ("0 0 110 110", CI(55, 55, 50, "#FFD9A8") + CI(55, 55, 40, "#FFEBD0", "") + CI(50, 52, 14, "#E8904A", ""))


def flower(b=False):
    s = L("M50 70V120", "#6DAF55", 7) + P("M50 104Q70 84 86 92Q76 112 50 110Z", "#6DAF55")
    s += "".join(CI(50 + 27 * math.cos(a), 44 + 27 * math.sin(a), 16, "#F79AC0") for a in [i * math.pi / 3 for i in range(6)]) + CI(50, 44, 15, Y)
    return ("-4 -8 190 132", s + g(82, -4, bee(), .8)) if b else ("4 -4 92 128", s)


def arm():
    """人の腕"""
    return ("-3 -3 196 74", P("M0 10Q60 0 116 14Q150 10 178 20Q192 26 186 34L160 36Q180 40 176 48Q150 62 116 52Q60 66 0 58Z", SKIN) + R(-2, 4, 52, 60, "#4F7FB0", 8))


FLIP = lambda s, w: f'<g transform="translate({w} 0) scale(-1 1)">{s}</g>'
S1 = "-2 -4 84 110"
me, sis, kid = my.guy("#4F7FB0", "#4B3527"), my.lady("#C65B6E", "#4B3527"), g(3, 14, my.guy("#6E9A55", "#4B3527"), .86)
F = os_.FIG
F.clear()
F.update({
    "bee": one(bee(), BV), "man": one(my.guy("#4F7FB0", "#4B3527"), "-2 -4 54 110"), "bee_dead": one(dead(), BV), "bee_torn": one(bee(torn=True), "-26 -2 136 80"), "bee_old": one(bee("#D9B25A", old=True), BV), "bee_young": one(bee("#FFE07A"), BV),
    "queen": one(bee(queen=True), "-26 -2 136 78"), "drone": one(bee("#D9A24A", male=True), "2 -2 108 80"), "worker": one(bee(), BV),
    "bees6": crowd(6, 3), "bees12": crowd(12, 4), "bees_row": crowd(5, 5), "swarm": crowd(8, 4, dx=84, dy=56),
    "hive": one(hive(), HV), "hive_gray": one(hive().replace(HONEY, "#A9B0BC").replace("#E09A2E", "#8B93A0"), HV), "two_hives": two_hives(), "hivebody": hivebody(), "comb": comb(),
    "barb": one(needle(), "4 -3 56 152"), "smooth": one(needle(False), "14 -3 36 152"), "barb_h": ("-3 4 152 56", f'<g transform="translate(0 64) rotate(-90)">{needle()}</g>'), "smooth_h": ("-3 14 152 36", f'<g transform="translate(0 64) rotate(-90)">{needle(False)}</g>'),
    "in_skin": in_skin(), "in_shell": in_shell(), "sting_full": sting_full(), "hornet": hornet(), "arm": arm(),
    "town1": town((4,)), "town4": town((1, 2, 4, 5)), "cows": cows(), "calf": one(cow("#B98058"), "-6 -4 140 96"), "paper": paper(),
    "me": one(with_rec(me, 1), S1), "me_gone": one(with_rec(me, 1, True).replace('<g transform="translate(40 40) scale(0.62)', '<g opacity=".38" transform="translate(40 40) scale(0.62)'), S1),
    "child": one(with_rec(kid, .5), S1), "sister": one(with_rec(sis, .5), S1), "sis10": people(10, 5, .5), "bro2": people(2, 2, .5), "cousin8": people(8, 8, 1 / 8),
    "rec1": one(recipe(), "-3 -3 66 80"), "rec_half": one(recipe(.5), "-3 -3 66 80"), "rec8": one(recipe(1 / 8), "-3 -3 66 80"),
    "recs": ("-3 -3 410 80", "".join(g(i * 68, 0, recipe(p)) for i, p in enumerate((.5, .5, .5, 1 / 8, 1 / 8, 1 / 8)))),
    "bee_rec": one(dead() + g(4, 6, recipe(), .74), "-22 -2 132 80"), "bees_rec": crowd(6, 3, lambda i: bee() + g(62, 26, recipe(), .62), 100, 72),
    "ant": one(ant(), "-3 4 104 68"), "ant_burst": one(ant(burst=True), "-50 -24 150 128"), "ant_stuck": one(ant("#4A5568", stuck=True), "-3 0 104 74"),
    "egg_y": one(egg(Y), "3 -3 54 90"), "egg_g": one(egg("#C3C8D0"), "3 -3 54 90"), "egg_x": one(egg("#C3C8D0", True), "0 -3 60 92"), "egg": one(egg(), "3 -3 54 90"),
    "eat_egg": eat_egg(), "fathers": fathers(), "drones12": drones(12, 4), "drones_dead": drones(4, 4, True),
    "queen1": ("-26 -3 250 82", bee(queen=True) + g(118, 0, bee("#D9A24A", male=True))),
    "queen12": ("-26 0 420 124", g(0, 24, bee(queen=True)) + "".join(g(122 + i % 4 * 70, i // 4 * 42, bee("#D9A24A", male=True), .6) for i in range(12))),
    "queen_gone": ("-26 -6 150 134", f'<g opacity=".3">{hive()}</g>' + g(0, 30, bee(queen=True, gray=True), .95) + CROSS(48, 70, 30)),
    "lay4": crowd(10, 5, lambda i: bee() + (g(34, 34, egg(Y), .5) if i in (1, 3, 5, 8) else ""), 96, 72),
    "wasp3": one(hornet()[1], BV), "sac0": one(sac(0), "4 -3 92 160"), "sac1": one(sac(1), "4 -3 92 160"),
    "ball": ball(), "ball2": ball(RD), "bee_flower": flower(True), "flower": flower(),
    "hand": hand(), "hand_web": hand(True), "wbc": one(wbc(), "-2 -4 102 94"), "pus": pus(), "cells": cells(), "cells_bad": cells(True), "ovum": ovum(),
    "guards": ("-3 -4 220 94", g(0, 0, wbc()) + g(112, 0, wbc())),
})
# ---- 2026年12月30日の組み直しで足した大きな図 ----
cor = lambda w, h: f'<path d="M0 0h1v1H0ZM{w-1} {h-1}h1v1h-1Z" fill="#fff" fill-opacity=".02"/>'
WL = "#fff"
box = lambda w, h, s: (f"-3 -3 {w+6} {h+6}", cor(w, h) + s)


def bearhead(k=1, mad=False):
    s = CI(24, 22, 17, "#8A5A3C") + CI(96, 22, 17, "#8A5A3C") + CI(24, 22, 8, "#D9A070", "") + CI(96, 22, 8, "#D9A070", "")
    s += E(60, 58, 54, 48, "#8A5A3C") + E(60, 74, 25, 20, "#E3B98D", 0, "") + E(60, 64, 9, 6.5, INK, 0, "") + L("M60 70V78M48 80Q60 90 72 80", INK, 3)
    return g(0, 0, s + CI(40, 50, 5, INK, "") + CI(80, 50, 5, INK, "") + (L("M30 38L46 43M90 38L74 43", INK, 4) if mad else ""), k)


def bearbody(k=1):
    s = E(70, 150, 62, 60, "#8A5A3C") + E(70, 158, 38, 40, "#D9A070", 0, "") + E(28, 206, 24, 14, "#7A4A30") + E(112, 206, 24, 14, "#7A4A30")
    s += E(14, 132, 14, 34, "#8A5A3C", 24) + E(126, 132, 14, 34, "#8A5A3C", -24)
    return g(0, 0, s + g(10, 0, bearhead()), k)


def forest(bear=False):
    """木のうろの巣(と、来たクマ)。380×230"""
    s = E(110, 40, 108, 46, "#4F8A4C") + P("M58 60H164Q160 140 182 226H38Q62 140 58 60Z", "#7A5334")
    s += E(110, 130, 42, 56, "#3A2413") + "".join(P(f"M{x} {y}Q{x} {y+h} {x+9} {y+h+4}Q{x+18} {y+h} {x+18} {y}Z", HONEY) for x, y, h in ((82, 94, 48), (102, 84, 72), (122, 94, 50)))
    s += "".join(g(x, y, bee(), .28) for x, y in ((166, 92), (178, 126), (20, 108), (150, 176)))
    return box(380, 230, s + L("M4 226H376", "#5E8F4E", 6) + (g(232, 20, bearbody()) if bear else ""))


def seesaw():
    s = P("M190 150L160 222H220Z", "#8B93A0") + f'<g transform="rotate(-9 190 150)">' + R(10, 142, 360, 14, "#C9CFD6", 6) + "</g>"
    return box(380, 226, s + g(4, 2, bearbody(.78)) + g(318, 84, bee(), .3))


def smell():
    """残った針から匂いが広がり、仲間が集まる。380×210"""
    s = "".join(f'<path d="M{120+r} {100-r*.7}A{r} {r} 0 0 1 {120+r} {100+r*.7}" fill="none" stroke="{Y}" stroke-width="5" stroke-dasharray="10 8" opacity="{o}"/>' for r, o in ((26, 1), (54, .8), (84, .6)))
    s += g(0, 20, sting_full()[1], .7)
    return box(380, 214, s + "".join(g(x, y, FLIP(bee(), 90), .6) for x, y in ((252, 6), (318, 40), (250, 74), (320, 108), (252, 142))))


def bunny():
    s = E(50, 10, 7, 19, "#fff", 10, 'stroke="#A9B0BC" stroke-width="2.5"') + E(64, 11, 7, 19, "#fff", 22, 'stroke="#A9B0BC" stroke-width="2.5"')
    s += E(32, 50, 28, 20, "#fff", 0, 'stroke="#A9B0BC" stroke-width="2.5"') + CI(58, 36, 16, "#fff", 'stroke="#A9B0BC" stroke-width="2.5"') + CI(4, 44, 7, "#fff", 'stroke="#A9B0BC" stroke-width="2.5"')
    return s + CI(63, 33, 2.8, INK, "") + CI(73, 39, 2.4, "#FF8082", "") + L("M16 68H30M44 68H58", "#A9B0BC", 5)


def grow(lost=False):
    """1匹 → 2匹 → 4匹と増える枝。lost=命を捨てて刺した1匹で途切れる。380×220"""
    s = ""
    if lost:
        s += "".join(L(d, "#8B93A0", 4).replace("/>", ' stroke-dasharray="9 8"/>', 1) for d in ("M96 110L160 56", "M96 110L160 164", "M222 56L290 28", "M222 56L290 84", "M222 164L290 136", "M222 164L290 192"))
        s += "".join(CI(x, y, 24, "#5B6472", 'stroke="#A9B0BC" stroke-width="3" stroke-dasharray="6 6" opacity=".6"') for x, y in ((190, 56), (190, 164), (320, 28), (320, 84), (320, 136), (320, 192)))
        return box(380, 220, s + g(8, 74, bee(torn=True), .78))
    s += "".join(L(d, "#fff", 4) for d in ("M84 110L160 56", "M84 110L160 164", "M232 56L290 28", "M232 56L290 84", "M232 164L290 136", "M232 164L290 192"))
    return box(380, 220, s + g(8, 74, bunny()) + "".join(g(x, y, bunny(), k) for x, y, k in ((160, 26, .8), (160, 134, .8), (298, 4, .62), (298, 60, .62), (298, 112, .62), (298, 168, .62))))


def castes():
    """女王だけが卵を産み、働きバチは産まない。360×210"""
    s = g(70, 0, bee(queen=True), 1.05) + L("M200 50H226M216 40L228 50L216 60", "#fff", 5) + "".join(g(242 + i * 34, 22, egg(), .56) for i in range(3))
    s += "".join(g(24 + i % 5 * 46, 116 + i // 5 * 42, bee(), .38) for i in range(10)) + L("M262 158H286M276 148L288 158L276 168", "#8B93A0", 5)
    return box(360, 210, s + g(302, 126, egg("#C3C8D0"), .7) + g(302, 134, L("M0 8L38 50M38 8L0 50", RD, 8)))


def rival():
    s = g(0, 40, hive()) + g(260, 40, hive()) + g(146, 60, flower()[1], .9)
    return box(380, 180, s + g(100, 6, bee(), .5) + g(216, 6, FLIP(bee(), 90), .5) + L("M172 26l12 12M184 26l-12 12", RD, 5))


def cowtree(step):
    """1=1頭を食べた 2=親と兄弟が見える 3=家族からまた生まれる。380×230"""
    s = ""
    if step > 1:
        s += L("M190 74V96M62 116V96H318V116M190 96V116", "#fff", 4) + g(130, 0, cow(), .82)
        s += g(0, 118, cow(), .74) + g(272, 118, cow(), .74)
    s += f'<g opacity=".38">{g(136, 118, cow("#B98058"), .74)}</g>' + g(166, 130, L("M0 0L44 44M44 0L0 44", RD, 9))
    if step == 3:
        s += L("M318 190V200", "#fff", 4) + g(262, 192, cow("#D9964A"), .42) + g(316, 192, cow("#D9964A"), .42) + CI(290, 214, 0, Y, "")
    return box(380, 236, s)


def fam(step):
    """両親から半分ずつもらう。1=両親と自分 2=妹も。380×230"""
    def rc(a, b):
        return R(0, 0, 60, 74, "#FFFDF4", 6) + "".join(L(f"M10 {11+i*7.6:.1f}H50", (a if i < 4 else b), 4.4) for i in range(8))
    s = g(70, 0, my.guy("#4FA3DD", "#4B3527"), .82) + g(114, 14, rc(B, B), .7) + g(222, 0, my.lady("#F0934B", "#4B3527"), .82) + g(270, 14, rc("#FFB347", "#FFB347"), .7)
    s += L("M190 60V104M98 122V104H" + ("282V122" if step > 1 else "190"), "#fff", 4)
    s += g(64, 126, me, .92) + g(116, 138, rc(B, "#FFB347"), .84)
    if step > 1:
        s += g(244, 126, sis, .92) + g(300, 138, rc(B, "#FFB347"), .84)
    return box(380, 228, s)


def copies():
    """自分は消えても、写しは家族の中にある。380×230"""
    pts = [(190 + 150 * math.cos(a), 112 + 82 * math.sin(a)) for a in [i * math.pi / 4 + math.pi / 8 for i in range(8)]]
    s = "".join(L(f"M190 112L{x:.0f} {y:.0f}", "#fff", 3).replace("/>", ' stroke-dasharray="7 7"/>', 1) for x, y in pts)
    s += "".join(g(x - 21, y - 26, recipe(p), .7) for (x, y), p in zip(pts, (.5, .5, .25, .5, .5, .25, .5, .125)))
    return box(380, 226, s + CI(190, 112, 44, "#2B3038", 'stroke="#fff" stroke-width="3"') + g(158, 72, f'<g opacity=".5">{with_rec(me, 1)}</g>', .78))


def nest(step=1):
    """巣の中。女王1匹と大勢の働きバチ。2=新しい巣へ分かれる。380×230"""
    if step == 1:
        s = "".join(R(190 - w / 2, y, w, 42, HONEY if i % 2 else "#E09A2E", 20) for i, (y, w) in enumerate(((0, 170), (36, 270), (74, 340), (112, 360), (150, 320), (186, 220))))
        s += "".join(g(56 + i % 7 * 40, 44 + i // 7 * 36, bee(), .32) for i in range(28) if i not in (9, 10, 11, 16, 17, 18))
        return box(380, 230, s + g(134, 74, bee(queen=True), .86))
    s = g(0, 46, hive()) + L("M130 96L214 50M200 46L216 49L208 63M130 126L214 172M200 176L216 173L208 159", "#fff", 6) + g(236, 0, hive(), .8) + g(236, 124, hive(), .8)
    return box(360, 226, s + g(132, 26, bee(queen=True), .5) + g(134, 164, bee("#D9A24A", male=True), .5))


def dots():
    """4000個の点(1つが10匹)。1つだけ赤い"""
    s = "".join(f'<path d="M4 {4+r*5.4:.1f}H396" stroke="{HONEY}" stroke-width="3.6" stroke-linecap="round" stroke-dasharray="0 3.96"/>' for r in range(40))
    return box(400, 218, s + CI(202, 112, 5, RD, 'stroke="#fff" stroke-width="2"'))


def antfight():
    s = g(118, 26, ant(burst=True), 1.3) + g(0, 20, FLIP(ant("#4A5568", stuck=True), 104)) + g(4, 124, FLIP(ant("#4A5568", stuck=True), 104)) + g(262, 24, ant("#4A5568", stuck=True)) + g(266, 128, ant("#4A5568", stuck=True))
    return box(374, 200, s)


def comet():
    """空を飛ぶ女王を、十数匹のオスが追う。380×200"""
    pts = ((214, 40), (206, 92), (166, 14), (160, 62), (154, 112), (112, 34), (108, 84), (104, 134), (60, 12), (56, 60), (54, 110), (6, 40), (2, 92))
    return box(380, 176, "".join(g(x, y, bee("#D9A24A", male=True), .42) for x, y in pts) + g(272, 44, bee(queen=True), .92))


def grid(n, per, f, d, r=4):
    rows = math.ceil(n / per)
    return box(per * d, rows * d, "".join(f(i, i % per * d + d / 2, i // per * d + d / 2) for i in range(n)))


def phylo():
    """ハチやアリの家系図。根もとは相手が1匹の女王。380×230"""
    s = L("M190 176V140M70 100V140H310V100M190 140V100", "#fff", 5)
    s += "".join(L(f"M{x} 100L{x-34} 72M{x} 100V72M{x} 100L{x+34} 72", "#fff", 4) for x in (70, 190, 310))
    s += g(32, 6, bee(), .72) + g(152, 10, ant(), .8) + g(270, 6, hornet()[1], .72)
    return box(380, 236, s + CI(190, 206, 0, Y, "") + g(120, 168, bee(queen=True), .8) + g(210, 172, bee("#D9A24A", male=True), .72))


def thermo():
    """45度と46度の差。340×230"""
    lv = lambda t: 200 - (t - 40) * 24
    s = R(60, 4, 40, 190, "#F4F6FA", 20) + CI(80, 200, 30, RD) + f'<rect x="70" y="{lv(46.3):.0f}" width="20" height="{200-lv(46.3):.0f}" fill="{RD}"/>'
    s += "".join(L(f"M104 {lv(t)}H{118 if t%5 else 128}", "#fff", 4) for t in range(41, 48))
    s += f'<path d="M132 {lv(45)}H258" stroke="{B}" stroke-width="5" stroke-dasharray="11 8"/>' + f'<path d="M132 {lv(46)}H258" stroke="{RD}" stroke-width="6"/>'
    return box(340, 232, s + g(150, 98, hornet()[1], .9))


def bodycells():
    """体の細胞の中に、子どもへ渡す細胞がひとにぎり。8×4"""
    s = ""
    for i in range(32):
        s += g(i % 8 * 46, i // 8 * 46, (CI(21, 21, 21, "#FFD9A8") + CI(21, 21, 13, "#FFF3E0", "") + CI(21, 21, 6, "#E8904A", "")) if i in (21, 22) else R(0, 0, 42, 42, "#F7C7B0", 11) + CI(21, 21, 8, "#D9708A", ""))
    return box(364, 180, s)


def survive():
    """上=大昔の巣(守った巣と食べられた巣) 下=今残っている巣。380×230"""
    G = hive().replace(HONEY, "#A9B0BC").replace("#E09A2E", "#8B93A0")
    s = ""
    for i, ok in enumerate((1, 0, 1, 0, 0, 1)):
        s += g(i * 65, 0, hive() if ok else f'<g opacity=".7">{G}</g>', .45)
        s += L(f"M{i*65+27} 66V{116 if ok else 84}", "#fff" if ok else "#8B93A0", 4)
        if ok:
            s += L(f"M{i*65+19} 108L{i*65+27} 118L{i*65+35} 108", "#fff", 4) + "".join(g(i * 65 + a, 126 + b, hive(), .32) for a, b in ((-14, 0), (28, 0), (8, 44)))
        else:
            s += g(i * 65 + 14, 90, L("M0 0L26 26M26 0L0 26", RD, 6))
    return box(400, 212, g(16, 0, s))


def zoom():
    """遺伝子 < 1匹 < 巣"""
    s = g(20, 0, hive(), 1.9).replace("#5A3B1E", "#E09A2E") + E(134, 128, 88, 66, "#2B3038", 0, 'stroke="#fff" stroke-width="4"') + g(74, 74, bee(), 1.2)
    return box(270, 244, s + CI(104, 134, 23, "#2B3038", 'stroke="#fff" stroke-width="4"') + g(92, 119, recipe(), .4))


F.update({
    "forest1": forest(), "forest2": forest(True), "seesaw": seesaw(), "smell": smell(), "rabgrow": grow(), "beegrow": grow(True), "castes": castes(), "rival": rival(),
    "cowtree1": cowtree(1), "cowtree2": cowtree(2), "cowtree3": cowtree(3), "fam1": fam(1), "fam2": fam(2), "copies": copies(), "nest1": nest(), "nest2": nest(2), "dots": dots(),
    "antfight": antfight(), "comet": comet(), "phylo": phylo(), "thermo": thermo(), "bodycells": bodycells(), "survive": survive(), "zoom": zoom(),
    "eggs100": grid(100, 10, lambda i, x, y: g(x - 7, y - 10, egg("#C3C8D0" if i in (12, 27, 41, 58, 63, 76, 89) else Y), .24), 24),
    "thou": grid(1000, 40, lambda i, x, y: CI(x, y, 3.6 if i != 499 else 6, HONEY if i != 499 else "#fff", "" if i != 499 else f'stroke="{RD}" stroke-width="3"'), 10),
    "batsu": box(44, 44, L("M5 5L39 39M39 5L5 39", "#fff", 13) + L("M5 5L39 39M39 5L5 39", RD, 8)),
    "bearhead": box(120, 110, bearhead()),
})
# ---- 2026年12月31日の組み直し: 人はふつうの棒人間。仕掛けの絵(hiro = 1匹だけの明かりが巣ぜんたいに広がる) ----
spec2 = importlib.util.spec_from_file_location("naze_tomodachi_figs", Path(__file__).with_name("naze_tomodachi_figs.py"))
to = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(to)
bo, W4, UP, SAD = to.bo, to.W4, to.UP, to.SAD
hito = lambda c="#fff", face=to.OK: bo(26, 42, 1.12, c, face)


def town(idle):
    s = "".join(g(i * 66, 0, bo(26, 44, 1.05, RD if i in idle else "#fff", "M-5 -4H5" if i in idle else to.OK, "M0 6L-15 14L-4 -2M0 6L15 14L4 -2" if i in idle else "M0 6L-17 22M0 6L20 14") + ("" if i in idle else L("M47 34L53 96", "#A9713C", 4) + P("M46 92L62 90L64 106H47Z", "#D9B54A", W4))) for i in range(6))
    return ("-4 2 398 110", s)


def people(n, per, part):
    rows = math.ceil(n / per)
    return (f"-4 0 {per*78+4} {rows*112}", "".join(g(i % per * 78, i // per * 112, with_rec(hito(), part)) for i in range(n)))


def fam(step):
    """両親から半分ずつもらう。1=両親と自分 2=妹も"""
    OR = "#FFB347"
    rc = lambda a, b: R(0, 0, 60, 74, "#FFFDF4", 6) + "".join(L(f"M10 {11+i*7.6:.1f}H50", (a if i < 4 else b), 4.4) for i in range(8))
    s = g(66, 0, hito(B), .84) + g(116, 14, rc(B, B), .74) + g(220, 0, hito(OR), .84) + g(270, 14, rc(OR, OR), .74)
    s += L("M190 52V104M98 122V104H" + ("282V122" if step > 1 else "190"), "#fff", 4)
    s += g(62, 124, hito(), .9) + g(116, 138, rc(B, OR), .84) + ((g(246, 124, hito(), .9) + g(300, 138, rc(B, OR), .84)) if step > 1 else "")
    return box(380, 228, s)


def copies():
    pts = [(190 + 150 * math.cos(a), 112 + 82 * math.sin(a)) for a in [i * math.pi / 4 + math.pi / 8 for i in range(8)]]
    s = "".join(L(f"M190 112L{x:.0f} {y:.0f}", "#fff", 3).replace("/>", ' stroke-dasharray="7 7"/>', 1) for x, y in pts)
    s += "".join(g(x - 21, y - 26, recipe(p), .7) for (x, y), p in zip(pts, (.5, .5, .25, .5, .5, .25, .5, .125)))
    return box(380, 226, s + CI(190, 112, 46, "#2B3038", 'stroke="#fff" stroke-width="3"') + to.GH(190, 104, 1.05))


def hiro(k):
    """0: 暗やみに倒れた1匹 1: 明かりが広がって巣が見える 2: みんなが同じ印(黄色い光)を持っている"""
    s = R(0, 0, 420, 236, "#22305C", 16, 'stroke="#fff" stroke-width="4"')
    q = '<defs><radialGradient id="ha"><stop offset="0" stop-color="#FFF3A8" stop-opacity=".95"/><stop offset=".5" stop-color="#FFE45C" stop-opacity=".45"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>'
    if k:
        s += "".join(R(210 - w / 2, y, w, 44, HONEY if i % 2 else "#E09A2E", 20) for i, (y, w) in enumerate(((8, 180), (44, 290), (80, 370), (116, 390), (152, 340), (186, 230))))
        for i in range(32):
            x, y = 40 + i % 8 * 45, 24 + i // 8 * 48
            if i in (27, 28) or (i // 8 == 0 and i % 8 in (0, 1, 6, 7)) or (i // 8 == 3 and i % 8 in (0, 7)) or i in (19, 20):
                continue
            s += (CI(x + 13, y + 13, 25, "url(#ha)", "") if k == 2 else "") + g(x, y, bee(), .36)
        s += (CI(212, 158, 50, "url(#ha)", "") if k == 2 else "") + g(168, 126, dead(gray=k == 1), .78)
    else:
        s += P("M170 0H250L318 190H102Z", "#5A6FA8", "") + E(210, 176, 108, 40, "#FFF3C4", 0, "") + g(168, 126, dead(), .78)
    return ("-4 -4 428 244", q + s)


def jumyo():
    """参加しなかったハチと、参加したハチの残りの寿命(4つの目盛り)"""
    s = ""
    for r, n in ((0, 4), (1, 1)):
        y = r * 92
        s += g(4, y + 6, bee("#D9B25A", old=True) if r else bee(), .7) + R(104, y + 6, 236, 58, "#2B3038", 10, 'stroke="#fff" stroke-width="4"') + R(341, y + 22, 9, 26, "#fff", 3, "")
        s += "".join(R(112 + i * 56, y + 14, 50, 42, RD if r else B, 5, "") for i in range(n))
    return ("0 0 356 162", s)


def arm_card():
    """刺された所に残った針を、カードで横にこする"""
    s = P("M0 60Q90 44 210 62V130Q90 142 0 126Z", SKIN, W4) + CI(96, 66, 17, "#FF9E8C", 'opacity=".8"')
    s += g(82, 14, L("M14 44L10 24", STEEL, 5) + E(8, 14, 9, 12, POISON, -14))
    s += '<g>' + R(132, 10, 74, 48, B, 6, W4) + R(132, 20, 74, 9, "#1F4E6B", 0, "") + "</g>" + L("M124 6H84M96 -6L84 6L96 18", "#fff", 6)
    return ("-4 -10 220 150", s)


def pudi(k):
    """文字なしのオチ。0: 空のプリンと、自分のレシピを指さす人 1: 針で留めた請求書"""
    cup = P("M196 170H254L246 214H204Z", "#EAF3FA", W4) + P("M200 192H250L246 214H204Z", "#8A4B22", "") + L("M262 212L292 168", "#C9CED8", 6)
    s = L("M4 216H420", "#A9713F", 10) + cup
    if not k:
        s += bo(80, 118, 1.6, "#fff", "M-7 -7Q0 5 7 -7Z", "M0 6L-17 22M0 6L34 -4") + g(144, 64, recipe(), 1)
    else:
        s += bo(80, 118, 1.6, "#fff", "M-5 -4Q0 -10 5 -4", UP)
        s += R(306, 84, 92, 122, "#FFFDF4", 6, W4) + T(352, 176, "¥", 58, INK) + L("M320 192H384", "#C6CAD3", 6)
        s += g(332, -12, needle(), .72) + g(318, -8, "", 1)
    return ("0 -16 424 240", s + L("M0 -14H1M420 -14H421", "#ffffff10", 2))


F.update({f"hiro{k}": hiro(k) for k in range(3)} | {"town1": town((4,)), "town4": town((1, 2, 4, 5)), "me_gone": ("-2 -2 84 116", to.GH(26, 42, 1.12) + g(40, 40, f'<g opacity=".4">{recipe()}</g>', .62)),
    "sis10": people(10, 5, .5), "bro2": people(2, 2, .5), "cousin8": people(8, 4, 1 / 8), "fam1": fam(1), "fam2": fam(2), "copies": copies(), "jumyo": jumyo(), "arm_card": arm_card(),
    "pudi0": pudi(0), "pudi1": pudi(1), "bee_mark": F["bee"], "queen_vs": ("-26 -2 300 80", bee(queen=True) + g(132, 0, FLIP(bee(queen=True), 110))),
    "rec_hikari": ("0 0 300 300", '<defs><radialGradient id="hr"><stop offset="0" stop-color="#FFF3A8" stop-opacity=".7"/><stop offset=".5" stop-color="#FFE45C" stop-opacity=".22"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>' + CI(150, 150, 150, "url(#hr)", "") + g(93, 80, recipe(), 1.9)),
    "arm": ("-3 -3 196 74", arm()[1].replace("#4F7FB0", "#fff"))})

def hiro_b(k):
    """仕掛けの2・3枚目(ハチを大きくした版)"""
    s = R(0, 0, 420, 236, "#22305C", 16, 'stroke="#fff" stroke-width="4"')
    q = '<defs><radialGradient id="ha"><stop offset="0" stop-color="#FFF9CF" stop-opacity="1"/><stop offset=".55" stop-color="#FFE45C" stop-opacity=".6"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>'
    s += "".join(R(210 - w / 2, y, w, 56, HONEY if i % 2 else "#D98F26", 26) for i, (y, w) in enumerate(((6, 220), (52, 370), (98, 402), (144, 372), (178, 250))))
    for x, y in ((122, 6), (222, 6), (38, 60), (132, 60), (226, 60), (316, 60), (24, 116), (326, 116), (52, 168), (300, 168)):
        s += (CI(x + 32, y + 26, 44, "url(#ha)", "") if k == 2 else "") + g(x, y, bee(), .66)
    s += (CI(212, 150, 74, "url(#ha)", "") if k == 2 else "") + g(146, 104, dead(gray=k == 1), 1.14)
    return ("-4 -4 428 244", q + s)


def hitor():
    """レシピと、そのレシピで作られた体"""
    return ("0 0 330 170", g(0, 8, recipe(), 1.75) + L("M150 84H206M190 68L206 84L190 100", "#fff", 7) + to.bo(278, 62, 1.6))


def ushi(k):
    """0: 牛 1: 食べてしまった牛(ステーキ)"""
    a = g(0, 24, cow(), 1.3)
    if k:
        a = P("M14 60H36V34H132V22H172V76H140V152H20V76Z", "none", 'stroke="none"') + g(0, 24, cow("#8E96A6"), 1.3) + L("M34 40L130 140M130 40L34 140", RD, 13) + L("M172 86H226M210 70L226 86L210 102", "#fff", 7)
        a += E(322, 104, 84, 34, "#F4F6FA") + E(322, 100, 62, 23, "#DDE3EC", 0, "") + P("M276 90Q288 64 326 70Q368 68 370 92Q366 114 330 112Q286 116 276 90Z", "#9A5236") + P("M292 90Q300 78 322 82Q318 98 300 100Z", "#F3DCC0", "")
    return ("-4 0 416 150", a + L("M-2 2H-1M410 148H411", "#ffffff10", 2))


def ronbun():
    """計算だらけの論文を前に、2人の学者が頭をかかえる"""
    q = lambda x, y: T(x, y, "?", 46, Y)
    w = f'stroke="{INK}" stroke-width="3.5"'
    m = lambda x: bo(x, 78, 1.75, "#fff", to.SAD, to.UP) + CI(x - 12, 49, 10, "none", w) + CI(x + 12, 49, 10, "none", w)
    return ("0 -6 470 206", g(160, 0, paper()[1]) + m(66) + m(404) + q(120, 34) + q(350, 34))


F.update({"ronbun": ronbun()})
F.update({"ushi0": ushi(0), "ushi1": ushi(1), "hiro1": hiro_b(1), "hiro2": hiro_b(2), "hitor": hitor()})
if __name__ == "__main__":
    os_.RITTAI = True
    os_.main()
