"""ペスト医師の回の自作の絵(平らなイラスト)と地図。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_pest_kamen_figs.py scripts/naze_pest_kamen_scenes.txt <作業フォルダ>
色: 紫=くさい空気(毒)、薄赤=ペスト・ノミ、水色=守り、緑=香り、黄=結論。部品と書き出しは naze_osu_figs.py を使う"""
import importlib.util, math, random
from pathlib import Path


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    m = importlib.util.module_from_spec(spec)
    m.lines_only = True
    spec.loader.exec_module(m)
    return m


os_ = load("naze_osu_figs")
B, O, RD, Y, GN, PU, GY, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GN, os_.PU, os_.GY, os_.INK, os_.W, os_.g
COAT, HAT, LEA, SKIN = "#5E6B85", "#3E475C", "#C98F52", "#F6D3AE"
P = lambda d, c, extra=W: f'<path d="{d}" fill="{c}" {extra}/>'
L = lambda d, c="#fff", w=3: f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
CI = lambda x, y, r, c, extra=W: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
one = lambda s, vb: (vb, s)
CROSS = lambda x, y, r: L(f"M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}", "#fff", 13) + L(f"M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}", RD, 8)


def leaf(c=GN):
    return P("M0 0Q4 -14 20 -16Q18 0 0 0Z", c) + L("M2 -2L14 -11", "#fff", 1.5)


def herbs():
    s = L("M50 96L34 50M50 96L50 38M50 96L68 50", "#4E9A55", 5)
    for x, y, r in ((36, 58, -70), (42, 72, 0), (33, 48, -40), (50, 56, -80), (52, 66, 10), (66, 58, 10), (60, 74, -80), (68, 50, -20)):
        s += g(x, y, leaf(), 1.1, r)
    for x, y, c in ((50, 30, "#FF9EB5"), (28, 38, "#E8D5FF"), (74, 38, Y)):
        s += "".join(CI(x + 8 * math.cos(a), y + 8 * math.sin(a), 6.5, c, 'stroke="#fff" stroke-width="1.5"') for a in [i * math.pi * .4 for i in range(5)]) + CI(x, y, 5, "#FFF3C4", "")
    return s + P("M38 84H62L58 92H42Z", O)


def stink(k=1):
    s = P("M22 74Q4 74 6 58Q8 44 24 46Q26 26 48 28Q62 14 80 28Q100 26 102 46Q120 48 116 62Q112 76 96 74Z", PU)
    for x in (34, 60, 86):
        s += L(f"M{x} 64Q{x-7} 57 {x} 51Q{x+7} 45 {x} 38", "#6E4AA0", 4)
    return s


def mask(eye=62, hole=True, leather=LEA, inside=False, fuzzy=False):
    """横向き(右向き)の仮面。inside=中身が見える"""
    s = P("M14 92Q8 40 46 34Q80 34 78 66L74 92Z", HAT)
    beak = "M62 46Q100 44 146 82Q104 88 66 80Q56 64 62 46Z"
    s += P(beak, "#FBEFD9" if inside else leather)
    if inside:
        for x, y, r, c in ((78, 70, -20, GN), (90, 74, 10, "#5DB36A"), (98, 76, -30, GN), (84, 64, -10, "#5DB36A"), (110, 80, -10, GN), (72, 78, 0, GN)):
            s += g(x, y, leaf(c), .75, r)
        s += CI(80, 58, 5, "#FF9EB5") + CI(104, 70, 4.5, "#FF9EB5") + CI(92, 62, 4, Y)
        s += f'<path d="{beak}" fill="none" stroke="{leather}" stroke-width="5" stroke-linejoin="round"/>'
    elif fuzzy:
        random.seed(2)
        for _ in range(70):
            t = random.random(); x = 66 + 66 * t; y = 50 + 28 * t + random.random() * (28 - 24 * t)
            s += L(f"M{x:.0f} {y:.0f}l-2 -5", "#E3B9F2", 1.6)
    else:
        s += L("M72 68Q104 70 134 80", "#8A5A2B", 2)
    if hole and not inside:
        s += CI(86, 62, 2.6, INK, "")
    if eye:
        s += CI(eye - 4, 53, 10, "#BFE9FF") + L(f"M{eye-8} 51l5 -4", "#fff", 2)
    s += P("M2 38Q44 24 92 38Q90 46 46 42Q8 46 2 38Z", HAT) + P("M20 33Q22 4 46 4Q70 4 72 33Q46 27 20 33Z", HAT) + L("M21 29Q46 22 71 29", LEA, 4)
    return s


MASK = mask()
VB = "0 0 150 96"


def wide():
    """正面の仮面。目が左右に離れすぎ"""
    s = P("M14 46Q14 12 60 12Q106 12 106 46Q106 84 60 96Q14 84 14 46Z", LEA)
    s += CI(20, 44, 13, "#BFE9FF") + CI(100, 44, 13, "#BFE9FF") + P("M46 46Q60 38 74 46L60 108Z", "#A96F38")
    return s + L("M36 62H46M74 62H84", RD, 0) + L("M46 26H74", RD, 4) + L("M52 20L45 26L52 32M68 20L75 26L68 32", RD, 4)


def doctor(cane=True, flea=False):
    s = L("M112 92V222", "#A9713C", 7) if cane else ""
    s += P("M36 84Q18 100 8 210Q50 224 98 210Q92 104 74 84Z", COAT) + L("M54 98V212", "#8794B0", 2.5) + "".join(CI(60, y, 2.4, "#D9E0EE", "") for y in (112, 132, 152, 172))
    s += P("M22 212H46V222H18Z", "#7B5231") + P("M58 212H82L88 222H58Z", "#7B5231")
    s += P("M66 100Q96 112 108 122L102 136Q76 130 60 120Z", COAT) + CI(110, 128, 8, LEA)
    s += g(8, 0, MASK, .9)
    if flea:
        for x, y, r in ((-2, 196, 0), (116, 206, 0), (20, 176, 0)):
            s += g(x, y, fleab(), .32, r)
        s += f'<ellipse cx="92" cy="50" rx="62" ry="38" fill="none" stroke="{B}" stroke-width="5" stroke-dasharray="10 7"/>'
    return s


def fleab(c=RD):
    s = L("M34 50L18 60L22 76M48 54L38 70L46 82M66 54L84 60L76 82L92 86", "#fff", 8) + L("M34 50L18 60L22 76M48 54L38 70L46 82M66 54L84 60L76 82L92 86", "#B8414A", 4.5)
    s += P("M16 40Q22 14 58 14Q92 16 90 40Q86 58 56 58Q30 58 16 40Z", c) + L("M40 18Q34 36 42 55M56 15Q50 36 58 57M72 18Q66 36 73 54", "#B8414A", 2.5)
    s += CI(17, 40, 11, c) + CI(14, 38, 2.6, INK, "") + L("M10 48L6 60", "#fff", 3)
    return s


FLEA = fleab()


def man(c=O, face="ok", arm=""):
    s = P("M8 72V46Q8 31 25 31Q42 31 42 46V72H36V104H27V80H23V104H14V72Z", c) + CI(25, 15, 13, SKIN if c != O else c)
    e = {"ok": "M20 19Q25 23 30 19", "sad": "M20 22Q25 17 30 22"}[face]
    return s + CI(20, 14, 1.8, INK, "") + CI(30, 14, 1.8, INK, "") + L(e, INK, 1.8) + arm


def mandoc(face="ok", c="#4C5D86", bag=True, young=False):
    """ふつうの町の医者(仮面なし)。黒っぽい長い服と帽子"""
    s = P("M12 34Q2 60 0 100H50Q48 60 38 34Z", c) + P("M20 34L25 44L30 34Z", "#fff", "") + CI(25, 17, 13, SKIN)
    s += CI(20, 17, 1.8, INK, "") + CI(30, 17, 1.8, INK, "") + L("M20 22Q25 26 30 22" if face == "ok" else "M20 25Q25 20 30 25", INK, 1.8)
    s += P("M12 12Q13 0 26 2Q38 2 38 12Q30 8 25 10Q18 12 12 12Z", "#A9713C") if young else P("M8 10H42L36 -4H14Z", HAT)
    return s + ((P("M44 74H64V90H44Z", "#A9713C") + L("M49 74V68H59V74", "#A9713C", 3)) if bag else "")


def sick():
    return (P("M4 60H122V80H4Z", "#A9713C") + P("M4 34H14V94H4Z", "#8A5A2B") + P("M112 52H122V94H112Z", "#8A5A2B") + P("M16 46H40V60H16Z", "#fff")
            + CI(36, 40, 13, "#F2A48F") + P("M46 62Q50 40 74 42Q108 42 112 62Z", "#8FB7D9") + L("M31 38l5 3M31 42l5 -1M42 38l-4 3M42 42l-4 -1", INK, 1.8) + L("M34 48Q37 45 41 48", INK, 1.8)
            + "".join(CI(x, y, 2.4, RD, "") for x, y in ((30, 47), (44, 46), (40, 32))) + L("M22 22q-4 -5 0 -10M34 20q-4 -5 0 -10M46 22q-4 -5 0 -10", RD, 3))


def bubo():
    """上半身。高い熱、わきの下と足のつけ根のはれ"""
    s = P("M40 62Q24 66 6 104L20 112L40 86V190H58V150H66V190H84V86L104 112L118 104Q100 66 84 62Z", SKIN) + CI(62, 34, 26, "#F2A48F")
    s += P("M40 140H84V160H40Z", "#8FB7D9") + L("M50 30l8 4M74 30l-8 4M52 48Q62 41 72 48", INK, 3)
    for x, y in ((38, 88), (86, 88), (50, 138), (74, 138)):
        s += CI(x, y, 9, RD) + CI(x - 2, y - 2, 3, "#FFC1C1", "")
    return s + L("M34 6q-6 -7 0 -14M62 0q-6 -7 0 -14M90 6q-6 -7 0 -14", RD, 5)


def docs(n, cols, face=None):
    return ("-6 -8 %d 224" % (9 * 68 - 4), "".join(g(i % 9 * 68, i // 9 * 114, f'<g opacity="{o}">{mandoc(f, c, False)}</g>') for i, (c, o, f) in enumerate(cols)))


def meat():
    return P("M10 60Q4 26 44 22Q92 18 96 48Q98 80 56 82Q18 84 10 60Z", "#9C6B62") + P("M26 56Q24 38 48 36Q78 34 80 50Q80 68 54 70Q30 70 26 56Z", "#7F8F5B") + CI(48, 52, 9, "#F3EAD6") + "".join(CI(x, y, 3.4, GN, "") for x, y in ((20, 62), (70, 74), (86, 44), (64, 28))) + "".join(L(f"M{x} 14Q{x-7} 7 {x} 0Q{x+7} -7 {x} -14", PU, 5) for x in (28, 54, 80))


def swamp():
    s = P("M2 74Q0 52 40 50Q80 44 112 54Q134 60 126 78Q100 92 60 90Q8 92 2 74Z", "#5F7A4A") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.4}" fill="none" stroke="#A7C08A" stroke-width="2.5"/>' for x, y, r in ((40, 68, 12), (86, 74, 15), (70, 60, 8)))
    s += L("M16 60V24M24 62V16M110 62V22M102 60V30", "#7DA85A", 4) + "".join(f'<rect x="{x-4}" y="{y}" width="8" height="18" rx="4" fill="#8A5A2B" stroke="#fff" stroke-width="1.5"/>' for x, y in ((16, 14), (24, 4), (110, 10), (102, 20)))
    return s + "".join(L(f"M{x} 42Q{x-7} 35 {x} 28Q{x+7} 21 {x} 14", PU, 5) for x in (48, 66, 84))


def house(x, h, c, r="#8A4B3A"):
    return P(f"M{x} 90V{90-h}H{x+34}V90Z", c) + P(f"M{x-4} {90-h}L{x+17} {64-h}L{x+38} {90-h}Z", r) + P(f"M{x+12} 90V74H{x+22}V90Z", "#6B4A2E", "") + P(f"M{x+7} {98-h}H{x+15}V{108-h}H{x+7}ZM{x+20} {98-h}H{x+28}V{108-h}H{x+20}Z", "#FFE9A8", "")


def town():
    return house(8, 42, "#E9D5B0") + house(48, 54, "#D9BE94") + house(88, 40, "#E9D5B0") + g(-6, 48, stink(), .5) + g(74, 52, stink(), .5) + "".join(L(f"M{x} 4Q{x-7} -3 {x} -10Q{x+7} -17 {x} -24", PU, 5) for x in (28, 66, 104))


def milkbin():
    cup = P("M4 0H34L30 44H8Z", "#EAF6FF") + P("M6.5 14H31.5L29.5 42H8.5Z", "#E8E3B0", "") + CI(16, 24, 3, GN, "") + CI(24, 32, 3.4, GN, "")
    return g(52, 4, cup, .95, 24) + L("M84 8q12 6 14 20M92 32l6 -4l5 5", Y, 5) + P("M24 66H96L88 134H32Z", GY) + P("M18 58H102V68H18Z", "#8D95A3") + L("M44 78L47 124M60 78V124M76 78L73 124", "#8D95A3", 4)


SPONGE = f'<rect x="0" y="0" width="26" height="18" rx="5" fill="{Y}" {W}/>' + "".join(CI(x, y, 2, "#C9A72E", "") for x, y in ((6, 6), (14, 11), (20, 5), (8, 13)))


def head(extra=""):
    """横顔(右向き)の胸から上"""
    return P("M4 120Q4 84 40 82Q76 84 78 120Z", "#7D8FB8") + P("M20 40Q20 10 48 10Q72 10 72 36L82 52L72 56Q74 76 54 76V86H34V74Q20 66 20 40Z", SKIN) + P("M18 44Q8 4 50 6Q74 8 72 26Q54 20 44 30Q38 44 30 48Z", "#8A5A2B") + CI(63, 38, 2.6, INK, "") + L("M62 64H70", INK, 2.5) + extra


def armed(one_hand):
    pat = g(92, 58, P("M0 40Q0 8 14 8Q28 8 28 40Z", "#8FB7D9") + CI(14, -4, 13, "#F2A48F") + L("M9 -5l4 2M19 -5l-4 2M10 4Q14 1 18 4", INK, 1.8))
    if one_hand:
        return head(L("M40 104L66 92L84 60", "#7D8FB8", 13) + CI(88, 62, 7, SKIN) + g(74, 26, herbs(), .42)) + g(44, 6, pat)
    return P("M4 120Q4 84 40 82Q76 84 78 120Z", COAT) + g(0, -4, MASK, .84) + L("M40 100L86 88M46 112L88 104", COAT, 12) + CI(91, 86, 6.5, LEA) + CI(93, 103, 6.5, LEA) + g(12, 6, pat)


def tubeface():
    return head(P("M70 34L122 44V56L70 62Z", LEA) + L("M70 40Q46 34 22 42", LEA, 5) + g(118, 60, leaf(), .8, -20) + CI(122, 50, 5, "#FF9EB5"))


def clove():
    s = ""
    for x, y, r in ((30, 10, -18), (60, 4, 6), (88, 14, 24)):
        s += g(x, y, L("M0 24V72", "#fff", 11) + L("M0 24V72", "#8A5230", 7) + CI(0, 12, 9, "#B9753F") + P("M-12 24L0 18L12 24L7 30H-7Z", "#6E3E20"), 1, r)
    return s


def camphor():
    s = ""
    for x, y in ((4, 46), (42, 46), (80, 46), (23, 14), (61, 14)):
        s += P(f"M{x} {y+8}L{x+9} {y}H{x+36}L{x+28} {y+8}Z", "#fff", f'stroke="#9CC9DD" stroke-width="2"') + P(f"M{x} {y+8}H{x+28}V{y+28}H{x}Z", "#E4F5FC", 'stroke="#9CC9DD" stroke-width="2"') + P(f"M{x+28} {y+8}L{x+36} {y}V{y+20}L{x+28} {y+28}Z", "#BFE3F2", 'stroke="#9CC9DD" stroke-width="2"')
    return s


def hole():
    """正面寄りのくちばし。穴が2つ"""
    s = P("M20 40Q60 -6 100 40Q108 66 60 120Q12 66 20 40Z", LEA) + CI(34, 26, 14, "#BFE9FF") + CI(86, 26, 14, "#BFE9FF") + L("M60 24V108", "#8A5A2B", 3)
    for x in (47, 73):
        s += CI(x, 62, 6, INK, 'stroke="#fff" stroke-width="2"') + f'<circle cx="{x}" cy="62" r="12" fill="none" stroke="{Y}" stroke-width="4"/>'
    return s


def gasmask():
    return (P("M14 52Q12 6 60 6Q108 6 106 52Q104 84 84 92H36Q16 84 14 52Z", "#5E6B5A") + CI(38, 44, 17, "#BFE9FF") + CI(82, 44, 17, "#BFE9FF") + CI(60, 86, 20, "#8D95A3") + CI(60, 86, 12, INK, "")
            + L("M52 82H68M52 90H68", "#B9BEC7", 3) + L("M30 38l8 -7M74 38l8 -7", "#fff", 3))


def fabric(kind, flea=False):
    """服の表面を大きく見た図。wool=毛が立っている、wax=つるつる"""
    s = ""
    if kind == "wool":
        s += P("M0 78H160V104H0Z", "#B98A5A")
        random.seed(4)
        for x in range(4, 160, 7):
            h = 22 + random.random() * 12
            s += L(f"M{x} 80q{random.choice((-7, 7))} {-h/2:.0f} {random.choice((-3, 3))} {-h:.0f}", "#E2BD8E", 4)
        s += g(40, 6, FLEA, .72) if flea else "".join(CI(x, y, 8, PU) for x, y in ((24, 60), (54, 68), (82, 56), (110, 68), (136, 58)))
    else:
        s += P("M0 58L160 86V104H0Z", "#8FD3EE") + L("M6 64L150 89", "#fff", 5)
        s += (g(72, 4, FLEA, .72, 14) + L("M66 40L48 36M64 52L42 48", "#fff", 4)) if flea else "".join(CI(x, y, 8, PU) for x, y in ((38, 50), (76, 57), (114, 64), (148, 70))) + L("M58 34L94 41M94 41l-9 -7M94 41l-11 4", Y, 5)
    return s


def cloth():
    s = P("M4 14Q34 4 60 14T116 12V84Q88 94 60 84T4 86Z", "#EADFC3")
    return s + "".join(L(f"M{x} 14V84", "#CDBD94", 1.6) for x in range(16, 112, 12)) + "".join(L(f"M8 {y}H112", "#CDBD94", 1.6) for y in range(24, 82, 12))


def robe(fleas=False, c=None):
    c = c or ("#B98A5A" if fleas else "#7FC4E4")
    s = P("M44 8Q60 18 76 8L104 34L118 96L100 102L90 62L98 158Q60 170 22 158L30 62L20 102L2 96L16 34Z", c) + L("M60 18V160", "#fff", 2.5) + "".join(CI(67, y, 3, "#fff", "") for y in (40, 62, 84, 106))
    if fleas:
        return s + "".join(g(x, y, FLEA, .24) for x, y in ((28, 40), (72, 30), (36, 78), (70, 92), (34, 118), (72, 132), (6, 72), (96, 74)))
    return s + L("M36 50Q34 90 30 146M84 50Q86 70 87 90", "#E8FAFF", 5)


def stretcher():
    return L("M0 46H180", "#8A5A2B", 7) + P("M22 42H158V52H22Z", "#7FC4E4") + P("M34 42Q38 16 66 18Q130 16 148 42Z", "#7FC4E4") + L("M56 26Q90 20 128 30", "#E8FAFF", 4) + CI(40, 32, 11, "#F2A48F") + L("M34 52V64M146 52V64", "#8A5A2B", 5)


def carriage():
    wheel = lambda x: CI(x, 84, 18, "none") + f'<circle cx="{x}" cy="84" r="18" fill="none" stroke="#A9713C" stroke-width="6"/>' + "".join(L(f"M{x} 84l{15*math.cos(a):.1f} {15*math.sin(a):.1f}", "#A9713C", 3) for a in [i * math.pi / 3 for i in range(6)]) + CI(x, 84, 4, Y, "")
    return P("M18 16Q70 0 122 16L114 70H26Z", "#7FC4E4") + L("M30 24Q70 12 108 24", "#E8FAFF", 4) + P("M52 28H88V50H52Z", INK) + L("M114 64H150", "#8A5A2B", 6) + wheel(42) + wheel(98)


CANE = L("M10 0V120", "#fff", 11) + L("M10 0V120", "#A9713C", 7) + CI(10, 2, 9, Y)


def caneuse():
    bed = g(128, 88, sick(), 1.0)
    return g(0, 0, doctor(False), .85) + L("M96 110L176 128", "#fff", 10) + L("M96 110L176 128", "#A9713C", 6) + bed


def claw():
    return P("M20 100V62Q20 44 44 44H78Q100 44 100 62V100Z", LEA) + "".join(P(f"M{x} 50Q{x-2} 22 {x+4} 2Q{x+14} 24 {x+13} 50Z", "#F3EAD6") for x in (22, 42, 62, 83)) + L("M30 84H92", "#8A5A2B", 3)


def winghour():
    w = "M0 0Q-34 -34 -58 -20Q-46 -14 -48 -8Q-40 -4 -40 4Q-30 4 -28 12Q-14 12 0 8Z"
    return g(56, 44, P(w, "#fff", f'stroke="{GY}" stroke-width="2"')) + f'<g transform="translate(94 44) scale(-1 1)">{P(w, "#fff", f"stroke={chr(34)}{GY}{chr(34)} stroke-width={chr(34)}2{chr(34)}")}</g>' + P("M58 12H92Q92 34 78 44Q92 54 92 78H58Q58 54 72 44Q58 34 58 12Z", "#DDF3FC") + P("M64 24H86Q82 36 75 42Q68 36 64 24ZM62 74Q66 60 75 58Q84 60 88 74Z", O, "") + P("M52 6H98V14H52ZM52 76H98V84H52Z", "#A9713C")


def kids():
    def k(c):
        return CI(30, 14, 12, SKIN) + P("M20 28H38L40 58H18Z", c) + L("M22 56L8 74M36 56L48 70L58 66M22 34L6 40M38 34L52 26", SKIN, 6) + CI(33, 12, 2, INK, "") + f'<ellipse cx="36" cy="19" rx="3" ry="4" fill="{INK}"/>' + P("M18 12Q18 0 32 2Q24 6 22 14Z", "#8A5A2B")
    return k(O) + g(62, 6, k("#8FB7D9")) + g(124, 0, k(GN))


def docsmask():
    return ("-6 -10 %d 126" % (8 * 64 + 40), "".join(g(i * 64 + (20 if i > 4 else 0), 0, mandoc("ok", "#4C5D86", False)) if i != 4 else g(4 * 64 - 6, -6, doctor(False), .5) for i in range(8)))


def ravendoc():
    return P("M4 124Q4 88 40 86Q76 88 78 124Z", "#3A4152") + g(0, 0, mask(leather="#4A5160"), .9)


def hooded():
    return P("M30 70Q10 92 4 210H106Q100 92 80 70Z", "#7FC4E4") + L("M40 92Q30 140 26 200M78 100Q82 130 84 170", "#E8FAFF", 5) + P("M18 76Q12 6 55 6Q98 6 92 76Q55 92 18 76Z", "#7FC4E4") + P("M32 58Q30 24 55 24Q80 24 78 58Q55 74 32 58Z", SKIN) + CI(44, 44, 11, "#DDF3FC", f'stroke="{INK}" stroke-width="4"') + CI(67, 44, 11, "#DDF3FC", f'stroke="{INK}" stroke-width="4"') + CI(45, 44, 2.4, INK, "") + CI(66, 44, 2.4, INK, "") + L("M49 62H62", INK, 2.5) + P("M20 210H48V220H16ZM62 210H90L94 220H62Z", "#7B5231")


def door5():
    s = P("M4 0H84V130H4Z", "#A9713C") + P("M14 10H74V56H14ZM14 66H74V122H14Z", "#8A5A2B", "")
    return s + "".join(g(64, y, os_.lock(Y), .42) for y in (4, 29, 54, 79, 104))


def window():
    return P("M30 4H110V96H30Z", "#23406B") + CI(92, 24, 8, "#FFF3C4", "") + P("M30 4L2 -8V108L30 96Z", "#DDF3FC") + P("M110 4L138 -8V108L110 96Z", "#DDF3FC") + L("M2 50L30 50M110 50L138 50", "#fff", 3) + P("M24 96H116V106H24Z", "#A9713C") + g(52, 44, FLEA, .42)


def monk():
    return P("M26 62Q8 80 2 168H96Q90 80 72 62Z", "#8A5A2B") + P("M4 150H94L96 168H2Z", "#6E4522", "") + L("M14 112H84", "#EADFC3", 6) + L("M60 114V150", "#EADFC3", 5) + P("M22 66Q49 90 76 66Q70 54 49 54Q28 54 22 66Z", "#6E4522") + CI(49, 34, 24, SKIN) + P("M25 34Q24 14 40 10Q30 22 34 28ZM73 34Q74 14 58 10Q68 22 64 28Z", "#6B4A2E", "") + L("M27 24Q49 14 71 24", "#6B4A2E", 7) + CI(40, 36, 2.6, INK, "") + CI(58, 36, 2.6, INK, "") + L("M42 47Q49 51 56 47", INK, 2.5) + P("M30 100L50 92L70 100V122L50 114L30 122Z", "#F3EAD6") + L("M50 94V113", "#A9713C", 2.5)


def city(river_dirty, pipe):
    """町と川の断面。pipe=下水管が下流へ運ぶ"""
    w = "#8B7A3C" if river_dirty else "#58B4E4"
    s = P("M0 96H250V190H0Z", "#7A5B40") + P("M250 96Q262 130 262 190H400V96Z", "#7A5B40", "") + P("M236 104H400V190H258Q252 140 236 104Z", w)
    s += L("M262 114q12 -7 24 0t24 0t24 0t24 0t24 0", "#fff", 3)
    for i, x in enumerate((14, 74, 134)):
        s += g(x, 6, house(6, 44, "#E9D5B0"))
        s += L(f"M{x+22} 96V{150 if pipe else 126}", "#5A4630", 9)
    if pipe:
        s += L("M20 152H400", "#fff", 21) + L("M20 152H400", "#8D95A3", 16) + L("M24 152H396", "#8B7A3C", 7) + L("M330 152h30M360 152l-9 -8M360 152l-9 8", Y, 5) + g(330, 86, f'<path d="M0 0h1" />') 
    else:
        s += L("M30 128H246", "#fff", 19) + L("M30 128H250", "#8B7A3C", 14) + L("M190 128h40M230 128l-9 -8M230 128l-9 8", Y, 5)
        s += g(262, 22, stink(), .7) + g(326, 32, stink(), .6)
    return s


def germ(c=RD):
    return P("M14 42Q4 22 26 16L84 6Q106 6 104 26Q102 40 82 42L34 52Q20 54 14 42Z", c) + L("M103 22q14 -8 18 4t16 2", c, 5) + CI(34, 30, 3, INK, "") + CI(52, 27, 3, INK, "") + L("M34 41Q44 34 56 38", INK, 2.6) + L("M27 20l9 4M60 14l-8 6", INK, 3)


def badwater():
    return P("M8 6H92L82 116H18Z", "#DDF3FC") + P("M11 34H89L81.500 112H18.500Z", "#A89A55", "") + g(24, 46, germ(), .34) + g(46, 66, germ(), .34) + g(28, 86, germ(), .34) + L("M20 16L24 60", "#fff", 5)


def pipe():
    return P("M0 20H78V70H0Z", "#8D95A3") + P("M70 10H90V80H70Z", GY) + L("M8 32H66", "#C9CED8", 5) + P("M90 34H104Q126 40 122 96Q108 104 96 96Q104 60 90 58Z", "#58B4E4")


def smoke():
    return "".join(CI(x, y, r, "#A9AFBB") for x, y, r in ((40, 78, 16), (62, 70, 18), (42, 52, 20), (70, 42, 22), (46, 24, 17), (76, 16, 14))) + "".join(CI(x, y, r, "#C6CBD4", "") for x, y, r in ((44, 52, 12), (70, 40, 13), (62, 72, 9)))


def house2(dirty):
    s = g(20, 6, house(6, 48, "#E9D5B0")) + P("M0 96H130V140H0Z", "#7A5B40")
    if dirty:
        return s + P("M6 98Q30 90 64 98T124 98V112Q60 122 6 112Z", "#8B7A3C") + g(92, 60, germ(), .36) + g(6, 100, germ(), .3) + g(76, 100, germ(), .3)
    return s + L("M44 96V118H128", "#fff", 17) + L("M44 96V118H128", "#8D95A3", 12) + L("M100 118h18M118 118l-7 -6M118 118l-7 6", Y, 4) + g(96, 50, os_.g(0, 0, P("M14 0Q30 22 30 34A16 16 0 0 1 -2 34Q-2 22 14 0Z", B)), .8)


DC = "#4C5D86"
os_.FIG.clear()
os_.FIG.update({
    "mask": one(MASK, VB), "mask_x": one(MASK + CROSS(70, 50, 34), VB), "cut": one(mask(inside=True), VB), "stink": one(stink(), "0 14 124 66"),
    "stink_x": one(stink() + CROSS(61, 48, 26), "0 14 124 66"), "doctor": one(doctor(), "-4 -2 152 230"), "doctor_flea": one(doctor(flea=True), "-10 -2 174 238"),
    "wide": one(wide(), "0 6 120 106"), "nohole": one(mask(hole=False) + CROSS(86, 63, 8), VB), "velvet": one(mask(hole=False, leather="#8E4FB0", fuzzy=True), VB),
    "bubo": one(bubo(), "-2 -20 128 214"), "men10": ("0 -1 490 108", "".join(g(i * 49, 0, man(RD if i < 3 else "#E8A3A3" if i < 6 else GY)) for i in range(10))),
    "docs18": docs(18, [(DC, 1, "ok")] * 18), "docs1": docs(18, [(DC, 1, "ok")] + [(RD, .85, "sad")] * 5 + [(DC, .22, "sad")] * 12),
    "mandoc": one(mandoc(), "-3 -8 70 112"), "mandoc_sad": one(mandoc("sad", "#6B6F78", False), "-3 -8 56 112"), "mandoc_young": one(mandoc("ok", "#5C9A6B", False, True), "-3 -4 56 108"),
    "sick": one(sick(), "0 4 126 94"), "man": one(man(), "0 -1 50 108"), "milkbin": one(milkbin(), "12 -4 98 142"), "meat": one(meat(), "0 -20 102 106"),
    "swamp": one(swamp(), "-2 0 134 94"), "townstink": one(town(), "-10 -30 146 124"), "herbs": one(herbs(), "8 10 88 90"),
    "sponge": one(head(L("M44 108L76 98L92 76", "#7D8FB8", 13) + CI(94, 74, 7, SKIN) + g(84, 50, SPONGE)), "0 2 116 120"),
    "onehand": one(armed(True), "0 2 168 120"), "twohand": one(armed(False), "0 -6 136 128"), "tubeface": one(tubeface(), "0 2 144 120"),
    "clove": one(clove(), "6 -2 104 88"), "camphor": one(camphor(), "0 10 120 66"), "hole": one(hole(), "12 6 96 118"), "gasmask": one(gasmask(), "8 2 104 108"),
    "wool": one(fabric("wool"), "-2 40 164 66"), "wax": one(fabric("wax"), "-2 28 164 78"), "wool_flea": one(fabric("wool", True), "-2 4 164 102"), "wax_flea": one(fabric("wax", True), "-2 0 164 106"),
    "cloth": one(cloth(), "0 4 120 90"), "robe": one(robe(), "-2 2 124 166"), "robefleas": one(robe(True), "-2 2 124 166"), "stretcher": one(stretcher(), "-4 12 188 56"),
    "carriage": one(carriage(), "14 2 142 104"), "cane": one(CANE, "-4 -10 28 134"), "caneuse": one(caneuse(), "-4 -2 262 196"),
    "claw": one(claw(), "14 -2 92 106"), "winghour": one(winghour(), "-6 2 162 86"), "kids": one(kids(), "0 -2 186 86"), "docsmask": docsmask(),
    "ravendoc": one(ravendoc(), "0 0 136 128"), "hooded": one(hooded(), "0 2 110 220"), "flea": one(FLEA, "0 8 98 84"), "door5": one(door5(), "0 -4 92 138"),
    "window": one(window(), "-2 -12 144 124"), "monk": one(monk(), "-2 4 102 168"), "river": one(city(True, False), "0 20 400 170"), "sewer": one(city(False, True), "0 20 400 170"),
    "germ": one(germ(), "4 2 138 56"), "badwater": one(badwater(), "4 2 92 118"), "pipe": one(pipe(), "-3 6 132 98"), "smoke": one(smoke(), "18 0 78 98"),
    "house_pipe": one(house2(False), "-2 -2 134 144"), "house_dirty": one(house2(True), "-2 -2 134 144"),
})


def map_beak(path, ne):
    """イタリアと南フランスだけ明るい地図。ドイツは水色がかった灰色"""
    sk = load("naze_shikai_figs")
    q, lon0, lat0, deg = sk.Q, 10.5, 46.0, 21
    img, dr = sk.new((22, 48, 74), (22, 48, 74))
    s, k = sk.H * q / deg, math.cos(math.radians(lat0))
    pt = lambda p: ((p[0] - lon0) * k * s + sk.W * q / 2, (lat0 - p[1]) * s + sk.H * q / 2)
    for f in sk.load(ne, "ne_50m_admin_0_countries"):
        a = f["properties"]["ADMIN"]
        for po in sk.polys(f["geometry"]):
            if any(abs(p[0] - lon0) < deg * 2 and abs(p[1] - lat0) < deg for p in po[0]):
                xy = [pt(p) for p in po[0]]
                dr.polygon(xy, fill=(214, 140, 62) if a == "Italy" else (104, 112, 124) if a == "Germany" else (78, 86, 82))
                dr.line(xy + xy[:1], fill=(30, 40, 46), width=2 * q)
    south = {"Bouches-du-Rhône", "Var", "Vaucluse", "Alpes-Maritimes", "Alpes-de-Haute-Provence", "Gard", "Hérault", "Hautes-Alpes"}
    for f in sk.load(ne, "ne_10m_admin_1_states_provinces"):
        if f["properties"].get("admin") == "France" and f["properties"].get("name") in south:
            for po in sk.polys(f["geometry"]):
                dr.polygon([pt(p) for p in po[0]], fill=(214, 140, 62))
    sk.save(img, path)
    for n, lo, la in (("イタリア", 12.5, 42.8), ("南フランス", 5.6, 43.9), ("ドイツ", 10.4, 51.1)):
        x, y = pt((lo, la))
        print(n, "位置=%.1f,%.1f" % (11 + 78 * x / (sk.W * q), 71.8 * y / (sk.H * q)))


os_.MAPS = {"map_beak": map_beak}
if __name__ == "__main__":
    os_.main()
