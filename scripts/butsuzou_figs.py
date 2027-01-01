"""No.130「なぜ最初の仏教には仏像がなかったのか」の自作の絵。
PYTHONPATH=. python scripts/butsuzou_figs.py scripts/naze_butsuzou_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。人は顔だけ。名前は区切り表の文字と矢印で付ける。
同じ場所で入れかわる絵(uma1〜3・heya0/1・ueru0〜2・seki0/1・me0〜2・map_a/b)は、まわりの枠を同じ大きさにそろえてある"""
import functools
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("heikei", Path(__file__).with_name("heikei_b_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK, K, LL = n.os_, n.INK, n.K, n.LL
BL, YE, PK = "#7FD4F5", "#FFE45C", "#FF8082"
SAND, SAND2, SAND3 = "#E2B77F", "#C98F55", "#F3D6A6"
STONE, STONE2, STONE3 = "#C9C3B8", "#A9A196", "#E4DFD5"
HADA, GOLD, GR, GR2, WOOD, WOOD2 = "#FFE3C8", "#E9B949", "#6FB36A", "#4E8F55", "#8A5A36", "#6B4430"
V = {}


def P(d, c, e=K):
    return f'<path d="{d}" fill="{c}" {e}/>'


def C(x, y, r, c, e=K, ry=None):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{c}" {e}/>'


def R(x, y, w, h, c, r=4, e=K):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'


def L(d, c=INK, w=4):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def g(x, y, s, k=1.0, rot=0, flip=False):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-k if flip else k} {k})">{s}</g>'


def panel(w, h, inner, bg, i=[0]):
    """角の丸い1枚の場面"""
    i[0] += 1
    return (f"0 0 {w} {h}", f'<defs><clipPath id="c{i[0]}"><rect x="3" y="3" width="{w-6}" height="{h-6}" rx="16"/></clipPath></defs><g clip-path="url(#c{i[0]})"><rect width="{w}" height="{h}" fill="{bg}"/>{inner}</g><rect x="3" y="3" width="{w-6}" height="{h-6}" rx="16" fill="none" {K}/>')


# ---- 部品 ----
def foot(c=STONE3, wheel="#A9743A", k=1.0, left=False):
    """足の裏(70×170くらい。つま先が上)"""
    s = P("M12 52Q6 96 16 128Q20 160 38 160Q58 160 58 128Q56 104 62 82Q66 60 58 46Q36 34 12 52Z", c)
    for x, y, r in ((18, 32, 9), (33, 23, 9), (46, 22, 8.5), (57, 27, 8), (67, 36, 7)):
        s += C(x, y, r, c, ry=r * 1.35)
    s += C(37, 84, 17, "none", f'stroke="{wheel}" stroke-width="4"') + C(37, 84, 5, wheel, "")
    s += "".join(f'<path d="M37 84L37 68" stroke="{wheel}" stroke-width="3" transform="rotate({a} 37 84)"/>' for a in range(0, 360, 45))
    return g(0, 0, g(74, 0, s, 1, 0, True) if left else s, k)


def feet(x, y, k=1.0, c=STONE3, wheel="#A9743A"):
    """足あと1組。幅160×高さ170"""
    return g(x, y, foot(c, wheel, 1, True) + g(82, 0, foot(c, wheel)), k)


def bud(x, y, k=1.0, c=GOLD, c2="#F7D77E", halo=True):
    """すわった仏像 200×230。(x,y)は左上"""
    s = (C(100, 74, 70, "#FFF1B8") if halo else "")
    s += P("M14 214Q8 184 50 172L150 172Q192 184 186 214Z", c) + P("M52 180Q44 116 82 108H118Q156 116 148 180Z", c2)
    s += L("M86 110Q96 150 146 160M64 124Q70 160 100 178", "#B98522", 4)
    s += P("M70 178Q100 160 130 178Q132 194 100 196Q68 194 70 178Z", c2) + L("M30 206Q66 184 100 206Q134 184 170 206", INK, 4)
    s += C(70, 72, 7, c2, ry=15) + C(130, 72, 7, c2, ry=15) + C(100, 66, 31, c2, ry=35)
    s += P("M68 60Q68 26 86 24Q86 8 100 8Q114 8 114 24Q132 26 132 60Q118 42 100 42Q82 42 68 60Z", "#4A4F63")
    s += L("M80 68Q87 74 94 68M106 68Q113 74 120 68M92 86Q100 92 108 86", INK, 3.6) + C(100, 53, 3.2, "#fff", "")
    return g(x, y, s, k)


def leafs(x, y, k=1.0, big=True):
    """菩提樹。(x,y)は幹の根元。高さ 210"""
    s = P("M-16 0Q-8 -50 -12 -100H12Q8 -50 18 0Z", WOOD) + L("M0 -84Q-26 -106 -44 -112M0 -90Q28 -108 42 -116", WOOD2, 8)
    for a, b, r in ((-62, -124, 38), (60, -126, 38), (-32, -164, 42), (34, -166, 42), (0, -126, 42)):
        s += C(a, b, r, GR)
    s += C(0, -132, 60, GR, "") + C(-36, -140, 34, GR, "") + C(36, -142, 34, GR, "")
    for a, b in ((-58, -128), (-26, -168), (6, -146), (40, -170), (62, -130), (-14, -118), (28, -120)):
        s += P(f"M{a} {b-10}Q{a+13} {b-4} {a} {b+14}Q{a-13} {b-4} {a} {b-10}Z", "#9AD08C", "")
    return g(x, y, s, k)


def hana(x, y, k=1.0, c=PK):
    return g(x, y, "".join(C(0, -9, 6.5, c, f'stroke="{INK}" stroke-width="2.5" transform="rotate({a})"') for a in range(0, 360, 72)) + C(0, 0, 5, YE, f'stroke="{INK}" stroke-width="2"'), k)


def hito(x, y, k=1.0, kami="mage", c="#33333F", cr=False, me=True):
    """顔だけの人。mage=まげの男の人、kata=短い髪、naga=髪の長い人、bo=お坊さん、o=王冠"""
    s = ""
    if kami == "naga":
        s += P("M-44 44Q-56 -46 0 -46T44 44Z", c)
    if kami == "mage":
        s += C(0, -46, 15, c)
    s += C(0, 4, 38, HADA, ry=40)
    if kami != "bo":
        s += P("M-38 0Q-40 -40 0 -40T38 0Q24 -18 0 -20T-38 0Z", c)
    if kami == "kan":
        s += P("M-30 -26Q-32 -50 -16 -50H16Q32 -50 30 -26Q0 -36 -30 -26Z", "#22252E") + P("M-10 -48V-78H12V-48Z", "#22252E")
    if cr or kami == "o":
        s += P("M-34 -22L-40 -60L-18 -42L0 -66L18 -42L40 -60L34 -22Q0 -34 -34 -22Z", YE)
    s += (C(-14, 4, 4.5, INK, "") + C(14, 4, 4.5, INK, "") if me else L("M-20 4q6 6 12 0M8 4q6 6 12 0", INK, 4)) + L("M-9 20q9 8 18 0")
    s += C(-24, 16, 6, "#FFB7A8", "", 4) + C(24, 16, 6, "#FFB7A8", "", 4)
    return g(x, y, s, k)


def uma(x, y, k=1.0, c=SAND3, flip=False):
    """右へ歩く馬。220×190。背中は (100,62)"""
    d = ("M52 78Q36 66 26 84Q16 108 22 138Q34 122 38 104Q40 118 46 124L40 150L44 184H58L62 150L76 126Q104 138 130 128L132 156L128 184H142L150 150L154 122"
         "Q164 104 166 82L184 76Q196 82 206 74Q214 64 206 54L188 26L184 10L176 20Q156 24 146 46Q136 62 118 64Q84 58 52 78Z")
    s = P("M64 120L82 148L74 182H88L98 146L92 124ZM146 120L170 142L160 170L174 176L188 138L160 112Z", "#DDB27A") + P(d, c)
    s += P("M176 20Q154 20 142 44Q134 60 124 66Q140 72 152 58Q160 40 178 30Z", "#B0763F") + C(188, 42, 3.8, INK, "") + L("M198 66q5 0 8 -4", INK, 3)
    s += P("M84 62Q102 56 122 64L126 98Q104 104 84 96Z", PK) + L("M88 88Q104 94 123 90", YE, 5) + L("M206 62L190 52L176 24M192 54L152 70", "#7A4B2A", 4)
    return g(x, y, s, k, 0, flip)


def kasa(x, y, k=1.0):
    """日傘。(x,y)は柄の下の端。高さ 150"""
    s = LL("M0 0V-118", WOOD, 5) + P("M-62 -100Q-56 -146 0 -152Q56 -146 62 -100Q46 -110 31 -100Q16 -110 0 -100Q-16 -110 -31 -100Q-46 -110 -62 -100Z", "#fff") + L("M0 -150Q-26 -130 -31 -102M0 -150Q26 -130 31 -102", INK, 3) + C(0, -156, 6, YE)
    return g(x, y, s, k)


def zou(x, y, k, hiza=False, flip=False):
    """象(200×130)。hiza=前足のひざをつく"""
    leg = P("M20 96H46V132H20ZM56 96H80V132H56Z", "#8893A8") + (P("M98 92H126V112Q150 112 156 122V132H110Q98 128 98 110ZM128 88H150V108L170 118V130H138Q126 122 128 104Z", "#8893A8") if hiza else P("M98 92H122V132H98ZM130 92H154V132H130Z", "#8893A8"))
    s = leg + P("M14 104V62Q14 14 74 12H146Q166 20 160 70Q156 100 140 104Z", "#9AA3B5") + C(152, 46, 36, "#9AA3B5")
    s += LL("M180 54Q192 84 184 112Q184 122 198 120", "#9AA3B5", 14) + C(150, 58, 30, "#9AA3B5", "")
    s += C(126, 50, 25, "#BCC4D3", ry=31) + C(164, 40, 4.5, INK, "") + P("M166 64Q176 84 196 80Q184 76 180 62Z", "#fff") + L("M14 62Q4 76 6 92")
    return g(x, y, s, k, 0, flip)


def hachi(x, y, k=1.0):
    return g(x, y, P("M8 30Q10 96 60 100H100Q150 96 152 30Z", "#4F7F86") + C(80, 30, 72, "#2E4F57", ry=16) + C(80, 27, 72, "none", ry=16) + L("M26 58Q34 80 54 86", "#A8D4D6", 6), k)


# ---- 城を出る場面: 砂岩の1枚の浮彫 ----
def relief(body):
    s = R(0, 0, 820, 24, SAND2, 0, "") + R(0, 306, 820, 40, SAND2, 0) + "".join(C(x, 13, 6, SAND3, "") for x in range(24, 820, 34))
    s += P("M14 306V120H92V306Z", SAND2) + "".join(P(f"M{x} 120V100H{x+18}V120Z", SAND2) for x in (14, 44, 74)) + P("M34 306V216Q54 188 74 216V306Z", "#8C5B30")
    return panel(820, 346, s + body, SAND)


V["uma1"] = relief(kasa(240, 176, .96) + uma(140, 120) + hito(412, 272, .72, "mage") + hito(486, 272, .72, "mage") + hito(560, 272, .72, "mage") + leafs(716, 308, .86))
V["uma2"] = relief(g(100, 150, uma(0, 0, .72)) + g(262, 150, uma(0, 0, .72)) + g(424, 150, uma(0, 0, .72)) + kasa(172, 192, .74) + kasa(334, 192, .74) + kasa(496, 192, .74) + R(634, 186, 120, 116, STONE, 10) + feet(646, 194, .6) + hito(784, 280, .5, "mage", me=False))
V["uma3"] = relief(uma(360, 120, 1, flip=True) + hito(560, 274, .72, "mage", me=False) + R(634, 186, 120, 116, STONE, 10) + feet(646, 194, .6) + kasa(694, 180, .84))

# ---- オープニングと1〜2章 ----
V["nomi"] = ("0 0 250 230", P("M70 206Q62 120 92 104H148Q176 120 168 206Z", STONE) + R(50, 204, 140, 22, STONE2) + L("M92 122Q118 160 166 158", STONE2, 6) + C(120, 62, 34, STONE, ry=38) + P("M84 56Q84 18 120 18T156 56Q138 40 120 40T84 56Z", STONE2) + C(108, 64, 4, INK, "") + C(132, 64, 4, INK, "") + L("M108 82q12 8 24 0")
             + g(196, 120, P("M-34 -8H8L20 0L8 8H-34Z", "#8FA0B5"), 1, 180) + g(226, 128, R(-16, -26, 32, 48, WOOD2, 6) + R(-6, 20, 12, 70, WOOD), 1, 0))
V["fuda"] = ("0 0 250 230", R(114, 120, 22, 106, WOOD) + R(20, 14, 210, 120, "#F4E3C0", 8) + g(74, 26, bud(0, 0, .44, halo=False)) + L("M78 32L172 124M172 32L78 124", "#D9483B", 10) + C(34, 28, 4, INK, "") + C(216, 28, 4, INK, ""))
V["seat"] = panel(250, 230, R(0, 190, 250, 40, "#C9A45C", 0) + leafs(125, 192, .86) + R(70, 168, 110, 30, STONE) + R(82, 156, 86, 14, PK, 6), "#BFE6F5")
V["kawa"] = panel(250, 230, "".join(L(f"M{x-20} {y}q15 -14 30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0", "#CDEFFC", 6) for x, y in ((-10, 34), (-30, 66), (-10, 166), (-30, 198))) + P("M0 96H250V136H0Z", SAND3) + L("M50 96V136M110 96V136M170 96V136M226 96V136", SAND2, 4), "#4FA3CF")
V["hashigo"] = panel(250, 230, P("M0 0H250V44Q228 62 204 46Q180 66 154 46Q128 66 100 46Q74 66 48 46Q22 62 0 44Z", "#fff") + R(0, 204, 250, 26, "#C9A45C", 0) + LL("M78 50V206M172 50V206", "#E0B070", 9) + "".join(LL(f"M78 {y}H172", "#E0B070", 9) for y in (66, 96, 126, 156, 186)) + g(114, 22, foot(k=.3)) + g(114, 142, foot(k=.3)), "#9CCBE8")
V["sole"] = ("0 0 190 190", g(2, 4, feet(0, 0, 1.12, HADA, "#D9483B")))
V["rinne"] = ("0 0 300 300", "".join(g(150, 150, L("M-42 -102A110 110 0 0 1 42 -102", "#fff", 9) + P("M34 -122L66 -94L26 -82Z", "#fff", ""), 1, a) for a in (45, 135, 225, 315))
               + n.kao(150, 46, "aka", .72) + n.kao(256, 150, "ko", .72) + n.kao(150, 254, "haha", .72) + n.kao(46, 150, "jiji", .72))
V["honoo"] = ("0 0 170 230", R(50, 110, 70, 96, "#FFF6E0", 6) + P("M50 112Q62 140 70 122Q84 150 96 120Q108 136 120 112Z", "#F3DDB0") + R(28, 204, 114, 22, GOLD, 8) + L("M85 110V92", INK, 6) + LL("M85 78Q62 62 84 44T82 8", "#D5DAE4", 6))
V["zo"] = ("-4 -4 208 226", bud(0, 0))
V["stone"] = ("0 0 230 220", P("M16 40Q18 12 48 12H184Q212 12 214 42L220 184Q218 208 190 208H42Q12 208 10 182Z", STONE) + P("M10 176Q60 190 120 184T220 178L220 184Q218 208 190 208H42Q12 208 10 182Z", STONE2, "") + feet(36, 18, .98))


def hon(x, y, c, w=150):
    return R(x, y, w, 20, "#F6E8C6", 3) + R(x, y - 3, w, 7, c, 3) + R(x, y + 17, w, 7, c, 3) + R(x + w * .28, y - 3, 7, 27, GOLD, 1, "") + R(x + w * .68, y - 3, 7, 27, GOLD, 1, "")


V["okyo"] = ("0 0 440 300", "".join(hon(10 + (i * 7) % 18, 272 - i * 27, c, 130) for i, c in enumerate(["#8C4B3A", "#3F6C8C", "#8C4B3A", "#55795A", "#8C4B3A", "#3F6C8C", "#8C4B3A", "#55795A", "#3F6C8C"]))
             + "".join(hon(156 + (i * 11) % 16, 272 - i * 27, c, 130) for i, c in enumerate(["#55795A", "#8C4B3A", "#3F6C8C", "#8C4B3A", YE, "#3F6C8C", "#8C4B3A"]))
             + "".join(hon(300 + (i * 5) % 12, 272 - i * 27, c, 126) for i, c in enumerate(["#3F6C8C", "#55795A", "#8C4B3A", "#3F6C8C", "#55795A"]))
             + C(240, 172, 46, "none", f'stroke="{INK}" stroke-width="18"') + C(240, 172, 46, "#BFE6F5", 'fill-opacity=".25" stroke="#fff" stroke-width="10"') + LL("M274 206L322 254", WOOD, 14))


# ---- 3章 ----
def heya(front):
    s = R(0, 280, 640, 66, "#C9A45C", 0) + leafs(66, 286, .9) + leafs(584, 286, .9)
    s += P("M132 284V110H508V284Z", "#E8CFA4") + P("M104 116L320 24L536 116Z", "#B5583C") + L("M150 102H490M206 78H434M262 54H378", "#8C3F29", 4)
    s += P("M248 284V172Q320 120 392 172V284Z", "#4A3527") + R(276, 242, 88, 22, WOOD) + R(284, 230, 72, 14, PK, 6)
    return panel(640, 346, s + front, "#BFE6F5")


V["heya0"] = heya(hito(176, 262, .62, "naga") + hana(216, 268, 1.1) + hito(464, 262, .62, "mage") + hana(424, 268, 1.1, "#F2923A"))
V["heya1"] = heya("".join(hana(x, y, 1.25, c) for x, y, c in ((230, 296, PK), (262, 302, "#F2923A"), (294, 294, "#fff"), (326, 304, PK), (358, 295, "#C58BE0"), (392, 302, "#F2923A"), (246, 322, "#C58BE0"), (280, 326, PK), (314, 328, "#F2923A"), (348, 326, "#fff"), (380, 324, PK), (410, 322, "#C58BE0"), (212, 318, "#fff"))) + hito(78, 292, .56, "naga", me=False) + hito(562, 292, .56, "mage", me=False))
V["hako"] = ("0 0 180 210", P("M30 190Q20 110 90 104Q160 110 150 190Z", GOLD) + R(16, 186, 148, 20, GOLD, 6) + P("M40 108Q44 62 90 58Q136 62 140 108Z", "#F7D77E") + R(28, 102, 124, 14, GOLD, 6) + P("M80 58L90 22L100 58Z", GOLD) + C(90, 18, 9, YE) + "".join(C(x, 148, 9, c) for x, c in ((58, BL), (90, PK), (122, BL))))
V["ki"] = ("0 0 210 220", R(38, 196, 134, 20, STONE, 6) + leafs(105, 198, .94))


def mon(body, night=False):
    s = (C(300, 54, 26, "#FFF1B8", "") if night else "") + R(0, 276, 640, 70, "#4B6B52" if night else "#C9A45C", 0)
    s += "".join(R(x, 124, 28, 156, SAND) for x in (388, 568)) + R(366, 124, 252, 22, SAND2) + R(376, 92, 232, 20, SAND2) + C(492, 78, 14, GOLD) + R(0, 228, 0, 0, SAND)
    return panel(640, 346, s + body, "#27375E" if night else "#BFE6F5")


mi = lambda x, y, k=1: g(x, y, C(0, 0, 13, "#B05A7E") + L("M0 -13Q4 -22 12 -22", GR2, 5), k)
V["ueru0"] = mon(leafs(96, 284, 1.1) + mi(60, 196) + mi(130, 186) + L("M176 206Q250 116 320 236", YE, 7) + P("M308 226L324 254L336 222Z", YE, "") + P("M290 286Q322 264 356 286Z", WOOD2) + mi(322, 268, .9))
V["ueru1"] = mon(leafs(96, 284, 1.1) + leafs(300, 290, 1.36))
V["ueru2"] = mon(leafs(96, 284, 1.1) + leafs(300, 290, 1.36) + R(236, 280, 128, 24, STONE) + R(250, 268, 100, 14, PK, 6) + C(300, 266, 84, "#FFF1B8", 'fill-opacity=".45"', 70), True)


def stupa(x, y, k=1.0, c=STONE3):
    return g(x, y, R(-44, -8, 88, 12, STONE2) + P("M-38 -8Q-38 -60 0 -60T38 -8Z", c) + R(-9, -72, 18, 13, STONE) + LL("M0 -72V-88", WOOD, 3) + P("M-14 -84Q0 -96 14 -84Z", YE), k)


import math
V["wakeru"] = ("0 0 340 320", "".join(LL(f"M{170+52*math.cos(a):.0f} {166+46*math.sin(a):.0f}L{170+84*math.cos(a):.0f} {166+80*math.sin(a):.0f}", BL, 5) for a in [math.pi * i / 4 + .39 for i in range(8)])
               + "".join(stupa(170 + 126 * math.cos(a), 196 + 118 * math.sin(a), .74) for a in [math.pi * i / 4 + .39 for i in range(8)]) + g(132, 122, V["hako"][1], .42))


for k_, c_ in (("maru", BL), ("maruw", "#fff")):
    V[k_] = ("0 0 100 100", C(50, 50, 36, "none", f'stroke="{INK}" stroke-width="24"') + C(50, 50, 36, "none", f'stroke="{c_}" stroke-width="15"'))
for k_, c_ in (("batsu", PK), ("batsuw", "#fff")):
    V[k_] = ("0 0 100 100", LL("M18 18L82 82M82 18L18 82", c_, 16))


# ---- 4章 ----
def sweater(c, c2, kira=False, k2=""):
    s = P("M62 42Q100 62 138 42L176 62L194 160L164 168L150 110V196H50V110L36 168L6 160L24 62Z", c) + P("M62 42Q100 62 138 42L132 32Q100 48 68 32Z", c2) + R(50, 186, 100, 16, c2) + LL("M31 162L11 157M169 162L189 157", c2, 9)
    s += L("M66 96L82 82L100 96L118 82L134 96M66 126L82 112L100 126L118 112L134 126", c2, 6)
    if kira:
        s += "".join(P(f"M{x} {y-r}L{x+r*.28} {y-r*.28}L{x+r} {y}L{x+r*.28} {y+r*.28}L{x} {y+r}L{x-r*.28} {y+r*.28}L{x-r} {y}L{x-r*.28} {y-r*.28}Z", "#fff", f'stroke="{INK}" stroke-width="2.5"') for x, y, r in ((30, 30, 18), (178, 34, 14), (100, 156, 15)))
    return ("0 8 200 200", s)


V["sweater"] = sweater("#3E7CB1", "#A9D3EE")
V["sweater2"] = sweater("#8DB9DA", "#E4F3FC", True)
V["sweater_k"] = sweater("#6B6F7C", "#A5A9B5")
V["isu"] = ("0 0 170 210", LL("M30 196Q86 214 140 196", WOOD, 9) + LL("M44 130L38 198M122 130L130 198", WOOD, 9) + P("M32 18Q84 4 128 18L122 120H42Z", "#B98A5B") + L("M58 20L62 118M84 14V118M108 18L102 118", WOOD2, 5) + P("M28 118H140Q150 132 138 142H32Q20 132 28 118Z", "#8C3F3F") + LL("M28 84H10V122M134 84H156V122", WOOD, 8))
V["te"] = ("0 0 560 250", C(450, 126, 92, "#DDF5FF", 'fill-opacity=".55"') + R(442, 30, 30, 192, "#4A3527", 8) + C(450, 126, 52, "#F4F0E4") + C(450, 126, 52, "none", f'stroke="{GOLD}" stroke-width="9"') + C(450, 126, 57, "none") + L("M450 126V92M450 126L472 138", INK, 6)
           + P("M0 82L96 76Q150 62 196 78L300 92Q322 98 318 112Q312 124 292 120L232 116Q284 130 300 142Q306 156 290 160Q270 160 232 146Q262 160 262 174Q256 186 240 180L176 156Q140 184 96 176L0 180Z", HADA) + R(-4, 74, 62, 112, "#3E7CB1", 6)
           + "".join(C(x, y, r, BL) for x, y, r in ((336, 96, 8), (358, 118, 10), (338, 142, 7), (384, 100, 9), (378, 146, 8))))


def tokei(old):
    s = R(66, 2, 48, 226, "#5A3B28" if old else "#33384A", 10) + C(90, 115, 64, "#C9A24A" if old else "#DDE2EA") + C(90, 115, 50, "#EFE2BF" if old else "#fff") + "".join(f'<path d="M90 70V80" stroke="{INK}" stroke-width="5" transform="rotate({a} 90 115)"/>' for a in range(0, 360, 30)) + L("M90 115V84M90 115L112 126", INK, 7) + C(90, 115, 6, INK, "") + R(152, 106, 14, 18, "#C9A24A" if old else "#DDE2EA")
    if old:
        s += L("M60 92L78 104L72 118L88 136", "#8A7546", 4) + L("M112 82L124 96M78 20L100 30M76 200L96 190M104 206L82 214", "#C4A58A", 4)
    return ("0 0 180 230", s)


V["tokei0"], V["tokei1"] = tokei(True), tokei(False)

# ---- 5章 ----
V["nobiru"] = ("0 0 520 240", P("M10 54Q12 20 50 20H196Q226 20 228 54L232 190Q230 222 196 222H46Q14 222 8 190Z", STONE) + P("M290 54Q292 20 330 20H476Q506 20 508 54L512 190Q510 222 476 222H326Q294 222 288 190Z", STONE)
               + f'<g transform="translate(46 28) scale(.9 1.1)">{feet(0, 0)}</g>' + f'<g transform="translate(328 78) scale(.9 .56)">{feet(0, 0)}</g>' + LL("M262 40V206M248 58L262 38L276 58", YE, 6) + LL("M276 0", YE, 6))
V["hachi"] = ("0 4 160 100", hachi(0, 0))
V["zou1"] = ("0 -52 210 190", zou(0, 0, 1, True) + R(46, 3, 72, 13, PK, 5) + hachi(42, -48, .5))
V["zou8"] = ("0 0 650 210", "".join(zou(205 + (i % 4) * 96 + (40 if i < 4 else 0), 24 if i < 4 else 98, .56) for i in range(8)) + LL("M152 128H212", WOOD, 5) + R(18, 112, 140, 22, WOOD) + C(50, 152, 28, "#C48A55") + C(126, 152, 28, "#C48A55") + "".join(L(f"M{x} 126V178M{x-26} 152H{x+26}", WOOD2, 5) for x in (50, 126)) + hachi(38, 32, .78))
V["gap"] = ("0 0 620 330", L("M44 12V300H600", "#fff", 7) + LL("M52 262Q240 250 352 170T576 34", YE, 10) + LL("M52 268H576", BL, 10) + "".join(g(x, y, V["ki"][1], .22) for x, y in ()) + LL("M576 62V246M562 82L576 60L590 82M562 226L576 248L590 226", PK, 6)
            + "".join(hito(x, y, .34, h) for x, y, h in ((120, 218, "mage"), (222, 196, "naga"), (262, 176, "bo"), (338, 128, "mage"), (372, 104, "naga"), (406, 84, "kata"), (446, 52, "bo"), (482, 30, "mage"))))


# ---- 6〜8章 ----
V["zos"] = ("0 0 470 250", "".join(g(x, y, R(0, 92, 96, 20, "#B98A5B") + P("M-8 20L48 -14L104 20Z", "#B5583C") + LL("M6 22V92M90 22V92", "#E8CFA4", 7) + bud(17, 22, .32), 1) for x, y in ((14, 20), (130, 20), (246, 20), (362, 20), (72, 138), (188, 138), (304, 138))))


def seki(body):
    return panel(640, 346, R(0, 270, 640, 76, "#B98A5B", 0) + R(0, 0, 640, 30, "#B5583C", 0) + "".join(R(x, 30, 26, 246, "#D9A25E") for x in (20, 596)) + P("M78 30Q96 120 52 200V30ZM562 30Q544 120 588 200V30Z", PK) + body, "#F3DDB0")


dai = lambda x: R(x, 236, 190, 46, WOOD) + R(x + 16, 222, 158, 18, PK, 8)
WD, WD2 = "#C98F55", "#E3B37C"
V["seki0"] = seki(dai(230) + bud(240, 20, .96, WD, WD2, halo=False) + hito(140, 262, .8, "o") + hana(190, 288, 1.2) + hito(520, 268, .62, "mage") + hana(478, 288, 1.2, "#F2923A"))
stand = P("M30 250Q20 150 62 108H118Q160 150 150 250Z", WD2) + L("M70 110Q84 190 146 200M52 130Q60 220 96 250", "#A9713C", 4) + P("M66 250H84V262H62ZM98 250H116L120 262H98Z", WD2)
atama = "".join((C(60, 72, 7, "{c}", ry=15), C(120, 72, 7, "{c}", ry=15), C(90, 66, 31, "{c}", ry=35), P("M58 60Q58 26 76 24Q76 8 90 8Q104 8 104 24Q122 26 122 60Q108 42 90 42Q72 42 58 60Z", "#4A4F63"), L("M70 68Q77 74 84 68M96 68Q103 74 110 68M82 86Q90 92 98 86", INK, 3.6)))
V["seki1"] = seki(dai(96) + g(268, 60, stand + LL("M58 130Q86 160 96 130M122 130Q96 160 92 130", WD2, 15) + atama.replace("{c}", WD2), .96)
                  + C(526, 140, 74, "#FFF1B8") + g(436, 60, stand.replace(WD2, "#F2923A").replace("#A9713C", "#B9601C") + LL("M58 130Q86 160 96 130M122 130Q96 160 92 130", HADA, 15) + atama.replace("{c}", HADA), .96))


def daibutsu(body, hitomi):
    """大仏の顔(右を大きく)と目"""
    s = P("M470 346Q420 300 428 190Q434 40 600 20Q760 24 800 130V346Z", "#C79A3C") + P("M430 150Q436 20 600 2Q760 4 820 110Q720 76 620 84Q500 92 430 150Z", "#3E4560")
    s += P("M438 150Q404 150 410 200Q414 262 440 290Q452 250 440 150Z", "#C79A3C") + L("M424 184Q420 226 436 262", "#7A5A1C", 5)
    s += "".join(C(x, y, 15, "#59618A", f'stroke="{INK}" stroke-width="3"') for x, y in ((466, 92), (500, 62), (540, 40), (584, 26), (630, 24), (676, 30), (720, 44), (514, 96), (556, 74), (600, 60), (648, 58), (696, 66), (744, 74), (770, 60)))
    s += P("M474 190Q530 148 604 190Q538 226 474 190Z", "#FBF6E6") + P("M668 190Q728 152 790 190Q736 222 668 190Z", "#FBF6E6")
    if hitomi:
        s += C(540, 188, 17, INK, "")
    s += L("M470 158Q536 122 610 156M664 156Q726 126 792 158", "#7A5A1C", 7) + L("M640 182Q630 232 612 246Q636 264 660 248", "#7A5A1C", 6) + L("M590 296Q636 314 684 296", "#7A3A1C", 7)
    return panel(820, 346, s + body, "#5B3F35")


fude = lambda: g(516, 192, P("M0 0L-34 -14Q-42 0 -34 14Z", "#22252E") + R(-170, -10, 138, 20, "#C48A55", 6) + R(-46, -13, 14, 26, GOLD, 3), 1, -12)
bou = lambda: L("M262 0V160M398 0V160", "#E8CFA4", 5) + hito(330, 120, .78, "bo") + R(250, 154, 160, 14, WOOD)
himo = LL("M352 226Q300 306 240 262T120 272T20 250", "#3D74C7", 7)
V["me0"] = daibutsu(fude() + bou(), False)
V["me1"] = daibutsu(himo + fude() + bou(), False)
te_ = lambda x, y: g(x, y, R(-20, -13, 40, 27, HADA, 11) + L("M-8 -11V6M3 -11V6", INK, 3))
V["me2"] = daibutsu(hito(60, 216, .62, "kan") + hito(140, 214, .6, "naga") + hito(216, 204, .58, "bo") + himo + te_(60, 277) + te_(140, 267) + te_(216, 252) + fude() + bou(), True)
V["saidan"] = ("0 0 420 300", P("M60 90L210 14L360 90Z", GOLD) + R(84, 88, 252, 130, "#8C3F3F") + R(104, 104, 212, 100, "#5A2A2A") + "".join(hon(146, y, c, 128) for y, c in ((178, "#3F6C8C"), (151, "#55795A"), (124, "#3F6C8C"))) + R(56, 216, 308, 26, GOLD) + R(76, 240, 268, 50, "#A85A3A")
               + "".join(g(x, 216, R(-9, -34, 18, 34, "#FFF6E0", 3) + P("M0 -62Q12 -46 0 -36Q-12 -46 0 -62Z", "#F2923A")) for x in (70, 350)) + hana(128, 268, 1.2) + hana(210, 268, 1.2, "#F2923A") + hana(292, 268, 1.2))
V["ishidan"] = panel(640, 346, leafs(60, 210, 1.0) + leafs(580, 210, 1.0) + "".join(R(x, 8, 30, 130, "#D9483B") for x in (226, 384)) + R(190, 2, 260, 26, "#D9483B") + R(212, 44, 216, 18, "#D9483B")
                      + "".join(P(f"M{196-i*58} {112+i*78}H{444+i*58}L{470+i*58} {162+i*78}H{170-i*58}Z", STONE3) + P(f"M{170-i*58} {162+i*78}H{470+i*58}V{190+i*78}H{170-i*58}Z", STONE2) for i in range(3))
                      + "".join(f'<g transform="translate({x} {y}) scale({a} {b})">{feet(0, 0, 1, "#8F877B", "#D9483B")}</g>' for x, y, a, b in ((270, 115, .62, .26), (262, 193, .72, .26), (254, 271, .82, .26))), "#BFE6F5")


# ---- 地図(海岸線は Natural Earth) ----
@functools.lru_cache(1)
def land():
    import cartopy.io.shapereader as sr
    get = lambda nm, c="physical": [r.geometry for r in sr.Reader(sr.natural_earth("50m", c, nm)).records()]
    return get("land"), [(r.attributes.get("name") or "", r.geometry) for r in sr.Reader(sr.natural_earth("50m", "physical", "rivers_lake_centerlines")).records()]


def chizu(x0, x1, y0, y1, w, h, body):
    """body(xy) に 経度・緯度 → 画面 の関数を渡す"""
    from shapely.geometry import box
    my = lambda la: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))
    xy = lambda lo, la: ((lo - x0) / (x1 - x0) * w, (my(y1) - my(la)) / (my(y1) - my(y0)) * h)
    b, (ls, rs) = box(x0 - 2, y0 - 2, x1 + 2, y1 + 2), land()
    pth = lambda cs: "M" + "L".join("%.1f %.1f" % xy(*c[:2]) for c in cs)
    s = ""
    for q in ls:
        q = q.intersection(b)
        for p in getattr(q, "geoms", [q]):
            if p.geom_type == "Polygon" and p.area > .05:
                s += P(pth(p.exterior.coords) + "Z", "#D9C792", f'stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"')
    for nm, q in rs:
        if nm in ("Ganges", "Indus", "Yamuna", "Brahmaputra", "Padma"):
            q = q.intersection(b)
            s += "".join(L(pth(p.coords), "#4FA3CF", 4) for p in getattr(q, "geoms", [q]) if p.geom_type == "LineString")
    return panel(w, h, s + body(xy), "#5FA9CE")


def ten(xy, lo, la, c=BL, r=10):
    x, y = xy(lo, la)
    return C(round(x), round(y), r, c)


def maps():
    def a(b):
        def f(xy):
            x, y = xy(83, 26)
            x2, y2 = xy(84.99, 24.7)
            x3, y3 = xy(71.57, 34.01)
            s = C(round(x), round(y), 62, BL, f'fill-opacity=".6" stroke="{INK}" stroke-width="3"', 44) + C(round(x2), round(y2), 10, "#fff")
            if b:
                s += LL(f"M{x2-14:.0f} {y2-12:.0f}Q{(x2+x3)/2+40:.0f} {(y2+y3)/2-36:.0f} {x3+20:.0f} {y3+6:.0f}M{x3+46:.0f} {y3-4:.0f}L{x3+18:.0f} {y3+5:.0f}L{x3+32:.0f} {y3+32:.0f}", YE, 6) + C(round(x3), round(y3), 16, YE)
            return s
        return f
    V["map_a"], V["map_b"] = chizu(62, 96, 6, 38, 620, 620 * .92, a(False)), chizu(62, 96, 6, 38, 620, 620 * .92, a(True))
    V["map4"] = chizu(79.5, 88.5, 23.2, 28.6, 400, 290, lambda xy: "".join(ten(xy, lo, la, BL, 13) for lo, la in ((83.28, 27.47), (84.99, 24.7), (83.02, 25.38), (83.89, 26.74))))

    def nara(xy):
        p = [xy(84.99, 24.7), xy(108.94, 34.27), xy(135.8, 34.68)]
        s = ""
        for (x, y), (x2, y2) in zip(p, p[1:]):
            s += LL(f"M{x+14:.0f} {y-10:.0f}Q{(x+x2)/2:.0f} {min(y, y2)-46:.0f} {x2-16:.0f} {y2-12:.0f}M{x2-42:.0f} {y2-24:.0f}L{x2-14:.0f} {y2-11:.0f}L{x2-34:.0f} {y2+10:.0f}", YE, 6)
        return s + "".join(g(x - 20, y - 22, feet(0, 0, .26)) for x, y in p)
    V["map_n"] = chizu(72, 152, 8, 44, 860, 480, nara)


if __name__ == "__main__":
    maps()
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
