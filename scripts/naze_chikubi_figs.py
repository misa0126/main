"""男の乳首の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_chikubi_figs.py scripts/naze_chikubi_scenes.txt <作業フォルダ>
色: 水色=男・オス、オレンジ=女・メス、黄=乳首(の元)、薄赤=消す・男性ホルモン、紫=子宮の元、灰=消えた物。部品と書き出しは naze_osu_figs.py を使う"""
import importlib.util, math
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu_figs", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
B, O, RD, Y, GY, PU, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GY, os_.PU, os_.INK, os_.W, os_.g
SKIN, PINK, WATER = "#FFE0C2", "#F4B6B0", "#3E8FC9"
line = lambda d, c, w=6: f'<path d="{d}" stroke="#fff" stroke-width="{w+5}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
eyes = lambda x, y, d=8, r=3.2: f'<circle cx="{x-d}" cy="{y}" r="{r}" fill="{INK}"/><circle cx="{x+d}" cy="{y}" r="{r}" fill="{INK}"/>'
smile = lambda x, y, w=6, k=5: f'<path d="M{x-w} {y}Q{x} {y+k} {x+w} {y}" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
dot = lambda x, y, r=5, c=Y: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="{max(1, r*.3):.1f}"/>'


def person(c, dots=True, k=1.0):
    """丸い人形(胸から上)。胸の2つの黄色い点だけで見せる"""
    s = f'<path d="M12 132V96Q12 66 44 64H76Q108 66 108 96V132Q108 138 102 138H18Q12 138 12 132Z" fill="{c}" {W}/><circle cx="60" cy="34" r="31" fill="{c}" {W}/>'
    if c == O:
        s = f'<path d="M26 36Q22 -2 60 -2Q98 -2 94 36L98 62Q88 66 84 58V30H36V58Q32 66 22 62Z" fill="#D97A1E" {W}/>' + s + '<path d="M31 28Q40 4 60 5Q80 4 89 28Q74 24 62 12Q50 24 31 28Z" fill="#D97A1E"/>'
    return s + eyes(60, 36, 10, 3.6) + smile(60, 47, 6, 6) + (dot(38, 98, 6) + dot(82, 98, 6) if dots else "")


BODY = "M60 50Q92 50 97 78L108 128Q104 138 96 131L85 94V214Q84 222 74 222Q66 222 66 214V150H54V214Q54 222 46 222Q36 222 35 214V94L24 131Q16 138 12 128L23 78Q28 50 60 50Z"


def dog_belly():
    """おなかを見せた犬。わきの下から足の付け根まで、2本の線に乳首が並ぶ"""
    c, d = "#C98B52", "#8A5A32"
    s = f'<path d="M96 196Q124 190 112 158" stroke="#fff" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M96 196Q124 190 112 158" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/>'
    for x, y in ((22, 100), (98, 100), (28, 204), (92, 204)):
        s += f'<ellipse cx="{x}" cy="{y}" rx="13" ry="22" fill="{c}" {W}/>'
    s += f'<ellipse cx="60" cy="146" rx="42" ry="68" fill="{c}" {W}/><ellipse cx="60" cy="150" rx="31" ry="56" fill="#F6E3C8"/>'
    s += f'<circle cx="60" cy="44" r="34" fill="{c}" {W}/><path d="M34 20Q12 22 14 56Q26 64 34 46Z" fill="{d}" {W}/><path d="M86 20Q108 22 106 56Q94 64 86 46Z" fill="{d}" {W}/>'
    s += f'<ellipse cx="60" cy="56" rx="17" ry="13" fill="#F6E3C8"/><ellipse cx="60" cy="50" rx="6" ry="4.4" fill="{INK}"/>' + eyes(60, 38, 13, 4) + smile(60, 59, 6, 5)
    for i in range(5):
        y = 108 + i * 21
        s += dot(46, y, 5) + dot(74, y, 5)
    return s


def lined(mode, c="#7E8CA6"):
    """体(正面)に、わきの下から足の付け根までの2本の線と点"""
    s = f'<circle cx="60" cy="24" r="23" fill="{c}" {W}/><path d="{BODY}" fill="{c}" {W}/>'
    X = lambda y: 17 - (y - 68) * .09
    if mode in ("line", "five"):
        s += "".join(f'<path d="M{60+k*17} 66L{60+k*9.500} 148" stroke="{Y}" stroke-width="5" stroke-linecap="round" fill="none"/>' for k in (-1, 1))
    ys = {"line": (), "five": (68, 86, 104, 122, 140), "one": (80,), "three": (80,), "eight": tuple(66 + 11.5 * i for i in range(8))}[mode]
    s += "".join(dot(60 + k * X(y), y, 5 if mode != "eight" else 4.4) for y in ys for k in (-1, 1))
    if mode == "three":
        s += dot(60 - X(112), 112, 5) + f'<circle cx="{60-X(112):.1f}" cy="112" r="12" fill="none" stroke="{RD}" stroke-width="4"/>'
    return s


def mouse(c, n):
    """立った丸いネズミ(正面)。おなかの黄色い点=乳首"""
    s = line("M84 118Q122 122 116 88Q112 74 124 66", PINK, 5)
    s += "".join(f'<circle cx="{x}" cy="24" r="21" fill="{c}" {W}/><circle cx="{x}" cy="25" r="12" fill="{PINK}"/>' for x in (24, 86))
    s += f'<path d="M14 100Q14 60 55 60Q96 60 96 100Q96 138 55 138Q14 138 14 100Z" fill="{c}" {W}/><ellipse cx="55" cy="104" rx="30" ry="31" fill="#fff" opacity=".85"/>'
    s += f'<circle cx="55" cy="44" r="29" fill="{c}" {W}/>' + eyes(55, 40, 11, 4) + f'<ellipse cx="55" cy="50" rx="5" ry="3.6" fill="#E2726E"/><path d="M44 52L26 48M44 56L27 59M66 52L84 48M66 56L83 59" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
    s += "".join(f'<ellipse cx="{x}" cy="139" rx="13" ry="6" fill="{PINK}" {W}/>' for x in (36, 74))
    return s + "".join(dot(55 + k * 14, 82 + i * 11.5, 4.4) for i in range(n // 2) for k in (-1, 1))


def horse(c, dots):
    s = line("M146 50Q168 58 160 96", INK, 8)
    s += "".join(f'<rect x="{x}" y="78" width="15" height="52" rx="6" fill="{c}" {W}/><rect x="{x}" y="118" width="15" height="12" rx="4" fill="{INK}"/>' for x in (48, 68, 112, 132))
    s += f'<path d="M40 60Q44 42 70 42H128Q152 42 152 66Q152 92 130 92H62Q42 92 40 72Z" fill="{c}" {W}/><path d="M44 78L22 38Q4 42 0 32Q-2 24 10 18L28 6L32 -6L40 6Q58 20 72 50Z" fill="{c}" {W}/><path d="M36 0Q62 14 78 46" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="26" cy="17" r="3.4" fill="{INK}"/><circle cx="6" cy="29" r="2" fill="{INK}"/>'
    return s + (dot(103, 95, 6) + dot(119, 95, 6) if dots else "")


def bud(kind="full", rec=None):
    """皮ふの断面: 上に出た芽(黄)と、まわりの受け皿(薄赤のくぼんだ皿)・男性ホルモン(薄赤の玉)"""
    h = {"full": 34, "half": 15, "no": 0}[kind]
    s = f'<rect x="0" y="50" width="150" height="50" rx="8" fill="{SKIN}" {W}/><path d="M4 74H146" stroke="{PINK}" stroke-width="4" stroke-dasharray="10 8"/>'
    if h:
        s += f'<path d="M48 52Q52 {52-h*1.3:.0f} 75 {52-h*1.3:.0f}Q98 {52-h*1.3:.0f} 102 52Q98 78 75 78Q52 78 48 52Z" fill="{Y}" {W}/>'
        s += eyes(75, 52 - h * .4, 8, 3) + (smile(75, 60 - h * .4, 5, 5) if h > 20 else f'<path d="M69 60Q75 55 81 60" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    else:
        s += f'<path d="M52 50Q75 60 98 50" stroke="{GY}" stroke-width="4" stroke-dasharray="6 6" fill="none"/>'
    if rec:
        for x in (24, 126):
            if rec == "on":
                s += f'<path d="M{x} 62V50" stroke="{RD}" stroke-width="6" stroke-linecap="round"/><path d="M{x-14} 36Q{x-12} 52 {x} 52Q{x+12} 52 {x+14} 36" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M{x-14} 36Q{x-12} 52 {x} 52Q{x+12} 52 {x+14} 36" stroke="{RD}" stroke-width="6" fill="none" stroke-linecap="round"/>' + horm(x, 34, 9)
            else:
                s += horm(x, 12, 9) + f'<path d="M{x} 26V40M{x-6} 34L{x} 41L{x+6} 34" stroke="{GY}" stroke-width="4" fill="none" stroke-linecap="round" stroke-dasharray="5 5"/>'
    return s


def horm(x, y, r=10):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RD}" {W}/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.25:.1f}" fill="#fff" opacity=".8"/>'


def horms():
    return "".join(horm(x, y, 13) for x, y in ((16, 22), (50, 14), (84, 26), (32, 52), (68, 56)))


def eraser(w=1):
    s = f'<g transform="rotate(-18 80 50)"><rect x="8" y="24" width="134" height="58" rx="10" fill="#fff" stroke="{INK}" stroke-width="2.5"/><path d="M54 24H132Q142 24 142 34V72Q142 82 132 82H54Z" fill="{RD}" stroke="{INK}" stroke-width="2.5"/><path d="M74 24V82" stroke="#fff" stroke-width="7"/></g>'
    return s + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="{GY}" {W}/>' for x, y in ((14, 106), (32, 112), (52, 108)))


def uterus(c=PU):
    s = line("M54 28Q26 8 10 34M106 28Q134 8 150 34", c, 9)
    return s + "".join(f'<ellipse cx="{x}" cy="46" rx="13" ry="10" fill="#E3D0F7" {W}/>' for x in (12, 148)) + f'<path d="M48 22Q80 10 112 22Q120 44 96 72V98Q96 106 80 106Q64 106 64 98V72Q40 44 48 22Z" fill="{c}" {W}/><path d="M80 34V88" stroke="#fff" stroke-width="4" opacity=".6" stroke-linecap="round"/>'


def ducts(mode="both"):
    """下書きの2種類の管。紫=子宮になる管、水色=精子の通り道"""
    s = ""
    u = "M52 12Q50 60 72 88V130M108 12Q110 60 88 88V130"
    m = "M28 12Q24 74 50 130M132 12Q136 74 110 130"
    s += line(m, B, 11)
    if mode == "both":
        return s + line(u, PU, 11)
    return s + f'<path d="{u}" stroke="{GY}" stroke-width="5" stroke-dasharray="7 9" fill="none" stroke-linecap="round"/>'


def embryo():
    s = f'<path d="M70 6Q104 8 104 44Q104 58 92 64Q112 92 92 122Q74 146 44 134Q24 124 32 110Q40 102 52 110Q66 116 70 102Q74 88 60 80Q28 70 28 42Q30 6 70 6Z" fill="{SKIN}" {W}/>'
    s += f'<circle cx="52" cy="40" r="6" fill="{INK}"/><ellipse cx="66" cy="84" rx="7" ry="5" fill="{PINK}" {W}/><ellipse cx="78" cy="122" rx="7" ry="5" fill="{PINK}" {W}/>'
    return s + f'<path d="M84 76Q98 96 86 116" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round"/>' + dot(89, 84, 4.6)


def draft():
    """紙の上の、点線だけの下書きの人形。胸の点だけ黄色"""
    s = f'<rect x="0" y="0" width="150" height="150" rx="6" fill="#FBF4E2" {W}/>' + "".join(f'<path d="M6 {y}H144M{y} 6V144" stroke="#BBD3E6" stroke-width="1.2"/>' for y in range(25, 150, 25))
    s += f'<g fill="none" stroke="{INK}" stroke-width="3.6" stroke-dasharray="8 6" stroke-linecap="round"><circle cx="75" cy="44" r="25"/><path d="M34 140V104Q34 76 60 74H90Q116 76 116 104V140"/></g>' + dot(57, 106, 6.5) + dot(93, 106, 6.5)
    return s + g(116, 96, f'<path d="M0 34L30 -14L42 -6L12 42L-3 47Z" fill="{Y}" stroke="{INK}" stroke-width="2"/><path d="M0 34L12 42L-3 47Z" fill="{SKIN}" stroke="{INK}" stroke-width="2"/>', .9)


def fork(dots):
    s = line("M20 80H210", "#fff", 10) + line("M210 80Q250 80 280 36H400", B, 10) + line("M210 80Q250 80 280 124H400", O, 10)
    s += f'<circle cx="210" cy="80" r="15" fill="#fff" stroke="{INK}" stroke-width="4"/>' + g(405, -10, person(B, dots), .56) + g(405, 80, person(O, dots), .56) + f'<circle cx="16" cy="80" r="13" fill="{SKIN}" {W}/>'
    if dots:
        s += line("M116 80V52", Y, 5) + dot(116, 40, 15) + dot(116, 80, 8)
    return s


def tap(over=False):
    return f'<path d="M4 30H52Q84 30 84 60V72H60V60Q60 54 50 54H4Z" fill="#B9C6D8" {W}/><rect x="34" y="12" width="12" height="20" fill="#8FA0B8"/><rect x="18" y="4" width="44" height="12" rx="6" fill="{RD}" {W}/><rect x="0" y="22" width="10" height="40" rx="3" fill="#8FA0B8" {W}/>' + "".join(f'<path d="M72 {y}Q82 {y+15} 72 {y+20}Q62 {y+15} 72 {y}Z" fill="{O}" {W}/>' for y in (80, 104))


def sink(over=False):
    s = f'<path d="M14 {40 if over else 40}H146L128 98Q126 106 116 106H44Q34 106 32 98Z" fill="#E3E8EF" {W}/><path d="M{22 if over else 28} {46 if over else 70}H{138 if over else 132}L122 98H38Z" fill="{O}"/><rect x="70" y="104" width="20" height="26" fill="#8FA0B8" {W}/><ellipse cx="80" cy="117" rx="17" ry="10" fill="#7A5A48" {W}/>'
    if over:
        s = g(8, -76, tap()) + s + "".join(f'<path d="{d}" stroke="{O}" stroke-width="11" fill="none" stroke-linecap="round"/>' for d in ("M16 42Q2 50 4 92", "M144 42Q158 50 156 92")) + f'<path d="M10 42Q46 32 80 40T150 42" stroke="{O}" stroke-width="12" fill="none" stroke-linecap="round"/><ellipse cx="80" cy="140" rx="86" ry="9" fill="{O}" opacity=".85"/>'
    return s


def ducttree(big):
    """胸の中の乳の通り道。大人の女性は枝とふさ、男性は短い枝だけ"""
    s = f'<path d="M20 0Q{150 if big else 62} {30 if big else 40} {150 if big else 66} 70Q{150 if big else 62} {110 if big else 100} 20 140Z" fill="{O if big else B}" {W}/>'
    if big:
        for y in (30, 52, 88, 110):
            s += f'<path d="M140 70Q100 70 60 {y}" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>' + "".join(f'<circle cx="{56+a}" cy="{y+b}" r="7.5" fill="#fff"/>' for a, b in ((0, 0), (-12, -5), (-12, 7)))
        return s + dot(150, 70, 9)
    return s + "".join(f'<path d="M62 70Q50 70 38 {y}" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>' for y in (56, 70, 84)) + dot(66, 70, 7)


def people30():
    p = lambda c: f'<circle cx="12" cy="8" r="7.500" fill="{c}" stroke="#fff" stroke-width="1.5"/><path d="M1 34V26Q1 17 12 17Q23 17 23 26V34Z" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
    return "".join(g(i % 6 * 28, i // 6 * 40, p(Y if i == 14 else "#8D99AD")) for i in range(30))


def chrom(k):
    x = lambda c: f'<path d="M8 6L40 74M40 6L8 74" stroke="#fff" stroke-width="21" stroke-linecap="round"/><path d="M8 6L40 74M40 6L8 74" stroke="{c}" stroke-width="15" stroke-linecap="round"/>'
    y = f'<path d="M8 30L24 48L40 30M24 48V74" stroke="#fff" stroke-width="21" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M8 30L24 48L40 30M24 48V74" stroke="{B}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    return x(O) + g(66, 0, y if k == "xy" else x(O))


def ooze():
    s = f'<rect x="0" y="50" width="160" height="50" rx="8" fill="#9A7458" {W}/>' + "".join(f'<path d="M{x} 50L{x+(4 if i%2 else -4)} 34" stroke="#7A5A48" stroke-width="4" stroke-linecap="round"/>' for i, x in enumerate(range(10, 156, 12)))
    return s + "".join(f'<ellipse cx="{x}" cy="50" rx="6" ry="3" fill="{INK}"/><path d="M{x} {y-15}Q{x+11} {y+1} {x} {y+7}Q{x-11} {y+1} {x} {y-15}Z" fill="#fff" stroke="{INK}" stroke-width="2"/>' for x, y in ((40, 38), (80, 26), (120, 38)))


def nip():
    return f'<path d="M0 100V78Q34 70 54 40Q60 8 80 8Q100 8 106 40Q126 70 160 78V100Z" fill="{SKIN}" {W}/><path d="M54 42Q60 8 80 8Q100 8 106 42Q80 52 54 42Z" fill="{Y}" {W}/><path d="M80 -20Q91 -6 80 0Q69 -6 80 -20Z" fill="#fff" stroke="{INK}" stroke-width="2"/>'


def womb():
    s = f'<circle cx="75" cy="75" r="72" fill="{O}" {W}/><circle cx="75" cy="75" r="58" fill="#FFE9D0"/>'
    return s + "".join(g(x, y, mouse(B, 0), .42, r) for x, y, r in ((24, 36, 0), (78, 34, 0), (50, 76, 0)))


def book():
    s = f'<path d="M4 14Q40 2 76 16V112Q40 98 4 110Z" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M76 16Q92 10 104 9L96 30L112 44L98 62L114 80L100 104Q88 106 76 112Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' + "".join(f'<path d="M16 {y}Q40 {y-6} 64 {y+3}" stroke="{GY}" stroke-width="4" fill="none" stroke-linecap="round"/>' for y in (34, 50, 66, 82))
    return s + g(134, 18, f'<path d="M0 6L40 0L46 82L4 90L12 70L-2 54L10 38L-4 22Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>' + dot(24, 34, 8) + f'<path d="M14 56L36 53M16 68L36 65" stroke="{GY}" stroke-width="4" stroke-linecap="round"/>', 1, 14)


def arches():
    s = f'<path d="M10 92A120 88 0 0 1 250 92Z" fill="#E0B65A" {W}/><path d="M130 4V-12" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
    s += f'<rect x="4" y="90" width="252" height="112" fill="#C9A98A" {W}/>'
    s += "".join(f'<path d="M{x} 202V152A44 44 0 0 1 {x+88} 152V202Z" fill="#3B3F55" {W}/>' for x in (26, 146))
    tri = "M76 98H184Q148 110 130 146Q112 110 76 98Z"
    return s + f'<path d="{tri}" fill="{Y}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'


def seam(c="#7E8CA6"):
    s = f'<rect x="0" y="0" width="170" height="110" rx="14" fill="{SKIN}" {W}/><path d="M85 6V104" stroke="#C98F6B" stroke-width="5"/>'
    return s + "".join(f'<path d="M74 {y}L96 {y+7}" stroke="#A8683F" stroke-width="5" stroke-linecap="round"/>' for y in range(12, 96, 15))


def folds(gap, c, joined=False):
    a = f'<path d="M0 6Q-44 10 -44 50Q-44 92 0 96Z" fill="{c}" {W}/>'
    s = g(60 - gap, 0, a) + f'<g transform="translate({60+gap} 0) scale(-1 1)">{a}</g>'
    return s + (f'<path d="M60 10V92" stroke="{INK}" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>' if joined else "")


def lump():
    return person(B) + f'<circle cx="82" cy="98" r="17" fill="none" stroke="{RD}" stroke-width="6"/><circle cx="92" cy="86" r="6" fill="{RD}" stroke="#fff" stroke-width="2"/>'


def kid():
    return g(0, 0, person("#C8D0DC"))


area = lambda r, c: f'<circle cx="60" cy="60" r="{r}" fill="{c}" {W}/><circle cx="60" cy="60" r="{r*.36:.1f}" fill="{Y}" stroke="{INK}" stroke-width="2"/>'
P = "-1 -5 122 147"
L = "8 -3 104 230"
M = "-1 -2 130 152"
U = "-2 -4 154 108"
os_.FIG.clear()
os_.FIG.update({
    "man": (P, person(B)), "woman": (P, person(O)), "kid": (P, kid()), "lump": (P, lump()), "draft": ("-3 -3 160 156", draft()),
    "area_f": ("-2 -2 124 124", area(58, O)), "area_m": ("-2 -2 124 124", area(58, B)),
    "duct_f": ("16 -3 148 146", ducttree(True)), "duct_m": ("16 -3 62 146", ducttree(False)),
    "tap_on": ("-3 0 92 128", tap()), "sink": ("8 34 146 100", sink()), "sink_over": ("-8 -80 178 232", sink(True)),
    "horse_m": ("-6 -10 176 144", horse(B, False)), "horse_f": ("-6 -10 176 144", horse(O, True)),
    "ooze": ("-3 0 166 104", ooze()), "nip": ("-3 -24 166 128", nip()),
    "mouse_f": (M, mouse(O, 10)), "mouse_f0": (M, mouse(O, 0)), "mouse_m": (M, mouse(B, 0)), "mouse_m10": (M, mouse(B, 10)),
    "eraser": ("-4 -10 166 130", eraser()), "egg": ("0 0 80 80", f'<circle cx="40" cy="40" r="37" fill="{SKIN}" {W}/><circle cx="40" cy="40" r="13" fill="{PINK}"/>'),
    "line2": (L, lined("line")), "line5": (L, dog_belly()), "line1": (L, lined("one")), "line3": (L, lined("three")), "line8": (L, lined("eight")),
    "people30": ("-2 -3 172 202", people30()), "embryo": ("20 0 92 144", embryo()), "xy": ("-6 -8 126 96", chrom("xy")), "xx": ("-6 -8 126 96", chrom("xx")),
    "fork1": ("-2 -16 478 178", fork(False)), "fork2": ("-2 -16 478 178", fork(True)),
    "bud": (U, bud()), "bud_half": (U, bud("half")), "bud_no": (U, bud("no")), "bud_rec": (U, bud(rec="on")), "bud_free": (U, bud(rec="off")),
    "horm": ("0 -2 100 74", horms()), "womb": ("0 0 150 150", womb()), "uterus": ("-4 6 168 104", uterus()),
    "ducts": ("12 2 136 138", ducts()), "ducts_m": ("12 2 136 138", ducts("m")), "book_torn": ("0 0 188 120", book()),
    "arches": ("0 -18 260 224", arches()), "seam": ("-3 -3 176 116", seam()),
    "fold0": ("6 0 108 102", folds(9, GY)), "fold_f": ("6 0 108 102", folds(7, O)), "fold_m": ("6 0 108 102", folds(0, B, True)),
})
if __name__ == "__main__":
    os_.main()
