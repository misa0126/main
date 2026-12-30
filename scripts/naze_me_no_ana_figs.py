"""盲点(目の穴)の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_me_no_ana_figs.py scripts/naze_me_no_ana_scenes.txt <作業フォルダ>
色: 黄=脳がかいた絵・答え、薄赤=穴・見えない・病気、水色=目から届く知らせ・見えている。
部品は naze_myouji_figs.py(人)と naze_osu_figs.py(書き出し)を使う"""
import importlib.util, math, random
from pathlib import Path

spec = importlib.util.spec_from_file_location("naze_myouji_figs", Path(__file__).with_name("naze_myouji_figs.py"))
my = importlib.util.module_from_spec(spec)
spec.loader.exec_module(my)
os_, P, L, CI, g, one, T, R = my.os_, my.P, my.L, my.CI, my.g, my.one, my.T, my.R
B, RD, Y, GN, PU, GY, INK, SKIN = my.B, my.RD, my.Y, my.GN, my.PU, my.GY, my.INK, my.SKIN
CROSS = my.mj.pk.CROSS
W = 'stroke="#fff" stroke-width="3" stroke-linejoin="round"'
PINK, NAVY, NERVE = "#F4A6B7", "#22344F", "#FFC857"
E = lambda x, y, rx, ry, c, extra=W: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
FLIP = lambda s, w: f'<g transform="translate({w} 0) scale(-1 1)">{s}</g>'
N = [0]


def clip(shape, s):
    N[0] += 1
    return f'<clipPath id="c{N[0]}">{shape}</clipPath><g clip-path="url(#c{N[0]})">{s}</g>'


# ---- 実験の画面(横60%×縦36%。位置=48.5,24 に置くと、十字は画面の横23%、丸は63%になる) ----
def test(line=False, dot=True, joined=False):
    s = R(0, 0, 1152, 389, NAVY, 0, "")
    s += L("M86 165V225M56 195H116", "#fff", 11)
    if line:
        s += L("M560 195H807M901 195H1130" if not joined else "M560 195H1130", "#fff", 13)
    if dot:
        s += CI(854, 195, 47, "#F23B3B", "")
    return ("0 0 1152 389", s)


# ---- 目で見た景色 ----
def land():
    s = R(0, 0, 200, 130, "#8FD0F5", 0, "") + CI(38, 26, 13, "#FFE27A", "") + E(120, 24, 20, 7, "#fff", "") + E(134, 19, 13, 7, "#fff", "")
    s += P("M-5 84L46 38L84 78L118 46L170 88V96H-5Z", "#7FA3C9", "") + P("M46 38L58 50L48 56L38 47ZM118 46L128 55L118 61L109 54Z", "#fff", "")
    s += R(0, 80, 200, 60, "#86C96A", 0, "") + P("M86 130Q100 104 92 80H104Q124 104 128 130Z", "#EAD9A8", "")
    s += R(28, 82, 30, 22, "#F5E3C3", 1, "") + P("M23 84L43 66L63 84Z", "#D8604F", "") + R(39, 91, 9, 13, "#8A5A3C", 0, "")
    s += R(158, 84, 6, 18, "#8A5A3C", 0, "") + CI(161, 74, 15, "#3F9A52", "") + CI(150, 82, 9, "#3F9A52", "") + CI(172, 82, 9, "#3F9A52", "")
    return s


OV = '<ellipse cx="100" cy="65" rx="97" ry="62"/>'
RIM = '<ellipse cx="100" cy="65" rx="97" ry="62" fill="none" stroke="#fff" stroke-width="5"/>'


def view(over="", base=None):
    return ("0 0 200 130", clip(OV, (base or land()) + over) + RIM)


def gray(s, f="g"):
    return f'<filter id="{f}"><feColorMatrix type="saturate" values="0"/></filter><g filter="url(#{f})">{s}</g>'


def blur(s, f="b", d=5):
    return f'<filter id="{f}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{d}"/></filter><g filter="url(#{f})">{s}</g>'


HOLE = lambda x, y=66, r=15: CI(x, y, r, "#15151B", f'stroke="{RD}" stroke-width="4"')


def canvas(s=None, stand=True):
    """イーゼルにのった景色の絵"""
    t = L("M30 100L14 152M106 100L122 152M68 100V146", "#A9713C", 7) if stand else ""
    pic = clip('<rect x="4" y="4" width="128" height="88"/>', g(3, 3, s or land(), .66))
    return t + R(0, 0, 136, 96, "#FFFDF4", 4) + pic + '<rect x="4" y="4" width="128" height="88" fill="none" stroke="#C98A4B" stroke-width="6"/>'


# ---- 脳の絵かき ----
def brain(m="ok", beret=True):
    s = P("M60 14Q82 2 98 18Q122 20 122 44Q136 62 118 80Q112 100 88 96Q70 108 52 98Q26 102 18 80Q2 64 16 44Q16 20 40 20Q48 10 60 14Z", PINK)
    s += L("M66 16Q60 28 70 34M34 24Q40 34 30 42M20 52Q32 50 36 58M104 26Q96 34 104 42M118 52Q108 52 104 60M90 20Q84 26 88 32", "#D9738C", 3.4)
    if m == "sleep":
        s += L("M42 64Q48 69 54 64M80 64Q86 69 92 64", INK, 3.6) + L("M62 78H74", INK, 3.4) + T(128, 20, "Z", 24, "#fff") + T(148, 2, "Z", 17, "#fff")
    else:
        s += CI(48, 62, 5.4, INK, "") + CI(86, 62, 5.4, INK, "") + CI(50, 60, 1.8, "#fff", "") + CI(88, 60, 1.8, "#fff", "")
        s += L("M56 74Q67 86 78 74", INK, 3.6) + E(36, 72, 6, 3.6, "#FF7E96", "") + E(98, 72, 6, 3.6, "#FF7E96", "")
    if beret:
        s += P("M26 20Q30 -10 70 -12Q112 -12 116 10Q112 24 70 20Q42 20 26 20Z", "#C23B3B") + CI(72, -14, 5, "#C23B3B")
    return s


def painter():
    s = g(0, 26, brain()) + L("M36 122V140M92 120V140", PINK, 9) + E(34, 142, 11, 5, "#6B5A4A", "") + E(94, 142, 11, 5, "#6B5A4A", "")
    s += g(172, 4, canvas())
    s += L("M118 100Q140 104 156 88", PINK, 9) + L("M150 94L186 62", "#A9713C", 6) + P("M182 58Q190 44 200 50Q198 62 190 68Z", Y)
    s += L("M14 98Q2 112 14 122", PINK, 9) + E(22, 126, 22, 14, "#C98A4B") + CI(12, 122, 4, RD, "") + CI(24, 118, 4, Y, "") + CI(34, 126, 4, B, "")
    return ("-6 -4 322 164", s)


def eraser():
    return ("-6 -24 168 136", brain() + L("M14 74Q-2 86 10 96", PINK, 9) + L("M118 78Q138 72 140 56", PINK, 9) + g(122, 26, f'<g transform="rotate(20)">{R(0, 0, 34, 30, "#fff", 4)}{R(0, 14, 34, 16, B, 4, "")}</g>'))


# ---- 目 ----
def eye(closed=False, look=0, c="#6B4A2F"):
    if closed:
        return P("M0 34Q48 -4 96 34Q48 72 0 34Z", SKIN) + L("M4 36Q48 62 92 36", INK, 5) + L("M22 50L15 60M48 56V68M74 50L81 60", INK, 4)
    s = clip('<path d="M0 34Q48 -14 96 34Q48 78 0 34Z"/>', R(0, 0, 96, 70, "#fff", 0, "") + CI(48 + look, 33, 20, c, "") + CI(48 + look, 33, 10, INK, "") + CI(55 + look, 26, 4.5, "#fff", ""))
    return P("M0 34Q48 -14 96 34Q48 78 0 34Z", "none", f'stroke="{INK}" stroke-width="11"') + s + P("M0 34Q48 -14 96 34Q48 78 0 34Z", "none", 'stroke="#fff" stroke-width="3.5"')


def two(a=False, b=False, look=0):
    return ("-8 -2 246 78", eye(a, look) + g(134, 0, eye(b, look)))


def moons(n):
    return (f"-3 -3 {n*46+2} 50", "".join(CI(21 + i * 46, 21, 20, "#FFF0B8") + CI(15 + i * 46, 16, 4, "#E3CF8C", "") + CI(27 + i * 46, 25, 5, "#E3CF8C", "") + CI(17 + i * 46, 30, 3, "#E3CF8C", "") for i in range(n)))


# ---- 目の断面。右が目の奥。線: front=表(目の内側) / back=裏(外側) ----
def ball(kind="human", lines=9, wide=3.4):
    cx, cy, r = 130, 120, 108
    s = ""
    pt = lambda a, k: (cx + k * math.cos(math.radians(a)), cy + k * math.sin(math.radians(a)))
    arc = lambda a, b, k: f"M{pt(a,k)[0]:.1f} {pt(a,k)[1]:.1f}A{k} {k} 0 0 1 {pt(b,k)[0]:.1f} {pt(b,k)[1]:.1f}"
    if kind == "human":
        s += P("M230 150L322 172V206L216 182Z", NERVE) + L("M228 160L320 183M224 170L320 194", "#C98A2B", 2.5)
    else:
        s += P("M226 82L288 100V140L226 158Z", NERVE) + L("M232 100L288 112M232 120H288M232 140L288 128", "#C98A2B", 2.5) + E(292, 120, 20, 30, "#F0A93A")
    s += CI(cx, cy, r, "#FBF6EC") + CI(cx, cy, r - 13, "#CFE9F7", "")
    s += P("M36 66Q-8 120 36 174Z", "#BFE3F5") + E(56, 120, 15, 38, "#EAF7FF", 'stroke="#7FB6D6" stroke-width="4"') + L("M44 66V84M44 156V174", "#6B4A2F", 9)
    rk = r - 17
    if kind == "human":
        s += L(arc(-72, 22, rk), "#E8776A", 12) + L(arc(34, 72, rk), "#E8776A", 12)
        ex = pt(28, rk + 2)
        for i in range(lines):
            a = -66 + i * 82 / max(1, lines - 1) if lines > 3 else (-10, 8, 18)[i]
            p, q = pt(a, rk - 7), pt((a + 28) / 2, rk - 17 - (i % 3) * 4)
            s += f'<path d="M{p[0]:.0f} {p[1]:.0f}Q{q[0]:.0f} {q[1]:.0f} {ex[0]:.0f} {ex[1]:.0f}" stroke="{NERVE}" stroke-width="{wide}" fill="none"/>'
        for a in ((66, 56, 46) if lines > 3 else ()):
            p, q = pt(a, rk - 7), pt((a + 28) / 2, rk - 16)
            s += f'<path d="M{p[0]:.0f} {p[1]:.0f}Q{q[0]:.0f} {q[1]:.0f} {ex[0]:.0f} {ex[1]:.0f}" stroke="{NERVE}" stroke-width="{wide}" fill="none"/>'
        s += P("M203 160L228 142L240 168L214 184Z", NERVE, "")
        s += CI(ex[0] - 2, ex[1] + 1, 21, "none", f'stroke="{RD}" stroke-width="6"')
        return ("-2 6 328 228", s)
    s += L(arc(-72, 72, rk), "#E8776A", 12)
    for a in range(-54, 55, 12):
        p, q = pt(a, rk + 7), pt(a * .5, r + 5)
        s += f'<path d="M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}" stroke="{NERVE}" stroke-width="3.4"/>'
    return ("-2 6 318 228", s)


def cells(front=True, wall=False):
    """光を感じる細胞の列と線(光は上から来る)"""
    s = L("M30 -34V-8M30 -8l-8 -10M30 -8l8 -10M150 -34V-8M150 -8l-8 -10M150 -8l8 -10M90 -34V-8M90 -8l-8 -10M90 -8l8 -10", "#FFE27A", 6)
    y = 34 if front else 6
    ws = "".join(L(f"M{16+i*30} {30 if front else 74}V{16 if front else 90}", NERVE, 4) for i in range(6))
    ws += L(f"M2 {12 if front else 94}H190", NERVE, 5) + L(f"M2 {20 if front else 86}H190", NERVE, 4)
    s += ws + "".join(R(5 + i * 30, y, 22, 66, "#E8776A", 10) + CI(16 + i * 30, y + (16 if front else 50), 6, "#8E2430", "") for i in range(6))
    if wall:
        s += R(-4, 102, 200, 34, "#C94B4B", 6) + "".join(CI(14 + i * 30, 119, 8, "#FFB4A8", "") for i in range(7))
        return ("-8 -40 210 182", s)
    return ("-4 -40 200 146", s)


# ---- 人 ----
guy, lady = my.guy, my.lady
HAIR = "#4B3527"


def cover():
    """左目を手でかくした人(正面)"""
    s = P("M10 130Q14 96 62 94Q110 96 114 130Z", "#4F7FB0") + CI(62, 56, 40, SKIN) + P("M22 52Q18 8 62 10Q106 8 102 52Q94 30 62 32Q32 30 22 52Z", HAIR)
    s += CI(47, 60, 6, INK, "") + L("M52 78Q60 84 68 78", INK, 4)
    return ("0 4 134 130", s + L("M104 122Q122 104 100 74", SKIN, 15) + R(68, 44, 34, 32, SKIN, 13, 'stroke="#C98A6A" stroke-width="2.5"') + L("M76 46V62M84 45V62M92 46V62", "#C98A6A", 2.5))


def mariotte():
    s = R(0, 0, 132, 128, "#3A3F55", 4) + CI(44, 48, 6.5, "#fff", "") + CI(98, 52, 6.5, "#fff", "")
    m = P("M8 34Q8 28 25 28Q42 28 42 34L46 78H4Z", "#6B4A7F") + P("M12 78H23V103H12ZM27 78H38V103H27Z", "#EDE3D0") + my.face() + P("M9 16Q6 0 25 0Q44 0 41 16L46 40Q36 42 36 30L35 10Q25 6 15 10L14 30Q14 42 4 40Z", "#8A6A45")
    return ("-3 -3 372 134", s + g(300, 22, m) + L("M150 118H286M150 118l12 -8M150 118l12 8M286 118l-12 -8M286 118l-12 8", "#fff", 4))


def court(head=True):
    b = P("M4 40Q6 30 25 30Q44 30 46 40L50 84H0Z", "#A8453F") + P("M19 32H31L25 46Z", "#fff") + P("M11 84H23V108H11ZM27 84H39V108H27Z", "#EDE3D0")
    if head:
        b += my.face() + P("M9 16Q6 0 25 0Q44 0 41 16L46 36Q36 38 36 28L35 10Q25 6 15 10L14 28Q14 38 4 36Z", "#5A3B28")
    else:
        b += f'<circle cx="25" cy="15" r="15" fill="none" stroke="{RD}" stroke-width="3" stroke-dasharray="5 5"/>'
    return one(b, "-4 -4 58 116")


def crowd(n, per, hot, c=RD, off="#8E97A8"):
    rows = math.ceil(n / per)
    s = "".join(g(i % per * 50, i // per * 112, (guy if i % 2 else lady)(c if i in hot else off, HAIR)) for i in range(n))
    return (f"-3 -4 {per*50+4} {rows*112}", s)


def vr():
    s = guy("#4F7FB0", HAIR) + R(12, 9, 31, 14, "#2B2B33", 4) + L("M8 14H42", "#2B2B33", 3)
    return ("-3 -4 58 112", s)


# ---- 線・ぬりたし・ドーナツ ----
def seg(j):
    return ("0 0 220 70", R(0, 0, 220, 70, NAVY, 8) + (L("M14 35H206", Y, 9) if j else L("M14 35H84M136 35H206", "#fff", 9)))


def fillin(line, done):
    s = R(0, 0, 100, 70, "#3F9ADF", 6)
    if line:
        s = R(0, 0, 100, 70, NAVY, 6) + L("M6 35H94", "#fff", 7)
    return s + (CI(50, 35, 17, "#15151B", f'stroke="{RD}" stroke-width="3"') if not done else f'<circle cx="50" cy="35" r="18" fill="none" stroke="{Y}" stroke-width="3" stroke-dasharray="5 5"/>')


def pair(line):
    return ("-3 -3 266 76", fillin(line, False) + L("M112 35H146M146 35l-11 -9M146 35l-11 9", "#fff", 5) + g(160, 0, fillin(line, True)))


ring = f'<circle cx="60" cy="60" r="38" fill="none" stroke="#fff" stroke-width="44"/><circle cx="60" cy="60" r="38" fill="none" stroke="{Y}" stroke-width="38"/>'


def grat(noise=False, c="#fff", mark=False, a=0):
    random.seed(3)
    s = R(0, 0, 120, 120, "#5C6472", 0, "") + "".join(R(i * 20, -20, 10, 160, "#F4F6FA" if not noise else "#C6CBD4", 0, "") for i in range(6))
    s = f'<g transform="rotate({a} 60 60)">{s}</g>'
    if noise:
        s += "".join(R(random.randint(0, 116), random.randint(0, 116), 5, 5, random.choice(("#30343D", "#E9ECF1", "#8E97A8")), 0, "") for _ in range(330))
    s = clip('<circle cx="60" cy="60" r="56"/>', s)
    if mark:
        s += f'<circle cx="60" cy="60" r="30" fill="none" stroke="{RD}" stroke-width="4" stroke-dasharray="8 6"/>'
    return ("0 0 120 120", s + f'<circle cx="60" cy="60" r="57" fill="none" stroke="{c}" stroke-width="5"/>')


def neuron(on):
    c = Y if on else "#8E97A8"
    s = L("M60 60L20 24M60 60L14 74M60 60L40 108M60 60L56 8M60 60L96 22", c, 7) + L("M60 60Q110 66 150 60M150 60l16 -14M150 60l18 2M150 60l14 16", c, 7) + CI(60, 60, 25, c) + CI(60, 60, 9, "#fff", "")
    if on:
        s += L("M98 88L108 100M112 82L126 90M84 98L88 112M8 48L-4 44M30 6L24 -6", "#fff", 5)
    else:
        s += T(118, 38, "Z", 24, "#fff") + T(138, 20, "Z", 17, "#fff")
    return ("-10 -12 184 132", s)


def stamp(on):
    s = canvas(stand=False)
    if on:
        s += f'<g transform="rotate(-9 70 50)">{R(16, 34, 104, 30, "#fff", 5, "")}<rect x="16" y="34" width="104" height="30" rx="5" fill="none" stroke="#E0403A" stroke-width="4"/>{T(68, 56, "ここは適当", 18, "#E0403A")}</g>'
    return ("-3 -3 142 102", s)


def wedge(txt, x=False):
    s = R(0, 0, 130, 78, "#FFFDF4", 6) + L("M4 6L65 46L126 6", "#B9BEC7", 4)
    return ("-3 -3 136 84", s + (CROSS(65, 40, 30) if x else ""))


# ---- 5章 ----
def fovea():
    random.seed(5)
    s = CI(80, 80, 76, "#2B3247")
    for i in range(230):
        r = 72 * random.random() ** 1.9
        a = random.random() * 6.283
        s += CI(80 + r * math.cos(a), 80 + r * math.sin(a), 3.2, (RD, GN, B)[i % 3], "")
    return ("0 0 160 160", s)


def fundus(shadow=True, disc=True):
    s = CI(100, 100, 96, "#E9824A") + CI(84, 100, 13, "#C8602F", "")
    if disc:
        s += CI(142, 96, 15, "#FFE9A8", "")
    if shadow:
        for d in (1, -1):
            f = lambda y: 96 + d * y
            s += L(f"M142 96Q134 {f(40)} 92 {f(56)}Q58 {f(66)} 34 {f(48)}M112 {f(48)}Q100 {f(74)} 76 {f(82)}M142 96Q152 {f(34)} 176 {f(48)}M140 {f(30)}Q146 {f(60)} 138 {f(82)}M78 {f(59)}Q62 {f(38)} 44 {f(28)}", "#7A2A1C", 5)
    return ("0 0 200 200", s)


def plain_view():
    return ("0 0 200 200", clip('<circle cx="100" cy="100" r="96"/>', g(-32, 0, land(), 1.55)) + f'<circle cx="100" cy="100" r="96" fill="none" stroke="{Y}" stroke-width="6"/>')


def mirror():
    s = R(78, 0, 74, 104, "#A9713C", 12) + R(85, 7, 60, 90, "#D7ECF7", 8, "") + clip('<rect x="85" y="7" width="60" height="90" rx="8"/>', g(90, 24, my.lady("#4F9ADF", HAIR)))
    return ("-3 -4 160 114", g(0, 0, FLIP(lady("#4F9ADF", HAIR), 50)) + s)


def beside():
    s = lady("#4F9ADF", HAIR) + g(96, 0, guy("#6E9A55", HAIR)) + L("M4 -14H46M46 -14l-9 -7M46 -14l-9 7M4 -14l9 -7M4 -14l9 7", Y, 5) + L("M90 14H60M60 14l8 -6M60 14l8 6", "#fff", 4)
    return ("-3 -26 154 134", s)


def blurpic():
    return ("-3 -3 142 102", R(0, 0, 136, 96, "#FFFDF4", 4) + clip('<rect x="4" y="4" width="128" height="88"/>', "".join(f'<g opacity="{o}">{g(3+dx, 3, land(), .66)}</g>' for dx, o in ((0, 1), (-14, .45), (14, .45), (-28, .3), (28, .3)))))


def saccade():
    return ("-8 -6 112 96", eye(look=20) + L("M14 82H78M78 82l-11 -8M78 82l-11 8", "#fff", 5))


def tape(cough=True):
    s = R(0, 0, 240, 84, NAVY, 8)
    for i in range(26):
        x = 12 + i * 8.6
        if 96 < x < 142 and cough:
            continue
        h = 10 + 24 * abs(math.sin(i * 1.7))
        s += L(f"M{x:.0f} {42-h:.0f}V{42+h:.0f}", B, 5)
    return ("-3 -3 246 90", s + (R(93, 6, 54, 72, RD, 6) + T(120, 50, "ゴホッ", 16, "#fff") if cough else ""))


# ---- 6章 ----
def road(sig=True):
    s = R(0, 0, 200, 130, "#8FD0F5", 0, "") + E(46, 28, 20, 7, "#fff", "") + R(0, 84, 200, 50, "#86C96A", 0, "") + P("M86 78H114L176 134H24Z", "#6B7280", "") + L("M100 84V94M100 102V118", "#fff", 4)
    s += R(6, 48, 30, 40, "#D9C3A0", 0, "") + R(166, 40, 28, 48, "#C9B1D9", 0, "") + R(12, 54, 7, 8, "#6B8FB0", 0, "") + R(24, 54, 7, 8, "#6B8FB0", 0, "") + R(172, 48, 6, 8, "#6B8FB0", 0, "") + R(183, 48, 6, 8, "#6B8FB0", 0, "")
    if sig:
        s += L("M158 88V22H132", "#4B5563", 5) + R(78, 12, 60, 23, "#2F3640", 9, 'stroke="#fff" stroke-width="2"') + CI(90, 23.5, 7.5, "#4A5A50", "") + CI(108, 23.5, 7.5, "#5A5540", "") + CI(126, 23.5, 7.5, "#FF3B3B", "")
    return ("-3 -3 206 136", clip('<rect width="200" height="130" rx="8"/>', s) + '<rect width="200" height="130" rx="8" fill="none" stroke="#fff" stroke-width="4"/>')


def drop():
    s = P("M30 40H70V52Q84 58 84 76V132Q84 142 74 142H26Q16 142 16 132V76Q16 58 30 52Z", "#D8F1FB") + R(18, 82, 64, 36, B, 0, "") + P("M36 40L44 14H56L64 40Z", "#fff") + L("M34 100H66", "#fff", 5)
    return ("0 0 110 148", s + P("M96 14Q108 32 96 38Q84 32 96 14Z", B))


def bonnet():
    s = R(0, 0, 200, 130, "#EADCC2", 6) + R(0, 96, 200, 34, "#B98A5A", 0, "") + R(20, 60, 50, 12, "#7B5231", 3, "") + L("M24 40V108M66 72V108M24 72V60", "#7B5231", 7)
    s += "".join(f'<g opacity=".55">{g(x, 34, q, .72)}</g>' for x, q in ((92, lady(PU, HAIR)), (142, guy(B, HAIR))))
    s += "".join(f'<path d="M{x} {y}h12v12h-12Z" fill="none" stroke="{PU}" stroke-width="3" opacity=".7"/>' for x, y in ((84, 10), (102, 10), (120, 10), (138, 10), (156, 10), (174, 10)))
    return ("-3 -3 206 136", s)


# ---- まとめ ----
def cat():
    c, d = "#F0A54A", "#C97A26"
    s = L("M150 70Q186 60 176 24", c, 12) + E(100, 78, 58, 30, c) + "".join(L(f"M{x} 52Q{x+4} 66 {x} 80", d, 5) for x in (90, 110, 130)) + "".join(R(x, 92, 13, 30, c, 6) for x in (58, 76, 118, 136))
    s += P("M20 30L22 2L42 16H56L76 2L78 30Z", c) + CI(49, 42, 31, c) + CI(38, 40, 4.4, INK, "") + CI(60, 40, 4.4, INK, "") + L("M42 52Q46 57 49 52Q52 57 56 52", INK, 3) + L("M22 48H8M22 55L10 60M76 48H90M76 55L88 60", "#fff", 2.6)
    return s


def fence(on=True):
    bars = "".join(R(x, -8, 15, 142, "#A9713C", 4) for x in range(-2, 190, 30)) if on else ""
    return ("-6 -12 202 150", cat() + bars)


def noren():
    s = "".join(g(6 + i * 56, 10, q) for i, q in enumerate((guy("#4F7FB0", HAIR), guy("#6E9A55", HAIR), lady("#C65B6E", HAIR))))
    s += "".join(R(i * 58, -6, 55, 84, "#2F4F8F", 3) for i in range(3)) + L("M-6 -8H180", "#A9713C", 8) + "".join(T(27 + i * 58, 48, c, 32, "#fff") for i, c in enumerate("そば屋"))
    return ("-10 -14 194 132", s)


def small_eye():
    return one(eye(), "-8 -8 112 88")


F = os_.FIG
F.clear()
F.update({
    "test1": test(), "test2": test(True), "eyes2": two(), "eye1": two(True, False), "eye": small_eye(),
    "view_l": view(HOLE(58)), "view_r": view(HOLE(142)), "view_full": view(), "moons9": moons(9), "moons8": moons(8),
    "view_gray": view(clip('<circle cx="100" cy="66" r="21"/>', land()) + CI(100, 66, 21, "none", 'stroke="#fff" stroke-width="2.5"'), gray(land())),
    "view_black": view('<path fill-rule="evenodd" d="M0 0H200V130H0ZM50 65a50 42 0 1 0 100 0a50 42 0 1 0 -100 0Z" fill="#0B0B10"/>'),
    "view_blur": view(clip('<circle cx="160" cy="80" r="34"/>', blur(land())) ),
    "view_miss": view(clip('<circle cx="160" cy="76" r="30"/>', R(0, 0, 200, 80, "#8FD0F5", 0, "") + R(0, 80, 200, 60, "#86C96A", 0, "")) + f'<circle cx="160" cy="76" r="30" fill="none" stroke="{RD}" stroke-width="3" stroke-dasharray="7 6"/>'),
    "cave": one(my.face() + P("M10 34Q10 29 25 29Q40 29 40 34L42 76H8Z", "#B98A5A") + P("M12 76H22V103H12ZM28 76H38V103H28Z", SKIN) + P("M8 20Q2 0 25 -2Q48 0 42 20L46 34L36 28L36 10Q25 6 14 10L14 28L4 34Z", "#4B3527") + L("M52 104V14", "#A9713C", 5) + P("M46 18L52 0L58 18Z", GY), "-4 -6 68 114"),
    "wig": one(mariotte()[1].split('<g transform="translate(300')[1].join(('<g transform="translate(300', "")), "294 18 64 112"),
    "cover": cover(), "mariotte": mariotte(), "court": court(), "headless": court(False),
    "ball_h": ball(), "ball_o": ball("octo"), "ball_t": ball("human", 9, 5.5), "ball_g": ball("human", 2, 5.5), "wire_f": cells(True), "wire_b": cells(False), "feed": cells(True, True),
    "bud": one(g(0, 0, brain(beret=False)) + L("M118 60H168", PINK, 15) + P("M160 34Q196 30 200 60Q196 92 160 86Q178 60 160 34Z", PINK) + E(204, 60, 9, 15, "#EAF7FF"), "-4 -4 224 112"),
    "dent": one(P("M0 20H60Q60 96 100 96Q140 96 140 20H200V112H0Z", "#E08A6A") + E(100, 24, 28, 12, "#EAF7FF") + L("M66 46Q70 84 100 86Q130 84 134 46", NERVE, 6), "-4 4 208 112"),
    "seg0": seg(False), "seg1": seg(True), "painter": painter(), "brain": one(brain(beret=False), "-2 -2 132 110"), "brain_sleep": one(brain("sleep", False), "-2 -20 166 128"), "eraser": eraser(),
    "picture": one(canvas(), "-3 -3 142 160"), "pair_blue": pair(False), "pair_line": pair(True), "ring": one(ring, "-2 -2 124 124"), "disc": one(CI(60, 60, 58, Y), "-2 -2 124 124"),
    "grat_mark": grat(mark=True), "grat": grat(), "grat_b": grat(c=B), "grat_y": grat(c=Y), "grat_noise": grat(True, B), "cell_off": neuron(False), "cell_on": neuron(True),
    "stamp": stamp(True), "nostamp": stamp(False), "hole": one(CI(40, 40, 36, "#15151B", f'stroke="{RD}" stroke-width="6"'), "0 0 80 80"), "letter": wedge(""), "letter_x": wedge("", True),
    "vr": vr(), "crowd3": crowd(10, 5, (1, 4, 8), Y), "crowd19": crowd(20, 10, [i for i in range(20) if i != 13], Y), "crowd1": crowd(20, 10, (6,)), "crowd50": crowd(20, 10, ()),
    "fovea": fovea(), "fundus": fundus(), "plain": plain_view(), "mirror": mirror(), "beside": beside(), "blurpic": blurpic(), "saccade": saccade(), "tape": tape(), "wave": tape(False),
    "road1": road(), "road0": road(False), "drop": drop(), "bonnet": bonnet(), "fence": fence(), "cat": fence(False), "noren": noren(),
    "camx": one(R(0, 22, 130, 84, "#4B5563", 12) + R(40, 6, 48, 22, "#4B5563", 6) + CI(65, 64, 31, "#DDEBF5") + CI(65, 64, 20, "#2F4F6F", "") + CI(58, 57, 6, "#fff", "") + CI(112, 38, 5, RD, "") + CROSS(65, 60, 44), "-3 2 136 108"),
})
# ---- 2026年12月30日の組み直しで足した大きな図 ----
cor = lambda w, h: f'<path d="M0 0h1v1H0ZM{w-1} {h-1}h1v1h-1Z" fill="#fff" fill-opacity=".02"/>'
box = lambda w, h, s: (f"-3 -3 {w+6} {h+6}", cor(w, h) + s)
AR = lambda x1, y1, x2, y2, c="#fff", w=6: L(f"M{x1} {y1}L{x2} {y2}" + "".join(f"M{x2} {y2}L{x2-13*math.cos(math.atan2(y2-y1,x2-x1)+d):.1f} {y2-13*math.sin(math.atan2(y2-y1,x2-x1)+d):.1f}" for d in (.6, -.6)), c, w)


def exit_():
    """線の出口を拡大した断面。細胞の列がとぎれ、線が集まって外へ出る。380×220"""
    s = R(0, 60, 380, 24, "#FFF3D6", 0, "")
    cells_ = [x for x in range(4, 372, 24) if not 150 < x < 212]
    s += "".join(R(x, 92, 18, 62, "#E8776A", 8) + CI(x + 9, 108, 5, "#8E2430", "") + L(f"M{x+9} 90V74", NERVE, 3) for x in cells_)
    s += R(0, 162, 158, 22, "#C94B4B", 5) + R(222, 162, 158, 22, "#C94B4B", 5)
    for i in range(6):
        s += f'<path d="M0 {60+i*4}H{128+i*4}Q{166+i*4} {62+i*3} {168+i*4} {110+i*2}V218" stroke="{NERVE}" stroke-width="3.4" fill="none"/>'
        s += f'<path d="M380 {60+i*4}H{252-i*4}Q{214-i*4} {62+i*3} {212-i*4} {110+i*2}V218" stroke="{NERVE}" stroke-width="3.4" fill="none"/>'
    s += "".join(AR(x, 4, x, 44, "#FFE27A") for x in (50, 190, 330))
    return box(380, 220, s + f'<rect x="153" y="88" width="74" height="70" rx="12" fill="none" stroke="{RD}" stroke-width="5" stroke-dasharray="10 7"/>')


def conv():
    """別々の道から、似た形の目にたどり着く。380×220"""
    s = L("M190 214V188M190 188Q60 186 60 120M190 188Q320 186 320 120", "#8E97A8", 7) + CI(190, 206, 9, "#8E97A8")
    s += g(24, 60, guy("#4F7FB0", HAIR), .7)
    s += g(286, 62, P("M4 34Q4 0 36 0Q68 0 68 34V46H4Z", "#FF7F50") + "".join(L(f"M{12+i*12} 44Q{4+i*16} 62 {12+i*14} 72", "#FF7F50", 9) for i in range(5)) + CI(24, 28, 6, INK, "") + CI(48, 28, 6, INK, ""))
    s += AR(84, 62, 138, 40) + AR(286, 62, 242, 40)
    return box(380, 220, s + g(150, 4, eye(), .84))


def both():
    """左右の穴が別の場所にあるので、両目ならどちらかが見ている"""
    h = lambda x, c: f'<circle cx="{x}" cy="66" r="15" fill="#15151B" fill-opacity=".72" stroke="{c}" stroke-width="4" stroke-dasharray="7 5"/>'
    return view(h(56, RD) + h(144, RD))


def tiles(step):
    """知らせのます目。0=まん中だけ知らせなし 1=まわりの青でぬる 2=線つきで知らせなし 3=線をつなぐ"""
    s = ""
    for r in range(5):
        for c in range(9):
            hole = 3 <= c <= 5 and 1 <= r <= 3
            col = "#3F9ADF" if step < 2 else NAVY
            if hole and step in (0, 2):
                col = "#15151B"
            s += R(c * 42, r * 42, 38, 38, col, 4, "")
            if step >= 2 and r == 2 and not (hole and step == 2):
                s += R(c * 42, r * 42 + 14, 38, 10, "#fff" if not hole else Y, 0, "")
    s += f'<rect x="122" y="38" width="130" height="130" rx="8" fill="none" stroke="{RD if step in (0,2) else Y}" stroke-width="5" stroke-dasharray="{"0" if step in (0,2) else "11 8"}"/>'
    if step == 1:
        s += AR(92, 103, 146, 103, Y) + AR(282, 103, 228, 103, Y) + AR(187, 14, 187, 62, Y) + AR(187, 194, 187, 144, Y)
    return box(374, 206, s)


def cellrow(on):
    """大脳の細胞の列。まん中が盲点の係"""
    f = lambda i: g(i * 76, 0, neuron(i != 2 or on)[1].replace(Y, B if i != 2 else Y), .5)
    s = "".join(g(0, 46, f(i)) for i in range(5)) + f'<rect x="146" y="34" width="86" height="92" rx="12" fill="none" stroke="{RD if not on else Y}" stroke-width="5"/>'
    return box(380, 130, s)


def silent():
    """穴は『見えていない』と言えない"""
    s = CI(80, 110, 72, "#15151B", f'stroke="{RD}" stroke-width="7"') + P("M176 24H372V112H208L172 132L184 100H176Z", "#FFFDF4")
    return box(378, 190, s + T(274, 78, "見えない！", 32, "#30343D") + L("M200 34L350 104M350 34L200 104", RD, 11))


def drawer():
    """目と耳からの知らせが、脳の絵かきへ。380×220"""
    s = g(0, 14, eye(), .9) + g(16, 128, P("M30 0Q66 0 64 34Q62 52 48 62Q44 84 24 84Q8 80 8 60V30Q8 4 30 0Z", SKIN) + L("M20 34Q20 16 34 16Q48 18 46 34Q40 46 30 46", "#C98A6A", 5))
    s += AR(104, 48, 160, 84, B) + AR(104, 168, 160, 138, B)
    return box(380, 222, s + g(176, 44, painter()[1], .64))


def fade(early):
    """見える世界。そのままだと減り続ける / 早く薬を使うと減り方がゆるやか(形だけ)"""
    s = L("M8 2V196H378", "#fff", 5) + L("M12 14C120 40 210 130 362 186", RD, 9)
    return box(382, 200, s + (L("M12 14C110 30 230 54 362 64", B, 9) if early else ""))


F.update({"fade0": fade(0), "fade1": fade(1), "exit": exit_(), "conv": conv(), "both": both(), "tile0": tiles(0), "tile1": tiles(1), "tile2": tiles(2), "tile3": tiles(3), "cellrow0": cellrow(False), "cellrow1": cellrow(True),
          "silent": silent(), "drawer": drawer(), "crowd9": crowd(10, 5, [i for i in range(10) if i != 7]), "eyeL": two(False, False)})
if __name__ == "__main__":
    os_.main()
