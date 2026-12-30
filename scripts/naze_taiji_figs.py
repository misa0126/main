"""胎児の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_taiji_figs.py scripts/naze_taiji_scenes.txt <作業フォルダ>
色: 水色=お母さんの物、オレンジ=お父さんからの物(他人)、薄赤=攻撃、黄=合図・守る。体=会社、免疫=警備員、HLA=首から下げた身分証
部品は naze_myouji_figs.py(人・字)・naze_zou_gan_figs.py(警備員)、書き出しは naze_osu_figs.py を使う"""
import importlib.util, math
from pathlib import Path


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    m = importlib.util.module_from_spec(spec)
    m.lines_only = True
    spec.loader.exec_module(m)
    return m


my, zg = load("naze_myouji_figs"), load("naze_zou_gan_figs")
os_, P, L, CI, g, one, T, R = my.os_, my.P, my.L, my.CI, my.g, my.one, my.T, my.R
B, O, RD, Y, GN, PU, GY, INK, SKIN = my.B, os_.O, my.RD, my.Y, my.GN, my.PU, my.GY, my.INK, my.SKIN
CELL, NUC, CROSS = "#FBE3D6", "#E7B9A4", my.mj.pk.CROSS


def eyes(x, y, d=8, m="ok", c=INK, r=2.4):
    s = CI(x - d, y, r, c, "") + CI(x + d, y, r, c, "")
    q = {"ok": f"M{x-4} {y+5}Q{x} {y+9} {x+4} {y+5}", "sad": f"M{x-4} {y+9}Q{x} {y+5} {x+4} {y+9}", "flat": f"M{x-3} {y+7}H{x+3}"}[m]
    return s + L(q, c, 2) + CI(x - d - 5, y + 5, 2.6, "#FF9EA8", 'opacity=".55"') + CI(x + d + 5, y + 5, 2.6, "#FF9EA8", 'opacity=".55"')


def badge(l, r=None, k=1, q=False):
    """首から下げる身分証。左半分の色 l、右半分の色 r。34×44"""
    r = r or l
    s = R(0, 0, 34, 44, "#FFFDF4", 5) + R(3, 3, 14.2, 38, l, 0, "") + R(17, 3, 14, 38, r, 0, "")
    s += R(8, 9, 18, 18, "#FFFDF4", 3, "") + (T(17, 24, "？", 15) if q else CI(17, 15, 4, INK, "") + P("M10 26Q10 20 17 20Q24 20 24 26Z", INK, "")) + L("M9 34H25", "#FFFDF4", 3)
    return g(0, 0, s, k)


def ticket(k=1):
    """黄色い通行証(「攻撃しないで」の合図)。44×34"""
    return g(0, 0, R(0, 0, 44, 34, Y, 5) + CI(22, 17, 11, "#FFFDF4", "") + L("M16 17L21 22L29 12", "#3E9A4B", 4), k)


def blob(c=CELL, n=NUC, m="ok"):
    """丸い細胞 80×80"""
    return P("M40 4Q66 2 74 26Q82 54 58 72Q32 84 12 64Q-4 38 12 16Q24 4 40 4Z", c) + P("M40 14Q58 14 60 28Q58 20 40 20Q24 20 20 30Q22 14 40 14Z", "#fff", 'opacity=".45"') + CI(20, 58, 6.5, n, 'opacity=".8"') + eyes(40, 34, 10, m)


def wearing(card, c=CELL, m="ok", k=.8):
    """身分証を首から下げた細胞"""
    return blob(c, NUC, m) + L("M18 52L40 66L62 52", "#fff", 5) + L("M18 52L40 66L62 52", "#5A6478", 2.5) + g(40 - 17 * k, 62, card, k)


tcell = lambda: zg.guard("#3F7FD9")


def nk():
    """黒メガネの、紫の殺し屋(NK細胞)"""
    s = P("M12 76Q8 52 34 52Q60 52 56 76Z", "#5B4A7A") + P("M34 52L27 58L34 72L41 58Z", "#fff", "") + P("M34 57L31 61L34 73L37 61Z", INK, "")
    s += CI(34, 34, 24, PU) + P("M8 20Q34 12 60 20L56 25Q34 18 12 25Z", INK) + P("M16 19Q16 2 34 2Q52 2 52 19Q34 14 16 19Z", INK)
    return s + R(16, 28, 16, 11, INK, 4, "") + R(36, 28, 16, 11, INK, 4, "") + L("M30 32H38", INK, 3) + L("M20 31L24 35M40 31L44 35", "#fff", 1.8) + L("M28 47Q34 51 40 47", INK, 2.4)


def treg(hand=True):
    """緑のブレーキ役。手のひらを出して止める"""
    s = P("M10 76Q8 50 34 50Q60 50 58 76Z", "#3E9A4B") + CI(34, 32, 23, "#9BE59B") + eyes(34, 32, 9)
    s += P("M12 24Q12 4 34 4Q56 4 56 24Q34 16 12 24Z", "#3E9A4B") + CI(34, 12, 4.5, Y)
    if hand:
        s += L("M54 62L76 48", "#fff", 14) + L("M54 62L76 48", "#3E9A4B", 9) + "".join(L(f"M{80+dx} {40+dy}L{80+dx*2.6} {30+dy*1.6}", "#fff", 9) for dx, dy in ((-5, 2), (-1, 0), (3, 0), (7, 3)))
        s += CI(81, 45, 10, "#9BE59B") + "".join(L(f"M{80+dx} {40+dy}L{80+dx*2.6} {30+dy*1.6}", "#9BE59B", 5.5) for dx, dy in ((-5, 2), (-1, 0), (3, 0), (7, 3)))
    return s


def baby(l=B, r=O, m="sleep", mark=""):
    """まるまった赤ちゃん。左半分=お母さんの色、右半分=お父さんの色。100×104"""
    body = "M50 40Q84 38 84 68Q84 98 50 98Q16 98 16 68Q16 38 50 40Z"
    s = f'<defs><clipPath id="hl"><rect x="0" y="0" width="50" height="110"/></clipPath><clipPath id="hr"><rect x="50" y="0" width="60" height="110"/></clipPath></defs>'
    s += P(body, l) + f'<g clip-path="url(#hr)">{P(body, r, "")}</g>' + P(body, "none")
    s += CI(28, 92, 9, SKIN) + CI(72, 92, 9, SKIN) + CI(22, 66, 8, SKIN) + CI(78, 66, 8, SKIN)
    s += CI(50, 30, 27, SKIN) + L("M50 3Q58 -5 60 4Q59 9 54 7", "#6B4A35", 3.5)
    s += L("M36 31Q40 35 44 31M56 31Q60 35 64 31", INK, 2.6) if m == "sleep" else L("M36 33Q40 29 44 33M56 33Q60 29 64 33", INK, 2.6)
    s += CI(33, 38, 4, "#FF9EA8", 'opacity=".6"') + CI(67, 38, 4, "#FF9EA8", 'opacity=".6"') + L("M46 41Q50 45 54 41" if m == "sleep" else "M45 44Q50 39 55 44", INK, 2.4)
    return s + (CI(50, 74, 13, "#fff", "") + T(50, 82, mark, 24, RD) if mark else "")


def kidney(bad=False):
    s = P("M44 8Q82 6 84 48Q84 92 48 92Q26 92 30 72Q34 60 46 54Q50 48 44 42Q28 36 26 24Q28 8 44 8Z", O if not bad else "#D98A66")
    s += L("M44 48H22Q14 48 14 60V92", "#FFE1A8", 6) + P("M52 18Q72 20 73 42Q66 26 50 26Z", "#fff", 'opacity=".45"') + eyes(62, 48, 8, "sad" if bad else "ok")
    return s + (CROSS(56, 50, 26) if bad else "")


def brain(hair_c="#4B3527", cell_c=O):
    """横顔ではなく正面の頭。中の脳に、子どもの細胞が1つ"""
    s = P("M14 100Q14 82 50 82Q86 82 86 100Z", B) + CI(50, 48, 42, SKIN) + P("M18 38Q16 10 50 10Q84 10 82 38Q82 48 70 47Q60 54 50 48Q40 54 30 47Q18 48 18 38Z", "#F7A8B8")
    s += L("M50 13V46M32 22Q38 28 32 35M42 18Q38 24 44 30M68 22Q62 28 68 35", "#D9708A", 2.5)
    return s + eyes(50, 62, 14) + CI(59, 30, 11, cell_c) + eyes(59, 28, 4, "ok", INK, 1.5)


def limb():
    return P("M0 30Q0 14 16 14H150Q170 14 172 30Q170 48 150 48H16Q0 48 0 30Z", SKIN) + CI(170, 24, 9, SKIN) + R(150, 13, 34, 36, SKIN, 14) + "".join(L(f"M168 {y}H182", "#E0A985", 1.8) for y in (22, 30, 38))


def arm(days, n):
    """腕に移した皮ふ(オレンジ)がだめになる。左=移した直後 → 右=はがれた"""
    s = g(0, 14, limb()) + g(0, 0, P("M52 34H96V56H52Z", O) + L("M52 34H96V56H52Z", INK, 1.8))
    s += L("M200 44H226M218 36L227 44L218 52", RD, 6)
    s += g(240, 14, limb()) + P("M292 34L308 38L318 33L336 36V56L322 53L310 58L292 54Z", "#8A5A4A") + CROSS(314, 45, 13)
    return s + (g(118, -30, tcell(), .55) if n > 1 else "") + (g(150, -30, tcell(), .55) if n > 1 else "")


def mom(mark="", m="ok"):
    """お腹の大きいお母さん(横にふくらんだ正面)。70×124"""
    s = P("M10 14Q2 42 12 54H22V14ZM58 14Q66 42 56 54H46V14Z", "#4B3527") + P("M20 40Q12 62 8 84Q6 112 34 112Q62 112 60 84Q56 62 48 40Z", B) + P("M22 108H31V122H22ZM37 108H46V122H37Z", SKIN)
    s += CI(34, 84, 20, "#BFE9FB", "") + CI(34, 22, 18, SKIN) + eyes(34, 24, 7, m) + P("M15 24Q12 2 34 2Q56 2 53 24Q46 10 34 11Q22 10 15 24Z", "#4B3527")
    return s + (CI(34, 84, 14, "#fff", "") + T(34, 92.5, mark, 26, INK) if mark else L("M34 92C18 82 24 72 34 79C44 72 50 82 34 92Z", RD, 0) + P("M34 94C16 82 24 71 34 79C44 71 52 82 34 94Z", RD, ""))


def placenta(ticketed=False):
    """丸くて平たい胎盤と、へその緒。100×104"""
    s = P("M8 40Q6 8 50 8Q94 8 92 40Q90 62 50 62Q10 62 8 40Z", "#E58A7B") + P("M18 38Q18 18 50 18Q82 18 82 38Q80 52 50 52Q20 52 18 38Z", "#F2A89B", "")
    s += L("M50 36L30 26M50 36L70 26M50 36L28 42M50 36L72 42M50 36V22", "#B8475A", 3) + L("M50 38Q34 58 52 72Q70 84 54 102", "#fff", 13) + L("M50 38Q34 58 52 72Q70 84 54 102", "#F6D3AE", 8.5) + L("M48 48Q52 58 46 60M52 70Q60 74 58 84", RD, 2.4)
    return s


def wall(kind):
    """tile=タイルの壁(継ぎ目から警備員が入る) one=継ぎ目のない壁 hole=小さな細胞が通りぬける"""
    s = ""
    if kind == "tile":
        for i in range(5):
            s += R(60, 4 + i * 28, 30, 24, B, 4) + CI(75, 16 + i * 28, 5, "#2F7FA8", "")
        return s + g(4, 40, tcell(), .72) + L("M52 58H112M102 49L113 58L102 67", RD, 6)
    s = P("M58 4H92V142H58Z", "#F2A89B") + "".join(CI(75, y, 5, "#B8475A", "") for y in (16, 38, 58, 88, 108, 130))
    if kind == "one":
        return s + g(2, 40, tcell(), .72) + CROSS(110, 73, 10)
    return s + R(56, 63, 38, 20, "#3A3F55", 9) + g(98, 60, blob(O), .34) + g(62, 60, blob(O), .3) + L("M44 73H20M30 64L19 73L30 82", O, 6)


def cell_son():
    return blob(O, "#C97A20")


def y27():
    """カレンダーに27年"""
    s = R(0, 8, 92, 82, "#FFFDF4", 8) + P("M0 30V16Q0 8 8 8H84Q92 8 92 16V30Z", RD) + L("M24 2V16M68 2V16", "#5A6478", 6)
    return s + T(46, 76, "27年", 36)


def antibody():
    s = "M30 62V36L10 12M30 36L50 12"
    return L(s, "#fff", 17) + L(s, Y, 11) + CI(10, 11, 7, "#FFF3B0") + CI(50, 11, 7, "#FFF3B0") + eyes(30, 44, 4, "ok", INK, 1.5).replace('opacity=".55"', 'opacity="0"')


def people(n, per, hit):
    s = ""
    for i in range(n):
        x, y, c = i % per * 15, i // per * 27, (Y if i == hit else "#8FA3C7")
        s += CI(x + 6, y + 5, 4.6, c, "") + P(f"M{x+1} {y+23}V{y+15}Q{x+1} {y+10.5} {x+6} {y+10.5}Q{x+11} {y+10.5} {x+11} {y+15}V{y+23}Z", c, "")
    return (f"-3 -3 {per*15+3} {n//per*27+3}", s)


def id_ab(show):
    """A と B の札が付いた細胞(show=False で外れて足もとに落ちている)"""
    s = blob(CELL if show else "#E9E6EE", NUC)
    f = lambda x, y, t, c, r=0: g(x, y, R(-13, -13, 26, 26, c, 5) + T(0, 8.5, t, 23), 1, r)
    return s + (L("M8 40L-10 40M72 40L90 40", GY, 4) + f(-18, 40, "A", B) + f(98, 40, "B", O) if show else L("M8 40L-6 40M72 40L86 40", GY, 4) + f(-10, 86, "A", "#9AA3B5", -18) + f(90, 86, "B", "#9AA3B5", 16))


def vessel(w, coil):
    if coil:
        d = "M8 100Q-6 70 26 68Q58 66 40 48Q22 34 48 26Q74 18 60 2"
        return L(d, "#fff", w + 5) + L(d, "#D94F5C", w) + L(d, "#FF9AA2", w * .3)
    return P("M22 2Q26 50 4 100H96Q74 50 78 2Z", "#D94F5C") + P("M34 2Q36 52 22 100H78Q64 52 66 2Z", "#FF9AA2", "") + "".join(CI(x, y, 6.5, "#C22F40", "") + CI(x, y, 3, "#E8707C", "") for x, y in ((44, 20), (57, 40), (42, 58), (60, 72), (40, 86)))


def mouse(c="#C9CDD6", patch=None):
    s = L("M84 44Q104 44 102 28Q100 18 110 14", "#F2A7B5", 4) + P("M8 46Q18 16 54 14Q90 14 90 48Q88 58 70 58H22Q10 58 8 46Z", c) + CI(36, 14, 11, c) + CI(36, 14, 6, "#F7C2CC", "") + CI(8, 45, 4, "#F2A7B5", "") + CI(23, 35, 2.8, INK, "") + L("M16 47Q20 50 24 47", INK, 2)
    return s + (P("M52 20Q70 18 74 32Q68 42 54 38Q46 28 52 20Z", patch) if patch else "")


def heart(x, y, k=1):
    return g(x, y, P("M0 10C-16 0 -9 -12 0 -4C9 -12 16 0 0 10Z", RD), k)


def womb_mouse():
    s = mouse() + CI(60, 38, 17, "#FFE3EA") + g(50, 32, mouse("#E9ECF2"), .17) + g(48, 37, mouse("#E9ECF2"), .15)
    return s + g(74, -42, blob(O), .4) + L("M88 -6L74 14M72 4L73 15L84 12", O, 4)


def shell():
    s = P("M50 2Q90 10 92 62Q90 108 50 110Q10 108 8 62Q10 10 50 2Z", "#EAF7FF", 'stroke="#fff" stroke-width="5"') + P("M50 10Q82 18 84 62Q82 100 50 102Q18 100 16 62Q18 18 50 10Z", "none", f'stroke="{B}" stroke-width="3" stroke-dasharray="7 5"')
    return s + P("M34 44Q30 26 48 26Q66 28 64 46Q78 54 72 74Q62 90 44 84Q34 78 40 66Q50 66 52 58Q40 58 34 44Z", "#F5A9A9") + CI(47, 42, 2.8, INK, "") + L("M58 66L48 72M66 78L56 84", "#D97A7A", 4)


def virus(c=PU, m=True):
    s = "".join(L(f"M{45+24*math.cos(a):.1f} {45+24*math.sin(a):.1f}L{45+36*math.cos(a):.1f} {45+36*math.sin(a):.1f}", "#fff", 9) + L(f"M{45+24*math.cos(a):.1f} {45+24*math.sin(a):.1f}L{45+36*math.cos(a):.1f} {45+36*math.sin(a):.1f}", Y, 5) + CI(round(45 + 38 * math.cos(a), 1), round(45 + 38 * math.sin(a), 1), 5.5, Y) for a in [i * math.pi / 4 + .2 for i in range(8)])
    return s + CI(45, 45, 26, c) + eyes(45, 43, 9)


def virus_in():
    """ウイルスが道具(黄)で細胞の膜にくっつく"""
    return g(62, 6, blob(CELL, NUC, "sad"), 1.3) + g(-8, 14, virus(), .9) + L("M66 54H76", Y, 12)


def fuse():
    """細胞どうしがとけ合って1つの膜に"""
    s = P("M6 40Q6 8 38 10Q54 12 64 20Q74 12 92 10Q108 10 122 20Q134 10 152 12Q176 16 174 42Q172 70 146 70Q130 70 120 62Q108 70 92 70Q74 70 62 62Q52 70 36 70Q8 70 6 40Z", "#F2A89B")
    return s + "".join(CI(x, 40, 11, "#B8475A", "") + CI(x - 3, 37, 3, "#fff", 'opacity=".5"') for x in (36, 91, 146)) + "".join(L(f"M{x} 16V8M{x} 64V72", Y, 5) for x in (63, 120))


def egg():
    return CI(50, 50, 46, "#FFE1A8", 'stroke="#fff" stroke-width="6" opacity=".75"') + CI(50, 50, 33, O) + CI(56, 44, 11, "#FFF3D6", "") + eyes(46, 58, 8)


def plane():
    s = P("M4 50Q4 38 26 36L98 30Q112 30 112 40Q110 54 90 56L28 62Q6 62 4 50Z", "#7E8F6B") + P("M88 32L98 6H110L108 36Z", "#7E8F6B") + P("M40 52L70 84H84L68 48Z", "#667657") + P("M30 37Q34 24 48 27L56 34Z", "#CFEAF5") + CI(76, 44, 7, "#fff", "") + CI(76, 44, 3.5, B, "") + L("M3 34V66", "#D9DDE5", 4)
    return g(0, 14, s, 1, 14) + g(100, 0, P("M0 40Q-10 26 4 18Q2 4 18 6Q24 -8 38 2Q52 6 46 20Q54 34 38 38Q28 48 16 42Z", "#6A6F7C") + P("M4 40Q0 30 10 28Q10 18 20 22Q30 26 24 38Q16 48 4 40Z", "#FF9A3D", ""))


eat = lambda: R(0, 0, 44, 34, Y, 5) + CI(22, 17, 12, "#fff", "") + L("M15 13Q22 24 29 13", RD, 3.5) + L("M12 27L32 7", RD, 3.5)
hold = lambda c, card, m="ok": blob(c, NUC, m) + g(54, 46, card, .95)

os_.FIG.clear()
os_.FIG.update({
    "tcell": one(tcell(), "0 0 60 70"), "tcell_sleep": one(zg.guard("#3F7FD9", "sleep") + T(62, 16, "z", 20, "#fff") + T(74, 4, "z", 15, "#fff"), "0 -12 84 82"),
    "nk": one(nk(), "2 -2 64 80"), "treg": one(treg(), "4 0 102 80"),
    "treg4": ("0 0 300 80", "".join(g(i * 74, 0, treg(False)) for i in range(4))),
    "baby": one(baby(), "8 -8 84 114"), "baby_o": one(baby(O, O), "8 -8 84 114"), "baby_p1": one(baby(mark="＋"), "8 -8 84 114"), "baby_p2": one(baby(m="sad", mark="＋"), "8 -8 84 114"),
    "kidney_x": one(kidney(True), "8 2 82 96"), "kidney_h": one(kidney(), "8 2 82 96"), "brain_cell": one(brain(), "4 2 92 100"),
    "cells_id": ("-2 0 256 104", "".join(g(i * 86, 0, wearing(badge(B)), .98) for i in range(3))), "cell_other": one(wearing(badge(O, q=False), CELL, "sad"), "0 0 80 102"),
    "plane": one(plane(), "-24 -10 180 130"), "arm1": one(arm(14, 1), "-3 14 430 52"), "arm2": one(arm(5, 2), "-3 -32 430 98"),
    "id_o": one(badge(O), "-2 -2 38 48"), "id_b": one(badge(B), "-2 -2 38 48"), "id_h": one(badge(O, B), "-2 -2 38 48"),
    "mom": one(mom(), "0 0 68 124"), "mom_minus": one(mom("－"), "0 0 68 124"), "placenta": one(placenta(), "2 4 96 104"),
    "wall_tile": one(wall("tile"), "0 0 120 146"), "wall_one": one(wall("one"), "0 0 126 146"), "wall_hole": one(wall("hole"), "10 0 122 146"),
    "cell_son": one(cell_son(), "0 0 80 80"), "y27": one(y27(), "-3 -2 98 95"), "antibody": one(antibody(), "-2 0 64 72"), "p200": people(200, 25, 87),
    "c_ab": one(id_ab(True), "-34 0 148 80"), "c_none": one(id_ab(False), "-30 0 140 104"), "c_pass": one(hold(CELL, ticket()), "0 0 100 82"), "c_eat": one(hold("#E9E6EE", eat()), "0 0 100 82"), "c_o": one(wearing(badge(O), CELL, "sad"), "0 0 80 102"),
    "v_thin": one(vessel(9, True), "-6 -4 84 110"), "v_wide": one(vessel(0, False), "0 0 100 102"),
    "mice_same": ("-2 0 262 62", mouse() + heart(126, 34, 1.3) + g(142, 0, mouse())), "mice_diff": ("-2 0 262 62", mouse() + heart(126, 34, 1.3) + g(142, 0, mouse(O))),
    "mouse_womb": one(womb_mouse(), "0 -46 116 108"), "mouse_patch": one(mouse(patch=O), "0 0 116 62"),
    "shell": one(shell(), "4 -2 92 116"), "virus": one(virus(), "-2 -2 94 94"), "virus_b": one(virus("#FF9EB5"), "-2 -2 94 94"), "virus_in": one(virus_in(), "-10 6 178 106"),
    "fuse": one(fuse(), "2 4 176 72"), "egg": one(egg(), "0 0 100 100"), "pass": one(ticket(), "-2 -2 48 38"),
    "hito": ("-2 -6 112 112", my.guy("#5CA5EE", "#4B3527") + g(56, 0, my.lady("#FF9EB5", "#4B3527"))),
    "cancer": one(blob("#D9707A", "#8E2F3D", "flat") + L("M22 20L34 26M58 20L46 26", INK, 3) + g(54, 46, ticket(), .95), "0 0 100 82"),
})

# ---- 2026年12月30日に組み直したときの大きな図(同じ画面で育てる・入れかえる図は、見えない点 cor で大きさをそろえる) ----
cor = lambda w, h: f'<path d="M1 1H3M{w-3} {h-1}H{w-1}" stroke="#fff" stroke-width="2" opacity=".03"/>'


def office(step):
    """体=会社。1=身分証を下げた細胞 2=警備員 3=よそ者を追い出す。420×200"""
    s = cor(420, 200) + R(4, 20, 262, 172, "#E8EEF7", 10) + R(4, 8, 262, 24, "#8FA3C7", 8) + "".join(R(22 + i * 62, 44, 40, 24, "#BFE3F7", 4, "") for i in range(4)) + R(12, 178, 246, 10, "#B9C4D6", 3, "")
    s += "".join(g(16 + i * 64, 84, wearing(badge(B)), .86) for i in range(3))
    if step > 1:
        s += g(212, 92, tcell(), 1.2)
    if step > 2:
        s += g(338, 84, wearing(badge(O), CELL, "sad"), .9) + L("M288 128H328M316 115L330 128L316 141", RD, 9)
    return s


def womb():
    """お母さんの子宮の断面。左の壁に胎盤、へその緒の先に赤ちゃん。330×230"""
    s = P("M165 6Q318 6 318 112Q318 222 165 222Q12 222 12 112Q12 6 165 6Z", "#D9707A") + P("M170 28Q296 30 296 112Q296 200 170 200Q48 200 48 112Q48 28 170 28Z", "#FFE9E4", "")
    s += L("M0 74Q24 76 34 88M0 112H36M0 150Q24 148 34 136", "#C22F40", 7)
    s += P("M42 54Q92 66 92 112Q92 158 42 170Q30 142 30 112Q30 82 42 54Z", O) + "".join(L(f"M40 {y}Q60 {y-6} 76 {y+(112-y)*.3:.0f}", "#C9651F", 3) for y in (78, 94, 112, 130, 146))
    s += L("M90 112Q112 78 130 116Q146 150 172 134", "#fff", 14) + L("M90 112Q112 78 130 116Q146 150 172 134", "#F6D3AE", 9)
    return s + g(150, 38, baby(), 1.38)


def pipe(step):
    """子宮の壁(下)の血管と、上の胎盤。1=細い 2=胎盤の細胞が入る 3=太い 4=NK細胞が手伝う。360×220"""
    s = cor(360, 220) + P("M4 84H356V214H4Z", "#F2B8AE") + P("M4 84H356V98H4Z", "#E58A7B", "") + P("M60 6H300Q316 30 300 52H60Q44 30 60 6Z", O)
    if step < 3:
        d = "M180 84Q150 104 180 118Q214 132 180 148Q146 164 180 180Q200 192 180 212"
        s += L(d, "#fff", 17) + L(d, "#D94F5C", 12) + L(d, "#FF9AA2", 4)
    else:
        s += P("M112 84H248Q236 150 196 212H164Q124 150 112 84Z", "#D94F5C") + P("M130 86H230Q218 146 188 210H172Q142 146 130 86Z", "#FF9AA2", "")
        s += "".join(CI(x, y, 8, "#C22F40", "") + CI(x, y, 3.6, "#E8707C", "") for x, y in ((156, 108), (190, 124), (212, 102), (172, 150), (186, 182)))
        s += L("M168 80V60M157 70L168 57L179 70M206 80V60M195 70L206 57L217 70", "#fff", 7)
    if step == 2:
        s += "".join(g(x, y, blob(O, "#C97A20"), .36) for x, y in ((128, 58), (166, 62), (204, 58), (166, 92)))
    if step > 2:
        s += "".join(g(x, y, blob(O, "#C97A20"), .32) for x, y in ((92, 92), (106, 124), (242, 92), (228, 124)))
    if step == 4:
        s += g(26, 128, nk(), 1.0) + g(272, 128, nk(), 1.0) + L("M88 176L104 158", "#D9DDE5", 8) + CI(107, 155, 7, "#D9DDE5") + L("M270 176L254 158", "#D9DDE5", 8) + CI(251, 155, 7, "#D9DDE5")
    return s


def sleepgate():
    """警備員が寝ている門から、ばい菌が入る。400×180"""
    germ = lambda c: "".join(L(f"M{24+15*math.cos(a):.0f} {20+11*math.sin(a):.0f}L{24+26*math.cos(a):.0f} {20+20*math.sin(a):.0f}", c, 4) for a in [i * math.pi / 4 for i in range(8)]) + P("M6 20Q6 6 24 6Q42 6 42 20Q42 34 24 34Q6 34 6 20Z", c) + eyes(24, 17, 6, "ok")
    s = R(4, 30, 26, 146, "#8FA3C7", 4) + R(150, 30, 26, 146, "#8FA3C7", 4) + R(0, 14, 180, 24, "#5B6E92", 6)
    s += g(176, 84, zg.guard("#3F7FD9", "sleep"), 1.32) + T(262, 84, "z", 26, "#fff") + T(280, 66, "z", 20, "#fff")
    return s + g(48, 60, germ("#7BD67B"), 1.1) + g(80, 118, germ("#7BD67B"), 1.1) + g(286, 112, germ("#7BD67B"), 1.1) + g(346, 80, germ("#7BD67B"), 1.1) + g(344, 134, germ("#7BD67B"), 1.1)


def p59(hit):
    s = ""
    for i in range(59):
        x, y, c = i % 12 * 15, i // 12 * 27, O if i < hit else "#AEB9CE"
        s += CI(x + 6, y + 5, 4.6, c, "") + P(f"M{x+1} {y+23}V{y+15}Q{x+1} {y+10.5} {x+6} {y+10.5}Q{x+11} {y+10.5} {x+11} {y+15}V{y+23}Z", c, "")
    return ("-3 -3 184 138", s)


def borrow():
    """人間と牛が、ちがうウイルスから同じ道具(黄)をもらう枝分かれ。400×230"""
    tool = lambda x, y: L(f"M{x-14} {y}H{x+14}", Y, 13)
    arw = lambda x: L(f"M{x} 78V128M{x-11} 116L{x} 130L{x+11} 116", "#fff", 7)
    s = g(38, 0, virus(), .82) + g(286, 0, virus("#FF9EB5"), .82) + arw(75) + arw(323) + tool(110, 104) + tool(358, 104)
    s += g(20, 138, my.guy("#5CA5EE", "#4B3527") + g(56, 0, my.lady("#FF9EB5", "#4B3527")), .84)
    cow = P("M10 40Q8 14 34 14H104Q124 16 124 44V60H12Z", "#fff") + P("M34 14H62Q64 38 46 40Q32 38 34 14ZM84 14H108Q116 34 100 44Q84 40 84 14Z", "#3A3F55", "") + "".join(R(x, 58, 14, 34, "#fff", 4) + R(x, 84, 14, 9, "#3A3F55", 3, "") for x in (18, 40, 84, 106))
    cow += P("M-26 14Q-26 -2 -4 -2Q16 -2 16 18Q16 44 -6 44Q-28 44 -26 14Z", "#fff") + P("M-26 30Q-26 48 -6 48Q14 48 14 30Q-6 22 -26 30Z", "#F7B5C2") + CI(-14, 14, 2.6, INK, "") + CI(4, 14, 2.6, INK, "") + CI(-12, 36, 2, "#B8475A", "") + CI(0, 36, 2, "#B8475A", "") + L("M-22 -2L-28 -12M12 -2L18 -12", "#FFE1A8", 6)
    return s + g(284, 142, cow, .86)


def tregs(n):
    return cor(300, 170) + "".join(g(i % 5 * 60, i // 5 * 86, treg(False), .82) for i in range(n))


os_.FIG.update({
    "office1": ("0 0 420 200", office(1)), "office2": ("0 0 420 200", office(2)), "office3": ("0 0 420 200", office(3)),
    "womb": one(womb(), "-6 0 332 230"), "pipe1": ("0 0 360 220", pipe(1)), "pipe2": ("0 0 360 220", pipe(2)), "pipe3": ("0 0 360 220", pipe(3)), "pipe4": ("0 0 360 220", pipe(4)),
    "sleepgate": one(sleepgate(), "-4 8 412 176"), "p59_0": p59(0), "p59_1": p59(37), "borrow": one(borrow(), "4 -6 406 236"),
    "treg2": ("0 0 300 170", tregs(2)), "treg10": ("0 0 300 170", tregs(10)), "batsu": one(CROSS(20, 20, 14), "0 0 40 40"),
})

if __name__ == "__main__":
    os_.main()
