"""ゾウとがんの回(2回目)の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_zou_gan_2_figs.py scripts/naze_zou_gan_2_scenes.txt <作業フォルダ>
色: 薄赤=傷・がん、水色(青)=見張り番、オレンジ=人間とみかん。前の版 naze_zou_gan_figs.py の部品に、みかん箱・細胞100個・ゾウの図を足した"""
import importlib.util, math, random, re
from pathlib import Path

spec = importlib.util.spec_from_file_location("z1", Path(__file__).with_name("naze_zou_gan_figs.py"))
z = importlib.util.module_from_spec(spec)
spec.loader.exec_module(z)
os_, g, W, INK = z.os_, z.g, z.W, z.INK
F = os_.FIG
C, BAD, DIE = z.cell(), z.bad(), z.dying()
W3 = 'stroke="#fff" stroke-width="3" stroke-linejoin="round"'


def ele(red=False, flip=True):
    """「fluent elephant」と同じゾウ(幅164・高さ136。flip で右向き)"""
    from material_collector.flat_icon import icons
    b = icons()["elephant"]["body"]
    if red:
        b = re.sub(r"#[0-9a-fA-F]{6}", lambda m: {"#d3d3d3": "#F7A6A2", "#636363": "#9E2F2F"}.get(m[0].lower(), "#E05550" if m[0].lower() != "#1c1c1c" else m[0]), b)
    return f'<g transform="translate({164 if flip else 0} 0) scale({-5.45 if flip else 5.45} 5.45) translate(-1 -3.5)">{b}</g>'


def ele_cells():
    q, dots = random.Random(5), ""
    for j in range(12):
        for i in range(17):
            dots += f'<circle cx="{i*12+(j%2)*6+2}" cy="{j*12+6}" r="5.6" fill="{q.choice(("#F8DDB0","#FFD08A","#F3C08C"))}"/><circle cx="{i*12+(j%2)*6+2}" cy="{j*12+6}" r="2.2" fill="#D99A5B"/>'
    body = 'M20 80Q18 24 80 22Q106 18 122 28Q138 12 160 22Q184 32 184 64V96Q185 104 192 102L198 100Q202 112 190 116Q170 118 168 98V78Q160 84 146 82V134H118V106H70V134H42V108Q22 100 20 80Z'
    s = f'<defs><clipPath id="e"><path d="{body}"/></clipPath></defs><path d="M22 66Q8 74 10 96" stroke="#F3C08C" stroke-width="6" fill="none" stroke-linecap="round"/><g clip-path="url(#e)"><rect width="210" height="140" fill="#B9763A"/>{dots}</g><path d="{body}" fill="none" {W3}/>'
    return ("0 6 208 136", s + f'<path d="M122 34Q100 30 98 56Q98 82 118 86Q136 80 138 58" fill="none" stroke="#7A4B22" stroke-width="3.5"/><circle cx="158" cy="46" r="5" fill="{INK}"/><path d="M166 72Q178 84 186 78" stroke="#FFF8E6" stroke-width="7" fill="none" stroke-linecap="round"/>')


def ele20():
    return ("-2 0 268 196", "".join(g(i % 5 * 53, i // 5 * 49, ele(i == 7, False), .28) for i in range(20)))


def dish(n):
    """細胞100個のうち n 個が消えた"""
    q = random.Random(n + 2)
    gone = set(q.sample(range(100), n))
    s = '<rect x="-10" y="-10" width="220" height="220" rx="16" fill="#1B2340" opacity=".88" stroke="#fff" stroke-width="4"/>'
    for i in range(100):
        x, y = i % 10 * 20 + 10, i // 10 * 20 + 10
        s += f'<circle cx="{x}" cy="{y}" r="7.6" fill="none" stroke="#7FE0FF" stroke-width="2.4" stroke-dasharray="4 3"/>' if i in gone else f'<circle cx="{x}" cy="{y}" r="8.6" fill="#F8DDB0"/><circle cx="{x}" cy="{y}" r="3.6" fill="#D99A5B"/>'
    return ("-13 -13 226 226", s)


def mikan(x, y, c="#FF9B2E", mold=0, band=False):
    s = f'<circle cx="0" cy="0" r="17" fill="{c}" stroke="#C9661A" stroke-width="1.6"/><path d="M-4 -13Q0 -17 4 -13Q0 -10 -4 -13Z" fill="#4E9A4A"/><path d="M-9 -4Q-7 -10 -2 -10" stroke="#FFD49A" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if mold:
        s += '<path d="M-6 4Q-10 -4 0 -5Q11 -6 11 3Q12 12 2 12Q-6 13 -6 4Z" fill="#6E8F7A" stroke="#fff" stroke-width="1.4"/><circle cx="1" cy="2" r="2" fill="#D9E8DD"/><circle cx="6" cy="6" r="1.6" fill="#D9E8DD"/>' if mold > 1 else '<path d="M-3 3Q-4 -4 4 -3Q11 -1 9 5Q5 10 0 8Z" fill="#9C5A26"/>'
    if band:
        s += '<g transform="rotate(-28)"><rect x="-13" y="-1" width="26" height="9" rx="4" fill="#FFE3C4" stroke="#B98A5E" stroke-width="1"/><rect x="-4" y="-1" width="8" height="9" fill="#fff"/></g>'
    return f'<g transform="translate({x} {y})">{s}</g>'


def mbox(kind):
    """上の開いた段ボール箱。0=空 1=1個だけ傷んだ 2=カビだらけ 3=傷んだ1個を捨てた 4=手当て"""
    s = f'<path d="M8 46L-10 22L34 14L46 46ZM182 46L200 22L156 14L144 46Z" fill="#C98F55" {W}/><rect x="8" y="22" width="174" height="60" fill="#6B4424"/>'
    pos = [(30 + i * 32.5, 34) for i in range(5)] + [(30 + i * 32.5, 60) for i in range(5)]
    if kind:
        for i, (x, y) in enumerate(pos):
            if kind == 3 and i == 7:
                s += f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="#7FE0FF" stroke-width="3" stroke-dasharray="6 5"/>'
                continue
            m = {1: 1 if i == 7 else 0, 2: 2 if i in (1, 2, 3, 6, 7, 8) else 0}.get(kind, 0)
            s += mikan(x, y, mold=m, band=kind == 4 and i == 7)
    s += f'<path d="M4 78H186L180 142H10Z" fill="#D9A05B" {W3}/><text x="95" y="122" font-family="Noto Sans JP, Noto Sans CJK JP" font-weight="900" font-size="32" text-anchor="middle" fill="#A8541A">みかん</text>'
    return ("-14 8 218 138", s)


def tube():
    return ("0 0 60 130", f'<path d="M14 12H46V104Q46 122 30 122Q14 122 14 104Z" fill="#F4F8FC" {W3}/><path d="M17 52H43V103Q43 118 30 118Q17 118 17 103Z" fill="#C8323C"/><rect x="9" y="4" width="42" height="15" rx="5" fill="#7A4FB0" {W}/><path d="M22 58V98" stroke="#F08A8A" stroke-width="4" stroke-linecap="round"/>')


def vs100():
    s = g(0, 74, C, .9) + '<path d="M64 98H86M86 98l-8 -7M86 98l-8 7" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s += "".join(g(104 + i % 10 * 20, i // 10 * 20, C, .36) for i in range(100))
    return ("-4 -4 312 208", s)


def lif8(on):
    s = ""
    for i in range(8):
        live = on and i == 5
        c1, c2 = ("#7BC67B", "#4E9A6A") if live else ("#8A8F99", "#A9AEB8")
        vb, h = os_.helix(c1, c2)
        s += g(i * 74, 0, h + ("" if live else z.crack(50, 56, 1.8)), .92)
    return ("10 -2 584 108", s)


def fixed():
    return ("-3 -3 58 56", C + '<g transform="translate(26 26) rotate(-32)"><rect x="-19" y="-7" width="38" height="14" rx="6" fill="#FFB98A" stroke="#fff" stroke-width="1.6"/><rect x="-6" y="-7" width="12" height="14" fill="#FFE9D6"/></g>')


def grow():
    """体が大きくなるほど見張り番も増える(4段)"""
    s = ""
    for i, (k, n) in enumerate(((.24, 1), (.42, 3), (.66, 6), (.95, 10))):
        x = (0, 66, 176, 340)[i]
        s += g(x, 206 - 136 * k, ele(), k)
        w = min(n, 5)
        for j in range(n):
            s += g(x + 82 * k - w * 13 + j % 5 * 26, 206 - 136 * k - 34 - j // 5 * 30, z.guard(), .4)
    return ("-6 -2 560 214", s + '<path d="M-2 208H548" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')


def ele_gone():
    return ("-4 -4 172 144", f'<g opacity=".45">{ele(flip=False)}</g><path d="M30 14L134 126M134 14L30 126" stroke="#FF8082" stroke-width="9" stroke-linecap="round"/>')


def sizes():
    s = ""
    for x, k, n in ((0, .22, 1), (56, .42, 2), (152, .72, 4)):
        s += g(x, 110 - 136 * k, ele(), k) + "".join(f'<circle cx="{x+k*(60+i*22)}" cy="{110-136*k+k*(62+(i%2)*22)}" r="{max(3.4, 8*k)}" fill="#FF5A5A" stroke="#fff" stroke-width="1.4"/>' for i in range(n))
    return ("-4 6 304 108", s)


F.update({
    "cells12": z.grid([C] * 12, 4), "cells12d": z.grid([DIE if i in (1, 4, 6, 11) else C for i in range(12)], 4),
    "vs100": vs100(), "ele20": ele20(), "ele_cells": ele_cells(), "ele_gone": ele_gone(), "tube": tube(), "fixed": fixed(), "grow": grow(), "sizes": sizes(),
    "dish3": dish(3), "dish7": dish(7), "dish15": dish(15), "lif8a": lif8(False), "lif8b": lif8(True),
    **{f"mikan{k}": mbox(k) for k in range(5)},
})
# ---- 2026年12月30日の組み直しで足した大きな図 ----
CI = lambda x, y, r, c, st=W: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {st}/>'
R = lambda x, y, w, h, c, r=0, st=W: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {st}/>'
P = lambda d, c, st=W: f'<path d="{d}" fill="{c}" {st}/>'
L = lambda d, c="#fff", w=5, x="": f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" {x}/>'
T = lambda x, y, t, s, c="#fff": f'<text x="{x}" y="{y}" font-family="Noto Sans JP, Noto Sans CJK JP" font-weight="900" font-size="{s}" text-anchor="middle" fill="{c}">{t}</text>'
box = lambda w, h, s: (f"-3 -3 {w+6} {h+6}", f'<path d="M0 0h1v1H0ZM{w-1} {h-1}h1v1h-1Z" fill="#fff" fill-opacity=".02"/>' + s)
tip = lambda x, y, a, c="#fff", w=6: L("".join(f"M{x} {y}L{x-14*math.cos(a+d):.1f} {y-14*math.sin(a+d):.1f}" for d in (.6, -.6)), c, w)
AR = lambda x1, y1, x2, y2, c="#fff", w=6: L(f"M{x1} {y1}L{x2} {y2}", c, w) + tip(x2, y2, math.atan2(y2 - y1, x2 - x1), c, w)
YE, RE, BL, GR = "#FFE45C", "#FF6B6B", "#7FE0FF", "#7D8694"
CROSS = lambda x, y, r, w=9: L(f"M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}", RE, w)


def ic(name, x, y, k, flip=False, op=1):
    from material_collector.flat_icon import icons
    t = f"translate({x+32*k} {y}) scale({-k} {k})" if flip else f"translate({x} {y}) scale({k})"
    return f'<g transform="{t}" opacity="{op}">{icons()[name]["body"]}</g>'


def man_cells():
    q, d = random.Random(3), ""
    for j in range(24):
        for i in range(12):
            x, y = i * 9 + (j % 2) * 4.5 - 2, j * 9 - 2
            d += CI(x, y, 4.3, q.choice(("#F8DDB0", "#FFD08A", "#F3C08C")), "") + CI(x, y, 1.7, NUC2, "")
    b = "M50 4A25 25 0 1 1 49.9 4ZM22 60H78Q96 62 96 82V140H80V94H76V208H54V150H46V208H24V94H20V140H4V82Q4 62 22 60Z"
    return box(100, 212, f'<defs><clipPath id="m"><path d="{b}"/></clipPath></defs><g clip-path="url(#m)"><rect width="100" height="212" fill="#B9763A"/>{d}</g><path d="{b}" fill="none" {W3}/>')


NUC2 = "#D99A5B"


def copy2():
    b = z.blueprint()
    return box(330, 176, g(0, 40, b, 1.2) + AR(136, 74, 190, 44) + AR(136, 102, 190, 132) + g(208, 0, b, 1.05) + g(208, 92, b, 1.05))


def tall10():
    s = L("M0 212H210", "#fff", 5) + g(18, 48, z.man("#C9CDD6"), 1.57) + g(112, 24, z.man(), 1.8)
    return box(212, 214, s + L("M8 48H200M100 24H200", YE, 3, 'stroke-dasharray="8 7"') + L("M200 26V46", YE, 6) + T(172, 18, "10cm", 22, YE))


def scat(mode):
    q = random.Random(4)
    s = L("M10 4V196H330", "#fff", 5)
    for i in range(26 if mode != "263" else 90):
        x = 26 + (i * 11.4 if mode != "263" else q.random() * 290)
        y = {"dog": 176 - (x - 20) * .48, "all": 118, "263": 142 - (x - 20) * .2}[mode] + q.uniform(-1, 1) * {"dog": 16, "all": 48, "263": 34}[mode]
        s += CI(round(x), round(y), 6 if mode != "263" else 4.5, {"dog": "#FFB04D", "all": BL, "263": "#C9CDD6"}[mode], "")
    ln = {"dog": "M20 178L322 32", "all": "M20 118H322", "263": "M20 144L322 82"}[mode]
    s += L(ln, RE if mode != "all" else BL, 5)
    s += T(292, 224, "体の重さ", 24) + T(56, 22, "がん", 24)
    return box(336, 232, s)


def same_diff():
    s = R(0, 0, 200, 150, "#23304A", 16, W3) + R(220, 0, 200, 150, "#23304A", 16, W3)
    s += ic("dog", 14, 82, 1.6) + ic("dog", 66, 60, 2.3) + ic("dog", 132, 40, 2) .replace("scale(2)", "scale(2.9)").replace("translate(132 40)", "translate(108 42)")
    return box(420, 150, s + ic("mouse", 234, 92, 1.3) + ic("dog", 276, 66, 2.1) + ic("elephant", 334, 44, 2.7))


def zoo_row():
    s, x = L("M0 152H440", "#fff", 5), 4
    for n, k in (("mouse", .7), ("rabbit", 1), ("dog", 1.5), ("kangaroo", 2), ("lion", 2.3), ("horse", 2.8), ("elephant", 4.4)):
        s += ic(n, x, 151 - 30.5 * k, k); x += 32 * k + 1
    return box(440, 156, s)


def rays():
    s = ic("radioactive", 0, 44, 3) + "".join(L(f"M112 {70+i*18}q9 -10 18 0t18 0t18 0t18 0", YE, 5) + tip(190, 70 + i * 18, 0, YE, 5) for i in range(4))
    for i in range(16):
        s += g(212 + i % 4 * 46, i // 4 * 46, BAD if i in (1, 4, 6, 7, 9, 10, 12, 15) else C, .82)
    return box(394, 184, s)


def fork():
    s = g(0, 62, BAD, 1.7) + AR(100, 84, 146, 48, RE) + AR(100, 128, 146, 160, BL)
    return box(290, 208, s + g(158, -8, z.tumor(), .84) + g(168, 124, DIE, 1.4))


def bad_face():
    s = CI(60, 60, 56, "#FFC2BC", W3) + L("M84 10L72 30L90 38L78 54", INK, 5) + CI(42, 56, 5, INK, "") + CI(72, 62, 5, INK, "") + L("M44 80Q56 90 70 82", INK, 4)
    return box(120, 120, s + '<ellipse cx="32" cy="70" rx="7" ry="4" fill="#FF8F8F"/><ellipse cx="82" cy="78" rx="7" ry="4" fill="#FF8F8F"/>')


def scale80():
    s = P("M20 92H240L258 176H2Z", "#8E97A6", W3) + R(8, 80, 244, 16, "#C9CDD6", 8) + R(74, 108, 112, 50, "#1B2340", 8) + T(130, 146, "80g", 38, YE)
    return box(262, 180, s + mikan(130, 40).replace("translate(130 40)", "translate(130 40) scale(2.3)"))


def watch():
    s = R(0, 20, 200, 160, "#2F6FC4", 8, W3) + g(0, 20, z.blueprint(True), 2)
    s += L("M186 128L236 176", "#6B4424", 16) + f'<circle cx="150" cy="92" r="50" fill="#fff" fill-opacity=".18" stroke="#fff" stroke-width="9"/>'
    return box(400, 200, s + g(226, 8, z.guard(), 2.7))


def cleanup():
    s = g(116, 62, DIE, 1.3)
    for i, (x, y) in enumerate(((0, 54), (60, -4), (156, -4), (222, 54), (156, 118), (60, 118))):
        a = math.atan2(100 - (y + 38), 156 - (x + 38))
        cx, cy = x + 38, y + 38
        m = f'<path d="M{cx} {cy}L{cx+46*math.cos(a-.42):.1f} {cy+46*math.sin(a-.42):.1f}L{cx+46*math.cos(a+.42):.1f} {cy+46*math.sin(a+.42):.1f}Z" fill="#7A4B22"/>'
        s += CI(cx, cy, 36, "#F8DDB0", W3) + m + CI(cx - 4, cy - 18, 4.5, INK, "")
    return box(298, 194, s)


def sunburn():
    s = ic("sun", 0, -4, 2.6) + "".join(L(f"M{70+i*52} {34+i*4}L{98+i*50} {74}", YE, 5) + tip(98 + i * 50, 74, .95, YE, 5) for i in range(4))
    s += R(0, 84, 330, 116, "#E89A7C", 10, W3)
    for i in range(18):
        s += g(10 + i % 6 * 52, 92 + i // 6 * 35, DIE if i in (1, 3, 4, 8) else (BAD if i in (0, 2, 5) else C), .62)
    return box(330, 200, s)


def surround():
    s = CI(140, 100, 38, "#F8DDB0", W3) + CI(140, 100, 17, NUC2, "") + L("M140 74L134 86L144 92", RE, 5)
    for i in range(10):
        a = i * math.pi / 5 - math.pi / 2
        s += g(round(140 + 112 * math.cos(a) - 22), round(100 + 78 * math.sin(a) - 26), z.guard(), .74)
    return box(280, 206, s)


def guard_push():
    return box(130, 118, g(26, 0, z.guard(), 1.65) + L("M50 88L12 62", "#fff", 21) + L("M50 88L12 62", "#3F7FD9", 14) + CI(10, 60, 9, "#FFE8CC"))


def gate():
    s = "".join(g(i % 5 * 44, i // 5 * 42, z.guard(), .66) for i in range(20))
    return box(396, 170, s + AR(232, 84, 274, 84) + g(278, 18, z.zombie_dna()[1], 1.25))


def stairs():
    s = ""
    for x, n, c in ((0, 5.5, "#6E9ED6"), (112, 14, "#4F86CC"), (224, 19, YE)):
        s += R(x, 160 - n * 8, 108, n * 8, c, 3)
    return box(332, 162, s)


def ele_one():
    return box(290, 206, g(0, 0, ele(), 1.5) + g(248, 142, z.guard(), .72) + L("M0 204H290"))


def life():
    s = L("M6 104H420", "#fff", 7) + tip(426, 104, 0, "#fff", 7)
    s += CI(12, 104, 11, "#fff") + CI(262, 104, 13, YE) + CROSS(130, 104, 17)
    return box(430, 130, s + g(0, 60, ele(), .24) + g(90, 26, ele(), .5) + g(196, 0, ele(), .64) + g(312, 62, ele(), .22))


def survive():
    s = L("M0 152H440")
    for i in range(4):
        x, live = i * 112, i == 2
        s += f'<g opacity="{1 if live else .38}">' + g(x, 74, ele(), .56) + "</g>"
        s += "".join(g(x - 2 + j % 4 * 24, 8 + j // 4 * 30, z.guard(), .4) for j in range(8)) if live else CROSS(x + 46, 112, 30)
    return box(440, 154, s)


def paper():
    s = P("M0 0H250L290 40V206H0Z", "#F6F2E6", W3) + P("M250 0V40H290Z", "#CFC8B4", "")
    s += T(145, 72, "ピートのパラドックスの", 23, INK) + T(145, 108, "証拠はない", 34, "#D8343A") + L("M30 136H260M30 158H260M30 180H190", "#B9B3A2", 6)
    return box(290, 206, s)


def two_lines():
    s = L("M10 4V196H340", "#fff", 5) + T(292, 226, "体の大きさ", 24)
    return box(346, 234, s + L("M20 184Q120 168 200 96T300 8", RE, 6, 'stroke-dasharray="13 10"') + L("M20 184Q160 178 322 142", BL, 8))


def guards_few():
    s = "".join(f'<g opacity=".5">{g(i%7*62, i//7*70, z.guard("#6E86A8", "sleep"), .94)}</g>' if i not in (3, 10) else g(i % 7 * 62 - 4, i // 7 * 70 - 4, z.guard(), 1.06) for i in range(20))
    return box(434, 212, s)


def mouse_guards():
    s = ic("mouse", 74, 22, 4.6)
    for x, y in ((0, 0), (0, 74), (0, 146), (232, 0), (232, 74), (232, 146), (84, 156), (150, 156)):
        s += g(x, y, z.guard(), .86)
    return box(286, 212, s)


def onoff():
    s = g(0, 20, z.guard("#6E86A8", "sleep"), 2.2) + T(140, 36, "Z", 34) + T(164, 18, "z", 24) + AR(172, 96, 222, 96)
    return box(420, 176, s + g(240, 0, z.guard(), 2.5) + g(372, 116, BAD, .95))


def hawk():
    return box(330, 190, ic("eagle", 0, -10, 4.2, True) + L("M150 96Q190 132 226 142", RE, 6, 'stroke-dasharray="12 9"') + tip(230, 143, .3, RE) + ic("mouse", 246, 112, 2.4) + L("M0 188H330"))


def ele_lion():
    return box(380, 188, g(0, 10, ele(), 1.3) + ic("lion", 288, 98, 2.8) + AR(276, 128, 236, 128, RE) + CROSS(256, 128, 16, 7) + L("M0 187H380"))


def smoke():
    s = ic("cigarette", 0, 60, 4) + L("M118 90Q146 74 150 100T196 92", "#9AA1AD", 17) + L("M108 64Q140 40 156 62T204 52", "#C9CDD6", 14)
    return box(370, 190, s + g(216, 10, z.guard(GR, "down"), 2.5) + z.crack(262, 142, 2.2))


def find():
    s = "".join(g(i % 6 * 52, i // 6 * 52, BAD if i == 15 else C) for i in range(24))
    s += L("M212 166L262 214", "#6B4424", 17) + '<circle cx="180" cy="130" r="46" fill="#fff" fill-opacity=".2" stroke="#fff" stroke-width="9"/>'
    return box(312, 220, s + g(144, 94, BAD, 1.45))


def raise_():
    s = g(140, 60, z.guard(GR, "down"), 1.7, 78) + ic("pill", 150, 24, 2.2) + AR(156, 124, 212, 124, YE)
    return box(380, 172, s + g(232, 4, z.guard(), 2.35))


def p77():
    s = "".join(g(i % 13 * 27, i // 13 * 36, z.man("#7FE0FF" if i < 15 else "#8B93A0").replace("stroke-width=\"2.5\"", "stroke-width=\"4\""), .32) for i in range(77))
    return box(342, 212, s)


def ele_pill():
    s = P("M90 0H190V180H90A90 90 0 0 1 90 0Z", "#FF6B6B", "") + P("M190 0H290A90 90 0 0 1 290 180H190Z", "#FFF3D6", "") + P("M90 0H290A90 90 0 0 1 290 180H90A90 90 0 0 1 90 0Z", "none", W3)
    return box(380, 180, s + g(112, 28, ele(), .95))


def mikan_guard():
    return box(310, 180, g(14, 0, box_(1)[1], 1.05) + g(196, 14, z.guard("#D8443E"), 1.9))


box_ = globals()["mbox"]
F.update({
    "man_cells": man_cells(), "copy2": copy2(), "tall10": tall10(), "scat_dog": scat("dog"), "scat_all": scat("all"), "scat_263": scat("263"), "same_diff": same_diff(), "zoo_row": zoo_row(), "rays": rays(), "fork": fork(),
    "bad_face": bad_face(), "scale80": scale80(), "watch": watch(), "cleanup": cleanup(), "sunburn": sunburn(), "surround": surround(), "guard_push": guard_push(), "gate": gate(), "stairs": stairs(), "ele_one": ele_one(),
    "life": life(), "survive": survive(), "paper": paper(), "two_lines": two_lines(), "guards_few": guards_few(), "mouse_guards": mouse_guards(), "onoff": onoff(), "hawk": hawk(), "ele_lion": ele_lion(), "smoke": smoke(),
    "find": find(), "raise": raise_(), "p77": p77(), "ele_pill": ele_pill(), "mikan_guard": mikan_guard(),
})

if __name__ == "__main__":
    os_.main()


def helix_bg(path):
    """「生き返った遺伝子」の章の下地(DNAのらせん。写真はどれも透かし入りだったので描く)"""
    import math
    from PIL import Image, ImageDraw, ImageFilter
    from material_collector.zukai import mute_photo
    im = Image.new("RGB", (1920, 1080), "#0C2A44")
    for cy, amp, wid, blur, col in ((250, 130, 520, 16, "#1F5C86"), (640, 230, 760, 0, "#4FB3DE")):
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        f = lambda x, p: cy + amp * math.sin(2 * math.pi * x / wid + p) - (x - 960) * .18
        for x in range(-40, 1980, 42):
            d.line((x, f(x, 0), x, f(x, math.pi)), fill=col + "B0", width=9)
        for p in (0, math.pi):
            for x in range(-40, 1980, 2):
                y = f(x, p); r = 19 + 8 * math.cos(2 * math.pi * x / wid + p)
                d.ellipse((x - r, y - r, x + r, y + r), fill=col)
        if blur:
            lay = lay.filter(ImageFilter.GaussianBlur(blur))
        im.paste(lay, (0, 0), lay)
    im = mute_photo(im).convert("RGB").filter(ImageFilter.GaussianBlur(7))
    im.point(lambda v: v * .7).save(path, quality=90)


if __name__ == "__main__":
    import sys as _s
    from pathlib import Path as _P
    from material_collector.auto_images import numbered_keywords as _n
    _no = next(r["no"] for r in _n(_P(_s.argv[1]).read_text(encoding="utf-8")) if "青いDNA" in r["ja"])
    helix_bg(_P(_s.argv[2]) / "選んだ画像" / f"{_no:03d}_下地_青いDNAのらせん_自作.jpg")
