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


F = os_.FIG
F.clear()
F.update({
    "eye": eye(), "eye_glow": eye("#2FF0E6", "#2238B8", "#F2B848", GLOW), "eye_dull": eye("#6F8583", "#3C4052", "#8F8260"), "eye_seal": eye(more=SEAL), "feather": feather(),
    "pea_long": side(290), "pea_mid": side(150), "pea_short": side(0), "hen": hen(), "fan": fan(), "fan_cut": fan(True), "gaze": fan(zone=True), "back": back(),
    "lek": lek(), "ten": ten(), "five": five(), "grow": grow(), "dot5": dot5(), "dot1": dot1(), "onemany": onemany(), "wid3": wid3(), "glue": glue(),
    "cert": cert(), "resume": resume(), "store": store(), "barb": barb(), "hencam": hencam(), "call": call(),
    "watch_c": watch("#3A3F4C", "#8D94A1", "#fff", False), "watch_g": watch("#D9A72E", "#F2C230", "#1C2670", True), "boxes": boxes(), "nest": nest(), "gazelle": gazelle(),
})
if __name__ == "__main__":
    os_.main()
