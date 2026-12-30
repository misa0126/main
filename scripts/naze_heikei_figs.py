"""閉経の回の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_heikei_figs.py scripts/naze_heikei_scenes.txt <作業フォルダ>
色: 黄=助ける力・答え、薄赤=損・死ぬ危険、水色=産む力・産む時期。部品は naze_myouji_figs.py、書き出しは naze_osu_figs.py"""
import importlib.util, random
from pathlib import Path

spec = importlib.util.spec_from_file_location("my", Path(__file__).with_name("naze_myouji_figs.py"))
my = importlib.util.module_from_spec(spec)
my.lines_only = True
spec.loader.exec_module(my)
os_, P, L, CI, g, T, R, INK, one, face, hair, SKIN, WOOD, GN = my.os_, my.P, my.L, my.CI, my.g, my.T, my.R, my.INK, my.one, my.face, my.hair, my.SKIN, my.WOOD, my.GN
YE, PK, BL = "#FFE45C", "#FF8082", "#7FE0FF"
W2 = 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round"'
POT, POTATO = "#B9845A", "#C97A5A"


# ---- 人(50×104) ----
def granny(m="ok", stick=False, c="#8E5FA8"):
    """白い髪のおだんごのおばあさん"""
    s = CI(25, -4, 8, "#E9EAF0") + P("M12 31Q6 58 5 84H45Q44 58 38 31Z", c) + P("M17 46H33L36 82H14Z", "#fff", 'opacity=".6"') + P("M15 84H23V103H15ZM27 84H35V103H27Z", "#5A6275") + face(m)
    s += P("M11 16Q9 1 25 1Q41 1 39 16Q34 9 25 9Q16 9 11 16Z", "#E9EAF0") + L("M15 16H23M27 16H35", "#6B7080", 1.2) + CI(20, 16, 4.6, "none", 'stroke="#6B7080" stroke-width="1.4"') + CI(30, 16, 4.6, "none", 'stroke="#6B7080" stroke-width="1.4"')
    return s + (L("M50 102V58Q50 50 57 53", WOOD, 4.5) if stick else "")


def mom(m="ok", c="#D9697F", h="#4B3527"):
    return my.lady(c, h, m)


def kid(c="#E0A24A", m="ok", girl=False):
    return (my.lady if girl else my.guy)(c, "#4B3527", m)


def baby(c=BL):
    """おくるみの赤ちゃん(40×44)"""
    return P("M4 26Q2 44 20 46Q38 44 36 26Q30 16 20 16Q10 16 4 26Z", c) + CI(20, 14, 11, SKIN) + CI(16, 14, 1.6, INK, "") + CI(24, 14, 1.6, INK, "") + L("M17 18Q20 20.5 23 18", INK, 1.6) + L("M20 3Q25 1 23 6", "#4B3527", 2.4)


def holding(p, c=BL):
    return p + g(14, 40, baby(c), .8)


def pair(*items, step=54, w=None):
    """(絵, 大きさ) を足もとをそろえて並べる"""
    s, x = "", 0
    for it, k in items:
        s += g(x, 104 - 104 * k, it, k)
        x += step * max(k, .62)
    return (f"-4 -14 {x+6:.0f} 122", s)


def ground(w, h):
    return P(f"M0 60Q{w/2} 50 {w} 60V{h}H0Z", "#A9713C") + P(f"M0 60Q{w/2} 50 {w} 60V70Q{w/2} 60 0 70Z", "#C9A45C", "")


def potato(x, y, k=1):
    return g(x, y, P("M0 14Q0 2 18 2Q38 0 40 14Q38 28 20 28Q2 28 0 14Z", POTATO) + L("M10 10h5M22 18h6M26 8h4", "#8A4A34", 2), k)


def dig():
    s = ground(230, 176) + P("M116 58L152 58L146 140Q134 150 122 140Z", "#6E4526", "") + potato(116, 134, .9) + potato(40, 140, .8) + potato(172, 146, .8)
    s += L("M96 22L134 128", "#fff", 8) + L("M96 22L134 128", WOOD, 5)
    return ("0 -52 230 230", s + g(56, -38, granny()) + L("M88 6L102 34", SKIN, 7))


def gpotato():
    return ("-6 -14 104 122", granny() + potato(50, 60, .95) + potato(60, 80, .85))


def hungry():
    return ("-6 -6 74 114", kid("#8FA3C7", "sad") + CI(25, 54, 12, "#ffffff55", "") + L("M18 54Q22 48 25 54T32 54", PK, 3))


# ---- 卵・店・人数 ----
def eggs(kind):
    q, s = random.Random(3), ""
    if kind == "many":
        for j in range(11):
            for i in range(17):
                s += CI(round(i * 13 + (j % 2) * 6 + q.uniform(-1.5, 1.5), 1), round(j * 12 + q.uniform(-1.5, 1.5), 1), 5.2, "#FFD9E2", 'stroke="#fff" stroke-width="1"')
        return ("-8 -8 234 138", s)
    s = "".join(CI(round(i * 13 + (j % 2) * 6, 1), j * 12, 5.2, "#6E7486", 'opacity=".55"') for j in range(11) for i in range(17))
    return ("-8 -8 234 138", s + CI(110, 60, 6.5, YE, 'stroke="#fff" stroke-width="2"') + CI(110, 60, 15, "none", f'stroke="{YE}" stroke-width="3"'))


def shop():
    s = R(0, 30, 150, 90, "#E9D5B0", 4, W2) + P("M-6 30L8 4H142L156 30Z", "#C65B6E") + "".join(P(f"M{x} 4L{x-6+i*2} 30H{x+18-6+i*2}L{x+18} 4Z", "#fff", 'opacity=".75"') for i, x in enumerate((26, 62, 98)))
    s += R(14, 44, 122, 76, "#9AA3B2", 2, W2) + "".join(L(f"M14 {y}H136", "#7B8495", 2.5) for y in range(54, 118, 10))
    return ("-10 -2 170 126", s + R(44, 66, 62, 32, "#FFFDF4", 4, 'stroke="#2B2B33" stroke-width="2"') + T(75, 90, "閉店", 22))


def ten():
    """2歳の4人と70歳の6人"""
    s = "".join(g(i * 34, 56, kid(("#E0A24A", "#6E9A55", "#C65B6E", "#4F7FB0")[i], girl=i % 2 == 0), .46) for i in range(4))
    return ("-4 -10 436 118", s + "".join(g(142 + i * 49, 0, granny(c="#8E5FA8") if i % 2 == 0 else my.grandpa()) for i in range(6)))


def dots(n):
    s = "".join(CI(i % 20 * 15, i // 20 * 22, 6, YE if i < n else "#7A8296", 'stroke="#fff" stroke-width="1.2"' if i < n else "") for i in range(100))
    return ("-9 -9 304 107", s)


def jomon():
    s = P("M12 31Q8 58 8 78H42Q42 58 38 31Z", "#C9A06A") + P("M14 78H23V103H14ZM27 78H36V103H27Z", SKIN) + face() + P("M9 20Q5 0 25 0Q45 0 41 20L36 26Q38 10 25 9Q12 10 14 26Z", INK)
    return s + L("M13 44L18 50L23 44L28 50L33 44L38 50", "#8A3A2B", 2.5) + L("M9 64H41", "#8A3A2B", 3)


# ---- 鍋・家・体重 ----
def pot():
    s = P("M14 40H146L136 92Q134 100 124 100H36Q26 100 24 92Z", "#4A5060", W2) + R(4, 34, 152, 12, "#6E7588", 6, W2) + P("M20 34Q30 18 54 24Q66 12 84 22Q104 14 114 24Q134 20 140 34Z", "#E9C98A") + CI(56, 28, 6, "#E58A4A") + CI(98, 27, 6, "#77B36B")
    return ("-2 -20 164 124", s + "".join(L(f"M{x} 10Q{x-7} 2 {x} -6T{x} -16", "#fff", 3.5) for x in (54, 80, 106)))


def village(far):
    h = my.mj.house
    s = g(0, 0, h(8, 42, "#F0DDBA")) + g(8, 46, granny(), .5)
    x = 210 if far else 74
    s += g(x, 0, h(8, 42, "#FFF0CC")) + g(x + 4, 46, mom(), .5) + g(x + 32, 66, kid(), .3)
    if far:
        s += P("M84 98L114 40L132 70L148 48L186 98Z", "#6E9A55")
    else:
        s += g(x + 48, 66, kid("#6E9A55", girl=True), .3) + g(x + 64, 66, kid("#4F7FB0"), .3) + L("M46 74H70M70 74l-8 -6M70 74l-8 6", YE, 4)
    return (f"-6 -4 {x+(100 if not far else 72)} 106", s)


def tasuki():
    """たすきを渡す"""
    s = g(0, 4, my.lady("#D9697F", "#4B3527")) + g(96, 0, my.lady("#6E9A55", "#4B3527"))
    s += L("M36 44L62 52", SKIN, 7) + L("M112 44L86 52", SKIN, 7)
    return ("-4 -4 154 114", s + P("M58 46Q74 38 90 46L88 56Q74 48 60 56Z", YE, 'stroke="#fff" stroke-width="1.5"') + P("M70 48L64 82L72 80L76 50Z", YE, 'stroke="#fff" stroke-width="1.5"'))


def lifeline():
    s = R(0, 0, 130, 34, BL, 6, W2) + R(134, 0, 96, 34, YE, 6, W2) + T(65, 26, "産む", 24) + T(182, 26, "助ける", 24)
    return ("-4 -4 238 42", s)


# ---- シャチ(横 200×90、頭が左) ----
def orca(fin=46, scar=False, patch=True):
    s = P(f"M4 54Q14 26 62 24Q80 {24-fin} 96 {20-fin}Q94 6 106 26Q150 32 176 46L200 28Q200 44 192 54Q202 66 204 80L176 62Q130 82 74 78Q20 76 4 54Z", "#1E2430", W2)
    s += P("M5 57Q26 60 44 60Q74 66 92 62Q120 58 132 48Q144 60 126 70Q100 78 74 77Q22 75 5 57Z", "#fff", "") + P("M30 42Q38 34 52 40Q48 48 34 47Z", "#fff", "") + CI(27, 48, 2.2, "#fff", "") + P("M56 62Q58 82 72 92Q82 86 78 66Z", "#1E2430", W2)
    s += P("M104 27Q124 26 136 34Q122 38 110 34Z", "#AEB6C2", "") if patch else ""
    if scar:
        s += "".join(L(f"M{112+i*8} 40l12 14", PK, 2.6) for i in range(4))
    return s


def salmon(k=1):
    return P("M0 18Q22 0 58 6L62 -2L68 8Q84 12 92 16L108 4V32L92 22Q60 40 24 32Q8 28 0 18Z", "#E8836B", W2) + CI(14, 16, 2.4, INK, "") + L("M28 12Q34 20 28 28", "#B8523F", 2)


def salmon_half():
    s = '<clipPath id="a"><rect x="-6" y="-10" width="54" height="60"/></clipPath><clipPath id="b"><rect x="48" y="-10" width="80" height="60"/></clipPath>'
    return ("-6 -8 140 48", s + f'<g clip-path="url(#a)">{salmon()}</g>' + g(16, 0, f'<g clip-path="url(#b)">{salmon()}</g>'))


def lead():
    s = g(70, 26, orca(30)) + g(230, 0, orca(26), .72) + g(236, 64, orca(46), .76) + g(384, 44, orca(16), .5)
    s += g(0, 24, salmon(), .5) + g(-22, 60, salmon(), .5) + g(6, 94, salmon(), .5)
    return ("-28 -28 522 162", s)


def fin():
    """背びれと、その後ろの白っぽい模様"""
    s = P("M0 96Q50 74 84 72Q104 26 142 0Q136 44 150 74Q220 80 270 100Z", "#1E2430", W2)
    return ("-4 -6 280 128", s + P("M148 80Q186 78 224 92Q206 98 186 90Q170 98 148 80Z", "#C9D1DC", "") + CI(186, 87, 30, "none", f'stroke="{YE}" stroke-width="4"'))


def calf_pair(c=16):
    return ("0 -14 208 158", orca(30) + g(60, 82, orca(c), .55))


# ---- チンパンジー・アブラムシ ----
def chimp(old=False):
    f, s = "#4A4038", ""
    s = CI(9, 18, 7, "#C99B7A") + CI(51, 18, 7, "#C99B7A") + P("M12 40Q0 60 4 92H20L22 78H38L40 92H56Q60 60 48 40Z", f) + CI(30, 20, 19, f) + P("M16 20Q14 8 23 9Q30 13 37 9Q46 8 44 20Q46 34 30 35Q14 34 16 20Z", "#E0B796", "")
    s += CI(24, 17, 2.1, INK, "") + CI(36, 17, 2.1, INK, "") + L("M23 27Q30 31 37 27", INK, 2) + P("M22 48Q30 44 38 48L36 72H24Z", "#6E6054", "")
    return s + (P("M22 32Q30 42 38 32Q34 36 30 36Q26 36 22 32Z", "#fff", "") if old else "")


def aphid(c="#B7C96B", goo=False):
    s = "".join(L(p, "#5A4A36", 2.6) for p in ("M24 40L10 56M34 44L28 62M52 44L58 62M22 28L8 14M36 24L32 8M54 24L58 8")) + P("M12 34Q14 14 44 16Q78 18 78 36Q76 54 44 54Q14 54 12 34Z", c) + CI(14, 34, 10, c) + CI(10, 31, 2, INK, "") + L("M8 26Q0 18 -6 20M6 40Q-2 44 -8 42", "#5A4A36", 2)
    s += L("M36 18Q32 34 36 52M52 18Q50 34 52 52", "#8FA04A", 2)
    return s + (P("M60 24Q80 24 78 36Q76 50 60 48Z", YE, "") if goo else "")


def larva():
    s = "".join(L(f"M{x} 40L{x-6} 58", "#2B2B33", 3.4) for x in (28, 44, 60)) + P("M10 32Q14 16 40 16Q86 14 112 34Q90 50 44 48Q14 48 10 32Z", "#4A5468") + CI(14, 32, 11, "#2B2B33") + CI(10, 30, 2, "#fff", "")
    return s + "".join(CI(x, 24, 3.4, "#FFB04D", "") for x in (40, 56, 72, 88)) + "".join(CI(x, 38, 3.4, "#FFB04D", "") for x in (46, 62, 78))


def stuck():
    s = g(60, 30, larva(), 1.5) + P("M76 40Q92 18 116 34Q138 26 140 46Q150 62 128 64Q116 80 98 68Q72 72 74 54Q66 46 76 40Z", YE, 'opacity=".85"')
    s += g(36, -6, aphid(goo=True), .95) + g(136, 0, aphid(goo=True), .9) + P("M150 48Q170 34 188 48Q196 62 176 64Q156 66 150 48Z", YE, 'opacity=".85"')
    return ("24 -10 212 134", s)


def gall():
    s = L("M0 110Q60 90 150 40", "#fff", 13) + L("M0 110Q60 90 150 40", WOOD, 9) + P("M10 92Q-20 60 14 40Q34 62 24 90Z", GN) + P("M128 50Q130 14 166 8Q170 40 140 52Z", GN) + P("M60 96Q42 60 74 44Q112 34 118 66Q122 100 92 108Q70 110 60 96Z", "#B59A4A") + CI(98, 92, 5, INK, "")
    return ("-8 0 184 122", s)


def clones():
    return ("-12 0 392 134", "".join(g(i % 4 * 96, i // 4 * 66, aphid()) for i in range(8)))


def teach():
    s = granny() + g(64, 30, kid("#E0A24A"), .7) + g(108, 34, kid("#6E9A55", girl=True), .66) + g(150, 30, kid("#4F7FB0"), .7)
    return ("-4 -14 194 122", s + P("M36 58H62V76H36Z", "#fff", 'stroke="#2B2B33" stroke-width="2"') + L("M49 58V76M40 64H46M52 64H58", INK, 1.6))


S1 = "-4 -14 60 122"
KC = ("#E0A24A", "#6E9A55", "#4F7FB0", "#C65B6E")
F = os_.FIG
F.clear()
F.update({
    "granny": (S1, granny()), "granny_stick": ("-4 -14 68 122", granny(stick=True)), "mom": (S1, mom()), "mom_baby": (S1, holding(mom())), "wife_baby": (S1, holding(mom(c="#6E9A55"))),
    "wife": (S1, mom(c="#6E9A55")), "mil_baby": (S1, holding(granny())), "baby": one(baby(), "0 -4 40 54"), "baby_y": one(baby(YE), "0 -4 40 54"), "kid": (S1, kid()), "boy": (S1, kid("#4F7FB0")), "kid_hungry": hungry(),
    "granny_kid": pair((granny(), 1), (kid(), .68)), "granny_teen": pair((granny(stick=True), 1), (kid("#4F7FB0"), .9), step=66),
    "kids2": pair((kid(), .8), (kid("#6E9A55", girl=True), .8), step=58), "kids4": pair(*((kid(c, girl=i % 2 == 1), .8) for i, c in enumerate(KC)), step=58), "mom_kids": pair((holding(mom()), 1), (kid(), .66), (kid("#6E9A55", girl=True), .56)),
    "grannies": pair((granny(), 1), (granny(c="#4F7FB0"), 1), (granny(c="#C98A5E"), 1)), "dig": dig(), "gpotato": gpotato(),
    "eggs_many": eggs("many"), "eggs_few": eggs("few"), "shop": shop(), "ten": ten(), "dots3": dots(3), "jomon": (S1, jomon()), "pot": pot(), "near": village(False), "far": village(True), "tasuki": tasuki(), "lifeline": lifeline(),
    "orca_f": ("0 -14 208 112", orca(30)), "orca_m": ("0 -32 208 130", orca(48)), "orca_scar": ("0 -32 208 130", orca(48, True)), "orca_calf": calf_pair(), "salmon_half": salmon_half(), "lead": lead(), "fin": fin(),
    "grandpa": (S1, my.grandpa()), "chimp": ("-2 -4 64 100", chimp(True)), "chimp_y": ("-2 -4 64 100", chimp()), "aphid": ("-12 2 96 66", aphid()), "larva": ("0 10 116 54", larva()), "stuck": stuck(), "gall": gall(), "clones": clones(), "teach": teach(),
})
os_.MAPS = {}

# ---- 2026年12月30日の組み直しで足した大きな図 ----
import math
W3 = 'stroke="#fff" stroke-width="4"'
cor = lambda w, h: f'<path d="M0 0h1v1H0ZM{w-1} {h-1}h1v1h-1Z" fill="#fff" fill-opacity=".02"/>'
box = lambda w, h, s: (f"-3 -3 {w+6} {h+6}", cor(w, h) + s)
tip = lambda x, y, a, c="#fff", w=6: L("".join(f"M{x} {y}L{x-14*math.cos(a+d):.1f} {y-14*math.sin(a+d):.1f}" for d in (.6, -.6)), c, w)
AR = lambda x1, y1, x2, y2, c="#fff", w=6: L(f"M{x1} {y1}L{x2} {y2}", c, w) + tip(x2, y2, math.atan2(y2 - y1, x2 - x1), c, w)


def pie(x, y, r, p, c=YE):
    a = 2 * math.pi * p - math.pi / 2
    body = CI(x, y, r, c, "") if p >= 1 else CI(x, y, r, "#6C7280", "") + P(f"M{x} {y}V{y-r}A{r} {r} 0 {int(p>.5)} 1 {x+r*math.cos(a):.1f} {y+r*math.sin(a):.1f}Z", c, "")
    return body + CI(x, y, r, "none", W3)


def stages():
    s = L("M0 118H360", "#ffffff88", 5) + g(10, 48, kid("#E0A24A", girl=True), .62) + g(92, 10, holding(mom())) + g(196, 10, mom(c="#6E9A55")) + g(300, 10, granny())
    return box(364, 122, s + AR(54, 66, 78, 66) + AR(158, 66, 182, 66) + AR(262, 66, 286, 66))


def tv_remote():
    s = L("M60 4L84 28L112 4", "#C9CDD6", 5) + R(0, 26, 170, 104, "#4A5468", 10, W3) + R(12, 38, 126, 80, "#8FD0F2", 6, "") + sun_(75, 70) + P("M12 104Q50 84 90 100Q120 90 138 100V118H12Z", "#7DB56A", "") + CI(154, 54, 6, "#C9CDD6", "") + CI(154, 74, 6, "#C9CDD6", "") + L("M34 130V140M136 130V140", "#C9CDD6", 8)
    r = R(0, 0, 40, 104, "#3A3F4C", 9, W3) + CI(20, 16, 7, "#F0424E", "") + "".join(CI(10 + i % 3 * 10, 38 + i // 3 * 14, 3.6, "#C9CDD6", "") for i in range(12)) + L("M-4 60L12 54L22 68L44 58", "#fff", 4)
    return box(260, 146, s + g(212, 30, r) + L("M206 18L214 28M232 8V22M256 18L248 28", PK, 6))


def sun_(x, y):
    return CI(x, y, 14, YE, "")


def spread():
    """よく産む体が広まる。3世代の木"""
    n = lambda x, y, c, k: g(x - 25 * k, y, kid(c), k)
    s = L("M190 50L70 74M190 50V74M190 50L310 74", "#fff", 4) + "".join(L(f"M{x} 124L{x-36} 146M{x} 124V146M{x} 124L{x+36} 146", "#fff", 4) for x in (70, 190, 310))
    s += n(190, 0, YE, .5) + "".join(n(x, 74, YE, .48) for x in (70, 190, 310)) + "".join(n(x + d, 146, YE, .4) for x in (70, 190, 310) for d in (-36, 0, 36))
    return box(380, 190, s)


def hump():
    """大人が亡くなる年の山。72歳がいちばん高い"""
    pts = [(x, 150 - (118 * math.exp(-((x - 288) / 44) ** 2) + 84 * math.exp(-(x / 26) ** 2) + 9)) for x in range(0, 381, 4)]
    d = "M" + "L".join(f"{x} {y:.1f}" for x, y in pts)
    return box(384, 156, P(d + "L380 150L0 150Z", "#7FE0FF", 'opacity=".22"') + L(d, YE, 6) + L("M0 152H380", "#fff", 5) + L("M288 28V150", YE, 3))


def rel():
    """母がとる食べ物が多いほど子が育つ"""
    q = random.Random(2)
    s = L("M10 0V150H300", "#fff", 5) + L("M26 132L286 18", YE, 6)
    return box(304, 156, s + "".join(CI(30 + i * 16, 130 - i * 7 + q.uniform(-16, 16), 6, BL, "") for i in range(16)))


def busy():
    """赤ちゃんで手いっぱいの母と、おなかをすかせた上の子"""
    k = hungry()[1]
    s = L("M0 124H230", "#ffffff88", 5) + g(30, 0, holding(mom()), 1.18) + g(140, 38, k, .82) + T(200, 40, "ぐう", 22, PK) + L("M196 48L188 56", PK, 4)
    return box(236, 128, s)


def feed():
    s = L("M0 124H250", "#ffffff88", 5) + g(24, 4, granny(), 1.14) + g(176, 42, kid("#E0A24A"), .78) + L("M72 62L104 66", "#8E5FA8", 13) + potato(100, 46, 1.1) + AR(150, 62, 170, 62, YE)
    return box(250, 128, s)


def genetree():
    s = L("M170 52V74M170 118L104 140M170 118L236 140", "#fff", 5) + g(98, 0, granny(), .5) + pie(170, 27, 26, 1) + g(98, 72, kid("#E0A24A"), .46) + pie(170, 96, 22, .5) + pie(104, 164, 22, .25) + pie(236, 164, 22, .25) + g(52, 142, kid("#4F7FB0"), .42) + g(268, 142, kid("#6E9A55", girl=True), .42)
    return box(320, 192, s)


def bills():
    n = lambda w, t: R(0, 0, w, 62, "#CFE3C4", 4, 'stroke="#2B2B33" stroke-width="3"') + R(7, 7, w - 14, 48, "none", 2, 'stroke="#6E9A55" stroke-width="2.5"') + T(w / 2, 43, t, 32, "#33522B")
    s = g(0, 44, n(140, "1枚")) + R(156, 62, 28, 7, "#fff", 2, "") + R(156, 80, 28, 7, "#fff", 2, "") + g(204, 4, n(100, "半額")) + g(204, 84, n(100, "半額"))
    return box(308, 150, s)


def lever():
    """産む → 助ける の切りかえレバー"""
    s = R(20, 96, 260, 54, "#4A5468", 12, W3) + R(60, 112, 180, 14, "#23262F", 7, "") + L("M150 119L222 34", "#C9CDD6", 14) + CI(226, 28, 20, YE, W2) + L("M150 119L78 34", "#ffffff44", 10) + f'<path d="M96 20Q150 -10 196 14" stroke="{YE}" stroke-width="6" fill="none"/>' + tip(196, 14, .5, YE)
    return box(300, 156, s)


def register():
    s = P("M0 14Q70 -6 130 14Q190 -6 260 14V146Q190 128 130 148Q70 128 0 146Z", "#F6E8C6", 'stroke="#7A4B2C" stroke-width="5"') + L("M130 14V148", "#B8996A", 4)
    s += "".join(T(64, 50 + i * 34, t, 24, INK) for i, t in enumerate(("誕生", "結婚", "死")))
    return box(260, 152, s + L("M152 42Q196 34 240 42M152 62Q196 54 240 62M152 82Q196 74 240 82M152 102Q196 94 240 102M152 122Q196 114 216 118", "#8C7650", 4))


def steps():
    """長く生きた分だけ孫が増える階段"""
    s = ""
    for i in range(4):
        x, h = i * 92, 26 + i * 34
        s += R(x, 176 - h, 90, h, (YE if i else "#C9CDD6"), 3, "")
        for j in range(i * 2):
            s += g(x + 6 + j * (78 / max(1, i * 2)), 176 - h - 36, kid(KC_[j % 4], girl=j % 2 == 1), .33)
        s += T(x + 45, 168, ("50歳", "60歳", "70歳", "80歳")[i], 22, INK)
    return box(366, 180, s)


KC_ = ("#E0A24A", "#6E9A55", "#4F7FB0", "#C65B6E")


def fade75():
    s = '<defs><linearGradient id="f75"><stop offset="0" stop-color="#FFE45C"/><stop offset=".62" stop-color="#FFE45C"/><stop offset=".82" stop-color="#FFE45C" stop-opacity=".25"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></linearGradient></defs>'
    return box(380, 118, s + f'<rect x="0" y="62" width="380" height="40" fill="url(#f75)"/>' + L("M0 110H380M262 50V116", "#fff", 5) + g(30, 0, granny(), .55) + g(74, 18, kid(), .4) + g(330, 0, granny(stick=True), .55))


def helped():
    s = L("M0 124H200", "#ffffff88", 5) + g(20, 6, mom(c="#6E9A55"), 1.12) + g(94, 10, granny(stick=True), 1.1) + L("M64 64L98 68", SKIN, 9)
    return box(200, 128, s)


def fight():
    """1つの鍋を2人の母が引っぱる"""
    s = g(114, 44, pot()[1], .9) + g(20, 14, holding(mom(c="#6E9A55")), 1.1) + g(282, 14, holding(granny()), 1.1)
    return box(364, 134, s + L("M74 78H112M286 78H250", SKIN, 10) + L("M96 10L108 26M182 0V18M268 10L256 26", PK, 7))


def orcafam():
    s = g(90, 20, orca(30), 1.15) + g(0, 116, orca(48), 1) + g(214, 118, orca(30), .9)
    return box(410, 220, s)


def share():
    s = g(0, 40, orca(30), .95) + g(198, 70, salmon_half()[1], .34) + AR(214, 118, 262, 118, YE)
    return box(480, 170, s + g(276, 46, orca(48), .95))


def pods():
    """自分の群れとよその群れ"""
    c = lambda x, col: f'<ellipse cx="{x}" cy="86" rx="104" ry="84" fill="#1D3E66" opacity=".75"/><ellipse cx="{x}" cy="86" rx="104" ry="84" fill="none" stroke="{col}" stroke-width="5"/>'
    s = c(106, "#fff") + c(330, "#fff")
    s += g(30, 24, orca(30), .52) + g(96, 60, orca(30), .46) + g(112, 108, orca(30), .3) + CI(142, 124, 32, "none", f'stroke="{PK}" stroke-width="5"')
    s += g(262, 24, orca(30), .52) + g(326, 60, orca(30), .46) + g(296, 112, orca(30), .3) + CI(326, 128, 32, "none", f'stroke="{YE}" stroke-width="5"')
    return box(436, 174, s)


def seapot():
    s = P("M0 40Q20 28 40 40T80 40T120 40T160 40T200 40T240 40T280 40T320 40T360 40T400 40V210H0Z", "#1D5E8F", 'opacity=".85"') + L("M0 40Q20 28 40 40T80 40T120 40T160 40T200 40T240 40T280 40T320 40T360 40T400 40", "#fff", 5)
    s += g(134, 80, pot()[1], .92) + g(2, 66, orca(30), .62) + f'<g transform="translate(398 66) scale(-.62 .62)">{orca(30)}</g>'
    return box(400, 212, s)


def five():
    w = lambda c, t: P("M0 30Q20 0 70 4Q120 6 150 30L176 14L170 34L180 50L148 40Q110 58 50 54Q8 52 0 30Z", c, W2) + CI(24, 26, 3, INK if c != "#23262F" else "#fff", "") + t
    b = ("#23262F", "#F3F5F8", "#C9CDD6", "#7D8AA0", "#5C6B80")
    s = g(0, 0, orca(30), .8) + g(200, 14, w("#F3F5F8", ""), .92) + g(0, 100, w("#C9CDD6", L("M0 30L-50 20", "#fff", 6)), .8) + g(170, 100, w("#7D8AA0", ""), .8) + g(90, 162, w("#5C6B80", ""), .8)
    return ("-44 -14 424 224", s)


def cycle():
    """おばあさん → 孫が多く残る → 長生きが増える → くり返し"""
    s = g(10, 58, granny(), .86) + "".join(g(150 + i * 32, 0, kid(KC_[i], girl=i % 2 == 1), .5) for i in range(3)) + "".join(g(290 + i * 36, 62, granny(c=c), .76) for i, c in enumerate(("#8E5FA8", "#4F7FB0", "#C98A5E")))
    a = lambda d, x, y, t: f'<path d="{d}" stroke="{YE}" stroke-width="7" fill="none" stroke-linecap="round"/>' + tip(x, y, t, YE, 7)
    return box(404, 214, s + a("M62 54Q90 18 136 18", 136, 18, 0) + a("M262 18Q312 20 330 50", 330, 50, 1.1) + a("M326 158Q190 236 62 160", 62, 160, math.pi + .55))


def leave():
    s = "".join(P(f"M{x} 40Q{x+4} -6 {x+34} 2Q{x+64} -4 {x+66} 40Q{x+58} 66 {x+34} 62Q{x+8} 66 {x} 40Z", c, "") + R(x + 26, 56, 14, 66, WOOD, 0, "") for x, c in ((0, "#4E7F45"), (60, "#5E9550"), (296, "#4E7F45"), (350, "#5E9550")))
    return box(416, 146, L("M0 140H416", "#ffffff88", 5) + s + g(40, 46, chimp(True), .96) + g(224, 52, chimp(), .9) + AR(124, 96, 206, 96, "#fff", 7) + AR(286, 96, 326, 96, "#fff", 7))


def gallin():
    """こぶの中。敵の幼虫が入ってきた"""
    s = P("M20 110Q-10 30 80 10Q190 -14 246 50Q286 120 220 166Q120 204 52 166Q26 146 20 110Z", "#8A7238", W3) + P("M40 108Q18 46 92 30Q182 12 226 62Q258 116 204 148Q120 180 68 150Q46 136 40 108Z", "#4A3B1E", "") + P("M232 84L286 74V118L236 116Z", "#4A3B1E", "")
    s += "".join(g(x, y, aphid(), .56) for x, y in ((56, 60), (110, 34), (70, 108), (126, 118), (118, 74))) + g(196, 66, larva(), .9)
    return box(330, 190, s)


def scale():
    """天びん。助けるほうが重い"""
    s = L("M190 10V178M130 180H250", "#C9CDD6", 10) + L("M60 26L320 66", "#C9CDD6", 9) + CI(190, 46, 9, YE, "") + L("M60 26L22 100M60 26L98 100M320 66L272 140M320 66L368 140", "#fff", 3)
    s += P("M10 100H110Q100 122 60 122Q20 122 10 100Z", "#8D94A1", W2) + P("M260 140H380Q370 164 320 164Q270 164 260 140Z", "#8D94A1", W2)
    return box(384, 186, s + g(42, 58, baby(), .9) + g(280, 72, granny(), .64) + g(318, 82, kid(), .54) + g(344, 88, kid("#4F7FB0"), .48))


def longlife():
    """産む時間のあとに足された長い時間"""
    s = R(0, 70, 150, 50, BL, 0, W2) + R(162, 70, 208, 50, YE, 0, W2) + T(75, 104, "産む", 30, INK) + T(266, 104, "助ける", 30, INK)
    return box(372, 124, s + g(48, 0, holding(mom()), .62) + g(222, 0, granny(), .62) + g(262, 22, kid(), .42) + g(290, 26, kid("#6E9A55", girl=True), .38))


F.update({n: globals()[n]() for n in "stages tv_remote spread hump rel busy feed genetree bills lever register steps fade75 helped fight orcafam share pods seapot five cycle leave gallin scale longlife".split()})
F.update({"aphid_goo": ("-12 2 96 66", aphid(goo=True))})
if __name__ == "__main__":
    os_.main()
