"""クジャクの回の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_kujaku_figs.py scripts/naze_kujaku_scenes.txt <作業フォルダ>
色: 黄=信用・証拠、水色=羽、薄赤=うそ・損。部品は naze_jiyuishi_figs.py から借りる"""
import importlib.util
from math import cos, radians, sin
from pathlib import Path

spec = importlib.util.spec_from_file_location("ji", Path(__file__).with_name("naze_jiyuishi_figs.py"))
ji = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ji)
os_, P, L, CI, g, T, R, INK = ji.os_, ji.P, ji.L, ji.CI, ji.g, ji.T, ji.R, ji.INK
YE, PK, W2, W3, K2 = ji.YE, ji.PK, ji.W2, ji.W3, ji.K2
BODY, GREEN, LIME, TEAL, DARK, GOLD, BROWN, CREAM = "#2F66D8", "#2F9E6B", "#8CCB5E", "#25C4C0", "#1C2670", "#D29A3A", "#A9794F", "#F3E6CF"
EL = lambda x, y, a, b, c, e=K2: f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a}" ry="{b}" fill="{c}" {e}/>'


# ---- 羽と目玉模様
def spot(x, y, r, rot=0, hole=False):
    """小さい目玉模様"""
    if hole:
        return g(x, y, EL(0, 0, r, r * 1.15, "#4A5060", 'stroke="#fff" stroke-width="1.5" stroke-dasharray="3 3"'), 1, rot)
    return g(x, y, EL(0, 0, r, r * 1.15, GOLD, "") + EL(0, r * .1, r * .68, r * .74, TEAL, "") + EL(0, r * .25, r * .36, r * .4, DARK, ""), 1, rot)


def eye(mid=TEAL, core=DARK, rim=GOLD, more=""):
    """目玉模様を大きく1つ"""
    s = "".join(L(f"M80 96L{80+92*cos(radians(a)):.0f} {92-90*sin(radians(a)):.0f}", GREEN if i % 2 else LIME, 7) for i, a in enumerate(range(-35, 216, 10)))
    s += P("M80 12Q148 18 146 92Q142 152 80 164Q18 152 14 92Q12 18 80 12Z", LIME, K2) + EL(80, 90, 54, 58, rim) + EL(80, 98, 40, 42, mid)
    s += P("M80 88Q92 72 106 86Q112 112 80 130Q48 112 54 86Q68 72 80 88Z", core, "")
    return ("-18 -4 196 176", s + more)


GLOW = CI(80, 98, 62, "#7FFBFF", 'opacity=".28"') + L("M34 22l8 14M126 22l-8 14M80 0v16M8 60l16 6M152 60l-16 6", "#fff", 6) + CI(62, 78, 7, "#fff", 'opacity=".8"')
SEAL = R(32, 48, 96, 96, "#F6F6F2", 12, K2) + P("M128 116V132Q128 144 116 144H100Z", "#C9CDD6", K2)


def feather(h=250):
    s = L(f"M50 60Q54 {h*.6:.0f} 44 {h}", "#F3E6CF", 7)
    for i in range(12):
        y = 96 + i * (h - 120) / 12
        w = 34 - i * 1.4
        s += L(f"M50 {y:.0f}Q{50-w*.6:.0f} {y-6:.0f} {50-w:.0f} {y-20:.0f}M50 {y:.0f}Q{50+w*.6:.0f} {y-6:.0f} {50+w:.0f} {y-20:.0f}", GREEN if i % 2 else LIME, 5)
    s += P("M50 0Q96 6 94 52Q90 92 50 100Q10 92 6 52Q4 6 50 0Z", LIME, K2) + EL(50, 50, 34, 37, GOLD, "") + EL(50, 55, 25, 27, TEAL, "")
    return ("-4 -4 108 %d" % (h + 8), s + P("M50 49Q58 40 66 48Q70 64 50 75Q30 64 34 48Q42 40 50 49Z", DARK, ""))


# ---- 横向きのクジャク(左向き)
def head(x, y, c, crest=TEAL, beak="#E9C46A", dot=False, open_=False):
    s = L(f"M{x+4} {y-12}L{x+2} {y-34}M{x+6} {y-12}L{x+12} {y-33}M{x+8} {y-10}L{x+21} {y-28}", INK, 2.5) + "".join(CI(a, b, 4.5, crest, 'stroke="#2B2B33" stroke-width="1.5"') for a, b in ((x + 2, y - 36), (x + 12, y - 35), (x + 22, y - 29)))
    s += (P(f"M{x-10} {y-6}L{x-32} {y-10}L{x-12} {y+1}Z", beak, K2) + P(f"M{x-10} {y+2}L{x-28} {y+12}L{x-6} {y+9}Z", beak, K2)) if open_ else P(f"M{x-11} {y-5}L{x-30} {y+2}L{x-10} {y+6}Z", beak, K2)
    s += CI(x, y, 14, c, K2) + EL(x - 3, y - 2, 6, 5, "#fff", "") + CI(x - 4, y - 2, 3, INK, "")
    return s + (CI(x - 4, y - 11, 6, "#F0303C", 'stroke="#fff" stroke-width="2"') if dot else "")


def legs(x, y):
    return L(f"M{x} {y}V{y+40}M{x+22} {y}V{y+40}M{x} {y+40}l-12 4M{x} {y+40}l10 4M{x+22} {y+40}l-12 4M{x+22} {y+40}l10 4", "#D8B98A", 5)


def side(n, c=BODY, tail=True, more="", **k):
    """n=飾り羽の長さ。0 なら短い茶色の尾だけ"""
    s = legs(92, 108) + (P("M128 84L176 92L172 108L124 108Z", BROWN, K2) if n < 60 else "")
    if n:
        e = 130 + n
        s += P(f"M112 66Q{130+n*.5:.0f} 72 {e} 112Q{e+12} 130 {e-8} 134Q{130+n*.45:.0f} 132 112 104Z", GREEN, K2)
        s += "".join(spot(x, y, 8) for i in range(max(1, int(n // 26))) for x, y in ((146 + i * 26, 88 + i * 26 * 26 / max(n, 60)), (158 + i * 26, 104 + i * 26 * 16 / max(n, 60))) if x < e - 6)
    s += P("M48 44Q50 92 74 108Q108 122 134 98Q142 78 112 64Q84 60 74 36Z", c, K2) + P("M84 74Q112 62 140 84Q128 104 98 100Q84 92 84 74Z", CREAM if c == BODY else "#8A6240", K2) + L("M98 82Q112 78 126 84M98 91Q110 90 120 93", BROWN if c == BODY else "#6B4A2E", 3)
    return ("8 -14 %d 172" % max(180, n + 148), s + P("M48 48Q46 26 60 22Q74 24 74 44Z", c, "") + head(60, 26, c, **k) + more)


def hen(more="", **k):
    s = legs(88, 108) + P("M120 74L172 88L168 106L112 108Z", "#8A6240", K2) + P("M48 44Q50 92 74 108Q108 122 134 98Q142 78 112 64Q84 60 74 36Z", BROWN, K2) + P("M54 74Q60 102 82 110Q100 114 112 110Q80 100 66 66Z", CREAM, "")
    s += P("M84 72Q112 62 140 84Q128 102 98 98Q84 90 84 72Z", "#8A6240", K2) + P("M47 48Q46 26 60 22Q74 24 75 44Q78 58 82 66Q60 74 50 62Z", "#5FA77B", "") + head(60, 26, BROWN, "#8CCB5E", "#D8CBB0", **k)
    return ("8 -14 170 172", s + more)


# ---- 正面で羽を広げたクジャク
def fanbody(back=False):
    s = L("M-14 0V34M14 0V34M-14 34l-10 4M-14 34l10 4M14 34l-10 4M14 34l10 4", "#D8B98A", 5) + P("M-34 -30Q-36 8 0 12Q36 8 34 -30Q26 -56 12 -64L10 -96H-10L-12 -64Q-26 -56 -34 -30Z", BODY, K2)
    s += L("M-8 -112L-14 -134M0 -114V-138M8 -112L14 -134", INK, 2.5) + "".join(CI(x, y, 4.5, TEAL, 'stroke="#2B2B33" stroke-width="1.5"') for x, y in ((-14, -136), (0, -140), (14, -136)))
    return s + CI(0, -100, 15, BODY, K2) + EL(-6, -102, 4.5, 5, "#fff", "") + EL(6, -102, 4.5, 5, "#fff", "") + CI(-6, -101, 2.4, INK, "") + CI(6, -101, 2.4, INK, "") + P("M-5 -96H5L0 -86Z", "#E9C46A", K2)


def fan(cut=False, zone=False):
    s = P("M0 0L-176 -6Q-184 -190 0 -196Q184 -190 176 -6Z", GREEN, K2)
    s += "".join(L(f"M0 0L{170*cos(radians(a)):.0f} {-188*sin(radians(a)):.0f}", LIME, 2.5) for a in range(4, 180, 9))
    holes = {(2, 5), (2, 6), (2, 7), (2, 8), (1, 3), (1, 6), (2, 2), (1, 5)} if cut else ()
    for row, (r, n, q) in enumerate(((92, 7, 10), (130, 10, 12), (166, 13, 13))):
        for i in range(n):
            a = 8 + 164 * i / (n - 1)
            s += spot(r * cos(radians(a)), -r * 1.06 * sin(radians(a)), q, 90 - a, (row, i) in holes)
    if zone:
        s += P("M0 0L-176 -6Q-181 -128 -112 -166Q0 -205 112 -166Q181 -128 176 -6Z M-168 -62H168V-4H-168Z", "#10131F", 'fill-rule="evenodd" opacity=".62"') + f'<rect x="-178" y="-62" width="356" height="66" rx="8" fill="none" stroke="{YE}" stroke-width="7"/>'
    return ("-186 -202 372 246", s + fanbody())


def back():
    """後ろから: 飾り羽の裏の軸と、短い茶色の尾"""
    s = P("M0 0L-176 -6Q-184 -190 0 -196Q184 -190 176 -6Z", "#7F8A78", K2) + "".join(L(f"M0 0L{172*cos(radians(a)):.0f} {-190*sin(radians(a)):.0f}", CREAM, 4) for a in range(5, 180, 10))
    s += L("M-14 0V34M14 0V34M-14 34l-10 4M-14 34l10 4M14 34l-10 4M14 34l10 4", "#D8B98A", 5)
    s += "".join(g(0, 0, P("M-11 0L-13 -84Q0 -98 13 -84L11 0Z", "#C07A3C", K2) + L("M0 -4V-84", "#7A4A22", 3), 1, a) for a in (-64, 64, -43, 43, -21, 21, 0))
    s += CI(0, -4, 25, "#F7F2E6", K2) + L("M130 -40Q104 -20 76 -36M76 -36l15 -8M76 -36l12 13", YE, 7)
    return ("-186 -202 372 246", s)


# ---- 並べた絵
def many(items, w, h):
    return (f"0 0 {w} {h}", "".join(g(x, y, s, k) for x, y, k, s in items))


def lek():
    b = fan()[1]
    return many([(110, 122, .6, b), (350, 122, .6, b), (590, 122, .6, b)], 700, 152)


def ten():
    return ("0 0 660 60", "".join(spot(30 + i * 60, 28, 24) if i < 10 else CI(630, 28, 23, "#5A6070", 'stroke="#fff" stroke-width="3"') for i in range(11)))


def five():
    s = side(44, "#8D94A1")[1]
    return many([(-4 + i * 205, 16, 1, s) for i in range(4)] + [(836, 16, 1, side(150)[1])], 1140, 172)


def grow():
    return many([(0, 16, 1, side(40)[1]), (240, 16, 1, side(110)[1]), (550, 16, 1, side(200)[1])], 900, 172)


def dot5():
    return many([(i * 205, 16, 1, side(44, dot=True)[1]) for i in range(5)], 1010, 172)


def onemany():
    h = hen()[1]
    return many([(150, 172, .82, fan()[1])] + [(330 + i * 150, 44, .86, h) for i in range(4)], 930, 210)


def widow(n):
    """とまったコクホウジャク。n=尾の長さ"""
    s = "".join(P(f"M{x} 62Q{x+d} {62+n*.6:.0f} {x+d*1.6:.0f} {62+n}L{x+12+d*1.6:.0f} {58+n}Q{x+16+d} {62+n*.5:.0f} {x+14} 58Z", "#23232B", W2) for x, d in ((14, -7), (22, 0), (30, 7)))
    s += P("M8 34Q8 8 32 8Q58 10 58 40Q56 68 34 70Q10 66 8 34Z", "#23232B", W2) + P("M34 34Q52 28 58 44Q52 62 38 62Q30 48 34 34Z", "#E8503A", W2) + L("M36 56Q46 58 54 52", "#fff", 4)
    return s + CI(22, 12, 14, "#23232B", W2) + CI(18, 10, 3, "#fff", "") + P("M9 9L-6 14L10 19Z", "#C9CDD6", W2)


def wid3():
    s = L("M-46 74H658", "#A9713F", 9)
    for i, n in enumerate((30, 84, 146)):
        s += g(i * 273, 0, widow(n))
    s += g(546, 0, L("M8 108H62", YE, 6))
    return ("-54 -8 720 220", s)


def glue():
    s = P("M20 44H84V136Q84 144 76 144H28Q20 144 20 136Z", "#F2C230", K2) + P("M30 44L44 14H60L74 44Z", "#E8503A", K2) + L("M52 14V-6", "#fff", 7) + R(26, 68, 52, 44, "#fff", 4, K2)
    return ("-4 -12 116 162", s + T(52, 99, "接着", 21, INK) + P("M96 26Q108 44 96 50Q84 44 96 26Z", "#7FE0FF", K2))


def dot1():
    s = head(0, 0, BODY, dot=True)
    return ("-36 -46 66 92", P("M-14 6Q-16 34 -24 46H26Q12 30 14 4Z", BODY, K2) + s)


def cert():
    s = R(0, 0, 230, 160, "#FFFBEA", 6, K2) + R(9, 9, 212, 142, "none", 4, f'stroke="{GOLD}" stroke-width="4"') + T(142, 48, "証明書", 32, INK)
    s += L("M92 72H196M92 92H196M92 112H160", "#B9B2A0", 5) + g(20, 22, feather(190)[1], .6)
    return ("-4 -4 238 168", s + CI(190, 124, 18, "#E8503A", K2) + CI(190, 124, 10, "none", 'stroke="#fff" stroke-width="3"'))


def resume():
    s = R(0, 0, 190, 236, "#fff", 5, K2) + T(95, 34, "履歴書", 27, INK) + R(122, 48, 52, 64, "#CFE3F2", 2, K2) + g(148, 109, fanbody(), .38) + R(120, 112, 60, 18, "#fff", 0, "") + R(122, 48, 52, 64, "none", 2, K2)
    for i, (a, b) in enumerate((("長所", "羽"), ("子育て", "なし"))):
        s += T(16, 72 + i * 34, a, 17, "#6B7280", "start") + T(110, 72 + i * 34, b, 19, INK, "end") + L(f"M14 {80+i*34}H112", "#C9CDD6", 2)
    return ("-4 -4 198 244", s + "".join(spot(34 + i * 31, 146, 12) for i in range(5)) + L("M16 180H174M16 200H174M16 220H120", "#C9CDD6", 4))


def store():
    """脂肪のたくわえ(樽の中の黄色い脂)"""
    s = R(10, 10, 110, 130, "#ffffff22", 14, W3) + P("M16 46Q40 34 65 46T114 46V126Q114 134 106 134H24Q16 134 16 126Z", YE, "") + EL(44, 80, 14, 11, "#FFF6C4", "") + EL(84, 100, 17, 12, "#FFF6C4", "") + EL(86, 64, 9, 7, "#FFF6C4", "")
    return ("4 0 122 146", s + R(4, 0, 122, 18, "#A9713F", 6, K2))


def barb():
    """羽の中の細かい並びが、青緑の光だけをはね返す"""
    s = R(0, 92, 260, 76, "#3B2F52", 8, W3) + "".join(CI(18 + i * 25, 108 + j * 22, 7.5, "#C9A8F0", 'stroke="#2B2B33" stroke-width="1.5"') for i in range(10) for j in range(3))
    s += L("M24 8L112 88", "#fff", 9) + L("M44 26l-12 0M44 26l0 -12", "#fff", 0) + L("M130 88L222 10M222 10l-24 4M222 10l-6 23", TEAL, 10)
    return ("-4 -2 268 174", s)


def hencam():
    b = R(48, -8, 30, 20, "#E9EBF0", 4, K2) + CI(46, 2, 8, "#2B2B33", 'stroke="#fff" stroke-width="3"') + CI(72, -3, 3.5, "#F0303C", "") + L("M52 12Q60 22 74 12", INK, 4)
    return ("8 -20 170 178", hen(b)[1])


def call():
    s = side(150, open_=True)[1] + L("M14 14Q4 26 12 40M0 4Q-16 26 -2 52M-16 -6Q-38 26 -18 64", PK, 7)
    return ("-36 -20 344 178", s)


def watch(strap, case, face, gold):
    s = R(30, 0, 60, 190, strap, 8, K2) + "".join(L(f"M34 {y}H86", "#00000033", 4) for y in (14, 28, 162, 176)) + CI(60, 95, 56, case, K2) + CI(60, 95, 43, face, K2) + R(115, 87, 12, 16, case, 3, K2)
    s += "".join(L(f"M{60+36*sin(radians(a)):.1f} {95-36*cos(radians(a)):.1f}L{60+30*sin(radians(a)):.1f} {95-30*cos(radians(a)):.1f}", INK if not gold else YE, 4) for a in range(0, 360, 30)) + L("M60 95L42 80M60 95L80 70", INK if not gold else "#fff", 5) + CI(60, 95, 4, "#F0303C", "")
    s += L("M4 30l8 12M116 30l-8 12M60 14v14", "#fff", 0) + ("".join(P(f"M{x} {y-13}L{x+4} {y-4}L{x+13} {y}L{x+4} {y+4}L{x} {y+13}L{x-4} {y+4}L{x-13} {y}L{x-4} {y-4}Z", "#fff", "") for x, y in ((14, 46), (112, 52))) if gold else "")
    return ("0 -4 132 198", s)


def nest():
    """地面のくぼみの巣と卵"""
    s = EL(100, 84, 98, 24, "#7A5A34") + EL(100, 72, 74, 22, "#C9A25A") + EL(100, 70, 58, 15, "#6B4A2E", "")
    s += "".join(EL(x, y, 17, 22, "#F3E6CF") for x, y in ((70, 60), (132, 60), (100, 54), (86, 66), (116, 66)))
    s += P("M34 72Q100 108 166 72Q160 100 100 102Q40 100 34 72Z", "#C9A25A", K2) + L("M52 86l22 6M84 94l24 -3M120 92l22 -8M20 62l-8 -30M30 64l0 -36M180 62l8 -30M170 64l2 -34", "#8CCB5E", 6)
    return ("-4 22 208 90", s)


def gazelle():
    """四本足をのばしたまま真上に跳ねるガゼル(トムソンガゼル: 横腹の黒い帯)"""
    leg = lambda x, d: L(f"M{x} 96L{x+d} 158", INK, 12) + L(f"M{x} 96L{x+d} 156", "#D9A05C", 7) + L(f"M{x+d} 154v7", INK, 9)
    s = leg(76, -10) + leg(92, -4) + leg(160, 6) + leg(176, 12)
    s += P("M54 80Q52 58 84 56Q130 52 166 56Q190 60 188 82Q186 106 160 106Q120 100 88 108Q56 110 54 80Z", "#D9A05C", K2) + P("M66 100Q110 90 180 98Q172 110 156 107Q120 101 88 109Q74 110 66 100Z", "#fff", "") + P("M72 84Q120 74 178 82L176 96Q120 88 74 98Z", "#2B2B33", "")
    s += P("M58 86Q36 58 34 34L56 28Q64 46 86 58Z", "#D9A05C", K2) + P("M56 26Q52 12 38 14L10 34Q8 42 18 42L44 42Q56 40 56 26Z", "#D9A05C", K2) + CI(37, 25, 3.5, INK, "") + L("M30 32L14 38", "#2B2B33", 4)
    s += L("M46 14Q46 -8 60 -24M54 14Q58 -6 72 -18", "#2B2B33", 5) + P("M56 22L76 14L62 32Z", "#D9A05C", K2) + L("M188 72Q202 66 200 54", "#2B2B33", 6)
    return ("0 -30 226 236", s + EL(124, 196, 62, 7, "#00000055", "") + L("M36 176V200M36 176l-9 10M36 176l9 10M212 176V200M212 176l-9 10M212 176l9 10", YE, 6))


def boxes():
    s = ""
    for x, y, w, h in ((0, 130, 92, 74), (98, 140, 84, 64), (188, 126, 88, 78), (28, 62, 84, 66), (120, 72, 90, 66), (66, 6, 78, 56)):
        s += R(x, y, w, h, "#C98F55", 3, K2) + R(x + w / 2 - 8, y, 16, h, "#E6BE8A", 0, "") + R(x + w - 30, y + h - 24, 22, 14, "#fff", 1, "")
    return ("-4 2 284 206", s)


# ---- 組み直し(2026年12月30日)で足した、1画面に1つの大きな図 ----
ic, tip, man, box, poly, T = ji.ic, ji.tip, ji.man, ji.box, ji.poly, ji.T
AR = lambda x1, y1, x2, y2, c="#fff", w=7: L(f"M{x1} {y1}L{x2} {y2}", c, w) + tip(x2, y2, __import__("math").atan2(y2 - y1, x2 - x1), c, w)
KID = "M0 26L-12 60M0 26L12 60", "M0 6L-24 22M0 6L24 22"
GRASS = lambda w, y: R(0, y, w, 12, "#4E8A4A", 5, W2)


def choose():
    return ("0 -4 560 220", g(10, 34, hen()[1], 1.05) + AR(206, 116, 260, 116, YE, 9) + g(440, 172, fan()[1], .62) + ic("red-heart", 214, 40, 1.3) + "")


def len150():
    s = g(0, 14, side(290)[1]) + g(530, 74, man(0, 0, 1.55, *KID))
    s += L("M140 176H436M140 166v20M436 166v20", "#fff", 5) + L("M600 18V172M590 18h20M590 172h20", "#fff", 5)
    return ("0 0 640 206", s)


def hunt():
    s = GRASS(560, 176) + "".join(R(x, 60, 20, 120, "#7A5230", 4, K2) + CI(x + 10, 40, 48, "#2F7A46", K2) for x in (30, 250)) + g(70, 34, ic("tiger", 0, 0, 4.4))
    return ("-32 -14 600 206", s + g(300, 28, side(110)[1], .98))


def lekwalk():
    b = sfan()
    s = "".join(g(x, 118, b, .56) for x in (110, 340, 570)) + L("M60 246H640", "#fff", 0) + "".join(CI(x, 214, 4, YE, "") for x in range(180, 640, 26))
    return ("0 0 680 250", s + g(40, 152, g(170, 0, "<g transform='scale(-1 1)'>" + hen()[1] + "</g>"), .56))


def tree():
    s = AR(150, 92, 108, 128) + AR(280, 92, 330, 128)
    s += g(140, 0, hen()[1], .56) + g(230, 2, side(110)[1], .54) + g(10, 134, side(150)[1], .6) + g(300, 134, hen()[1], .6)
    return ("0 -10 500 246", s)


def loop():
    s = L("M96 60Q200 -6 304 60", "#fff", 9) + tip(304, 60, .62, "#fff", 9) + L("M304 158Q200 224 96 158", "#fff", 9) + tip(96, 158, 3.76, "#fff", 9)
    s += R(-14, 72, 176, 74, "#2C5F8A", 16, W3) + R(238, 72, 176, 74, "#8A6B1C", 16, W3)
    return ("-22 10 444 196", s + T(74, 118, "羽が伸びる", 27, "#fff") + T(326, 118, "好みが強まる", 25, "#fff"))


def race():
    run = "M0 26L-20 52M0 26L20 44L16 62", "M0 6L-22 16M0 6L24 0"
    s = GRASS(500, 170) + g(170, 92, man(0, 0, 1.3, *run)) + g(330, 92, man(0, 0, 1.3, *run))
    s += g(292, 70, P("M-34 -26Q0 -36 34 -26Q42 14 34 40Q0 50 -34 40Q-42 14 -34 -26Z", "#E9D9B4", K2) + T(0, 18, "米", 30, INK), .9, -14)
    s += R(430, 20, 7, 154, "#fff", 2, "") + "".join(R(437 + (i % 3) * 18, 20 + (i // 3) * 18, 18, 18, "#fff" if i % 2 else "#2B2B33", 0, "") for i in range(6))
    return ("0 4 504 184", s)


def eaten():
    s = GRASS(560, 166) + g(20, 14, ic("fox", 0, 14, 4.2)) + g(170, 6, side(290)[1], .9)
    return ("0 -10 566 192", s + L("M206 -2L232 24M232 -2L206 24", PK, 7))


def takeoff():
    up = lambda x, n, t: g(x, 30, side(n)[1], .8) + AR(x + 46, 14, x + 46, -22, YE, 8)
    return ("0 -40 560 210", GRASS(560, 154) + up(20, 200, "羽あり") + up(340, 0, "羽なし"))


def fat():
    s = GRASS(620, 170) + g(0, 14, side(290)[1]) + g(480, 26, store()[1], .95)
    return ("0 -4 620 194", s)


def two_eyes():
    return ("-14 -4 460 206", g(0, 0, eye("#6F8583", "#3C4052", "#8F8260")[1], .95) + g(268, 0, eye("#2FF0E6", "#2238B8", "#F2B848", GLOW)[1], .95) + T(76, 196, "雑な羽", 24, "#fff") + T(344, 196, "丁寧な羽", 24, YE))


def shake():
    s = "".join(L(d, "#fff", 6) for d in ("M-206 -130Q-222 -90 -206 -50", "M-226 -140Q-246 -90 -226 -40", "M206 -130Q222 -90 206 -50", "M226 -140Q246 -90 226 -40"))
    return ("-250 -202 500 246", s + fan()[1])


def bags():
    s = ic("handbag", 0, 0, 4.4) + g(230, 0, f'<g opacity=".6">' + ic("handbag", 0, 0, 4.4) + "</g>")
    return ("-4 0 384 144", s)


def nesting():
    s = "".join(L(f"M{x} 176Q{x+d} 130 {x+2*d} 96", "#5E9A4A" if i % 2 else "#8CCB5E", 7) for i, (x, d) in enumerate(((20, -6), (44, 5), (68, -4), (290, 6), (316, -5), (340, 7), (364, -4))))
    s += g(94, 10, hen()[1].replace(legs(88, 108), "")) + P("M74 118H322Q306 178 198 178Q90 178 74 118Z", "#A9793F", K2) + L("M92 132L300 150M100 152L306 130M130 166L270 142", "#6E4A22", 4)
    return ("0 -8 384 194", s)


def surplus():
    s = g(130, 168, sfan(), .7) + "".join(g(268 + i * 88, 96, hen()[1], .5) for i in range(3))
    s += L("M548 6V190", "#fff", 5) + "".join(g(566 + i * 92, 96, side(44, "#8D94A1")[1], .5) for i in range(3))
    return ("-10 10 868 180", s)


def cert2():
    return ("0 -2 460 200", g(0, 26, hen()[1], 1) + g(190, 10, cert()[1], 1.12))



# ---- 図の作り込み(2026年12月31日「グラフ・地図・表に情報がぎっしりで」)で足した図。字は区切り表の「文字」で書く ----
def shapes(extent, hot=(), k=5.0, squash=1.0, tol=.35):
    """Natural Earth の国の形から自分で描く地図。hot の国だけ黄"""
    import cartopy.io.shapereader as sr
    from shapely.geometry import box as sbox
    w, e, s_, n = extent
    out, top = "", ""
    for r in sr.Reader(sr.natural_earth(resolution="110m", category="cultural", name="admin_0_countries")).records():
        q = r.geometry.buffer(0).intersection(sbox(w, s_, e, n))
        d = ""
        for a in getattr(q, "geoms", [q]):
            if a.geom_type != "Polygon" or a.area < tol:
                continue
            d += "M" + "L".join(f"{(x-w)*k*squash:.1f} {(n-y)*k:.1f}" for x, y in a.exterior.coords) + "Z"
        if not d:
            continue
        if r.attributes["NAME"] in hot:
            top += P(d, YE, 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round"')
        else:
            out += P(d, "#6E8296", 'stroke="#C9D3DE" stroke-width="1.2" stroke-linejoin="round"')
    return (f"-4 -4 {(e-w)*k*squash+8:.0f} {(n-s_)*k+8:.0f}", out + top)


def africa():
    return shapes((-19, 53, -36, 38), ("Kenya",), 4)


def eurasia():
    """イギリス(西の端)と日本(東の端)。伊豆は点で示す"""
    v, s = shapes((-12, 150, 18, 66), ("United Kingdom", "Japan"), 4, .72)
    x, y = (138.9 + 12) * 4 * .72, (66 - 34.9) * 4
    return (v, s + CI(x, y, 7, PK, 'stroke="#fff" stroke-width="3"'))


def ruler():
    """1メートル50の目盛りに、飾り羽と小学6年生を同じ縮尺で並べる"""
    s = "".join(L(f"M0 {y}H410", "#ffffff66", 2.5) for y in (0, 100, 200)) + L("M0 0V300M0 300H410", "#fff", 5) + "".join(L(f"M-9 {y}H9", "#fff", 5) for y in (0, 100, 200, 300))
    return ("-14 -10 430 320", s + g(58, 4, feather(250)[1], 1.17) + g(300, 108, man(0, 0, 2.96, *KID)))


def groups8():
    """8羽のオスに、くじ引きでメスを4羽ずつ"""
    a, h = side(44)[1], hen()[1]
    s = "".join(g(i * 118, 0, a, .56) + "".join(g(4 + i * 118 + (j % 2) * 46, 92 + (j // 2) * 46, h, .27) for j in range(4)) for i in range(8))
    return ("0 -12 942 196", s)


def males10():
    f = sfan(5)
    s = "".join(g(46 + i * 96, 92, f, .24) for i in range(10))
    return ("0 34 960 74", s + f'<rect x="1" y="38" width="90" height="67" rx="8" fill="none" stroke="{YE}" stroke-width="5"/>')


# ---- 仕組みの絵(2026年12月31日「すっきり直す」。表を減らして、起きていることをそのまま描く) ----
def lattice(ok=True):
    """羽の中の細かい粒。整って並ぶと青緑の光がそろってはね返り、乱れると散ってにぶくなる"""
    import random
    q = random.Random(4)
    s = R(0, 130, 400, 120, "#3B2F52", 10, W3)
    for i in range(11):
        for j in range(4):
            dx, dy = (0, 0) if ok else (q.uniform(-13, 13), q.uniform(-9, 9))
            s += CI(25 + i * 35 + dx, 150 + j * 27 + dy, 9, "#C9A8F0", 'stroke="#2B2B33" stroke-width="1.5"')
    for i in range(2):
        x = 100 + i * 190
        s += AR(x - 84, 12, x - 6, 116, "#fff", 9)
        ex, ey = (x + 84, 12) if ok else ((x + 34, 34), (x + 96, 72))[i]
        s += AR(x + 8, 116, ex, ey, TEAL if ok else "#7D9391", 12 if ok else 6)
    return ("-6 -4 412 260", s)


def mirror(f, w=186):
    return (f[0], g(w, 0, f"<g transform='scale(-1 1)'>{f[1]}</g>"))



# ---- 絵柄をそろえる(2026年12月31日「センスを30点あげて統一感だして」) ----
# 線は K2(同じ太さの黒)、色は BODY・GREEN・TEAL・GOLD・BROWN・CREAM・黄・薄赤だけ。よその絵柄(fluent)は使わない。
# 年表やグラフの印は目玉模様でそろえる
FLIP = lambda s, w: f"<g transform='translate({w} 0) scale(-1 1)'>{s}</g>"


def sfan(eyes=7, c=GREEN, body=True):
    """小さく並べる用の、目玉が1列だけの広げた羽"""
    s = P("M0 0L-176 -6Q-184 -190 0 -196Q184 -190 176 -6Z", c, K2) + "".join(L(f"M0 0L{172*cos(radians(a)):.0f} {-188*sin(radians(a)):.0f}", LIME, 5) for a in range(18, 170, 24))
    s += "".join(spot(142 * cos(radians(a)), -152 * sin(radians(a)), 24, 90 - a) for a in [12 + 156 * i / (eyes - 1) for i in range(eyes)])
    return s + (fanbody() if body else "")


def mark():
    return ("-24 -27 48 54", spot(0, 0, 21))


def quad(c, ear, belly, tail, patch=""):
    """横向きの犬の仲間(左向き)。キツネとリカオンを同じ形で描く"""
    lg = lambda x, d: P(f"M{x} 92L{x+d} 150H{x+d+13}L{x+18} 92Z", c, K2)
    s = tail + lg(76, -8) + lg(96, 2) + lg(162, 0) + lg(180, 8)
    s += P("M56 62Q80 48 130 52Q186 48 204 64Q212 92 196 106Q150 104 112 108Q74 110 62 94Z", c, K2) + P("M70 92Q110 104 180 100Q150 108 112 108Q80 110 70 92Z", belly, "")
    s += patch + P("M50 26L58 -2L74 22Z", ear, K2) + P("M66 26L80 2L88 32Z", ear, K2) + P("M74 70Q92 60 88 36Q84 16 58 18Q44 20 36 36L6 48Q4 58 16 60L44 62Q58 74 74 70Z", c, K2) + P("M6 48Q4 58 16 60L44 62Q34 50 6 48Z", belly, "")
    return s + CI(8, 50, 5, INK, "") + CI(48, 38, 4, INK, "")


def fox():
    return ("-4 -10 296 166", FLIP(quad("#E8874A", "#C96A30", "#FFF6E8", P("M196 66Q236 40 270 62Q290 80 284 104Q250 112 220 98Q200 90 196 66Z", "#E8874A", K2) + P("M262 58Q290 76 284 104Q270 108 258 104Q274 84 262 58Z", "#FFF6E8", "")), 288))


def lycaon():
    q = "".join(EL(x, y, a, b, col, "") for x, y, a, b, col in ((104, 68, 18, 10, "#2B2B33"), (140, 80, 16, 12, "#F3E6CF"), (174, 66, 18, 9, "#2B2B33"), (186, 88, 9, 10, "#D29A3A"), (118, 92, 12, 7, "#F3E6CF")))
    return ("-4 -10 266 166", quad("#A9794F", "#2B2B33", "#6B4A2E", P("M196 62Q230 60 250 92Q256 104 248 110Q226 100 198 78Z", "#F3E6CF", K2), q))


def chick(k=1.0):
    return L("M44 78V98M60 78V98M44 98l-9 3M44 98l7 3M60 98l-9 3M60 98l7 3", "#D8B98A", 5) + P("M34 44Q30 78 56 82Q86 82 92 50Q78 56 64 46Z", "#E2C48A", K2) + P("M56 58Q72 52 82 62Q72 74 58 68Z", BROWN, K2) + CI(36, 34, 20, "#E2C48A", K2) + P("M18 32L4 38L20 42Z", "#E9C46A", K2) + CI(31, 32, 3.5, INK, "")


def leave():
    """メスだけが残って育て、オスは去る"""
    s = GRASS(800, 196) + g(-4, 24, nesting()[1]) + g(368, 106, chick(), .92) + g(446, 112, chick(), .86)
    return ("0 0 800 214", s + g(556, 44, FLIP(side(110)[1], 250), .98))


def seesaw():
    s = P("M200 104L168 176H232Z", "#8D94A1", K2) + L("M36 74L364 134", INK, 17) + L("M36 74L364 134", CREAM, 12)
    s += P("M52 68L60 26H104L116 80Z", PK, K2) + CI(82, 18, 10, "none", f'stroke="{PK}" stroke-width="7"')
    h = "M0 34C-52 -4 -34 -46 0 -22C34 -46 52 -4 0 34Z"
    return ("20 0 370 182", s + g(312, 86, P(h, YE, K2), 1.35))


def coins(n):
    s = "".join(P(f"M4 {-i*13}V{-i*13+13}Q44 {-i*13+31} 84 {-i*13+13}V{-i*13}Z", GOLD, K2) + EL(44, -i * 13, 40, 12, "#F2C230") for i in range(n))
    return s


def coin1():
    return ("0 -14 88 46", coins(1))


def coin12():
    return ("0 -160 88 192", coins(12))


def bag(c="#C98F55", d="#A9713F"):
    return P("M34 44Q34 4 64 4Q94 4 94 44", "none", 'stroke="#2B2B33" stroke-width="13"') + P("M34 44Q34 4 64 4Q94 4 94 44", "none", f'stroke="{d}" stroke-width="8"') + P("M10 40H118L126 118Q126 126 118 126H10Q2 126 2 118Z", c, K2) + P("M10 40H118L121 70Q64 90 7 70Z", d, K2) + R(54, 66, 20, 20, YE, 4, K2)


def bag1():
    s = "".join(L(f"M{64+92*cos(radians(a)):.0f} {66-92*sin(radians(a)):.0f}L{64+112*cos(radians(a)):.0f} {66-112*sin(radians(a)):.0f}", YE, 8) for a in range(0, 181, 30))
    return ("-54 -50 236 182", s + bag())


def bag8():
    b = bag("#9AA0AB", "#7A808C")
    return ("-4 -4 640 278", "".join(g(i % 4 * 166, i // 4 * 142, b) for i in range(8)))


def scissors():
    s = P("M44 74L118 6Q124 14 118 22L58 88Z", "#DDE2EA", K2) + P("M88 74L14 6Q8 14 14 22L74 88Z", "#C3CAD6", K2) + CI(66, 60, 5, INK, "")
    return ("0 0 132 136", s + "".join(CI(x, 106, 19, "none", 'stroke="#2B2B33" stroke-width="15"') + CI(x, 106, 19, "none", f'stroke="{PK}" stroke-width="10"') for x in (36, 96)))


def mail():
    return ("-4 -4 108 78", R(0, 0, 100, 70, "#fff", 5, K2) + L("M3 5L50 42L97 5", INK, 4))


def door():
    return ("-6 -6 122 112", P("M0 48L55 0L110 48V54H0Z", PK, K2) + R(12, 52, 86, 50, CREAM, 0, K2) + R(43, 64, 26, 38, BROWN, 2, K2) + CI(63, 84, 3, YE, ""))


def rain():
    s = L("M56 40V96Q56 108 68 104", INK, 9) + L("M56 40V96Q56 108 68 104", BROWN, 5) + P("M4 56Q8 12 56 10Q104 12 108 56Q96 46 84 56Q70 46 56 56Q42 46 28 56Q16 46 4 56Z", BODY, K2)
    return ("-22 -16 156 130", s + L("M-8 4l-8 20M20 -10l-7 17M96 -10l-7 17M122 6l-8 20M-6 58l-8 20M124 60l-8 20", TEAL, 6))


def pen():
    s = R(0, 40, 76, 62, "#fff", 4, K2) + L("M12 58H60M12 72H60M12 86H40", "#9AA0AB", 4)
    return ("-4 -6 124 114", s + P("M50 88L56 68L102 10L116 22L70 80Z", YE, K2) + P("M50 88L56 68L70 80Z", CREAM, K2))


def long_():
    """長い羽: 横に物差し"""
    return ("0 -4 130 262", g(0, 0, feather()[1]) + L("M116 4V248M106 4h20M106 248h20", "#fff", 5))


def many9():
    return ("-4 -4 200 214", "".join(g(32 + i % 3 * 64, 34 + i // 3 * 70, spot(0, 0, 27)) for i in range(9)))


def ape(k, tail):
    """目玉の大きさ → ヒナの大きさ"""
    return g(60 * 1, 150 - 62 * k, spot(0, 0, 50 * k)) + AR(130, 150 - 62 * k, 176, 150 - 62 * k, "#fff", 8) + g(192, 150 - 101 * 1.5 * k, chick(), 1.5 * k)


def kids():
    return ("0 -10 860 170", ape(.5, 0) + g(430, 0, ape(1, 0)))


def gz(k):
    """跳ねる高さのちがうガゼル"""
    f = gazelle()[1].split('<ellipse cx="124.0"')[0]
    return g(0, -k, f) + EL(124, 176, 62, 8, "#00000066", "")


def hunt2():
    s = GRASS(1080, 178) + g(20, 0, gz(110)) + g(420, 0, gz(6)) + g(790, 26, lycaon()[1]) + AR(778, 88, 676, 88, PK, 10)
    return ("0 -146 1084 340", s)



# ---- 仕掛け(2026年12月31日「編集センスがいいとコメントがくる動画に」): 1本に3か所だけ ----
def fan_step(k):
    """まとめで目玉が1列ずつ埋まっていく羽。0 = 全部空っぽ、1〜3 = その列まで埋まった羽(前の絵に重ねて置く)、4 = 完成のきらめき"""
    VB, s = "-190 -206 380 250", ""
    if k < 4:
        s = P("M0 0L-176 -6Q-184 -190 0 -196Q184 -190 176 -6Z", GREEN, K2) + "".join(L(f"M0 0L{170*cos(radians(a)):.0f} {-188*sin(radians(a)):.0f}", LIME, 2.5) for a in range(4, 180, 9))
    for row, (r, n, q) in enumerate(((92, 7, 10), (130, 10, 12), (166, 13, 13))):
        if k < 4:
            s += "".join(spot(r * cos(radians(a)), -r * 1.06 * sin(radians(a)), q, 90 - a, row >= k) for a in (8 + 164 * i / (n - 1) for i in range(n)))
    if k == 4:
        st = lambda x, y, r: P(f"M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z", YE, "")
        return (VB, st(-164, -172, 26) + st(166, -170, 26) + st(-134, -192, 12) + st(136, -194, 12))
    return (VB, s + fanbody())


def feather_light():
    """答えの1枚: 羽だけ。後ろに淡い光"""
    v, f = feather()
    x, y, w, h = map(float, v.split())
    cx, cy = x + w / 2, y + 52
    s = '<defs><radialGradient id="hl"><stop offset="0" stop-color="#FFF3A0" stop-opacity=".75"/><stop offset=".45" stop-color="#FFE45C" stop-opacity=".28"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>' + CI(f"{cx:.0f}", f"{cy:.0f}", 150, "url(#hl)", "")
    return (f"{cx-150:.0f} {cy-150:.0f} 300 {h+110:.0f}", s + f)


def box_fan():
    """羽のかわりに段ボールを広げた、得意げなクジャク"""
    def bx(x, y, w, h, a):
        return f"<g transform='translate({x:.0f} {y:.0f}) rotate({a:.0f})'>" + R(-w/2, -h/2, w, h, "#C98F55", 3, K2) + R(-w*.1, -h/2+2, w*.2, h-4, "#E2C48A", 0, "") + R(w*.16, h*.08, w*.24, h*.26, "#fff", 1, "") + "</g>"
    s = ""
    for r, n, w, h in ((158, 9, 58, 48), (108, 6, 54, 46), (64, 4, 46, 40)):
        s += "".join(bx(r * cos(radians(a)), -r * sin(radians(a)), w, h, 90 - a) for a in (10 + 160 * i / (n - 1) for i in range(n)))
    s += fanbody()
    # どや顔: 半分とじた目と、上がったまゆ
    s += P("M-11.5 -108H-1V-102H-11.5Z", BODY, "") + P("M1 -108H11.5V-102H1Z", BODY, "") + L("M-12 -102H-1M1 -102H12", INK, 2.5) + L("M-13 -110L-3 -107M13 -112L3 -108", INK, 2.5)
    return ("-200 -196 400 240", s)


def kata():
    """羽が抜けてすっきりしたクジャクと、きちんと重ねた羽"""
    v, f = feather()
    x, y, w, h = map(float, v.split())
    sx, sy, sw, sh = map(float, side(0)[0].split())
    k = .62
    pile = "".join(f"<g transform='translate({sw+24+h*k:.0f} {sh-w*k-8-i*16:.0f}) rotate(90) scale({k})'>{g(-x, -y, f)}</g>" for i in range(3))
    return (f"0 0 {sw+32+h*k:.0f} {sh+8:.0f}", g(-sx, -sy, side(0)[1]) + pile)



F = os_.FIG
F.clear()
F.update({
    "eye": eye(), "eye_glow": eye("#2FF0E6", "#2238B8", "#F2B848", GLOW), "eye_dull": eye("#6F8583", "#3C4052", "#8F8260"), "eye_seal": eye(more=SEAL), "feather": feather(),
    "pea_long": side(290), "pea_mid": side(150), "pea_short": side(0), "hen": hen(), "fan": fan(), "fan_cut": fan(True), "gaze": fan(zone=True), "back": back(),
    "lek": lek(), "ten": ten(), "five": five(), "grow": grow(), "dot5": dot5(), "dot1": dot1(), "onemany": onemany(), "wid3": wid3(), "glue": glue(),
    "cert": cert(), "resume": resume(), "store": store(), "barb": barb(), "hencam": hencam(), "call": call(),
    "watch_c": watch("#3A3F4C", "#8D94A1", "#fff", False), "watch_g": watch("#D9A72E", "#F2C230", "#1C2670", True), "boxes": boxes(), "nest": nest(), "gazelle": gazelle(),
})
F.update({
    "choose": choose(), "len150": len150(), "hunt": hunt(), "lekwalk": lekwalk(), "tree": tree(), "loop": loop(), "race": race(), "eaten": eaten(), "takeoff": takeoff(), "fat": fat(),
    "two_eyes": two_eyes(), "shake": shake(), "bags": bags(), "nesting": nesting(), "surplus": surplus(), "cert2": cert2(),
})
F.update({"africa": africa(), "eurasia": eurasia(), "ruler": ruler(), "groups8": groups8(), "males10": males10(), "eye_fine": eye("#2FF0E6", "#2238B8", "#F2B848", GLOW)})
F.update({"hikari_ok": lattice(), "hikari_ng": lattice(False), "hencam_r": mirror(hencam()), "hen_r": mirror(hen())})
F.update({"mark": mark(), "fox": fox(), "lycaon": lycaon(), "leave": leave(), "seesaw": seesaw(), "coin1": coin1(), "coin12": coin12(), "bag1": bag1(), "bag8": bag8(), "scissors": scissors(),
          "mail": mail(), "door": door(), "rain": rain(), "pen": pen(), "long": long_(), "many9": many9(), "kids": kids(), "hunt2": hunt2(), "chick": ("0 8 100 98", chick())})
F.update({f"fan_{i}": fan_step(i) for i in range(5)})
F.update({"feather_light": feather_light(), "box_fan": box_fan(), "kata": kata(), "mark1": mark(), "mark2": mark(), "mark3": mark()})
# ---- 90点未満だった画面の描き足し(2026年12月31日) ----
HEART = lambda x, y, k=1: g(x, y, P("M0 18C-30 -2 -20 -24 -4 -18Q0 -16 0 -10Q0 -16 4 -18C20 -24 30 -2 0 18Z", PK, W3), k)


def erabu3():
    """メスが、目玉模様のいちばん多いオスへ向かう"""
    s = GRASS(900, 236) + g(196, 104, FLIP(hen()[1], 0), 1.02) + HEART(150, 56, 1.4)
    for i, (e, c) in enumerate(((4, "#5E8F7B"), (9, GREEN), (5, "#5E8F7B"))):
        s += g(330 + i * 220, 236, sfan(e, c), .56 if i != 1 else .82)
    return ("0 -6 900 258", s)


def motemusuko():
    """お母さん → 長い羽の息子 → 集まるメスたち"""
    s = GRASS(960, 150) + g(0, 22, hen()[1]) + AR(190, 80, 250, 80) + g(280, 22, side(150)[1])
    for i in range(3):
        s += g(610 + i * 116, 44, hen()[1], .8) + HEART(640 + i * 116, 14, 1)
    return ("0 -10 960 176", s)


def jamadate():
    """羽を引きずるオスと、ほれるメス"""
    return ("0 -16 640 180", GRASS(640, 146) + g(0, 18, side(250)[1]) + g(470, 18, hen()[1]) + HEART(446, 30, 1.4))


def misebi():
    """高い時計を見せびらかす人と、おどろく2人"""
    s = L("M0 156H520", "#fff", 5) + g(110, 80, man(0, 0, 1.3, "M0 26L-12 60M0 26L12 60", "M0 6L-24 22M0 6L26 -12"))
    s += g(152, 0, watch("#C98F2E", GOLD, "#1C2F7A", True)[1], .44) + L("M210 14l20 -8M214 38h22M206 62l18 10M142 20l-16 -8", YE, 6)
    for x in (360, 450):
        s += g(x, 88, man(0, 0, 1.15, "M0 26L-12 60M0 26L12 60", "M0 6L-20 -4L-12 -12M0 6L20 -4L12 -12"))
    return ("0 -14 520 176", s)


F.update({"erabu3": erabu3(), "motemusuko": motemusuko(), "jamadate": jamadate(), "misebi": misebi()})
if __name__ == "__main__":
    os_.RITTAI = True
    os_.main()
