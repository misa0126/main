"""赤ちゃんの記憶の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_akachan_kioku_figs.py scripts/naze_akachan_kioku_scenes.txt <作業フォルダ>
色: 黄=記憶・思い出の家、緑=新しい神経・新しい道、薄赤=忘れる、水色=覚えている。部品と書き出しは naze_osu_figs.py を使う"""
import importlib.util, math
from pathlib import Path

spec = importlib.util.spec_from_file_location("giyaku_figs", Path(__file__).with_name("naze_giyaku_figs.py"))
gi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gi)
os_ = gi.os_
B, O, RD, Y, GN, GY, INK, W, g, txt, line = gi.B, gi.O, gi.RD, gi.Y, gi.GN, gi.GY, gi.INK, gi.W, gi.g, gi.txt, gi.line
SK, BRAIN = gi.SK, gi.BRAIN
BOLT = f'<path d="M20 0L2 30H16L10 56L36 20H21L30 0Z" fill="{Y}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
CROSS = lambda x, y, k=1: g(x, y, f'<path d="M-20 -20L20 20M20 -20L-20 20" stroke="#fff" stroke-width="20" stroke-linecap="round"/><path d="M-20 -20L20 20M20 -20L-20 20" stroke="{RD}" stroke-width="12" stroke-linecap="round"/>', k)


# ---- 神経 ----
def nerve(c, r=15):
    arms = "".join(f'<path d="M0 0L{r*2.1*math.cos(a):.1f} {r*2.1*math.sin(a):.1f}" stroke="{c}" stroke-width="{r*.42:.1f}" stroke-linecap="round"/>' for a in [math.radians(d) for d in (20, 92, 165, 235, 305)])
    back = arms.replace(f'stroke="{c}"', 'stroke="#fff"').replace(f'stroke-width="{r*.42:.1f}"', f'stroke-width="{r*.42+5:.1f}"')
    return back + f'<circle r="{r}" fill="{c}" {W}/>' + arms + f'<circle r="{r*.42}" fill="#fff" opacity=".75"/>'


OLD = [(50, 60), (150, 40), (255, 62), (360, 42), (460, 66), (60, 170), (160, 150), (262, 172), (365, 150), (465, 175), (110, 262), (215, 268), (320, 262), (420, 270)]
MEM = [0, 6, 7, 3, 9]                     # 思い出のつながり
GREY = [(0, 1), (1, 2), (2, 3), (3, 4), (5, 6), (6, 10), (7, 11), (8, 9), (8, 12), (9, 13), (1, 6), (2, 7), (4, 9), (10, 11), (12, 13)]
NEW = [(105, 105), (208, 108), (312, 110), (412, 110), (110, 210), (268, 225), (370, 212), (205, 15)]


def net(lit=False, new=0, tag=False, broken=False):
    s = "".join(f'<path d="M{OLD[a][0]} {OLD[a][1]}L{OLD[b][0]} {OLD[b][1]}" stroke="#8D97A8" stroke-width="4"/>' for a, b in GREY)
    if lit:
        pairs = list(zip(MEM, MEM[1:]))
        for i, (a, b) in enumerate(pairs):
            if broken and i in (1, 2):
                continue
            s += line(f"M{OLD[a][0]} {OLD[a][1]}L{OLD[b][0]} {OLD[b][1]}", Y, 11)
    if new > 1:
        for (x, y) in NEW[:new]:
            near = sorted(OLD, key=lambda p: math.dist(p, (x, y)))[:3]
            s += "".join(line(f"M{x} {y}L{p[0]} {p[1]}", GN, 6) for p in near)
    for i, (x, y) in enumerate(OLD):
        hot = (lit or tag) and i in MEM
        s += g(x, y, nerve(Y if hot else GY, 19 if hot else 15))
        if tag and hot:
            s += g(x + 8, y - 48, f'<path d="M0 34V0H26L18 9L26 18H3" fill="{B}" {W}/>')
    return s + "".join(g(x, y, nerve(GN, 16)) for x, y in NEW[:abs(new)])


NETVB = "0 -22 515 325"


def group(n, per):
    return (f"-40 -40 {per*78+4} {math.ceil(n/per)*78+4}", "".join(g(i % per * 78, i // per * 78, nerve(GN, 17)) for i in range(n)))


# ---- 町 ----
def house(c, lit=True, k=1):
    f = "#FFF3B8" if lit else "#59606E"
    return g(0, 0, f'<path d="M8 44L50 8L92 44V102H8Z" fill="{c}" {W}/><path d="M0 48L50 4L100 48" stroke="{"#C9732E" if lit else "#3E4450"}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="40" y="66" width="22" height="36" fill="#7A4A20"/><rect x="16" y="56" width="18" height="18" fill="{f}" stroke="#fff" stroke-width="2"/><rect x="68" y="56" width="18" height="18" fill="{f}" stroke="#fff" stroke-width="2"/>', k)


def shop():
    return f'<rect x="6" y="30" width="96" height="66" fill="#F6E7CC" {W}/><path d="M0 14H108L102 42H6Z" fill="{O}" {W}/><path d="M22 14L20 42M54 14V42M86 14L88 42" stroke="#fff" stroke-width="7"/><rect x="60" y="54" width="28" height="42" fill="#7A4A20"/><ellipse cx="32" cy="66" rx="19" ry="12" fill="#D9A05B" {W}/><path d="M24 62l4 8M33 60l4 9" stroke="#8A5A28" stroke-width="3"/>'


def road(d, c="#7C8696", w=26):
    return f'<path d="{d}" stroke="#EEF1F5" stroke-width="{w+7}" fill="none" stroke-linejoin="round"/><path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linejoin="round"/>'


def town(route=False, new=0, broken=False, glow=False):
    """パン屋 → 角 → 橋 → 思い出の家"""
    s = f'<rect width="1000" height="440" rx="26" fill="#2E4038" {W}/><path d="M560 2Q520 110 580 210Q640 320 590 438H680Q730 320 670 210Q610 110 650 2Z" fill="#4A93C9"/>'
    s += road("M60 330H300V170H860") + road("M300 330H480V438") + road("M300 170V20") + road("M860 170V400")
    if broken:   # 角から橋への道が消え、別の道ができる
        s += f'<path d="M318 170H560" stroke="#2E4038" stroke-width="36"/>'
    s += f'<path d="M548 150H690M548 190H690" stroke="#E9D5B0" stroke-width="9" stroke-linecap="round"/>'
    if route:
        s += line("M170 330H300V170H820", Y, 13)
        s += f'<path d="M812 146L846 170L812 194Z" fill="{Y}" {W}/>'
    if new:
        for d in ("M300 250H470V60H520", "M130 330V120H300", "M480 330H540V250H470", "M760 170V60H930", "M760 170V320H860")[:new]:
            s += road(d, "#3FA85B", 22)
    if broken:
        s += line("M170 330H300V250H430", Y, 11) + CROSS(520, 170, 1.1)
    if glow:
        s += f'<circle cx="862" cy="96" r="92" fill="{Y}" opacity=".32"/><circle cx="862" cy="96" r="66" fill="{Y}" opacity=".4"/>'
    s += g(74, 222, shop(), .95) + g(810, 40, house("#FFF6DA", True), 1.05)
    lab = lambda x, y, t: f'<text x="{x}" y="{y}" font-family="Noto Sans CJK JP" font-weight="900" font-size="38" text-anchor="middle" fill="#fff" stroke="{INK}" stroke-width="9" paint-order="stroke" stroke-linejoin="round">{t}</text>'
    return s + lab(126, 394, "パン屋") + lab(620, 252 if not new else 262, "橋") + lab(858, 236, "思い出の家")


TVB = "-3 -3 1006 446"


def street(w, gone):
    s = f'<rect width="230" height="150" rx="14" fill="#2E4038" {W}/>' + road("M0 75H230", w=w)
    s += line("M20 75H205", Y, max(5, w * .3))
    if gone:
        s += f'<rect x="80" y="{75-w}" width="72" height="{w*2}" fill="#3FA85B"/>' + CROSS(116, 75, .9)
    else:
        s += f'<path d="M116 0V{75-w/2-3}M116 {75+w/2+3}V150" stroke="#3FA85B" stroke-width="20"/>'
    return s


def tagged(tag):
    s = house("#FFF6DA", tag)
    if tag:
        return s + g(30, 98, f'<rect x="-14" y="8" width="70" height="34" rx="5" fill="{Y}" {W}/>' + txt(21, 33, "ケーキ", 20))
    return s + g(30, 98, f'<rect x="-14" y="8" width="70" height="34" rx="5" fill="#8D97A8" {W}/>')


# ---- 頭と海馬 ----
HIPPO = lambda c, w=10: line("M48 56Q62 46 72 56Q78 66 66 70", c, w)


def head(c=Y, cut=False, move=False, cake=False):
    s = f'<path d="M34 150V122Q6 104 8 60Q12 4 72 4Q130 6 130 60L144 86Q144 93 132 93V112Q132 124 118 124H104V150Z" fill="#6E7F99" {W}/>' + g(18, 16, BRAIN, .92)
    if cut:
        return s + f'<path d="M48 60Q62 50 72 60Q78 70 66 74" stroke="#2B2B33" stroke-width="13" fill="none" stroke-linecap="round" stroke-dasharray="1 0"/><path d="M48 60Q62 50 72 60Q78 70 66 74" stroke="#fff" stroke-width="2.5" fill="none" stroke-dasharray="5 5"/>'
    s += g(0, 4, HIPPO(c))
    if move:
        for x, y in ((30, 38), (62, 24), (100, 34)):
            s += f'<path d="M62 54L{x} {y}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M62 54L{x} {y}" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="8" fill="{Y}" {W}/>'
        s += g(0, 4, HIPPO(c))
    return s


# ---- ネズミ ----
def mouse(c="#C9CED8", stiff=False, sad=False):
    """右を向いたネズミ(100×64)。stiff=体を固くしている"""
    s = f'<path d="M12 48Q-14 52 -10 26" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M12 48Q-14 52 -10 26" stroke="#F0A8A8" stroke-width="4" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M8 58Q2 16 44 16Q62 14 74 24Q92 32 98 46Q98 54 86 58Z" fill="{c}" {W}/><circle cx="60" cy="16" r="14" fill="{c}" {W}/><circle cx="60" cy="16" r="7.5" fill="#F0A8A8"/><circle cx="97" cy="46" r="4.5" fill="#E07A7A"/>'
    s += f'<circle cx="80" cy="36" r="{5 if stiff else 4}" fill="{INK}"/><circle cx="81.5" cy="34.5" r="1.5" fill="#fff"/><path d="M26 59h14M62 59h14" stroke="#F0A8A8" stroke-width="6" stroke-linecap="round"/>'
    if stiff:
        s += "".join(f'<path d="M{x} {y}q5 -5 0 -10q-5 -5 0 -10" stroke="{B}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ((14, 10), (30, 4), (92, 22)))
    return s


def cage(inner, c="#D9DEE8"):
    return f'<rect x="0" y="0" width="190" height="118" rx="8" fill="#39424F" {W}/>' + inner + "".join(f'<path d="M{x} 106V116" stroke="{c}" stroke-width="4"/>' for x in range(12, 190, 12)) + f'<path d="M4 106H186" stroke="{c}" stroke-width="4"/>'


box_shock = cage(g(48, 44, mouse(), .95) + g(8, 40, BOLT, .9) + g(148, 34, BOLT, .9))
box_freeze = cage(g(44, 42, mouse(stiff=True), 1))
box_free = cage(g(84, 44, mouse(), .92) + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#AEB7C4"/>' for x, y in ((22, 94), (40, 88), (58, 94))))
box_shock3 = cage(g(48, 44, mouse(), .95) + g(6, 40, BOLT, .9) + g(150, 34, BOLT, .9) + g(74, 2, BOLT, .75))


def wheel():
    s = f'<path d="M100 104L58 196H142Z" fill="none" stroke="#fff" stroke-width="15" stroke-linejoin="round"/><path d="M100 104L58 196H142Z" fill="none" stroke="#8E97A6" stroke-width="9" stroke-linejoin="round"/><circle cx="100" cy="100" r="88" fill="#39424F" stroke="#fff" stroke-width="16"/><circle cx="100" cy="100" r="88" fill="none" stroke="{O}" stroke-width="10"/>'
    s += "".join(f'<path d="M100 100L{100+84*math.cos(a):.0f} {100+84*math.sin(a):.0f}" stroke="#8E97A6" stroke-width="3"/>' for a in [i * math.pi / 4 + .2 for i in range(8)])
    return s + g(48, 112, mouse(), 1.05)


def mouse_light():
    return f'<path d="M66 0H92L112 66H46Z" fill="{B}" opacity=".45"/><rect x="64" y="-24" width="30" height="28" rx="4" fill="#E9EDF3" {W}/>' + g(14, 50, mouse(), 1) + f'<circle cx="79" cy="70" r="11" fill="{Y}" {W}/>'


def guinea(pill=False):
    s = f'<path d="M6 66Q0 14 58 12Q96 10 116 24Q140 34 142 54Q142 66 128 70H18Q8 72 6 66Z" fill="#F4EDE2" {W}/><path d="M7 62Q2 16 52 13Q62 40 40 70H18Q8 70 7 62Z" fill="#8A5A3A"/><path d="M96 14Q88 40 104 60Q124 44 118 25Q108 16 96 14Z" fill="{O}"/><path d="M96 20Q84 6 80 20Q80 34 96 32Z" fill="#6B4430" {W}/><circle cx="121" cy="42" r="4.6" fill="{INK}"/><circle cx="122.5" cy="40.5" r="1.5" fill="#fff"/><circle cx="141" cy="54" r="4" fill="#E07A7A"/><path d="M34 73h16M100 73h16" stroke="#F0A8A8" stroke-width="7" stroke-linecap="round"/>'
    return s


def room(light_on=False, rat=None, bolt=False):
    s = f'<rect x="0" y="0" width="100" height="110" fill="#F1E8D2" {W}/><rect x="100" y="0" width="100" height="110" fill="#20242C" {W}/><path d="M100 110V46Q100 34 100 34" stroke="#fff" stroke-width="3"/><rect x="92" y="44" width="16" height="66" fill="#20242C"/>'
    if rat == "in":
        s += g(116, 58, mouse("#E9EDF3"), .75)
    if rat == "out":
        s += g(12, 58, mouse("#E9EDF3"), .75)
    if rat == "go":
        s += g(62, 58, mouse("#E9EDF3"), .75)
    if bolt:
        s += g(140, 2, BOLT, .85)
    return s


# ---- モビールと赤ちゃん ----
def crib(ribbon=True, kick=False):
    t = -13 if kick else 0
    s = f'<path d="M30 172V20Q30 6 46 6H150" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M30 172V20Q30 6 46 6H150" stroke="#B9783F" stroke-width="7" fill="none" stroke-linecap="round"/>'
    toys = "".join(f'<path d="M{x} 0V{l}" stroke="#fff" stroke-width="2.5"/>' + g(x, l + 13, shape) for x, l, shape in (
        (-46, 34, f'<circle r="14" fill="{RD}" {W}/>'), (0, 46, f'<path d="M0 -16L5 -5L16 -4L8 4L10 16L0 9L-10 16L-8 4L-16 -4L-5 -5Z" fill="{Y}" {W}/>'), (46, 34, f'<rect x="-13" y="-13" width="26" height="26" rx="4" fill="{B}" {W}/>')))
    s += g(150, 8, f'<g transform="rotate({t})"><path d="M-50 0H50" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M-50 0H50" stroke="#B9783F" stroke-width="5" stroke-linecap="round"/>{toys}</g>')
    if kick:
        s += f'<path d="M80 60q-10 -14 2 -26M222 60q12 -14 0 -28" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'
    # 赤ちゃん(あお向け。頭は左、足は右)
    s += f'<rect x="12" y="160" width="270" height="24" rx="8" fill="#DCE6F2" {W}/>'
    foot = "M168 140Q200 132 206 104" if kick else "M168 146Q200 150 222 146"
    fx, fy = (207, 98) if kick else (228, 145)
    s += line("M166 150Q196 156 218 152", SK, 15) + line(foot, SK, 15)
    if ribbon:
        s += line(f"M{fx} {fy}Q{fx+30} 70 {206 if not kick else 200} {10 if not kick else -2}", "#F28BB4", 4)
        s += f'<circle cx="{fx}" cy="{fy}" r="9" fill="#F28BB4" {W}/>'
    s += f'<path d="M92 158Q88 122 128 122Q170 122 176 150Q176 160 166 160H98Z" fill="#9FD8B4" {W}/>' + line("M118 132Q128 112 142 108", SK, 12)
    s += f'<circle cx="74" cy="132" r="29" fill="{SK}" {W}/><path d="M50 116Q58 104 70 104" stroke="#8A5A3A" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="78" cy="122" r="3.2" fill="{INK}"/><circle cx="92" cy="128" r="3.2" fill="{INK}"/><path d="M76 138Q83 145 90 140" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return s


# ---- 縮む機械・アルバム ----
def machine():
    s = f'<rect x="10" y="20" width="170" height="112" rx="12" fill="#7B6BC9" {W}/><path d="M36 20L22 -6H92L78 20Z" fill="#5A4CA6" {W}/><rect x="116" y="82" width="46" height="38" rx="5" fill="{INK}" {W}/><circle cx="52" cy="54" r="11" fill="{RD}" {W}/><circle cx="84" cy="54" r="11" fill="{Y}" {W}/><circle cx="116" cy="54" r="11" fill="{GN}" {W}/>'
    return s + line("M180 60H204V36", "#C3CBD6", 7) + f'<circle cx="204" cy="32" r="9" fill="{RD}" {W}/><path d="M28 100h60M28 114h44" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".6"/>'


PHOTO = lambda x, y, c, r=0: g(x, y, f'<rect x="-27" y="-21" width="54" height="42" fill="#fff" stroke="#B8C2D0" stroke-width="2"/><rect x="-22" y="-16" width="44" height="32" fill="{c}"/><circle cx="0" cy="-3" r="7" fill="{SK}"/><path d="M-13 16Q-11 5 0 5Q11 5 13 16Z" fill="#fff"/>', 1, r)


def album(mode="full"):
    s = f'<path d="M0 12Q60 -4 118 12V150Q60 134 0 150Z" fill="#8A3F3F" {W}/><path d="M118 12Q176 -4 236 12V150Q176 134 118 150Z" fill="#8A3F3F" {W}/>'
    l = f'<path d="M8 14Q62 0 116 16V142Q62 126 8 142Z" fill="#FFFDF5"/>'
    if mode == "torn":
        l = f'<path d="M116 16V142Q104 137 96 135L102 118L88 104L98 88L84 70L97 54L86 36L96 12Z" fill="#FFFDF5"/>' + g(28, 60, f'<path d="M-14 -34L22 -26L12 -8L24 6L10 20L18 38L-24 30Z" fill="#FFFDF5" stroke="#B8C2D0" stroke-width="2"/>', 1, -16)
    r = f'<path d="M120 16Q176 0 228 14V142Q176 126 120 142Z" fill="#FFFDF5"/>'
    s += l + r + PHOTO(152, 44, B, -4) + PHOTO(196, 92, O, 5)
    if mode == "full":
        s += PHOTO(38, 46, GN, 4) + PHOTO(82, 92, Y, -5)
    return s


PERSON = lambda c: f'<circle cx="16" cy="11" r="10" fill="{c}" {W}/><path d="M0 52Q0 24 16 24Q32 24 32 52Z" fill="{c}" {W}/>'
one = lambda s, vb: (vb, s)
os_.FIG.clear()
os_.FIG.update({
    "net": one(net(), NETVB), "net_mem": one(net(True), NETVB), "net_new": one(net(True, -8), NETVB), "net_new2": one(net(True, 8, broken=True), NETVB),
    "net_tag": one(net(tag=True), NETVB), "nerve1": one(nerve(Y, 30), "-72 -72 144 144"), "nerve_new": one(nerve(GN, 30), "-72 -72 144 144"),
    "many": group(12, 4), "few": group(2, 2), "none": (f"-72 -72 144 144", nerve(GN, 30) + CROSS(0, 0, 2)),
    "town": one(town(), TVB), "town_route": one(town(True), TVB), "town_new": one(town(new=5), TVB), "town_lost": one(town(new=5, broken=True), TVB), "town_house": one(town(new=5, broken=True, glow=True), TVB),
    "street_thin": one(street(16, True), "-3 -3 236 156"), "street_thick": one(street(58, False), "-3 -3 236 156"),
    "house_tag": one(tagged(True), "-8 -4 116 148"), "house_no": one(tagged(False), "-8 -4 116 148"),
    "head": one(head(), "4 0 144 154"), "head_cut": one(head(cut=True), "4 0 144 154"), "head_move": one(head(move=True), "4 0 144 154"),
    "mouse": one(mouse(), "-20 -2 126 68"), "box_shock": one(box_shock, "-3 -3 196 124"), "box_shock3": one(box_shock3, "-3 -3 196 124"),
    "box_freeze": one(box_freeze, "-3 -3 196 124"), "box_free": one(box_free, "-3 -3 196 124"),
    "wheel": one(wheel(), "2 2 196 204"), "mouse_light": one(mouse_light(), "-8 -28 130 146"), "guinea": one(guinea(), "0 4 150 78"),
    "guinea_pill": one(guinea() + g(150, 6, gi.fake(), .6), "0 4 212 78"),
    "room_shock": one(room(rat="in", bolt=True), "-3 -3 206 116"), "room_go": one(room(rat="go"), "-3 -3 206 116"), "room_see": one(room(rat="out"), "-3 -3 206 116"), "bolt": one(BOLT, "-1 -2 40 60"),
    "crib": one(crib(), "0 -16 292 206"), "crib_kick": one(crib(True, True), "0 -16 292 206"), "crib_no": one(crib(False), "0 -16 292 206"), "crib_no_kick": one(crib(False, True), "0 -16 292 206"),
    "machine": one(machine(), "4 -10 214 146"), "album": one(album(), "-4 -2 244 156"), "album_torn": one(album("torn"), "-4 -2 244 156"), "album_blank": one(album("blank"), "-4 -2 244 156"),
    "mud": ("-2 -2 244 146", f'<path d="M10 96Q60 74 120 88Q180 74 230 96V130H10Z" fill="#E9D5A8" {W}/><path d="M0 104H240V138H0Z" fill="#B9783F" {W}/><circle cx="92" cy="66" r="31" fill="#8A5A3A" {W}/><path d="M74 52Q82 42 94 42" stroke="#C79A72" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M146 44H204L196 96H154Z" fill="{B}" {W}/><path d="M150 44Q175 6 200 44" stroke="#fff" stroke-width="9" fill="none"/><path d="M150 44Q175 6 200 44" stroke="{RD}" stroke-width="5" fill="none"/>'),
})
os_.FIG["people46"] = ("-3 -3 484 280", "".join(g(i % 12 * 40, i // 12 * 70, PERSON(Y if i < 9 else GY)) for i in range(46)))
if __name__ == "__main__":
    os_.main()
