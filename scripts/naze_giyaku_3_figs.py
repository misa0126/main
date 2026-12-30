"""偽薬の回の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_giyaku_3_figs.py scripts/naze_giyaku_3_scenes.txt <作業フォルダ>
色: 黄=予想と自分の痛み止め、水色=本物の成分、薄赤=痛み。部品は naze_jiyuishi_figs.py から借りる"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("ji", Path(__file__).with_name("naze_jiyuishi_figs.py"))
ji = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ji)
os_, P, L, CI, g, T, R, INK = ji.os_, ji.P, ji.L, ji.CI, ji.g, ji.T, ji.R, ji.INK
YE, PK, BL, NAVY, W2, W3, K2, rnd, box, poly = ji.YE, ji.PK, ji.BL, ji.NAVY, ji.W2, ji.W3, ji.K2, ji.rnd, ji.box, ji.poly
WOOD, SKIN, GR = "#A9713F", "#F4CDA6", "#8D94A1"
DASH = 'stroke="#ffffffaa" stroke-width="3" stroke-dasharray="8 7"'
BRAINPATH = ji.brain()[1]


# ---- 薬
def tab(full):
    """錠剤を半分に割って中を見せる。full=水色の粒が入っている"""
    s = P("M6 60Q6 14 66 14Q126 14 126 60V82Q126 126 66 126Q6 126 6 82Z", "#DDE1E8", K2) + f'<ellipse cx="66" cy="60" rx="60" ry="44" fill="#fff" {K2}/>'
    s += f'<ellipse cx="66" cy="60" rx="44" ry="31" fill="{"#DDF6FF" if full else "#454C60"}" stroke="#2B2B33" stroke-width="2"/>'
    if not full:
        s += '<path d="M24 66Q34 90 66 90Q98 90 108 66Q96 80 66 80Q36 80 24 66Z" fill="#8089A3"/>' + L("M58 46L74 62M74 46L58 62", "#AEB6CC", 5)
    if full:
        s += "".join(CI(x, y, 7.5, "#2FA9DC", 'stroke="#2B2B33" stroke-width="1.5"') for x, y in ((40, 56), (58, 44), (78, 46), (94, 60), (76, 66), (56, 68), (67, 80)))
    return ("0 6 132 126", s)


def tagged(price, dear):
    s = f'<ellipse cx="52" cy="72" rx="46" ry="32" fill="#DDE1E8" {K2}/><ellipse cx="52" cy="62" rx="46" ry="32" fill="#fff" {K2}/>' + L("M22 62H82", "#C5CAD4", 4)
    s += L("M92 48Q104 24 122 28", "#fff", 3) + P("M118 28L134 8H246V60H134Z", YE if dear else "#E3E6EC", K2) + CI(132, 30, 5, NAVY, "") + T(193, 43, price, 22, INK)
    return ("0 0 252 112", s)


def bottle(c="#fff", lab="#FFFDF4", txt="", cap="#5AA0D8"):
    s = R(22, 0, 56, 22, cap, 4, K2) + P("M26 22H74V32Q96 38 96 54V128Q96 140 84 140H16Q4 140 4 128V54Q4 38 26 32Z", c, K2) + R(4, 64, 92, 48, lab, 0, K2)
    return s + (T(50, 98, txt, 30, INK) if txt else "")


def bottles():
    s = ""
    for i in range(12):
        k = i // 4
        x = i * 34 + k * 24
        s += R(x + 6, 0, 16, 9, "#fff" if k < 2 else "#ffffff40", 2, W2)
        s += R(x, 9, 28, 48, "#2A3560", 6, W2) if k == 2 else R(x, 9, 28, 48, "#C98B4F", 6, W2) + "".join(CI(x + 9 + (j % 2) * 10, 48 - (j // 2) * 10, 4.4, BL if k == 0 else "#fff", 'stroke="#2B2B33" stroke-width="1"') for j in range(6))
    return ("-4 -4 460 66", s)


def gold():
    s = P("M0 34L24 12H164L140 34Z", "#F9E07A", K2) + P("M140 34L164 12V96L140 118Z", "#C9962B", K2) + R(0, 34, 140, 84, "#E8B93E", 0, K2) + R(12, 46, 116, 60, "none", 3, 'stroke="#FFF3B8" stroke-width="3"')
    s += T(70, 86, "高級", 32, "#5A3A12") + L("M224 70H180M180 70l12 -10M180 70l12 10", "#fff", 7)
    s += f'<ellipse cx="258" cy="78" rx="26" ry="18" fill="#DDE1E8" {K2}/><ellipse cx="258" cy="72" rx="26" ry="18" fill="#fff" {K2}/>'
    return ("-4 6 296 118", s)


def ptp():
    s = R(0, 0, 190, 100, "#C9D3E0", 8, K2)
    for i in range(8):
        x, y = 28 + (i % 4) * 45, 29 + (i // 4) * 43
        s += CI(x, y, 17, "#F2F6FB", K2) + CI(x, y, 11, "#FFE9A8", 'stroke="#C9962B" stroke-width="2"')
    return ("-4 -4 198 108", s)


# ---- 痛みのグラフ
def pain(kind):
    n = 24
    pts = {"up": [(20 + i * 8, 100 - 78 * (i / (n - 1)) ** 1.1) for i in range(n)],
           "back": [(20 + i * 8, 34 + 60 * min(1, i / 10) if i < 13 else 94 - 66 * (i - 12) / 11) for i in range(n)],
           "flat": [(20 + i * 8, 34) for i in range(n)]}[kind]
    s = box(224, 124) + L("M14 12V110H212", "#fff", 3.5)
    if kind != "up":
        s += f'<path d="M116 14V108" stroke="{YE}" stroke-width="3.5" stroke-dasharray="7 6"/>'
    s += poly(pts, PK, 7) + CI(pts[-1][0], pts[-1][1], 8, PK, W2)
    return ("-4 -4 232 132", s)


# ---- 鍵穴
HOLE = "M30 78V42Q30 14 58 14H132Q160 14 160 42V78"


def lock(kind):
    """脳の細胞の受け皿(くぼみ)に、丸い物がはまる"""
    s = P("M0 62H54V92Q54 110 72 110H118Q136 110 136 92V62H190V140H0Z", "#E08C9C", W3)
    s += P("M72 62V84Q72 92 80 92H110Q118 92 118 84V62Z", "#5A2A38", "") if kind == "empty" else ""
    c, n = {"mor": (BL, "モルヒネ"), "nal": ("#C9CDD6", "ナロキソン"), "end": (YE, "エンドルフィン")}[kind]
    if kind == "nal":
        s += P("M58 42H132V92Q132 106 118 106H72Q58 106 58 92Z", c, K2) + L("M80 58L110 88M110 58L80 88", "#C0392B", 8)
        s += g(150, 10, P("M0 0H40V26Q40 36 30 36H10Q0 36 0 26Z", BL, K2), .9, 18)
    elif kind == "mor":
        s += P("M58 34H132V92Q132 106 118 106H72Q58 106 58 92Z", c, K2) + CI(82, 58, 4, INK, "") + CI(108, 58, 4, INK, "") + L("M84 74Q95 84 106 74", INK, 4)
    else:
        s += P("M58 92V46Q58 14 95 14Q132 14 132 46V92Q132 106 118 106H72Q58 106 58 92Z", c, K2) + CI(82, 52, 4, INK, "") + CI(108, 52, 4, INK, "") + L("M84 70Q95 82 106 70", INK, 4)
    return ("-4 4 198 142", s)


# ---- 脳
def drop(x, y, k=1.0):
    return g(x, y, P("M0 -16Q13 2 13 10Q13 23 0 23Q-13 23 -13 10Q-13 2 0 -16Z", YE, K2), k)


def brain_make():
    return ("-24 -4 204 186", BRAINPATH + CI(82, 60, 30, YE, 'opacity=".45"') + CI(82, 60, 16, YE, K2) + drop(20, 146) + drop(60, 156, .85) + drop(140, 156, 1))


def brain_lit():
    s = BRAINPATH
    for x, y in ((38, 54), (74, 36), (108, 30), (92, 66), (132, 62), (58, 82), (112, 88)):
        s += CI(x, y, 15, YE, 'opacity=".45"') + CI(x, y, 8, YE, K2)
    return ("-2 -4 172 146", s)


FRONT = "M12 74Q4 50 24 36Q34 10 66 12Q54 40 60 62Q52 84 56 100Q44 104 36 94Q14 94 12 74Z"


def brain_front():
    return ("-10 -4 180 146", BRAINPATH + P(FRONT, YE, 'opacity=".82" stroke="#2B2B33" stroke-width="2"') + L("M8 22L-4 10M22 14L16 0M-2 42L-10 38", YE, 5))


def brain_cut():
    s = BRAINPATH + P(FRONT, "#8D94A1", 'opacity=".9" stroke="#2B2B33" stroke-width="2"')
    return ("-10 -4 180 146", s + f'<path d="M72 4Q58 40 66 62Q56 84 62 112" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="7 8"/>' + L("M52 46L78 72M78 46L52 72", PK, 9))


# ---- 背骨の関所
def spine(cmd):
    s = P("M104 100Q148 92 192 100Q218 106 220 132V232H78V132Q80 106 104 100Z", "#4B5A86", W2)
    s += L("M92 128Q58 150 26 176", "#4B5A86", 26) + CI(20, 180, 15, SKIN, K2)
    s += P("M100 50Q100 2 148 2Q196 2 196 50Q196 88 164 94V104H132V94Q100 88 100 50Z", SKIN, K2)
    s += g(112, 12, BRAINPATH, .44)
    s += "".join(R(138, 104 + i * 21, 20, 16, "#EDE8DA", 3, K2) for i in range(6))
    s += R(116, 160, 64, 10, YE if cmd else "#C9CDD6", 2, K2) + R(110, 150, 9, 30, "#C98B4F", 2, K2) + R(177, 150, 9, 30, "#C98B4F", 2, K2)
    s += L("M32 172Q80 150 104 164", INK, 14) + L("M32 172Q80 150 104 164M104 164l-16 -10M104 164l-17 6", PK, 9)
    s += CI(20, 180, 8, PK, "")
    if cmd:
        s += L("M140 150V86M140 86l-6 8M140 86l6 8", PK, 3) + L("M166 74V146", INK, 13) + L("M166 74V146M166 146l-11 -12M166 146l11 -12", YE, 8)
    else:
        s += L("M148 152V74", INK, 15) + L("M148 152V74M148 74l-12 13M148 74l12 13", PK, 10)
    return ("0 -4 226 240", s)


def gate():
    s = R(0, 20, 14, 100, "#C98B4F", 3, K2) + R(146, 20, 14, 100, "#C98B4F", 3, K2) + P("M-10 20L80 -8L170 20L160 30H0Z", "#5A6A94", K2)
    s += R(14, 34, 65, 84, YE, 2, K2) + R(81, 34, 65, 84, YE, 2, K2) + CI(70, 78, 5, INK, "") + CI(90, 78, 5, INK, "")
    return ("-14 -12 188 136", s)


# ---- 2階建て
def house(two, one):
    s = P("M-10 52L95 0L200 52Z", "#C0504D" if two else "none", W3 if two else DASH)
    s += R(8, 52, 174, 62, YE if two else "none", 0, K2 if two else DASH) + T(95, 95, "予想", 34, INK if two else "#ffffff77")
    s += R(8, 116, 174, 62, BL if one else "none", 0, K2 if one else DASH) + T(95, 159, "成分", 34, INK if one else "#ffffff77")
    return ("-14 -6 218 188", s)


def stair():
    s = P("M0 150V120H46V92H92V64H138V150Z", "#B08A5A", K2)
    s += f'<path d="M138 64V36H190V150H138" fill="none" {DASH}/>'
    s += L("M118 -6V26M118 26L98 62M118 26L150 30L166 52M118 4L92 -4M118 4L146 -14", "#2B2B33", 15) + L("M118 -6V26M118 26L98 62M118 26L150 30L166 52M118 4L92 -4M118 4L146 -14", "#fff", 10)
    s += CI(116, -28, 20, "#fff", K2) + CI(120, -30, 2.6, INK, "") + CI(130, -30, 2.6, INK, "") + CI(126, -20, 3.4, INK, "") + L("M178 58V84M178 84l-8 -9M178 84l8 -9", PK, 6)
    return ("-4 -52 200 206", s)


# ---- 病院の物
def pump():
    s = L("M50 0V170M20 170H80M22 6H78", "#C9CDD6", 7) + P("M6 14H42V56Q42 70 24 70Q6 70 6 56Z", "#DDF6FF", K2) + P("M7 38H41V56Q41 69 24 69Q7 69 7 56Z", BL, "")
    s += L("M24 70V92", BL, 4) + R(8, 90, 98, 58, "#3B4766", 8, W2) + R(18, 100, 52, 26, "#0E1A2E", 3, "") + T(44, 121, "2:30", 20, "#7CF29A") + CI(88, 108, 7, YE, "") + CI(88, 128, 7, PK, "")
    return ("0 -4 176 180", s + L("M106 126Q150 126 146 160", BL, 4) + L("M130 162H168", "#fff", 5))


def cut():
    s = R(0, 0, 190, 100, SKIN, 14, K2) + L("M56 50H134", "#C0392B", 5) + "".join(L(f"M{68+i*18} 40V60", "#2B2B33", 3) for i in range(4))
    return ("-4 -4 198 108", s)


def air():
    """空気の道を輪切りで: ふつう → せまい"""
    f = lambda x, r, c: CI(x, 60, 54, "#E8909A", W3) + CI(x, 60, r, "#1A2240", 'stroke="#2B2B33" stroke-width="2"') + L(f"M{x-r*.5} 60H{x+r*.5}M{x+r*.5} 60l-6 -6M{x+r*.5} 60l-6 6", c, 5)
    return ("0 0 300 120", f(58, 38, "#fff") + L("M126 60H170M170 60l-13 -11M170 60l-13 11", "#fff", 7) + f(240, 15, PK))


def dots():
    q = rnd(4)
    hot = set(q.sample(range(375), 10))
    s = "".join(CI(8 + (i % 25) * 16, 8 + (i // 25) * 13, 5.2, YE if i in hot else "#8D97B5", 'stroke="#fff" stroke-width="2"' if i in hot else "") for i in range(375))
    return ("-10 -10 420 208", box(420, 208).replace('x="0" y="0"', 'x="-10" y="-10"') + s)


# ---- 警報
def meter(x):
    s = P("M0 100Q0 0 100 0Q200 0 200 100V112H0Z", "#F4F6FA", K2) + "".join(P(f"M{a} L100 100Z", c, "") for a, c in (("18 100Q18 46 58 28", "#9AD6A0"), ("58 28Q100 6 142 28", "#FFE08A"), ("142 28Q182 46 182 100", PK)))
    s += CI(100, 100, 34, "#F4F6FA", "") + L("M100 100L150 48", INK, 7) + CI(100, 100, 11, INK, "")
    return ("-6 -8 212 126", s + (L("M34 8L166 108M166 8L34 108", "#D9303F", 14) if x else ""))


def alarm(on):
    s = CI(80, 74, 50, "#F4F6FA", K2) + CI(80, 74, 28, "#E03A48" if on else "#A7AFC0", K2) + CI(80, 74, 10, "#fff", 'opacity=".6"')
    if on:
        s += L("M18 34Q-2 74 18 114M142 34Q162 74 142 114M2 20Q-30 74 2 128M158 20Q190 74 158 128", PK, 8)
    else:
        s += L("M144 56Q154 74 144 92M16 56Q6 74 16 92", "#C9CDD6", 5)
    return ("-24 10 208 128", s)


def boot(inside):
    """作業靴とくぎ。inside=中が見えて、くぎは指の間"""
    base = "M20 0H84V58Q120 66 158 76Q184 84 184 112H20Z"
    s = P(base, "#ffffff22" if inside else "#B5793E", W3 if inside else K2) + R(14, 112, 174, 14, "#4A3A2E", 4, W2)
    if inside:
        s += P("M32 4H72V62Q96 72 120 78Q124 108 112 108H34Q26 60 32 4Z", SKIN, K2) + P("M116 80Q140 82 140 95Q140 106 116 108Z", SKIN, K2)
        s += g(150, 0, P("M0 84Q22 86 22 96Q22 106 0 108Z", SKIN, K2))
        nx = 145
    else:
        s += "".join(L(f"M56 {16+i*14}H82", "#fff", 4) for i in range(3))
        nx = 130
    s += L(f"M{nx} 146V34", INK, 11) + L(f"M{nx} 146V36", "#E3E8F0", 7) + P(f"M{nx-5} 40L{nx} 18L{nx+5} 40Z", "#E3E8F0", K2) + R(nx - 13, 144, 26, 7, "#E3E8F0", 2, K2)
    if not inside:
        s += L("M100 40L88 30M112 20L106 6M150 20L158 8M160 42L174 34", PK, 6)
    return ("0 -4 196 160", s)


# ---- 1784年の庭
def trees(fell):
    s = P("M-10 130H410V150H-10Z", "#5E8E4E", "")
    mag = 3
    for i in range(5):
        x = 36 + i * 82
        c = YE if i == mag else "#6FAE62"
        s += (CI(x, 52, 46, YE, 'opacity=".28"') if i == mag else "") + R(x - 6, 74, 12, 60, WOOD, 2, K2) + CI(x, 50, 32, c, K2) + CI(x - 18, 64, 18, c, "") + CI(x + 18, 64, 18, c, "")
        s += L(f"M{x-8} 38V54Q{x-8} 62 {x} 62Q{x+8} 62 {x+8} 54V38", "#C0392B", 6) if i == mag else ""
    if fell:
        s += g(86, 120, L("M0 0H46M46 0L74 6M46 0L72 -8M8 0L24 -14", INK, 13) + L("M0 0H46M46 0L74 6M46 0L72 -8M8 0L24 -14", "#fff", 9) + CI(-14, -2, 13, "#fff", K2) + L("M-20 -6l5 5M-15 -6l-5 5M-11 -6l5 5M-6 -6l-5 5", INK, 2))
    return ("-10 0 420 152", s)


def ume():
    s = P("M6 74Q82 150 158 74Z", "#EDE6D6", K2) + f'<ellipse cx="82" cy="74" rx="76" ry="16" fill="#FBF7EC" {K2}/>'
    s += P("M40 50Q38 18 78 16Q124 14 126 48Q126 82 84 84Q42 82 40 50Z", "#D83A4A", K2) + L("M56 38Q66 46 58 58M76 28Q84 42 74 54M98 30Q94 44 104 56M78 66Q90 70 100 66M112 44Q108 54 114 62", "#9E1F33", 4) + CI(64, 32, 5, "#fff", 'opacity=".5"')
    return ("0 8 164 110", s)


def drawer():
    """頭の中の引き出し。黄色い粒が出る"""
    s = P("M20 150V120Q-4 96 0 60Q6 0 72 0Q140 0 144 62L160 90L144 96V118Q140 130 116 126V150Z", "#E7C6A4", K2)
    s += R(26, 26, 84, 26, "#A9713F", 3, K2) + CI(68, 39, 4, YE, "") + R(26, 88, 84, 22, "#A9713F", 3, K2) + CI(68, 99, 4, YE, "")
    s += R(26, 54, 84, 30, "#4A3020", 2, K2) + P("M26 62H110L122 90H14Z", "#C98B4F", K2) + CI(68, 77, 4.5, YE, K2)
    s += "".join(CI(x, y, 9, YE, K2) for x, y in ((40, 58), (60, 54), (80, 56), (98, 58)))
    return ("-6 -6 172 160", s)


def glass():
    s = P("M4 0H86L76 116Q75 122 68 122H22Q15 122 14 116Z", "#ffffff33", W3) + P("M9 38Q28 30 46 38T83 38L76 110Q75 115 68 115H22Q15 115 14 110Z", BL, "")
    return ("-6 -6 102 134", s + L("M22 52L27 98", "#fff", 5))


# ---- 組み直し(2026年12月30日)で足した、1画面に1つの大きな図 ----
ic, tip, man = ji.ic, ji.tip, ji.man
AR = lambda x1, y1, x2, y2, c="#fff", w=7: L(f"M{x1} {y1}L{x2} {y2}", c, w) + tip(x2, y2, __import__("math").atan2(y2 - y1, x2 - x1), c, w)
pic = lambda k, x, y, z: g(x, y, os_.FIG_[k][1], z)
pill = lambda x, y, k=1, c="#fff": g(x, y, f'<ellipse cx="0" cy="8" rx="26" ry="17" fill="#DDE1E8" {K2}/><ellipse rx="26" ry="17" fill="{c}" {K2}/>', k)


def eraser():
    s = pill(44, 60, 1.6) + AR(100, 62, 132, 62) + "".join(CI(x, y, 13, YE, K2) for x, y in ((170, 36), (206, 66), (166, 92)))
    s += L("M152 20L222 108M222 20L152 108", PK, 11)
    return ("-6 6 330 120", s + g(276, 64, f'<rect x="-30" y="-15" width="60" height="30" rx="15" fill="{PK}" {K2}/><path d="M0 -15V15" stroke="{INK}" stroke-width="3"/>', 1.1, -28))


def scales(tilt):
    d = 22 if tilt else 0
    s = R(154, 26, 12, 136, "#C9CDD6", 4, K2) + P("M114 172Q160 142 206 172Z", "#C9CDD6", K2) + L(f"M50 {46-d}L270 {46+d}", "#2B2B33", 13) + L(f"M50 {46-d}L270 {46+d}", "#C9CDD6", 8) + CI(160, 44, 11, YE, K2)
    for x, y, c, t in ((50, 46 - d, YE, "塩水"), (270, 46 + d, BL, "モルヒネ")):
        s += L(f"M{x} {y}L{x-42} {y+62}M{x} {y}L{x+42} {y+62}", "#fff", 3) + P(f"M{x-52} {y+62}H{x+52}Q{x+42} {y+88} {x} {y+88}Q{x-42} {y+88} {x-52} {y+62}Z", "#fff", K2)
        s += P(f"M{x} {y+16}Q{x+18} {y+36} {x+18} {y+46}A18 18 0 0 1 {x-18} {y+46}Q{x-18} {y+36} {x} {y+16}Z", c, K2) + T(x, y + 82, t, 17, INK)
    return ("-10 6 340 172", s)


def four():
    f = lambda x, on: g(x, 0, CI(30, 30, 21, SKIN, K2) + P("M8 24Q8 2 30 2Q52 2 52 24Q30 16 8 24Z", "#6B7A4A", K2) + CI(23, 32, 2.6, INK, "") + CI(37, 32, 2.6, INK, "") + L("M23 41Q30 46 37 41" if on else "M23 44Q30 39 37 44", INK, 3) + P("M0 104V78Q2 54 30 54Q58 54 60 78V104Z", "#7F8F58" if on else "#6A7080", K2) + R(-2, 74, 64, 13, "#fff", 3, K2), 1)
    s = "".join(f(i * 76, i < 3) for i in range(4))
    return ("-6 -8 300 142", s + "".join(L(f"M{20+i*76} 118L{28+i*76} 127L{44+i*76} 110", YE, 7) for i in range(3)))


def ankle():
    s = P("M40 0H92V66Q92 92 130 98Q160 104 160 124H40Z", SKIN, K2) + CI(66, 92, 27, PK, 'opacity=".55"') + "".join(L(d, PK, 7) for d in ("M20 70L4 60", "M18 94H-2", "M24 118L8 130"))
    s += R(28, 124, 152, 11, "#8D94A1", 3, W2) + g(94, 52, ic("adhesive-bandage", -14, -14, 1.5)) 
    return ("-10 -6 200 148", s)


def calm():
    s = g(20, 0, os_.FIG_["alarm"][1], .9) + AR(186, 66, 214, 66) + ic("adhesive-bandage", 226, 18, 3) + AR(334, 66, 362, 66) + g(372, 0, os_.FIG_["alarm_off"][1], .9)
    return ("-8 0 534 136", s)


def teate():
    s = P("M0 40H130Q176 40 180 80V150H128V92H0Z", SKIN, K2) + CI(150, 62, 24, PK, 'opacity=".55"') + R(118, 104, 72, 50, "#5B7FB8", 6, K2)
    s += g(150, -8, ic("raised-hand", 0, 0, 2.6), 1, 0) + "".join(L(d, YE, 6) for d in ("M120 20L108 6", "M104 34H88", "M244 20L256 6"))
    return ("-6 -16 276 176", s)


def fire_quiet():
    return ("0 -4 320 140", ic("fire", 0, 0, 4) + g(150, 0, os_.FIG_["alarm_off"][1], .95) + L("M176 20L278 122", PK, 9))


def knob():
    import math
    s = CI(100, 90, 58, "#3B4766", W3) + CI(100, 90, 42, "#5B6A92", W2) + L("M100 90L72 60", YE, 10)
    for i in range(11):
        a = math.radians(-220 + i * 26)
        s += L(f"M{100+72*math.cos(a):.0f} {90+72*math.sin(a):.0f}L{100+84*math.cos(a):.0f} {90+84*math.sin(a):.0f}", YE if i < 5 else "#8D94A1", 7)
    return ("0 0 200 160", s + T(34, 156, "小", 24, "#fff") + T(166, 156, "大", 24, "#fff"))


def half():
    f = lambda x, on: g(x, 0, CI(22, 22, 20, "#fff" if on else "#7D8694", K2) + CI(15, 22, 2.4, INK, "") + CI(29, 22, 2.4, INK, "") + L("M15 30Q22 35 29 30" if on else "M15 32Q22 28 29 32", INK, 2.6) + P("M-2 92V68Q0 46 22 46Q44 46 46 68V92Z", "#fff" if on else "#7D8694", K2) + (g(22, 72, f'<ellipse rx="13" ry="8" fill="{YE}" {K2}/>') if on else ""))
    return ("-8 -4 464 102", "".join(f(i * 57, i < 4) for i in range(8)))


def lots():
    f = lambda x, y, c: g(x, y, CI(0, 0, 11, c, K2) + P("M-15 32Q-15 14 0 14Q15 14 15 32Z", c, K2))
    s = "".join(f(110 + i * 34, 14, "#fff") for i in range(4)) + R(126, 60, 70, 48, "#A9713F", 6, W2) + R(142, 56, 38, 9, INK, 4, "") + T(161, 94, "くじ", 24, "#fff")
    s += AR(120, 100, 84, 122) + AR(202, 100, 238, 122)
    s += "".join(f(14 + i * 34, 142, BL) for i in range(3)) + "".join(f(242 + i * 34, 142, YE) for i in range(3))
    return ("-8 -4 340 184", s)


def blind():
    f = lambda x, w: g(x, 0, P("M-6 130V98Q-4 66 40 66Q84 66 86 98V130Z", "#fff" if w else "#7FA8D8", K2) + CI(40, 36, 31, SKIN, K2) + P("M10 32Q8 2 40 2Q72 2 70 32Q56 16 40 18Q24 16 10 32Z", "#4A3A2E", "") + R(8, 28, 64, 17, NAVY, 4, W2) + L("M32 55Q40 59 48 55", INK, 3) + (L("M22 70Q24 96 40 96Q56 96 58 70", "#5B6A92", 5) if w else ""))
    s = f(10, True) + f(210, False) + pill(160, 92, 1.1) + T(160, 74, "？", 32, YE)
    return ("-2 -4 304 138", s + T(50, 122, "医者", 19, INK) + T(250, 122, "患者", 19, INK))


def natural():
    s = box(280, 156) + L("M34 14V130H266", "#fff", 5)
    s += poly([(40 + i * 5.5, 118 - 88 * __import__("math").exp(-((i - 14) / 9) ** 2)) for i in range(41)], PK, 6)
    s += pill(150, 24, .75) + L("M120 26H128", "#fff", 0) + T(76, 30, "つらさ", 18, PK) + T(236, 150, "日がたつ", 17, "#fff")
    return ("-4 -4 288 164", s)


def ritual():
    s = g(0, 14, os_.FIG_["bottle_med"][1], .84) + AR(100, 70, 128, 70) + g(142, 14, os_.FIG_["glass"][1], .92) + AR(238, 70, 266, 70) + ic("relieved-face", 280, 16, 3.3)
    return ("-6 -18 398 156", s)


def build2():
    v, s = os_.FIG_["house_both"]
    x, y, w, h = map(float, v.split())
    return (f"{x} {y-4} {w+90} {h+4}", s + g(x + w + 36, y + h - 74, man(0, 0, 1, "M0 26L-12 60M0 26L12 60", "M0 6L-26 -8M0 6L20 20") + R(-40, -22, 22, 14, "#8D94A1", 2, K2) + L("M-29 -8L-24 12", WOOD, 6)))


F = os_.FIG
F.clear()
F.update({
    "tab_full": tab(True), "tab_empty": tab(False), "tag250": tagged("2ドル50", True), "tag10": tagged("10セント", False),
    "bottle_gi": ("-4 -4 108 148", bottle(txt="偽薬")), "bottle_med": ("-4 -34 108 178", bottle("#C98B4F", txt="薬").replace(R(22, 0, 56, 22, "#5AA0D8", 4, K2), g(30, -26, R(22, 0, 56, 22, "#5AA0D8", 4, K2), 1, 14))),
    "bottles": bottles(), "box_gold": gold(), "ptp": ptp(),
    "pain_up": pain("up"), "pain_back": pain("back"), "pain_flat": pain("flat"), "lock_mor": lock("mor"), "lock_nal": lock("nal"), "lock_end": lock("end"),
    "brain_make": brain_make(), "brain_lit": brain_lit(), "brain_front": brain_front(), "brain_cut": brain_cut(), "spine0": spine(False), "spine1": spine(True), "gate": gate(),
    "house_both": house(True, True), "house_2": house(True, False), "house_1": house(False, True), "stair": stair(), "pump": pump(), "cut": cut(), "air_n": air(), "dots375": dots(),
    "meter": meter(False), "meter_x": meter(True), "alarm": alarm(True), "alarm_off": alarm(False), "nail_boot": boot(False), "nail_toe": boot(True),
    "trees0": trees(False), "trees1": trees(True), "ume": ume(), "drawer": drawer(), "glass": glass(),
})
os_.FIG_ = dict(F)
F.update({
    "eraser": eraser(), "scale": scales(False), "scale12": scales(True), "four": four(), "ankle": ankle(), "calm": calm(), "teate": teate(), "fire_quiet": fire_quiet(), "knob": knob(),
    "half": half(), "lots": lots(), "blind": blind(), "natural": natural(), "ritual": ritual(), "build2": build2(),
})
if __name__ == "__main__":
    os_.main()
