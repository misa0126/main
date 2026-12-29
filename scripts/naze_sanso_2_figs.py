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


F = os_.FIG
old = dict(F)
F.clear()
F.update({k: old[k] for k in ("anae_dead", "ten8", "bact", "mito", "mito_gone", "split", "ring", "arch", "arch_hug", "cell_in", "cell_many", "nail", "irons", "rustfall", "kairo", "tap", "motor", "bat2", "bat30", "wound", "para", "leafcell", "cyano", "depth")})
F.update({
    **{f"o2_{n}": (VB, face(n)) for n in (0, 1, 2, 4)}, "elec": ("-14 -14 28 28", elec()), "mud": ("-3 -3 156 116", sa.mud()),
    "incubator": incubator(), "glue": glue(), "dna_bad": dna(), "earth_red": earth(False), "earth_ice": earth(True), "relay": relay(), "relay_stop": relay(True),
    "o2_mark": o2_mark(), "drop_mark": drop_mark(), "seeds": seeds(), "co2": co2(), "melon": melon(), "reject": reject(), "wbc": wbc(False), "wbc_in": wbc(True), "salmon": salmon(), "stairs": stairs(),
})
if __name__ == "__main__":
    os_.main()
