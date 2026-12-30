"""酸素の回(2回目)の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_sanso_2_figs.py scripts/naze_sanso_2_scenes.txt <作業フォルダ>
色: 薄赤=腹ペコの酸素、水色=満腹の酸素・水、黄=電子・電池、緑=シアノバクテリア、オレンジ=ミトコンドリア。
酸素は、下の4つのくぼみに入った電子(黄)の数で顔と色が変わる。前の版の部品(naze_sanso_figs.py)を使う"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("sa", Path(__file__).with_name("naze_sanso_figs.py"))
sa = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sa)
os_, g, W, INK, line, eyes = sa.os_, sa.g, sa.W, sa.INK, sa.line, sa.eyes
RED, BLUE, YEL, ORG, GRN = "#FF7A76", "#5BBEF0", "#FFE04A", "#F5A03C", "#62C77A"
elec = lambda x=0, y=0, k=1: g(x, y, f'<circle r="12" fill="{YEL}" stroke="#2B2B33" stroke-width="2.5"/><path d="M-6 0H6" stroke="#2B2B33" stroke-width="3.500" stroke-linecap="round"/>', k)


def face(n):
    """酸素。n=食べた電子の数(0〜4)"""
    c = BLUE if n == 4 else ("#FF4A3D" if n else RED)
    s = ""
    if 0 < n < 4:
        s += "".join(line(d, "#FF4A3D", 5) for d in ("M12 14L2 2", "M50 2V-10", "M88 14L98 2", "M-4 46H-16", "M104 46H116"))
    s += f'<circle cx="50" cy="48" r="42" fill="{c}" {W}/><ellipse cx="34" cy="22" rx="10" ry="6" fill="#fff" opacity=".45" transform="rotate(-25 34 22)"/>'
    if n == 4:
        s += "".join(f'<path d="M{x-7} 44Q{x} 34 {x+7} 44" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x in (34, 66)) + f'<path d="M38 56Q50 68 62 56" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    elif n:
        s += f'<path d="M24 30L42 38M76 30L58 38" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + eyes(50, 45, 15, 4.5) + f'<path d="M36 64Q50 52 64 64" stroke="{INK}" stroke-width="4.500" fill="none" stroke-linecap="round"/>'
    else:
        s += eyes(50, 40, 15, 5) + f'<ellipse cx="50" cy="60" rx="13" ry="10" fill="#7A2030" stroke="{INK}" stroke-width="3"/><ellipse cx="50" cy="66" rx="7" ry="4" fill="#FFB3BE"/><path d="M64 64Q69 74 64 77Q59 74 64 64Z" fill="#BFE9FF" stroke="{INK}" stroke-width="1.5"/>'
    s += f'<rect x="-6" y="94" width="112" height="32" rx="16" fill="#142060" {W}/>'
    for i in range(4):
        x = 11 + i * 26
        s += elec(x, 110, .9) if i < n else f'<circle cx="{x}" cy="110" r="10" fill="none" stroke="#8FA0D0" stroke-width="2.5" stroke-dasharray="4 4"/>'
    return s


VB = "-20 -14 140 144"
O = lambda n, x, y, k: g(x, y, face(n), k)
sa.o2 = lambda work=False: g(4, 8, face(0), .86)  # 前の版の絵の中の酸素も、同じ顔にそろえる


def incubator():
    s = f'<path d="M10 72V40Q10 8 46 8H174Q210 8 210 40V72Z" fill="#CDEBFA" fill-opacity=".55" {W}/><path d="M30 38Q32 22 52 20" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
    s += "".join(f'<circle cx="{x}" cy="50" r="14" fill="none" stroke="#fff" stroke-width="5"/>' for x in (50, 170))
    s += f'<rect x="72" y="50" width="92" height="22" rx="11" fill="#FFF6E6" stroke="{INK}" stroke-width="2.5"/><circle cx="82" cy="50" r="15" fill="#FFE0C8" stroke="{INK}" stroke-width="2.5"/><path d="M74 50Q77 53 80 50M85 50Q88 53 91 50" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    return "-4 0 228 144", s + f'<rect x="4" y="72" width="212" height="24" rx="6" fill="#A9B4C4" {W}/><path d="M34 96V126M186 96V126" stroke="#A9B4C4" stroke-width="9"/><circle cx="34" cy="132" r="8" fill="#53637C" {W}/><circle cx="186" cy="132" r="8" fill="#53637C" {W}/>'


def glue():
    b = lambda x: f'<circle cx="{x}" cy="26" r="24" fill="#C3CBD6" {W}/>'
    return "-4 -2 172 56", b(24) + b(140) + f'<path d="M46 26H118" stroke="#fff" stroke-width="5" stroke-dasharray="6 6"/>' + elec(68, 26, 1.1) + elec(96, 26, 1.1)


def dna():
    s = ""
    for i in range(9):
        x, h = 14 + i * 22, 20 * (1 if i % 4 in (0, 1) else -1) * (1 if i % 2 == 0 else .6)
        if i not in (3, 4, 7):
            s += f'<path d="M{x} {36-h}V{36+h}" stroke="{YEL}" stroke-width="6"/>'
    up = "M4 36Q26 0 48 36T92 36T136 36T180 36T206 24"
    dn = "M4 36Q26 72 48 36T92 36T136 36T180 36T206 48"
    s += line(up, "#8FC3E8", 6) + line(dn, "#B99BE8", 6)
    return "-4 6 218 62", s + "".join(line(f"M{x} 22L{x+14} 34L{x+4} 40L{x+16} 54", "#FF4A3D", 4) for x in (72, 156))


def earth(ice):
    c = "#CFEFFC" if ice else "#3C7FA8"
    s = "" if ice else f'<circle cx="75" cy="75" r="73" fill="{RED}" opacity=".5"/>'
    s += f'<circle cx="75" cy="75" r="50" fill="{c}" {W}/>'
    l = "#fff" if ice else "#8A6A4A"
    s += f'<path d="M38 58Q54 38 70 50Q76 66 60 72Q42 76 38 58Z" fill="{l}"/><path d="M82 84Q104 74 112 90Q108 112 90 110Q76 100 82 84Z" fill="{l}"/>'
    if ice:
        return "18 18 114 114", s + eyes(75, 74, 12, 4) + f'<path d="M66 90l5 -5l5 5l5 -5l5 5" stroke="{INK}" stroke-width="3" fill="none"/>'
    return "0 0 150 150", s + "".join(O(0, x, y, .24) for x, y in ((4, 30), (62, -2), (118, 30), (118, 96), (2, 96), (60, 122)))


def relay(stop=False):
    n = 4
    s = f'<rect x="0" y="92" width="{n*92+110}" height="30" rx="6" fill="#D97A1E" {W}/><path d="M8 100H{n*92+100}M8 114H{n*92+100}" stroke="#FFD9A0" stroke-width="4" stroke-dasharray="3 7" stroke-linecap="round"/>'
    for i, c in enumerate((GRN, "#7FA8E8", "#B48AE0", "#F08FB0")):
        x = 46 + i * 92
        s += line(f"M{x+22} 62Q{x+36} 52 {x+44} 44", c, 7) + (line(f"M{x-22} 62Q{x-32} 56 {x-38} 50", c, 7) if i else "")
        s += f'<rect x="{x-26}" y="30" width="52" height="72" rx="18" fill="{c}" {W}/>' + eyes(x, 56, 9, 4)
        s += f'<path d="M{x-7} {72 if stop else 68}Q{x} {64 if stop else 76} {x+7} {72 if stop else 68}" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>' + elec(x + 46, 34, 1.05)
    x = n * 92 + 14
    if stop:
        s += f'<circle cx="{x+44}" cy="50" r="34" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="8 8"/>' + line(f"M{x+30} 36L{x+58} 64M{x+58} 36L{x+30} 64", "#FF4A3D", 7)
    else:
        s += O(3, x + 6, 0, .72).replace('fill="#FF4A3D"', f'fill="{RED}"')
    return f"-4 -14 {n*92+120} 140", s


def o2_mark():
    return VB, face(0) + f'<path d="M84 -10V24" stroke="{INK}" stroke-width="5"/><path d="M86 -10L116 0L86 12Z" fill="{YEL}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'


def drop_mark():
    s = f'<path d="M50 2C66 34 88 52 88 76A38 38 0 0 1 12 76C12 52 34 34 50 2Z" fill="{BLUE}" {W}/><path d="M30 66Q30 84 44 92" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return "0 -4 110 122", s + f'<path d="M66 26V68" stroke="{INK}" stroke-width="5"/><path d="M68 26L100 37L68 50Z" fill="{YEL}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'


def seeds():
    e = lambda x, y, r: g(x, y, f'<ellipse rx="22" ry="13" fill="#C98F4E" {W}/><path d="M-14 -2Q0 -10 14 -2" stroke="#8A5A28" stroke-width="3" fill="none"/>', 1, r)
    return "0 0 120 80", e(32, 28, -20) + e(80, 24, 18) + e(58, 54, 4)


def co2():
    s = f'<path d="M30 78Q2 78 6 52Q8 34 28 34Q36 6 68 10Q96 2 108 30Q138 28 138 54Q138 78 112 78Z" fill="#E6EAF0" {W}/>'
    return "0 0 144 84", s + f'<circle cx="46" cy="48" r="14" fill="{RED}" stroke="{INK}" stroke-width="2.5"/><circle cx="98" cy="48" r="14" fill="{RED}" stroke="{INK}" stroke-width="2.5"/><circle cx="72" cy="48" r="18" fill="#3B3F4A" stroke="{INK}" stroke-width="2.5"/>'


def melon():
    s = f'<circle cx="60" cy="60" r="54" fill="#4FA85A" {W}/>'
    s += "".join(f'<path d="M{60+d} 8Q{60+d*2.4} 60 {60+d} 112" stroke="#1F5F33" stroke-width="8" fill="none" stroke-dasharray="12 3"/>' for d in (-18, 0, 18))
    return "0 -10 120 130", s + '<path d="M60 6Q60 -6 72 -6" stroke="#6B8A3A" stroke-width="6" fill="none" stroke-linecap="round"/>'


def reject():
    p = lambda x, y, r: g(x, y, f'<rect width="70" height="90" rx="5" fill="#fff" stroke="{INK}" stroke-width="2.5"/><path d="M12 18H58M12 32H58M12 46H58M12 60H40" stroke="#9AA3B2" stroke-width="5" stroke-linecap="round"/>', 1, r)
    return "-20 -8 170 120", p(0, 10, -10) + p(34, 0, 0) + p(74, 0, 10) + line("M42 24L96 78M96 24L42 78", "#FF4A3D", 10)


def wbc(inner):
    if inner:
        s = f'<circle cx="80" cy="80" r="74" fill="#F4EEFF" {W}/><circle cx="80" cy="80" r="62" fill="#DCCBF5" stroke="#9A7BD0" stroke-width="4"/>'
        return "0 0 160 160", s + g(44, 66, sa.anae(True), .72) + O(2, 26, 26, .34) + O(1, 100, 24, .34) + O(2, 104, 92, .34) + O(1, 22, 98, .34)
    s = f'<path d="M20 60Q14 20 54 18Q80 -4 108 16Q146 14 146 52Q166 82 142 106Q134 140 98 132Q68 148 46 126Q8 124 16 90Q4 74 20 60Z" fill="#F4EEFF" {W}/>'
    s += f'<path d="M46 40Q66 26 78 44Q74 62 56 62Q40 58 46 40Z" fill="#B99BE8"/><path d="M84 38Q104 26 112 44Q108 60 92 58Q80 52 84 38Z" fill="#B99BE8"/>'
    s += eyes(62, 78, 13, 5) + f'<path d="M52 92Q62 102 72 92" stroke="{INK}" stroke-width="3.500" fill="none" stroke-linecap="round"/><circle cx="112" cy="94" r="29" fill="#DCCBF5" stroke="#9A7BD0" stroke-width="4"/>'
    return "0 -4 164 150", s + g(90, 72, sa.anae(), .44)


def salmon():
    s = f'<path d="M150 42L190 10V78Z" fill="#E88A78" {W}/><path d="M4 46Q40 4 96 10Q136 16 158 42Q136 74 92 80Q36 84 4 46Z" fill="#F2A08C" {W}/><path d="M18 34Q50 8 96 12Q134 18 154 40Q90 30 18 34Z" fill="#7E93A8"/><path d="M80 10L102 -8L116 14Z" fill="#7E93A8" {W}/>'
    return "-2 -12 198 98", s + f'<circle cx="32" cy="42" r="5" fill="{INK}"/><path d="M50 26Q60 46 50 66" stroke="#B9604E" stroke-width="4" fill="none"/>'


def stairs():
    d = "M0 150V120H40V92H80V64H120V36H160V8H200V150Z"
    return "-4 0 208 156", f'<path d="{d}" fill="#C3CBD6" {W}/><path d="M0 120H40M40 92H80M80 64H120M120 36H160M160 8H200" stroke="#fff" stroke-width="7"/>'


# ---- 組み直し(2026年12月30日)で足した、1画面に1つの大きな図 ----
def ic(name, x, y, k, turn=False):
    from material_collector.flat_icon import icons
    t = f"translate({x+32*k} {y}) scale({-k} {k})" if turn else f"translate({x} {y}) scale({k})"
    return f'<g transform="{t}">{icons()[name]["body"]}</g>'


def ar(x1, y1, x2, y2, c="#fff", w=6):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    return line(f"M{x1} {y1}L{x2} {y2}" + "".join(f"M{x2} {y2}L{x2-14*math.cos(a+d):.1f} {y2-14*math.sin(a+d):.1f}" for d in (.6, -.6)), c, w)


tx = lambda x, y, s, z=20, c=INK: f'<text x="{x}" y="{y}" font-family="Noto Sans JP" font-weight="900" font-size="{z}" text-anchor="middle" fill="{c}">{s}</text>'
bg = lambda w, h, c: f'<rect width="{w}" height="{h}" rx="9" fill="{c}" stroke="#fff" stroke-width="5"/>'
Fe = lambda x, y, c="#C3CBD6": g(x, y, f'<circle r="13" fill="{c}" stroke="{INK}" stroke-width="2.5"/>' + tx(0, 6, "鉄", 15))
old_ = lambda k, x, y, z: g(x, y, os_.FIG[k][1], z)


def hungry():
    s = O(0, 0, 0, 1) + "".join(elec(x, y, 1.25) for x, y in ((170, 20), (196, 58), (168, 96)))
    return "-20 -14 240 144", s + ar(150, 26, 118, 38, YEL) + ar(172, 58, 122, 56, YEL) + ar(148, 92, 118, 78, YEL)


def eat4():
    s = "".join(O(n, i * 170, 0, 1) for i, n in enumerate((0, 2, 4))) + ar(112, 48, 146, 48) + ar(286, 48, 316, 48)
    return "-20 -14 480 146", s


def eye():
    s = f'<circle cx="80" cy="80" r="74" fill="#FFF4EE" {W}/>'
    s += "".join(line(d, "#E0566A", 5) for d in ("M80 154Q70 120 40 110Q22 96 12 82", "M80 154Q76 116 60 92", "M80 154Q92 122 122 108Q142 96 148 80", "M56 116Q50 98 36 90", "M112 114Q116 96 130 88"))
    s += f'<circle cx="80" cy="58" r="32" fill="#7A5A3C" stroke="{INK}" stroke-width="3"/><circle cx="80" cy="58" r="16" fill="{INK}"/><circle cx="70" cy="48" r="6" fill="#fff"/>'
    s += "".join(line(f"M{x-8} {y-8}L{x+8} {y+8}M{x+8} {y-8}L{x-8} {y+8}", "#FF4A3D", 6) for x, y in ((30, 100), (132, 102), (66, 118)))
    return "0 0 230 160", s + O(0, 172, 10, .42) + O(0, 184, 88, .42) + ar(168, 52, 148, 62, RED)


def watercar():
    s = line("M0 132H270", "#8D94A1", 9) + ic("automobile", 96, 34, 3.4, turn=True) + old_("tap", 0, 6, .78)
    return "-6 0 280 140", s + f'<path d="M60 96Q74 108 92 104" stroke="{BLUE}" stroke-width="9" fill="none" stroke-linecap="round"/>'


def split_w():
    drop = f'<path d="M50 2C66 34 88 52 88 76A38 38 0 0 1 12 76C12 52 34 34 50 2Z" fill="{BLUE}" {W}/>' + tx(50, 84, "水", 30)
    s = g(0, 14, drop) + ar(100, 60, 138, 34) + ar(100, 82, 138, 104) + "".join(elec(156 + i * 28, 26, 1) for i in range(4)) + tx(198, 62, "使う", 22, YEL)
    can = f'<path d="M0 14H64L56 74H8Z" fill="#8D94A1" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>'
    return "0 0 262 160", s + O(0, 170, 66, .5) + g(158, 86, can) + ""


def sea(k):
    s = bg(280, 170, "#5FB4DC") + f'<rect x="3" y="44" width="274" height="123" rx="6" fill="#2C6FA0"/>' + line("M3 44H277", "#CDEBFA", 5)
    if k == 1:
        s += "".join(Fe(x, y) for x, y in ((34, 72), (80, 108), (124, 74), (170, 118), (212, 80), (250, 112), (50, 146), (126, 146), (212, 148)))
    else:
        s += f'<path d="M3 150Q70 136 140 148Q210 138 277 150V167H3Z" fill="#B5562E"/>' + O(0, 30, 54, .5) + O(0, 190, 50, .5) + Fe(108, 72) + Fe(262, 84)
        s += "".join(Fe(x, y, "#D9763F") for x, y in ((118, 112), (150, 132), (70, 134), (228, 128))) + ar(146, 66, 146, 110, "#FFD9A0", 5)
    return "-4 -4 288 178", s


def kairo_in():
    return "-20 -8 250 160", old_("kairo", 90, 0, 1) + O(0, -4, 22, .66) + ar(60, 56, 84, 56, RED)


def sake():
    return "0 0 200 120", ic("sake", 0, 6, 3.3) + g(108, 40, f'<path d="M0 30H76L66 74H10Z" fill="#E6EAF0" {W}/>') + ic("fire", 114, 0, 2.1)


def hold():
    s = f'<path d="M30 60Q-6 60 6 104L18 140H142L154 104Q166 60 130 60Z" fill="#F08FB0" {W}/>' + eyes(80, 112, 13, 5) + f'<path d="M68 126Q80 136 92 126" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    s += O(4, 38, -18, .82) + line("M22 78Q4 40 30 24", "#F08FB0", 15) + line("M138 78Q156 40 130 24", "#F08FB0", 15)
    return "-8 -30 176 176", s


def to_water():
    return "-20 -14 330 146", O(0, 0, 0, 1) + ar(116, 52, 178, 52) + g(196, 2, f'<path d="M50 2C66 34 88 52 88 76A38 38 0 0 1 12 76C12 52 34 34 50 2Z" fill="{BLUE}" {W}/>' + tx(50, 86, "水", 34))


def mouse_exp():
    return "-20 -20 470 150", o2_mark()[1] + ar(118, 52, 152, 52) + ic("mouse", 166, 0, 3.4) + ar(286, 52, 320, 52) + g(334, 0, drop_mark()[1])


def seedwater():
    s = seeds()[1] + tx(142, 54, "＋", 40, "#fff") + O(0, 176, -14, .84) + ar(284, 40, 322, 40)
    return "0 -30 430 130", s + g(334, -18, f'<path d="M50 2C66 34 88 52 88 76A38 38 0 0 1 12 76C12 52 34 34 50 2Z" fill="{BLUE}" {W}/>')


def rice_co2():
    s = ic("cooked-rice", 0, 26, 3.2) + ar(112, 60, 150, 34, YEL) + ar(112, 90, 150, 114) + "".join(elec(170 + i * 28, 24, 1) for i in range(4))
    return "-4 0 300 160", s + g(156, 74, co2()[1], .95)


def scale_melon():
    s = g(50, -14, melon()[1], .86) + f'<path d="M10 94H196L212 154H-6Z" fill="#8D94A1" {W}/><rect x="0" y="84" width="206" height="13" rx="5" fill="#C9CDD6" {W}/><rect x="50" y="106" width="106" height="36" rx="6" fill="#142060"/>'
    return "-12 -26 230 186", s + tx(103, 135, "6キロ", 27, YEL)


def genes():
    s = old_("mito", 0, 30, 1) + f'<circle cx="294" cy="76" r="66" fill="#C9A6EE" {W}/>' + tx(294, 132, "私たちのDNA", 15)
    s += "".join(f'<rect x="{252+i%4*24}" y="{36+i//4*22}" width="17" height="14" rx="3" fill="{ORG}" stroke="{INK}" stroke-width="2"/>' for i in range(12))
    s += "".join(f'<rect x="{54+i*18}" y="6" width="13" height="13" rx="3" fill="{ORG}" stroke="{INK}" stroke-width="2"/>' for i in range(2))
    return "-4 0 370 150", s + ar(150, 74, 214, 74, ORG)


def rej15():
    p = f'<rect width="40" height="52" rx="3" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M8 12H32M8 22H32M8 32H32" stroke="#9AA3B2" stroke-width="3.500"/>' + line("M8 10L32 42M32 10L8 42", "#FF4A3D", 5)
    return "-4 -4 262 180", "".join(g(i % 5 * 53, i // 5 * 60, p) for i in range(15))


def arch_o2():
    return "-6 -8 380 150", O(0, 270, 6, .62) + O(0, 316, 50, .5) + g(0, 0, arch_big()) + ar(268, 62, 238, 66, RED)


def arch_big():
    a, b = os_.FIG["arch"][1], os_.FIG["bact"][1]
    return g(0, 0, a, .95) + g(120, 40, b, .72)


def tree3():
    s = "".join(line(d, "#C9A6EE", 9) for d in ("M150 66V96", "M150 96H40V116", "M150 96V116", "M150 96H260V116"))
    s += g(116, -2, os_.FIG["cell_in"][1], .43) + ic("person", 8, 120, 2) + ic("deciduous-tree", 118, 120, 2) + ic("mushroom", 228, 120, 2)
    return "-6 -6 312 228", s + tx(40, 212, "動物", 24, "#fff") + tx(150, 212, "植物", 24, "#fff") + tx(260, 212, "キノコ", 24, "#fff")


def runner(x, y, k=1):
    d = "M0 26L20 34L14 54M0 26L-14 42L-32 38M0 6L20 14L30 0M0 6L-18 16L-26 2M0 4V26"
    return g(x, y, line(d, "#2B2B33", 17) + line(d, "#fff", 12) + f'<circle cy="-14" r="20" fill="#fff" stroke="#2B2B33" stroke-width="2.5"/>' + eyes(4, -16, 7, 2.4) + '<ellipse cx="6" cy="-3" rx="5" ry="4" fill="#7A2030"/>', k)


def stairs_run():
    s = g(0, 60, stairs()[1]) + runner(96, 66, .9)
    return "-4 -16 330 232", s + O(0, 232, 6, .5) + O(0, 270, 62, .5) + ar(226, 40, 150, 78, RED)


def escape():
    s = g(0, 30, os_.FIG["mito"][1]) + f'<path d="M138 66Q160 40 190 60" stroke="#FF4A3D" stroke-width="6" stroke-dasharray="9 8" fill="none"/>'
    return "-4 0 330 140", s + O(2, 206, 10, .85)


def cata():
    s = O(2, 0, 10, .72) + ar(94, 56, 118, 56) + f'<path d="M128 30Q128 6 160 6H210Q242 6 242 30V60L222 76L242 92V112Q242 134 210 134H160Q128 134 128 112Z" fill="#B99BE8" {W}/>'
    s += eyes(178, 56, 13, 5) + f'<path d="M166 72Q178 82 190 72" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>' + ar(250, 62, 282, 34) + ar(250, 82, 282, 108)
    s += g(290, -8, f'<path d="M50 2C66 34 88 52 88 76A38 38 0 0 1 12 76C12 52 34 34 50 2Z" fill="{BLUE}" {W}/>', .56) + tx(318, 38, "水", 20) + O(0, 294, 72, .5) + tx(178, 116, "道具", 22)
    return "-18 -12 376 156", s


def salmon_para():
    s = salmon()[1] + f'<circle cx="92" cy="58" r="9" fill="none" stroke="#FFE04A" stroke-width="4"/><path d="M100 53L212 6M98 65L212 86" stroke="#FFE04A" stroke-width="3"/>'
    return "-2 -14 300 122", s + f'<circle cx="238" cy="46" r="50" fill="#5A2A34" stroke="#FFE04A" stroke-width="5"/>' + g(214, 4, os_.FIG["para"][1], .62)


def web1():
    s = "".join(line(d, "#ffffffcc", 5) for d in ("M150 100L56 50", "M150 100L244 50", "M150 100L56 160", "M150 100L244 160"))
    s += O(0, 107, 40, .86) + g(2, 0, os_.FIG["nail"][1], .5) + ic("fire", 236, 4, 1.9) + g(10, 126, os_.FIG["anae_dead"][1], .75) + g(206, 128, os_.FIG["bat30"][1], .36)
    return "-22 -8 340 232", s + tx(28, 82, "さび", 22, "#fff") + tx(268, 88, "火事", 22, "#fff") + tx(46, 216, "毒", 22, "#fff") + tx(262, 212, "15倍の力", 22, "#fff")


def teacher():
    return "-24 -14 330 150", O(4, 0, 0, 1) + g(156, 36, os_.FIG["mito"][1]) + eyes(226, 66, 13, 5) + f'<path d="M214 82Q226 94 238 82" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>' + ar(152, 74, 118, 74, YEL)


def journey():
    s = g(0, 40, os_.FIG["cyano"][1], .82) + ar(130, 60, 156, 60) + O(0, 170, 14, .8) + ar(266, 60, 292, 60) + g(300, 22, os_.FIG["mito"][1], .9) + ar(432, 60, 458, 60)
    return "-4 0 560 126", s + g(462, 6, f'<path d="M50 2C66 34 88 52 88 76A38 38 0 0 1 12 76C12 52 34 34 50 2Z" fill="{BLUE}" {W}/>')


F = os_.FIG
old = dict(F)
F.clear()
F.update({k: old[k] for k in ("anae_dead", "ten8", "bact", "mito", "mito_gone", "split", "ring", "arch", "arch_hug", "cell_in", "cell_many", "nail", "irons", "rustfall", "kairo", "tap", "motor", "bat2", "bat30", "wound", "para", "leafcell", "cyano", "depth")})
F.update({
    **{f"o2_{n}": (VB, face(n)) for n in (0, 1, 2, 4)}, "elec": ("-14 -14 28 28", elec()), "mud": ("-3 -3 156 116", sa.mud()),
    "incubator": incubator(), "glue": glue(), "dna_bad": dna(), "earth_red": earth(False), "earth_ice": earth(True), "relay": relay(), "relay_stop": relay(True),
    "o2_mark": o2_mark(), "drop_mark": drop_mark(), "seeds": seeds(), "co2": co2(), "melon": melon(), "reject": reject(), "wbc": wbc(False), "wbc_in": wbc(True), "salmon": salmon(), "stairs": stairs(),
})
F.update({
    "hungry": hungry(), "eat4": eat4(), "eye": eye(), "watercar": watercar(), "split_w": split_w(), "sea1": sea(1), "sea2": sea(2), "kairo_in": kairo_in(), "sake": sake(), "hold": hold(),
    "to_water": to_water(), "mouse_exp": mouse_exp(), "seedwater": seedwater(), "rice_co2": rice_co2(), "scale_melon": scale_melon(), "genes": genes(), "rej15": rej15(), "arch_o2": arch_o2(),
    "tree3": tree3(), "stairs_run": stairs_run(), "escape": escape(), "cata": cata(), "salmon_para": salmon_para(), "web1": web1(), "teacher": teacher(), "journey": journey(),
})
if __name__ == "__main__":
    os_.main()
