"""酸素の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_sanso_figs.py scripts/naze_sanso_scenes.txt <作業フォルダ>
色: 薄赤=酸素・毒、水色=電子・水、黄=電池・力、緑=シアノバクテリア、オレンジ=ミトコンドリアと元の細菌、紫=ご先祖(アーキア)、茶=さび。部品と書き出しは naze_osu_figs.py を使う"""
import importlib.util, math
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu_figs", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
B, O, RD, Y, GN, PU, GY, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GN, os_.PU, os_.GY, os_.INK, os_.W, os_.g
RUST, IRON, WATER = "#B9622E", "#A9B4C4", "#3E8FC9"
txt = lambda x, y, s, size=20, c=INK: f'<text x="{x}" y="{y}" font-family="Noto Sans CJK JP" font-weight="900" font-size="{size}" text-anchor="middle" fill="{c}">{s}</text>'
line = lambda d, c, w=6: f'<path d="{d}" stroke="#fff" stroke-width="{w+5}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
eyes = lambda x, y, d=8, r=3.2: f'<circle cx="{x-d}" cy="{y}" r="{r}" fill="{INK}"/><circle cx="{x+d}" cy="{y}" r="{r}" fill="{INK}"/>'
smile = lambda x, y, w=6, k=5: f'<path d="M{x-w} {y}Q{x} {y+k} {x+w} {y}" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
dead = lambda x, y, d=9: "".join(f'<path d="M{x+s*d-4} {y-4}L{x+s*d+4} {y+4}M{x+s*d+4} {y-4}L{x+s*d-4} {y+4}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>' for s in (-1, 1))
ARM = lambda d, c: line(d, c, 7)
elec = lambda x=0, y=0, k=1: g(x, y, f'<circle r="12" fill="{B}" {W}/><path d="M-6 0H6" stroke="#fff" stroke-width="4" stroke-linecap="round"/>', k)


def o2(work=False):
    """酸素: 黒い目かくしをした赤い泥棒。働くときは黄のヘルメット"""
    s = (ARM("M20 58Q2 52 4 36", RD) + ARM("M80 58Q98 52 96 36", RD)) if not work else (ARM("M20 58Q6 66 10 80", RD) + ARM("M80 58Q96 58 98 44", RD))
    s += f'<circle cx="50" cy="52" r="34" fill="{RD}" {W}/>'
    if work:
        s += f'<path d="M16 38Q18 10 50 10Q82 10 84 38Z" fill="{Y}" {W}/><path d="M10 39H90" stroke="{Y}" stroke-width="7" stroke-linecap="round"/>' + eyes(50, 52, 11, 4) + smile(50, 64, 9, 9)
    else:
        s += f'<path d="M17 44Q34 36 50 42Q66 36 83 44Q82 56 66 56Q56 56 50 50Q44 56 34 56Q18 56 17 44Z" fill="{INK}"/><circle cx="36" cy="47" r="4.500" fill="#fff"/><circle cx="64" cy="47" r="4.500" fill="#fff"/>' + smile(50, 66, 9, 7)
    return s


def ros():
    p = "".join(f'{"M" if i == 0 else "L"}{60+(56 if i%2==0 else 39)*math.cos(math.pi*i/11):.1f} {60+(56 if i%2==0 else 39)*math.sin(math.pi*i/11):.1f}' for i in range(22)) + "Z"
    return f'<path d="{p}" fill="#FF4A3D" {W}/><path d="M34 44L52 52M86 44L68 52" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + eyes(60, 58, 14, 4.5) + f'<path d="M44 80Q60 66 76 80" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'


def cell_r(c, x, y, r=22, face=True):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {W}/><circle cx="{x-r*.35:.1f}" cy="{y-r*.4:.1f}" r="{r*.2:.1f}" fill="#fff" opacity=".6"/>' + (eyes(x, y + 1, r * .34, r * .13) + smile(x, y + r * .36, r * .22, r * .2) if face else "")


def cyano():
    return "".join(cell_r("#3FBF8A" if i % 2 else GN, 24 + i * 37, 26 + (4 if i % 2 else 0), face=i == 4) for i in range(5))


def cyano_sea():
    s = f'<path d="M0 18Q15 6 30 18T60 18T90 18T120 18T150 18T180 18V110H0Z" fill="{WATER}" {W}/>'
    return s + "".join(g(x, y, cyano(), .36) for x, y in ((8, 30), (92, 34), (50, 54), (118, 66), (6, 78), (80, 86)))


def anae(d=False, c="#B7C4D6"):
    s = "".join(line(f"M{50+30*math.cos(a):.1f} {50+24*math.sin(a):.1f}L{50+44*math.cos(a):.1f} {50+37*math.sin(a):.1f}", c, 4) for a in [i * math.pi / 5 + .3 for i in range(10)])
    s += f'<ellipse cx="50" cy="50" rx="36" ry="29" fill="{"#8792A3" if d else c}" {W}/>'
    return s + (dead(50, 46, 12) + f'<path d="M42 64Q50 58 58 64" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>' if d else eyes(50, 47, 11, 4) + smile(50, 58, 7, 6))


def bact(c=O):
    s = line("M112 42Q124 28 134 42T156 42", c, 4)
    return s + f'<rect x="6" y="12" width="108" height="60" rx="30" fill="{c}" {W}/><path d="M26 24Q40 18 60 18" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".65"/>' + eyes(56, 42, 12, 4.5) + smile(56, 54, 8, 8)


def mito(face=True, gone=False):
    c = "#8E97A6" if gone else O
    s = f'<rect x="4" y="4" width="132" height="74" rx="37" fill="{c}" {W}/><rect x="14" y="14" width="112" height="54" rx="27" fill="{"#C3CBD6" if gone else "#FFD9A0"}" stroke="{"#6E7788" if gone else "#D97A1E"}" stroke-width="3.5"/>'
    s += f'<path d="M34 16V44M54 66V38M74 16V44M94 66V38M112 22V46" stroke="{"#6E7788" if gone else "#D97A1E"}" stroke-width="7" stroke-linecap="round" fill="none"/>'
    return s + (f'<path d="M20 8L120 74" stroke="#fff" stroke-width="15" stroke-linecap="round"/><path d="M20 8L120 74" stroke="{RD}" stroke-width="9" stroke-linecap="round"/>' if gone else "")


def split():
    return f'<path d="M4 41Q4 4 44 4Q70 4 78 26Q86 4 112 4Q152 4 152 41Q152 78 112 78Q86 78 78 56Q70 78 44 78Q4 78 4 41Z" fill="{O}" {W}/>' + "".join(f'<rect x="{x}" y="15" width="54" height="52" rx="25" fill="#FFD9A0" stroke="#D97A1E" stroke-width="3.5"/><path d="M{x+16} 17V42M{x+36} 65V40" stroke="#D97A1E" stroke-width="7" stroke-linecap="round"/>' for x in (14, 88))


def ring():
    s = f'<circle cx="50" cy="50" r="40" stroke="#fff" stroke-width="24" fill="none"/><circle cx="50" cy="50" r="40" stroke="{O}" stroke-width="17" fill="none"/>'
    return s + "".join(f'<path d="M{50+33*math.cos(a):.1f} {50+33*math.sin(a):.1f}L{50+47*math.cos(a+.12):.1f} {50+47*math.sin(a+.12):.1f}" stroke="{(INK, "#fff")[i%2]}" stroke-width="4" stroke-linecap="round"/>' for i, a in enumerate(2 * math.pi * k / 20 for k in range(20)))


def arch(arms=True, hug=False):
    """ご先祖(アーキア): 紫の丸い体から長い腕"""
    s = ""
    for d in ("M40 60Q14 52 10 26", "M46 84Q18 92 8 118", "M70 92Q66 118 84 128", "M66 36Q60 14 76 2") + (("M88 50Q130 6 176 28", "M90 80Q130 128 180 104") if hug else ("M88 50Q112 42 116 20", "M90 78Q116 88 126 108")):
        s += ARM(d, "#A877D8")
    s += (g(104, 24, bact()) if hug else "")
    if hug:
        s += ARM("M92 78Q118 122 158 90", "#A877D8")
    return s + f'<circle cx="66" cy="64" r="33" fill="{PU}" {W}/><circle cx="54" cy="50" r="6" fill="#fff" opacity=".6"/>' + eyes(68, 62, 11, 4.2) + smile(68, 74, 8, 7)


def cell_in(n=1):
    s = f'<circle cx="80" cy="80" r="76" fill="{PU}" {W}/><circle cx="80" cy="80" r="67" fill="#E3D0F7"/>'
    if n == 1:
        return s + g(36, 40, mito(), .62) + eyes(80, 106, 14, 5) + smile(80, 120, 10, 9)
    s += f'<circle cx="80" cy="80" r="20" fill="#9A6FCB" {W}/>'
    return s + "".join(g(80 + r * math.cos(a) - 14, 80 + r * math.sin(a) - 8, mito(), .2, 0) for r, k in ((36, 7), (55, 11)) for a in [2 * math.pi * i / k + r for i in range(k)])


BODYP = "M60 48Q92 50 96 78L102 128Q96 136 90 128L84 92V214Q84 222 74 222Q66 222 66 214V148H54V214Q54 222 46 222Q36 222 36 214V92L30 128Q24 136 18 128L24 78Q28 50 60 48Z"


def body_mito():
    s = f'<circle cx="60" cy="24" r="23" fill="#6E7F99" {W}/><path d="{BODYP}" fill="#6E7F99" {W}/>'
    return s + "".join(g(x - 8, y - 5, f'<rect width="17" height="10" rx="5" fill="{O}" stroke="#fff" stroke-width="1.2"/>') for x, y in ((52, 16), (68, 26), (54, 34), (46, 62), (64, 58), (78, 66), (54, 78), (70, 84), (46, 96), (62, 104), (76, 104), (30, 88), (92, 88), (26, 112), (95, 112), (45, 124), (74, 126), (45, 148), (75, 150), (45, 172), (75, 176), (45, 198), (75, 202), (60, 132)))


def lung(c, c2):
    l = f'<path d="M44 24Q34 22 24 42Q8 72 8 98Q10 110 26 104Q46 98 48 88V34Z" fill="{c}" {W}/><path d="M40 46Q32 60 22 82M38 62L30 84" stroke="{c2}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return line("M60 0V26M60 26L48 40M60 26L72 40", c2, 7) + l + f'<g transform="translate(120 0) scale(-1 1)">{l}</g>'


def lung_bad():
    return lung("#8E7F86", "#5E5158") + dead(60, 78, 28)


def jar(c, lively):
    s = f'<rect x="26" y="0" width="68" height="14" rx="5" fill="#C48A52" {W}/><path d="M22 14H98Q114 22 114 40V112Q114 122 104 122H16Q6 122 6 112V40Q6 22 22 14Z" fill="{c}" fill-opacity=".55" {W}/>'
    m = f'<path d="M12 40Q-8 40 -6 22" stroke="#E7A6A6" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M8 48Q4 14 38 14Q56 14 72 36Q76 46 64 48Z" fill="#D7DCE4" {W}/><circle cx="48" cy="16" r="9" fill="#E7A6A6" {W}/><circle cx="73" cy="39" r="3" fill="#E58"/>'
    m += f'<circle cx="60" cy="31" r="3" fill="{INK}"/>' if lively else f'<path d="M56 31H64" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    return s + g(28, 70, m)


def depth():
    s = f'<rect x="0" y="0" width="200" height="190" rx="8" fill="#5FB4E0" {W}/><rect x="0" y="66" width="200" height="66" fill="#2F7FB8"/><path d="M0 132H200V182Q200 190 192 190H8Q0 190 0 182Z" fill="#17456E"/><path d="M0 14Q12 4 25 14T50 14T75 14T100 14T125 14T150 14T175 14T200 14V0H0Z" fill="#DDF1FB"/>'
    s += f'<path d="M0 146H200" stroke="{RD}" stroke-width="5" stroke-dasharray="12 8"/><path d="M182 26V136M172 126L182 140L192 126" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    d = f'<path d="M-34 0L-54 -10L-52 10Z" fill="{Y}" {W}/><path d="M-36 0Q-10 -14 12 -4L10 10Q-14 10 -36 0Z" fill="{INK}" {W}/><circle cx="22" cy="2" r="12" fill="#FFE0C2" {W}/><rect x="20" y="-5" width="15" height="10" rx="3" fill="{B}" stroke="{INK}" stroke-width="2"/><rect x="-22" y="-20" width="30" height="11" rx="5" fill="{Y}" {W}/>'
    return s + g(82, 60, d, 1.1, 28) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="2.5"/>' for x, y, r in ((122, 50, 5), (128, 36, 4), (120, 24, 3)))


def chair(bad=False):
    s = lambda x, y: f'<circle cx="{x}" cy="{y}" r="5" fill="{B}" {W}/>'
    c = "#C48A52"
    if not bad:
        return f'<rect x="14" y="0" width="14" height="124" rx="4" fill="{c}" {W}/><rect x="76" y="66" width="14" height="58" rx="4" fill="{c}" {W}/><rect x="14" y="8" width="14" height="50" fill="#A86F3D"/><rect x="8" y="56" width="90" height="16" rx="5" fill="#D9A05B" {W}/><rect x="24" y="94" width="58" height="9" rx="3" fill="{c}" {W}/>' + s(21, 64) + s(83, 64) + s(21, 98) + s(83, 98)
    return g(10, 2, f'<rect width="14" height="78" rx="4" fill="{c}" {W}/>', 1, -14) + g(6, 84, f'<rect width="92" height="16" rx="5" fill="#D9A05B" {W}/>', 1, 14) + g(92, 58, f'<rect width="14" height="58" rx="4" fill="{c}" {W}/>', 1, 34) + g(4, 108, f'<rect width="58" height="10" rx="3" fill="{c}" {W}/>') + s(48, 22) + s(66, 44) + s(78, 26) + s(56, 66)


def nail():
    n = lambda c, spots: f'<rect x="0" y="0" width="40" height="11" rx="4" fill="{c}" {W}/><path d="M13 11H27V92L20 112L13 92Z" fill="{c}" {W}/>' + spots
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8A4118"/>' for x, y, r in ((17, 26, 3), (23, 40, 4), (17, 58, 3.5), (23, 74, 3), (18, 88, 2.5), (10, 5, 2.5), (30, 6, 3)))
    return n(IRON, '<path d="M17 16V84" stroke="#fff" stroke-width="3" opacity=".7"/>') + line("M54 56H84M74 46L85 56L74 66", "#fff", 5) + g(100, 0, n(RUST, spots))


iron = lambda x, y, k=1: g(x, y, f'<circle r="17" fill="{IRON}" {W}/>' + txt(0, 7, "鉄", 19), k)
irons = "".join(iron(x, y) for x, y in ((20, 22), (62, 46), (106, 20), (150, 46), (194, 22), (236, 46)))
grain = lambda pts, c=RUST: "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.2"/>' for x, y, r in pts)


def rustfall():
    s = grain([(20 + (i * 47) % 220, 6 + (i * 29) % 62, 4 + i % 3) for i in range(20)])
    return s + f'<path d="M4 104Q30 80 70 88Q120 72 168 86Q214 78 252 104Z" fill="{RUST}" {W}/>'


def bif():
    cs = ["#7E2F22", "#B9622E", "#8E97A6", "#7E2F22", "#C98A4B", "#5E2A22", "#B9622E", "#A9B4C4"]
    s = '<clipPath id="r"><path d="M6 34Q18 4 60 8Q104 -2 146 14Q166 40 156 86Q150 108 108 104Q60 112 20 102Q-4 80 6 34Z"/></clipPath><g clip-path="url(#r)">'
    s += "".join(f'<path d="M-6 {i*14-2}Q40 {i*14-12} 82 {i*14}T170 {i*14-4}V{i*14+18}H-6Z" fill="{c}"/>' for i, c in enumerate(cs))
    return s + f'</g><path d="M6 34Q18 4 60 8Q104 -2 146 14Q166 40 156 86Q150 108 108 104Q60 112 20 102Q-4 80 6 34Z" fill="none" {W}/>'


def packet(full=False, sea=False):
    c = "#EAF2FA" if not sea else "#4B9BD0"
    s = f'<path d="M4 6L12 0L20 6L28 0L36 6L44 0L52 6L60 0L68 6L76 0L84 6L92 0L100 6V114L92 120L84 114L76 120L68 114L60 120L52 114L44 120L36 114L28 120L20 114L12 120L4 114Z" fill="{c}" {W}/>'
    if sea:
        s += f'<path d="M4 30Q16 20 28 30T52 30T76 30T100 30" stroke="#fff" stroke-width="4" fill="none"/>'
    return s + ("".join(grain([(18 + i % 6 * 14, 46 + i // 6 * 14, 6)]) for i in range(30)) if full else "".join(iron(x, y, .62) for x, y in ((28, 48), (54, 44), (78, 52), (38, 72), (66, 74), (26, 94), (52, 98), (80, 94))))


def kairo():
    return f'<rect x="0" y="0" width="84" height="112" rx="10" fill="#FFF4E2" {W}/><rect x="8" y="8" width="68" height="96" rx="6" fill="none" stroke="{O}" stroke-width="3"/>' + "".join(iron(x, y, .5) for x, y in ((26, 32), (56, 30), (40, 54), (24, 78), (58, 78))) + g(40, 96, "")


def heads(items, d, y=0):
    return "".join(g(i * d, y, s) for i, s in enumerate(items))


def earth_old():
    s = f'<circle cx="70" cy="70" r="68" fill="#D98A5B" opacity=".45"/><circle cx="70" cy="70" r="54" fill="#3C6E71" {W}/><path d="M30 50Q44 34 62 44Q70 58 54 66Q36 70 30 50Z" fill="#7A5A44"/><path d="M78 78Q98 68 108 84Q104 104 86 104Q74 94 78 78Z" fill="#7A5A44"/>'
    return s + f'<path d="M50 40L46 30M56 40L60 28" stroke="{RD}" stroke-width="3" stroke-linecap="round"/>'


def tap():
    return f'<path d="M0 22H54Q78 22 78 46V56H56V48Q56 44 50 44H0Z" fill="{IRON}" {W}/><path d="M24 22V6M8 5H42" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path d="M24 22V6M8 5H42" stroke="{WATER}" stroke-width="7" stroke-linecap="round"/><path d="M60 60H74V112Q67 120 60 112Z" fill="{B}" {W}/>'


def trash():
    return g(12, -6, o2(), .86) + f'<path d="M6 62H98L90 136H14Z" fill="#6E7F99" {W}/><path d="M30 74L34 124M52 74V124M74 74L70 124" stroke="#C3CBD6" stroke-width="5" stroke-linecap="round"/>'


def mud():
    return f'<rect x="0" y="0" width="150" height="110" rx="8" fill="#6FB8DE" {W}/><path d="M0 40Q38 28 75 40T150 40V102Q150 110 142 110H8Q0 110 0 102Z" fill="#6B4A35"/>' + g(8, 54, anae(), .44) + g(56, 62, anae(), .44) + g(102, 50, anae(), .44) + g(60, 0, o2(), .3)


STAIR = lambda d, c: f'<path d="{d}" fill="{c}" {W}/>'


def wheel(x, y, r):
    s = "".join(f'<path d="M{x+(r-7)*math.cos(a):.1f} {y+(r-7)*math.sin(a):.1f}L{x+(r+7)*math.cos(a):.1f} {y+(r+7)*math.sin(a):.1f}" stroke="#7A4A20" stroke-width="7"/><path d="M{x} {y}L{x+r*math.cos(a):.1f} {y+r*math.sin(a):.1f}" stroke="#A86F3D" stroke-width="4"/>' for a in [i * math.pi / 5 for i in range(10)])
    return f'<circle cx="{x}" cy="{y}" r="{r+9}" fill="#fff" opacity=".9"/>' + s + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#A86F3D" stroke-width="6"/><circle cx="{x}" cy="{y}" r="6" fill="{INK}"/>'


def wfall(h, r):
    w = 92 + 2 * r
    s = f'<path d="M0 14H66V{h+60}H0Z" fill="#6B7A6B" {W}/><path d="M0 {h+50}H{w}V{h+66}H0Z" fill="{WATER}" {W}/><path d="M0 6H66Q80 8 80 24V{h+52}H64V24Q64 20 58 20H0Z" fill="{B}" {W}/>'
    return f"-3 0 {w+6} {h+70}", s + wheel(80 + r, h + 40 - r * .6, r)


def drop(high, block=False):
    """食べ物の電子が、受け取る相手まで落ちる段。深いほど大きい力"""
    n, step = (5, 26) if high else (1, 26)
    H = 60 + n * step
    d = f"M0 40H40" + "".join(f"V{40+(i+1)*step}H{40+(i+1)*30}" for i in range(n)) + f"H{40+n*30+46}V{H}H0Z"
    s = f'<path d="{d}" fill="#53637C" {W}/>' + elec(20, 26)
    s += "".join(elec(40 + (i + .55) * 30, 40 + (i + 1) * step - 13, .8) for i in range(n - (1 if block else 0)))
    x = 40 + n * 30
    s += g(x + 2, 40 + n * step - 48, o2(), .5) if high else g(x, 40 + n * step - 40, anae(), .42)
    if block:
        s += g(x - 6, 40 + n * step - 52, f'<rect x="-7" y="0" width="14" height="52" rx="4" fill="{RD}" {W}/>' ) + g(x - 26, 40 + (n - 1) * step - 13, f'<path d="M-9 -9L9 9M9 -9L-9 9" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M-9 -9L9 9M9 -9L-9 9" stroke="{RD}" stroke-width="5.500" stroke-linecap="round"/>')
    return f"-3 8 {x+58} {H-4}", s


bat = lambda c=Y, e=False: f'<rect x="7" y="0" width="12" height="7" rx="2" fill="#fff"/><rect x="1" y="5" width="24" height="42" rx="5" fill="{"#53637C" if e else c}" {W}/>' + (f'<rect x="4" y="38" width="18" height="6" fill="{RD}"/>' if e else f'<path d="M14 12L6 28H12L10 40L20 23H14Z" fill="{INK}"/>')
bats = lambda n, per: (f"-3 -3 {per*30+4} {math.ceil(n/per)*54+2}", "".join(g(i % per * 30, i // per * 54, bat()) for i in range(n)))


def memb(n):
    s = f'<rect x="0" y="62" width="330" height="40" fill="#D97A1E" {W}/><path d="M0 72H330M0 92H330" stroke="#FFD9A0" stroke-width="4" stroke-dasharray="3 7" stroke-linecap="round"/>'
    for x, c in ((30, GN), (96, "#7FA8E8"), (162, PU)):
        s += f'<rect x="{x-20}" y="50" width="40" height="64" rx="14" fill="{c}" {W}/>'
    r = 24 if n == 4 else 0
    s += f'<rect x="256" y="52" width="36" height="50" rx="8" fill="{Y}" {W}/><rect x="268" y="98" width="12" height="26" fill="#C98A1E"/>' + g(274, 140, "".join(f'<ellipse cx="0" cy="-15" rx="11" ry="15" fill="{(Y, "#F0A93C")[i%2]}" stroke="#fff" stroke-width="2" transform="rotate({i*60+r})"/>' for i in range(6)))
    if n >= 2:
        s += elec(30, 74, .9) + elec(96, 82, .9) + elec(162, 92, .9) + line("M44 76L80 80M110 84L146 90", "#fff", 3) + g(192, 104, o2(), .46)
    H = lambda x, y: f'<circle cx="{x}" cy="{y}" r="8.500" fill="#fff" stroke="{INK}" stroke-width="2"/>' + txt(x, y + 4, "H", 11)
    if n >= 3:
        s += "".join(line(f"M{x} 46V30M{x-6} 36L{x} 29L{x+6} 36", "#fff", 3) for x in (30, 96, 162)) + "".join(H(x, y) for x, y in ((14, 14), (46, 18), (78, 10), (112, 18), (146, 12), (180, 18), (212, 10), (244, 16)))
    if n == 4:
        s += H(274, 20) + H(300, 12) + line("M274 32V46M267 40L274 47L281 40", "#fff", 3) + line("M242 124A36 36 0 0 0 246 168M238 158L247 169L254 157", Y, 5) + g(306, 132, bat(), .8)
    return f"-3 -2 336 180", s


def motor():
    s = f'<rect x="0" y="30" width="150" height="34" fill="#D97A1E" {W}/><path d="M0 39H150M0 55H150" stroke="#FFD9A0" stroke-width="4" stroke-dasharray="3 7" stroke-linecap="round"/><rect x="50" y="18" width="50" height="58" rx="10" fill="#F0A93C" {W}/><path d="M62 22V72M75 22V72M88 22V72" stroke="#C98A1E" stroke-width="3"/><rect x="68" y="72" width="14" height="36" fill="#C98A1E" {W}/>'
    s += g(75, 134, "".join(f'<ellipse cx="0" cy="-22" rx="16" ry="21" fill="{(Y, "#F0A93C")[i%2]}" {W} transform="rotate({i*60})"/>' for i in range(6)) + f'<circle r="9" fill="{INK}"/>')
    return s + line("M22 108A60 60 0 0 0 30 168M18 156L31 170L38 153", B, 6) + line("M128 160A60 60 0 0 0 120 100M132 112L119 98L112 115", B, 6)


def drop_w(x, y, c, k=1):
    return g(x, y, f'<path d="M0 -20Q17 4 0 14Q-17 4 0 -20Z" fill="{c}" {W}/>', k)


def h2o2():
    return f'<path d="M20 0H50V16L64 34V104Q64 112 56 112H14Q6 112 6 104V34L20 16Z" fill="#fff" {W}/><path d="M8 52H62V103Q62 110 55 110H15Q8 110 8 103Z" fill="#BFE3F5"/><rect x="18" y="-6" width="34" height="14" rx="4" fill="{RD}" {W}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x, y, r in ((22, 90, 5), (40, 78, 4), (50, 96, 6), (30, 66, 3)))


def bubble(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EAF7FF" stroke="#8CC4E4" stroke-width="2"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.3:.1f}" r="{r*.25:.1f}" fill="#fff"/>'


def wound():
    s = f'<path d="M0 60H92Q134 62 134 90Q134 118 92 120H0Z" fill="#FFE0C2" {W}/><path d="M100 72Q122 76 122 90Q112 96 100 94Z" fill="#fff" opacity=".8"/><path d="M34 74Q50 66 68 74" stroke="{RD}" stroke-width="7" stroke-linecap="round" fill="none"/>'
    return s + "".join(bubble(x, y, r) for x, y, r in ((36, 62, 10), (54, 56, 13), (70, 62, 9), (44, 40, 8), (62, 32, 6), (52, 20, 5), (74, 44, 5), (32, 26, 4)))


def enzyme():
    s = f'<path d="M60 60L112 26A62 62 0 1 0 112 94Z" fill="{Y}" {W}/><circle cx="56" cy="28" r="6" fill="{INK}"/>'
    return s + g(112, 60, h2o2(), .24) + bubble(-14, 40, 7) + bubble(-26, 58, 5) + drop_w(-16, 84, B, .7)


def para():
    return line("M30 74Q14 96 24 122M58 74Q74 98 60 124", "#D8C0E8", 5) + f'<path d="M44 0Q82 14 80 48Q76 82 44 86Q12 82 8 48Q6 14 44 0Z" fill="#D8C0E8" {W}/><circle cx="30" cy="34" r="12" fill="#fff" {W}/><circle cx="58" cy="34" r="12" fill="#fff" {W}/><circle cx="31" cy="35" r="5" fill="{INK}"/><circle cx="57" cy="35" r="5" fill="{INK}"/>' + smile(44, 60, 8, 6)


def leafcell():
    s = f'<rect x="0" y="0" width="160" height="120" rx="22" fill="#4E9A5B" {W}/><rect x="9" y="9" width="142" height="102" rx="16" fill="#D8F0D2"/>'
    ch = f'<ellipse cx="0" cy="0" rx="24" ry="14" fill="#3FBF8A" {W}/><path d="M-13 0H13M-9 -6H9M-9 6H9" stroke="#1F7F55" stroke-width="3" stroke-linecap="round"/>'
    return s + "".join(g(x, y, ch, 1, a) for x, y, a in ((42, 34, -12), (112, 32, 10), (76, 62, 0), (38, 88, 14), (118, 88, -10)))


one = lambda s, vb: (vb, s)
os_.FIG.clear()
os_.FIG.update({
    "o2": one(o2(), "-4 14 108 76"), "o2_work": one(o2(True), "2 4 104 86"), "o2x5": ("-4 14 500 76", heads([o2()] * 5, 98)), "o2_trash": one(trash(), "4 0 96 140"),
    "ros": one(ros(), "0 0 120 120"), "elec": one(elec(14, 14), "0 0 28 28"),
    "cyano": one(cyano(), "-2 0 200 56"), "cyano_sea": one(cyano_sea(), "-2 2 184 112"),
    "anae": one(anae(), "2 8 96 84"), "anae_dead": one(anae(True), "2 8 96 84"), "anae5": ("0 8 496 84", heads([anae()] * 5, 99)),
    "ten8": ("0 8 496 184", "".join(g(i % 5 * 99, i // 5 * 98, anae(i >= 2)) for i in range(10))),
    "bact": one(bact(), "2 8 160 68"), "mito": one(mito(), "0 0 140 82"), "mito_gone": one(mito(gone=True), "0 -2 140 86"), "mito4": ("0 0 1300 82", heads([mito()] * 4, 386)),
    "split": one(split(), "0 0 156 82"), "ring": one(ring(), "-4 -4 108 108"),
    "arch": one(arch(), "0 -6 134 140"), "arch_hug": one(arch(hug=True), "0 -6 264 140"), "cell_in": one(cell_in(), "0 0 160 160"), "cell_many": one(cell_in(18), "0 0 160 160"),
    "body_mito": one(body_mito(), "14 -2 92 228"), "lung_bad": one(lung_bad(), "2 -6 116 118"),
    "jar_o2": one(jar("#FF9C9C", True), "2 -4 116 130"), "jar_air": one(jar("#CFE6F2", False), "2 -4 116 130"), "depth": one(depth(), "-3 -3 206 196"),
    "chair": one(chair(), "4 -4 100 132"), "chair_bad": one(chair(True), "-6 -6 124 132"), "nail": one(nail(), "-3 -3 146 118"),
    "irons": one(irons, "0 0 256 68"), "rustfall": one(rustfall(), "0 -2 256 110"), "bif": one(bif(), "-4 0 168 112"),
    "packet": one(packet(), "0 -4 104 128"), "packet_full": one(packet(True), "0 -4 104 128"), "sea_packet": one(packet(sea=True), "0 -4 104 128"), "sea_packet_full": one(packet(True, True), "0 -4 104 128"),
    "kairo": one(kairo(), "-3 -3 90 118"), "earth_old": one(earth_old(), "0 0 140 140"), "tap": one(tap(), "-4 -4 88 126"), "mud": one(mud(), "-3 -3 156 116"),
    "wheel_low": wfall(48, 34), "wheel_high": wfall(120, 40), "drop_low": drop(False), "drop_high": drop(True), "drop_block": drop(True, True),
    "bat2": bats(2, 2), "bat30": bats(30, 10), "bat_empty": one(bat(e=True), "-2 -2 30 52"),
    **{f"memb{n}": memb(n) for n in (1, 2, 3, 4)}, "motor": one(motor(), "-3 14 156 168"),
    "h2o2": one(h2o2(), "2 -10 66 126"), "water_o2": ("-4 0 116 100", drop_w(24, 46, B, 1.6) + g(48, 14, o2(), .62)), "wound": one(wound(), "-3 12 140 112"), "enzyme": one(enzyme(), "-34 -4 168 128"),
    "para": one(para(), "4 -4 80 134"), "leafcell": one(leafcell(), "-3 -3 166 126"),
})
if __name__ == "__main__":
    os_.main()
