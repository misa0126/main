"""魔女狩りの回の自作の絵(平らなイラスト)と地図。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_majogari_figs.py scripts/naze_majogari_scenes.txt <作業フォルダ> [Natural Earth を置くフォルダ]
色: 薄赤=魔女だと疑う・広がる、水色=止める・証拠、黄=数字・結論。部品は naze_osu_figs.py・naze_pest_kamen_figs.py を使う"""
import importlib.util, math
from pathlib import Path

spec = importlib.util.spec_from_file_location("naze_pest_kamen_figs", Path(__file__).with_name("naze_pest_kamen_figs.py"))
pk = importlib.util.module_from_spec(spec)
pk.lines_only = True
spec.loader.exec_module(pk)
os_, P, L, CI, g, one, house = pk.os_, pk.P, pk.L, pk.CI, pk.g, pk.one, pk.house
B, RD, Y, GN, PU, GY, INK, SKIN = pk.B, pk.RD, pk.Y, pk.GN, pk.PU, pk.GY, pk.INK, pk.SKIN
TAN, WOOD, CLOTHES = "#E3B778", "#A9713C", ("#C98A5E", "#7FA36B", "#8FA3C7", "#B58BB0", "#C9A45C")
FACE = {"ok": "M20 21Q25 25 30 21", "sad": "M20 24Q25 19 30 24", "mad": "M20 24H30", "flat": "M21 23H29"}


def face(m="ok", c=SKIN):
    s = CI(25, 16, 13, c) + CI(20, 16, 1.8, INK, "") + CI(30, 16, 1.8, INK, "") + L(FACE[m], INK, 1.8)
    return s + (L("M16 11L22 13M34 11L28 13", INK, 2) if m == "mad" else "")


def woman(c=RD, m="ok", skin=SKIN):
    """頭巾と長いスカートの女の人(50×104)"""
    return P("M16 30Q6 60 2 102H48Q44 60 34 30Z", c) + P("M18 50H32L36 100H14Z", "#fff", 'opacity=".55"') + face(m, skin) + P("M11 18Q8 0 25 1Q42 0 39 18Q36 8 25 8Q14 8 11 18Z", "#F3EAD6")


def man(c, m="ok"):
    return P("M10 34Q10 29 25 29Q40 29 40 34L42 74H8Z", c) + P("M11 74H23V103H11ZM27 74H39V103H27Z", "#6B5A4A") + face(m) + P("M11 12Q12 1 25 1Q38 1 39 12Z", "#7B5231")


def row(items, step=54):
    return ("-2 -2 %d 108" % (len(items) * step), "".join(g(i * step, 0, s) for i, s in enumerate(items)))


def broom():
    return L("M0 0L78 -14", "#fff", 9) + L("M0 0L78 -14", WOOD, 5.5) + P("M-4 -8Q-34 -12 -44 2Q-34 20 -2 9Z", Y) + L("M-10 -4L-36 -2M-10 1L-38 5M-9 5L-32 11", "#B98A2B", 2)


def witch():
    """ほうきで飛ぶ魔女。目印の形なので帽子つき"""
    s = P("M-2 40Q14 26 28 34L34 62Q12 74 -14 66Z", "#4B3B63") + g(6, 74, broom())
    s += P("M20 60Q36 58 46 66L44 78Q30 72 18 74Z", "#4B3B63") + P("M44 76H56V83H44Z", INK) + L("M24 44L46 62", "#4B3B63", 9) + CI(48, 62, 4.5, SKIN)
    s += g(-1, 3, CI(25, 16, 12, SKIN) + CI(29, 15, 1.8, INK, "") + L("M26 21Q30 24 34 20", INK, 1.8))
    s += P("M2 12Q26 2 48 14Q24 20 2 12Z", INK) + P("M10 11L18 -20L38 12Q24 6 10 11Z", INK) + L("M12 8Q24 4 36 10", RD, 4)
    return s


def ride():
    """動物に乗って夜空を飛ぶ女の人"""
    s = CI(20, 6, 12, "#FFF3C4") + "".join(CI(x, y, 2, "#FFF3C4", "") for x, y in ((60, -2), (112, 4), (6, 40)))
    s += P("M28 66Q30 54 52 54H92Q104 50 106 38L118 36L128 48L116 54Q114 74 98 78L104 96H96L86 80H56L42 96H34L42 78Q28 78 28 66Z", GY) + L("M30 62Q18 60 16 72", GY, 5) + CI(116, 43, 2, INK, "") + L("M108 36L106 26M113 35L115 25", GY, 4)
    return s + g(48, 0, P("M8 30L4 66H34L30 30Z", RD) + g(-1, 4, face(), .75) + P("M8 14Q8 4 18 4Q28 4 28 14Q18 8 8 14Z", "#F3EAD6"))


def cloud(c="#8D97AB"):
    return P("M14 46Q0 44 2 30Q6 18 20 20Q26 2 46 4Q62 6 66 18Q86 14 90 30Q92 46 76 46Z", c)


def stones(pts, r=6):
    return "".join(CI(x, y, r, "#DDF3FF") + L(f"M{x-2} {y-2}l2 -2", "#fff", 2) for x, y in pts)


def hail():
    s = P("M0 134H200V152H0Z", "#6E8A4B") + "".join(L(f"M{x} 134Q{x+d} 118 {x+2*d} 108", "#D8B25A", 4) + CI(x + 2 * d, 107, 4, "#E9C76B", "") for x, d in zip(range(8, 120, 14), (8, -6, 9, 7, -8, 9, -7, 8)))
    s += g(126, 50, house(8, 42, "#E9D5B0")) + L("M140 88l8 8l-4 8M156 82l-4 8l6 6", INK, 3)
    return s + g(6, 0, cloud()) + g(98, 2, cloud("#768098")) + stones(((20, 62), (46, 78), (70, 60), (92, 84), (112, 62), (136, 72), (170, 64), (188, 82), (34, 98), (78, 104), (124, 100)))


def grow():
    s = g(0, 0, P("M30 128Q0 124 4 92Q10 66 38 70Q44 28 86 30Q122 32 130 66Q168 62 168 98Q164 128 136 128Z", "#66718A"))
    for x, y, r in ((44, 108, 4), (62, 84, 7), (88, 62, 11)):
        s += CI(x, y, r, "#DDF3FF")
    s += L("M40 116Q48 84 74 66", Y, 3) + CI(122, 92, 17, "#DDF3FF") + "".join(f'<circle cx="122" cy="92" r="{r}" fill="none" stroke="#8CC3E0" stroke-width="2"/>' for r in (5, 11))
    return s + L("M122 114V146M122 146l-8 -9M122 146l8 -9", "#fff", 5) + CI(122, 160, 9, "#DDF3FF")


def staff():
    s = P("M0 10L250 4V22L0 28Z", WOOD) + L("M8 15L242 9", "#C98F52", 2)
    return s + "".join(P(f"M{x} 4L{x+7} 18L{x+14} 3Z", INK, 'stroke="#fff" stroke-width="1.8"') for x in range(24, 226, 22))


def nextdoor():
    return (g(0, 0, house(8, 42, "#E9D5B0")) + g(170, 0, house(8, 42, "#D9BE94")) + g(52, 14, man(CLOTHES[2], "mad"), .72) + g(132, 18, woman(RD, "sad"), .68)
            + L("M94 50H126M126 50l-9 -6M126 50l-9 6", RD, 5))


def monk():
    return P("M12 34Q0 66 0 104H50Q50 66 38 34Z", "#F0EBDD") + P("M8 40Q4 70 6 100H18L20 36ZM42 40Q46 70 44 100H32L30 36Z", "#2F2F38") + face("mad") + P("M12 13Q13 2 25 2Q37 2 38 13Q34 8 25 9Q16 8 12 13Z", "#7B5231")


def bishop():
    return g(0, 22, P("M12 34Q0 66 0 104H50Q50 66 38 34Z", "#8E4FB0") + P("M20 34H30V100H20Z", Y) + face("mad")) + P("M12 28Q8 12 25 0Q42 12 38 28Z", "#fff", 'stroke="#C9A72E" stroke-width="3"') + L("M25 7V26M18 18H32", "#C9A72E", 3) + L("M58 126V40Q58 26 68 28Q76 32 70 40", "#C9A72E", 4.5)


def malleus():
    s = P("M6 6H84Q92 6 92 14V112Q92 120 84 120H6Z", "#7A2F2A") + P("M6 6H16V120H6Z", "#5A1F1C") + P("M20 110H92V120H12Q10 112 20 110Z", "#F3EAD6")
    s += f'<rect x="26" y="16" width="56" height="84" rx="3" fill="none" stroke="{Y}" stroke-width="2.5"/>'
    return s + g(54, 60, P("M-20 -22H20V-4H-20Z", GY) + P("M-4 -4H4V32H-4Z", WOOD), 1, 28)


def book(c):
    return P("M2 2H26V34H2Z", c, 'stroke="#fff" stroke-width="1.8"') + P("M2 2H7V34H2Z", "#00000055", "") + L("M12 10H22M12 15H20", "#fff", 1.6)


def book28():
    return ("0 0 212 154", "".join(g(i % 7 * 30, i // 7 * 38, book("#B0403A")) for i in range(28)))


def official():
    return P("M12 34Q2 66 2 104H48Q48 66 38 34Z", "#3E5480") + P("M16 32Q25 44 34 32L30 28H20Z", "#fff") + face("flat") + P("M6 10H44V4Q36 -3 25 -3Q14 -3 6 4Z", INK) + P("M38 54H66V88H38Z", "#F3EAD6") + L("M44 62H60M44 69H60M44 76H54", "#8A5A2B", 2.4)


def towns():
    cols = ["#E9A0A0", "#EE8383", RD, "#EE8383", "#E9A0A0"]
    s = "".join(g(i * 66, 0, house(8, 42, c)) for i, c in enumerate(cols))
    for x, d in ((132, -1), (190, 1), (66, -1), (256, 1)):
        s += L(f"M{x} 8Q{x+15*d} -8 {x+34*d} 6M{x+34*d} 6l{-9*d} 0M{x+34*d} 6l{-2*d} -9", "#fff", 4)
    return s


def tree(depth, h=200, w=560):
    """1人 → 3人 → 9人 … と名前が増える図。depth=段の数"""
    s, prev = "", [w / 2]
    ys = [16 + i * (h - 28) / 4 for i in range(5)]
    r = (15, 13, 10, 6.5, 3)
    out = CI(w / 2, ys[0], r[0], RD)
    for d in range(1, depth):
        n = 3 ** d
        cur = [w * (i + .5) / n for i in range(n)]
        for i, x in enumerate(cur):
            s += L(f"M{prev[i//3]:.1f} {ys[d-1]+r[d-1]:.1f}L{x:.1f} {ys[d]-r[d]:.1f}", "#fff", 2.6 if d < 3 else 1.4)
            out += CI(round(x, 1), ys[d], r[d], RD, 'stroke="#fff" stroke-width="1.6"' if d < 4 else "")
            if r[d] > 9:
                out += CI(round(x - 4, 1), ys[d] - 1, 1.5, INK, "") + CI(round(x + 4, 1), ys[d] - 1, 1.5, INK, "")
        prev = cur
    frame = f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fff" opacity=".012"/>'  # 段が増えても大きさをそろえる
    return (f"0 0 {w} {h}", frame + s + out + CI(w / 2 - 5, 15, 1.9, INK, "") + CI(w / 2 + 5, 15, 1.9, INK, ""))


def church(c, roof):
    s = P("M30 128V66L70 38L110 66V128Z", c) + P("M54 128V28H86V128Z", c) + P("M50 30L70 -4L90 30Z", roof) + P("M60 128V104Q70 90 80 104V128Z", "#6B4A2E")
    return s + CI(70, 56, 8, "#FFE9A8") + P("M38 84H46V104H38ZM94 84H102V104H94Z", "#FFE9A8", "") + L("M70 -4V-20M63 -14H77", "#fff", 4)


# 今のドイツの形(Natural Earth 50m を間引いたもの)。小さな国のモザイクは「細かく分かれている」ことを見せる図で、本当の境目ではない
GER = [(42, 134), (38, 131), (34, 131), (31, 129), (30, 132), (25, 133), (21, 133), (19, 129), (20, 125), (21, 120), (22, 115), (26, 109), (22, 106), (19, 105), (15, 105), (12, 103), (9, 102), (7, 99), (6, 95), (5, 92), (3, 89), (4, 85), (6, 82), (4, 79), (2, 75), (2, 72), (3, 68), (4, 64), (3, 61), (1, 57), (4, 55), (8, 55), (10, 54), (11, 50), (13, 47), (10, 44), (13, 41), (14, 36), (15, 31), (14, 28), (14, 24), (20, 22), (25, 22), (26, 25), (30, 24), (30, 20), (35, 19), (38, 19), (42, 24), (39, 19), (36, 18), (35, 12), (32, 10), (35, 8), (33, 4), (32, 0), (38, 1), (41, 1), (46, 2), (48, 6), (50, 9), (56, 11), (59, 9), (59, 13), (57, 16), (63, 17), (67, 14), (71, 13), (74, 10), (79, 8), (83, 11), (86, 14), (91, 16), (92, 20), (96, 21), (96, 24), (97, 29), (97, 33), (94, 36), (99, 41), (99, 45), (100, 48), (101, 51), (100, 56), (101, 59), (103, 62), (104, 66), (103, 70), (102, 74), (99, 71), (96, 70), (94, 74), (89, 76), (86, 78), (83, 80), (81, 81), (77, 82), (74, 84), (72, 87), (75, 90), (74, 93), (76, 96), (78, 99), (82, 102), (84, 105), (86, 108), (90, 110), (90, 114), (87, 114), (86, 118), (83, 120), (79, 122), (80, 125), (81, 128), (82, 133), (79, 131), (75, 132), (72, 130), (67, 132), (63, 134), (60, 136), (57, 134), (53, 133), (51, 136), (48, 136), (45, 133), (42, 133)]


def germany(bits=False):
    d = "M" + "L".join(f"{x} {y}" for x, y in GER) + "Z"
    if not bits:
        return P(d, "#E08C4A")
    import random
    random.seed(8)
    cols, s = ("#E08C4A", "#7FA36B", "#8FA3C7", "#D6B45A", "#B58BB0", "#C46B5E"), '<clipPath id="ge"><path d="' + d + '"/></clipPath><g clip-path="url(#ge)">'
    n = 9
    pt = [[(j * 104 / n + random.uniform(-4, 4), i * 138 / n + random.uniform(-4, 4)) for j in range(n + 1)] for i in range(n + 1)]
    for i in range(n):
        for j in range(n):
            q = (pt[i][j], pt[i][j + 1], pt[i + 1][j + 1], pt[i + 1][j])
            s += P("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in q) + "Z", random.choice(cols), 'stroke="#fff" stroke-width="1.4"')
    return s + "</g>" + f'<path d="{d}" fill="none" {pk.W}/>'


def salazar():
    """帽子の審問官。虫めがねを持つ"""
    s = P("M12 34Q-2 70 0 108H54Q54 70 38 34Z", "#2F3340") + P("M18 33L25 50L32 33Z", "#fff") + face() + P("M17 22Q25 40 33 22Q25 27 17 22Z", "#6B4A2E", "") + P("M4 8Q25 -2 46 8L40 10Q38 -8 25 -8Q12 -8 10 10Z", "#2F3340")
    return s + L("M40 48L58 58", "#2F3340", 9) + L("M60 60L66 48", WOOD, 5) + CI(70, 38, 11, "#BFE9FF", f'stroke="{B}" stroke-width="4"')


def zure():
    """3人が、それぞれちがう方を指さす"""
    s = ""
    for i, (c, d) in enumerate(((CLOTHES[0], (-24, -16)), (CLOTHES[1], (0, -40)), (CLOTHES[3], (26, 12)))):
        x = 34 + i * 92
        s += g(x, 28, (woman if i != 1 else man)(c, "flat"))
        sx, sy = x + (12 if d[0] < 0 else 38 if d[0] > 0 else 40), 68
        s += L(f"M{sx} {sy}L{sx+d[0]} {sy+d[1]}", "#fff", 11) + L(f"M{sx} {sy}L{sx+d[0]} {sy+d[1]}", c, 7) + CI(sx + d[0], sy + d[1], 5, SKIN)
    return s


def pot():
    return P("M16 28Q2 44 6 68Q10 88 44 88Q78 88 82 68Q86 44 72 28Z", "#8A5A3A") + P("M12 18H76V30H12Z", "#6E4428") + P("M26 48H62V70H26Z", "#F3EAD6") + CI(38, 57, 3, INK, "") + CI(50, 57, 3, INK, "") + L("M38 65H50", INK, 2.4) + "".join(CI(x, y, r, GN) for x, y, r in ((30, 10, 6), (46, 4, 8), (62, 11, 5)))


def press():
    """手で回す昔の印刷機"""
    s = P("M8 0H22V140H8ZM98 0H112V140H98Z", WOOD) + P("M4 0H116V16H4Z", "#8A5A2B") + P("M54 16H66V58H54Z", GY) + "".join(L(f"M54 {y}L66 {y-5}", INK, 2) for y in (28, 38, 48)) + L("M60 44L132 34", "#C98F52", 7)
    return s + P("M32 58H88V70H32Z", "#6E4428") + P("M36 78H84V84H36Z", "#fff") + P("M-6 86H126V98H-6Z", "#8A5A2B") + P("M18 98H102V108H18Z", "#6E4428")


def one_many():
    s = "".join(CI(8 + i % 40 * 12, 8 + i // 40 * 12, 4, RD if i == 6 * 40 + 20 else "#8E97A8", "") for i in range(520))
    return s + f'<circle cx="248" cy="80" r="15" fill="none" stroke="{Y}" stroke-width="4"/>'


os_.FIG.clear()
os_.FIG.update({
    "witch": one(witch(), "-50 -22 140 108"), "ride": one(ride(), "0 -10 134 110"), "germany": one(germany(), "-2 -2 108 142"), "bits": one(germany(True), "-2 -2 108 142"),
    "men10": row([(man if i in (3, 8) else woman)(CLOTHES[i % 5], "sad") for i in range(10)]), "women8": row([(man("#8E97A8", "sad") if i > 7 else woman(m="sad")) for i in range(10)]),
    "women3": row([woman(c, "sad") for c in (CLOTHES[0], CLOTHES[3], CLOTHES[1])]), "wman": one(woman(m="sad"), "-2 -2 54 108"),
    "folk": row([man(CLOTHES[2], "mad"), woman(CLOTHES[0], "mad"), man(CLOTHES[1], "mad"), woman(CLOTHES[4], "mad")]),
    "woman_angry": one(woman(CLOTHES[0], "mad") + L("M52 12L62 6M54 20H66M52 28L62 34", RD, 4), "-2 -2 72 108"),
    "hail": one(hail(), "0 0 202 154"), "grow": one(grow(), "0 26 172 146"), "cloudhail": one(cloud() + stones(((18, 62), (42, 74), (64, 60), (80, 78), (26, 86))), "0 0 94 98"),
    "staff": one(staff(), "-2 0 254 30"), "nextdoor": one(nextdoor(), "0 12 220 86"), "monk": one(monk(), "-2 0 54 108"), "bishop": one(bishop(), "-2 -2 82 132"),
    "malleus": one(malleus(), "4 4 92 120"), "book1": one(book("#8FA3C7"), "0 0 28 36"), "book28": book28(), "official": one(official(), "0 -6 70 112"),
    "towns": one(towns(), "0 -10 320 104"), "tree3": tree(2), "tree9": tree(3), "tree81": tree(5), "church_a": one(church("#E9D5B0", "#8A4B3A"), "28 -24 84 154"),
    "church_b": one(church("#DDE6F2", "#4C6A9A"), "28 -24 84 154"), "salazar": one(salazar(), "-2 -12 88 122"), "zure": one(zure(), "0 -4 300 140"), "pot": one(pot(), "2 -6 86 96"),
    "press": one(press(), "-8 -2 142 144"), "one_many": one(one_many(), "0 0 484 160"),
})


def map_eu(path, ne):
    """ドイツだけ赤っぽく、スペイン・イタリア・ポルトガル・アイルランドは水色の地図(今の国の形)"""
    sk = pk.load("naze_shikai_figs")
    q, lon0, lat0, deg = sk.Q, 3.5, 47.0, 25
    img, dr = sk.new((22, 40, 62), (22, 40, 62))
    s, k = sk.H * q / deg, math.cos(math.radians(lat0))
    pt = lambda p: ((p[0] - lon0) * k * s + sk.W * q / 2, (lat0 - p[1]) * s + sk.H * q / 2)
    blue = {"Spain", "Italy", "Portugal", "Ireland"}
    for f in sk.load(ne, "ne_50m_admin_0_countries"):
        a = f["properties"]["ADMIN"]
        for po in sk.polys(f["geometry"]):
            if any(abs(p[0] - lon0) < deg * 2 and abs(p[1] - lat0) < deg for p in po[0]):
                xy = [pt(p) for p in po[0]]
                dr.polygon(xy, fill=(205, 84, 84) if a == "Germany" else (62, 138, 170) if a in blue else (78, 86, 82))
                dr.line(xy + xy[:1], fill=(30, 40, 46), width=2 * q)
    sk.save(img, path)
    for n, lo, la in (("ドイツ", 10.4, 51.1), ("スペイン", -3.7, 40.2), ("イタリア", 12.5, 42.8), ("アイルランド", -8, 53.2)):
        x, y = pt((lo, la))
        print(n, "位置=%.1f,%.1f" % (11 + 78 * x / (sk.W * q), 71.8 * y / (sk.H * q)))


os_.MAPS = {"map_eu": map_eu}
if __name__ == "__main__":
    os_.main()
