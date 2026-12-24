"""「なぜ宇宙には物質だけが残ったのか？」の自作の絵(部品は naze_osu_figs.py と同じ太さの線・同じ色)

PYTHONPATH=. python scripts/naze_hanbusshitsu_figs.py scripts/naze_hanbusshitsu_scenes.txt <作業フォルダ>
色の意味: 水色=物質、薄赤=反物質、黄=光・答え
"""
import importlib.util
import math
import random
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec); spec.loader.exec_module(os_)
FIG = os_.FIG
B, R, Y, INK, GY = "#5CC8F2", "#FF8082", "#FFE45C", "#2B2B33", "#B9BEC7"
OR, GN, PU = "#FFB347", "#7BD67B", "#C79BF2"
W = 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
g = lambda x, y, s, k=1, r=0: f'<g transform="translate({x} {y}) rotate({r}) scale({k})">{s}</g>'
txt = lambda x, y, t, size=15, c=INK: f'<text x="{x}" y="{y}" font-family="Noto Sans CJK JP" font-weight="900" font-size="{size}" text-anchor="middle" fill="{c}">{t}</text>'
# 粒(中心が0,0、半径r)
def ball(c, r=20, t="", w=2.5):
    s = f'<circle r="{r}" fill="{c}" stroke="#fff" stroke-width="{w}"/>'
    if r > 6: s += f'<ellipse cx="{-r*.35}" cy="{-r*.42}" rx="{r*.28}" ry="{r*.17}" fill="#fff" opacity=".6" transform="rotate(-30 {-r*.35} {-r*.42})"/>'
    if t in ("+", "-"):
        s += f'<path d="M{-r*.42} 0H{r*.42}" stroke="{INK}" stroke-width="{r*.24}" stroke-linecap="round"/>'
        if t == "+": s += f'<path d="M0 {-r*.42}V{r*.42}" stroke="{INK}" stroke-width="{r*.24}" stroke-linecap="round"/>'
    elif t: s += txt(0, r * .38, t, r * 1.05)
    return s
def star(c=Y, R1=25, R2=13, n=10, edge="#fff"):
    p = " ".join(f"{(R1 if i%2==0 else R2)*math.sin(math.pi*i/n):.1f},{-(R1 if i%2==0 else R2)*math.cos(math.pi*i/n):.1f}" for i in range(2 * n))
    return f'<polygon points="{p}" fill="{c}" stroke="{edge}" stroke-width="2.2" stroke-linejoin="round"/>'
flash = star() + f'<circle r="8" fill="#fff"/>'
C = "-30 -30 60 60"
FIG["m"] = (C, ball(B)); FIG["a"] = (C, ball(R))
FIG["flash"] = (C, flash)
FIG["flash_weak"] = (C, f'<g opacity=".75">{star("#C9B45A", 17, 10)}</g>')
FIG["e_minus"] = (C, ball(B, 20, "-")); FIG["e_plus"] = (C, ball(R, 20, "+"))
FIG["p_plus"] = (C, ball(B, 24, "+")); FIG["p_minus"] = (C, ball(R, 24, "-"))
pair = g(-14, 0, ball(B, 12)) + g(14, 0, ball(R, 12))
FIG["pair"] = ("-30 -16 60 32", pair)

# 靴下
def sock(c, stripe="#fff"):
    d = "M8 2H26V26Q26 32 34 34Q46 37 45 45Q44 52 34 52H18Q8 52 8 40Z"
    return f'<path d="{d}" fill="{c}" {W}/><path d="M8 9H26" stroke="{stripe}" stroke-width="4"/><path d="M34 51Q32 42 42 37" stroke="{stripe}" stroke-width="2.2" fill="none"/>'
FIG["sock1"] = ("0 0 50 56", sock(B))
def socks(a, b):
    s = "".join(g((i % 5) * 26, (i // 5) * 27, sock(B), .48) for i in range(10)) + "".join(g((i % 5) * 26, 62 + (i // 5) * 27, sock(R), .48) for i in range(b))
    return s + (g(134, 27, sock(B), .48) + f'<circle cx="146" cy="40" r="17" fill="none" stroke="{Y}" stroke-width="3"/>' if a > 10 else "")
FIG["socks10"] = ("-3 -3 134 122", socks(10, 10))
FIG["socks11"] = ("-3 -3 170 122", socks(11, 10))

# 1個だけ多い(赤20・青21)
def grid(c, n, cols=5, r=6, d=15, seed=0): return "".join(g((i % cols) * d, (i // cols) * d, ball(c, r, "", 1.3)) for i in range(n))
FIG["extra"] = ("-12 -12 170 92", grid(R, 20) + g(88, 0, grid(B, 20)) + g(118, 62, ball(B, 8, "", 1.6)) + f'<circle cx="118" cy="62" r="13" fill="none" stroke="{Y}" stroke-width="3"/>')
FIG["m10"] = ("-8 -8 76 32", grid(B, 10)); FIG["a10"] = ("-8 -8 76 32", grid(R, 10))
FIG["a92"] = ("-6 -6 134 66", "".join(g((i % 14) * 9.4, (i // 14) * 9, ball(R, 3.8, "", .9)) for i in range(92)))
rnd = random.Random(4)
FIG["burnt"] = ("-12 -12 120 84", "".join(g(x * 24, y * 20, star(Y, 10, 5, 8), 1) for x in range(5) for y in range(4)))
FIG["photons"] = ("-8 -8 126 66", "".join(g(x * 13.8, y * 12.6, star(Y, 6.4, 3.4, 7)) for x in range(9) for y in range(5)))

# 人(まるい白い人)
person = '<g fill="#fff"><circle cx="30" cy="16" r="14"/><path d="M17 34H43Q50 34 51 41L55 64Q55 69 51 69Q47 69 46 65L43 52V96Q43 101 37.500 101Q32 101 32 96V74H28V96Q28 101 22.500 101Q17 101 17 96V52L14 65Q13 69 9 69Q5 69 5 64L9 41Q10 34 17 34Z"/></g>'
FIG["body"] = ("0 0 60 104", person)
FIG["body_pos"] = ("0 0 60 104", person + "".join(g(x, y, ball(R, 3.6, "+", 1)) for x, y in ((24, 42), (36, 47), (29, 57), (38, 62), (23, 66), (23, 84), (37, 88))))
def ghost(c, face=True):
    s = f'<path d="M4 50V24Q4 3 25 3Q46 3 46 24V50Q41 56 36 50Q30.500 56 25 50Q19.500 56 14 50Q9 56 4 50Z" fill="{c}" {W}/>'
    return s + f'<circle cx="18" cy="24" r="3" fill="{INK}"/><circle cx="32" cy="24" r="3" fill="{INK}"/><path d="M21 32Q25 36 29 32" stroke="{INK}" stroke-width="2.3" fill="none" stroke-linecap="round"/>'
FIG["ghost"] = ("0 0 50 58", ghost(B)); FIG["ghost_r"] = ("0 0 50 58", ghost(R))
FIG["ghost_big"] = ("0 0 62 58", g(0, 0, f'<path d="M3 50V26Q3 3 31 3Q59 3 59 26V50Q53 57 47 50Q42 57 36.500 50Q31 57 25.500 50Q20 57 15 50Q9 57 3 50Z" fill="{PU}" {W}/><circle cx="23" cy="25" r="3.300" fill="{INK}"/><circle cx="39" cy="25" r="3.300" fill="{INK}"/><path d="M27 35H35" stroke="{INK}" stroke-width="2.500" stroke-linecap="round"/>'))
arr = lambda x1, x2, y, c="#fff": f'<path d="M{x1} {y}H{x2-6}" stroke="{c}" stroke-width="3" stroke-linecap="round"/><path d="M{x2-9} {y-6}L{x2} {y}L{x2-9} {y+6}" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
FIG["body_pass"] = ("-45 0 150 104", person + "".join(f'<path d="M{x-24} {y}H{x-4}" stroke="{B}" stroke-width="2" stroke-dasharray="4 4"/>' + g(x, y - 9, ghost(B), .32) for x, y in ((-18, 30), (22, 58), (66, 26), (78, 70), (-14, 82))))
FIG["nu_change"] = ("0 0 210 58", g(0, 0, ghost(B)) + arr(60, 88, 28) + g(80 + 15, 0, ghost(OR)) + arr(152, 158, 28).replace("M152", "M148") + g(164, 0, ghost(GN), .92))
FIG["nu_change"] = ("0 0 226 58", g(0, 0, ghost(B)) + arr(58, 82, 28) + g(88, 0, ghost(OR)) + arr(146, 170, 28) + g(176, 0, ghost(GN)))
FIG["nubar_change"] = ("0 0 226 58", g(0, 0, ghost(R)) + arr(58, 82, 28) + g(88, 0, ghost(OR)) + arr(146, 170, 28) + g(176, 0, ghost(GN)))

# 物の中の粒
rnd = random.Random(2)
def pack(R1, cs, r, n, seed):
    q = random.Random(seed); P = []
    for _ in range(20000):
        a, d = q.random() * 6.283, R1 * q.random() ** .5
        x, y = d * math.cos(a), d * math.sin(a)
        if all((x - u) ** 2 + (y - v) ** 2 > (2 * r * .96) ** 2 for u, v in P): P.append((x, y))
        if len(P) == n: break
    return "".join(g(round(x, 1), round(y, 1), ball(cs[i % len(cs)], r, "", 1.2)) for i, (x, y) in enumerate(P))
FIG["grains"] = ("-34 -34 68 68", f'<circle r="31" fill="{INK}" fill-opacity=".6" stroke="#fff" stroke-width="2.500"/>' + pack(24, [B, OR, GN], 5, 14, 3))
FIG["dirac"] = ("0 0 200 44", f'<rect x="1.500" y="1.500" width="197" height="41" rx="6" fill="#2F5D50" {W}/><text x="100" y="31" font-family="DejaVu Serif" font-style="italic" font-size="21" text-anchor="middle" fill="#fff">(iγ·∂ − m)ψ = 0</text>')
FIG["alone"] = ("-60 -34 120 68", g(0, 0, ball(R, 11)) + "".join(g(round(45 * math.cos(t) * (1.15 if abs(math.cos(t)) > .5 else 1)), round(24 * math.sin(t)), ball(B, 7, "", 1.6)) for t in [i * math.pi / 5 for i in range(10)]))

# ダンス会場
def hall(shut):
    q = random.Random(7)
    s = f'<rect x="26" y="4" width="148" height="78" rx="6" fill="{INK}" fill-opacity=".78" {W}/>'
    s += f'<rect x="20" y="28" width="12" height="32" fill="{GY if shut else INK}" stroke="{B}" stroke-width="3"/>' + ('' if not shut else f'<path d="M12 34L40 54M40 34L12 54" stroke="{R}" stroke-width="5" stroke-linecap="round"/>')
    s += f'<rect x="168" y="28" width="12" height="32" fill="{INK}" stroke="{R}" stroke-width="3"/>'
    for i, (x, y) in enumerate([(55, 22), (92, 18), (132, 23), (72, 43), (112, 44), (150, 44), (55, 65), (94, 67), (133, 66)]):
        if shut and i in (0, 2, 3, 6, 7): continue
        s += g(x, y, pair, .5)
    if not shut: s += g(2, 44, pair, .4) + arr(-8, 16, 60, B)
    return s + g(196, 44, pair, .4) + arr(186, 212, 60, R)
FIG["hall_open"] = ("-14 0 230 86", hall(False)); FIG["hall_shut"] = ("-14 0 230 86", hall(True))
FIG["expand"] = ("0 -42 190 84", "".join(f'<circle cx="{x}" cy="0" r="{r}" fill="{c}" fill-opacity=".85" {W}/>' for x, r, c in ((14, 11, R), (66, 23, OR), (144, 39, "#4B7BD8"))) + arr(29, 41, 0) + arr(91, 103, 0))
def space(full):
    q = random.Random(5); s = f'<circle r="38" fill="#14182E" {W}/>'
    if full:
        s += "".join(f'<circle cx="{38*.8*q.uniform(-.8,.8):.1f}" cy="{38*.8*q.uniform(-.8,.8):.1f}" r="{q.uniform(.7,1.500):.1f}" fill="#fff"/>' for _ in range(22))
        s += g(-12, -12, star(Y, 10, 4.500, 5)) + g(13, 10, ball("#4FA8E8", 11) + '<path d="M-8 -2Q-3 -8 1 -4Q3 0 -2 3Q-6 4 -8 -2ZM3 4Q8 2 8 5Q6 9 3 8Z" fill="#6CCB6C"/>') + g(16, -18, star(Y, 5, 2.300, 5)) + g(-16, 16, star(Y, 6, 2.700, 5))
    else:
        s += "".join(f'<path d="M{x} {y}q3 -5 6 0t6 0t6 0" stroke="{Y}" stroke-width="2.200" fill="none" stroke-linecap="round"/>' for x, y in ((-28, -8), (-8, -22), (6, -4), (-18, 12), (8, 18)))
    return s
FIG["empty"] = ("-40 -40 80 80", space(False)); FIG["full"] = ("-40 -40 80 80", space(True))

# 渦巻きの銀河
def gal(c):
    q = random.Random(8); s = f'<ellipse rx="50" ry="25" fill="{c}" opacity=".22"/>'
    for arm in (0, math.pi):
        for i in range(120):
            t = i / 120 * 5.0; d = 6 + 9 * t
            x = d * math.cos(t + arm) + q.gauss(0, 1.500 + t * .4); y = (d * math.sin(t + arm) + q.gauss(0, 1.500 + t * .4)) * .5
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q.uniform(.8,2.100):.1f}" fill="{c if q.random()<.75 else "#fff"}"/>'
    return s + f'<ellipse rx="10" ry="7" fill="#fff"/>'
FIG["gal_b"] = ("-54 -30 108 60", gal(B)); FIG["gal_r"] = ("-54 -30 108 60", gal(R))
FIG["border"] = ("-12 -50 24 100", f'<path d="M0 -46L-6 -30L6 -14L-6 2L6 18L-6 34L0 46" stroke="{Y}" stroke-width="11" opacity=".35" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M0 -46L-6 -30L6 -14L-6 2L6 18L-6 34L0 46" stroke="{Y}" stroke-width="5" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
q = random.Random(11); L = [B, R] * 12; q.shuffle(L)
FIG["mixed"] = ("-8 -8 91 61", "".join(g((i % 6) * 15, (i // 6) * 15, ball(c, 6, "", 1.300)) for i, c in enumerate(L)))
FIG["split"] = ("-8 -8 121 61", "".join(g((i % 3) * 15, (i // 3) * 15, ball(B, 6, "", 1.300)) + g(75 + (i % 3) * 15, (i // 3) * 15, ball(R, 6, "", 1.300)) for i in range(12)))

# 角砂糖の中の光(410個を本当に描く)
def cube():
    q = random.Random(1); s = '<g stroke="#fff" stroke-width="2.200" stroke-linejoin="round" fill="#fff" fill-opacity=".14"><path d="M0 24L70 24V94H0Z"/><path d="M0 24L24 0H94L70 24Z"/><path d="M70 24L94 0V70L70 94Z"/></g>'
    for _ in range(410):
        x, y, z = q.random(), q.random(), q.random()
        s += f'<circle cx="{3+64*x+24*z:.1f}" cy="{27+64*y-24*z:.1f}" r="1.250" fill="{Y}"/>'
    return s
FIG["cube410"] = ("-2 -2 98 98", cube())
FIG["mirror"] = ("-62 -36 124 72", g(-36, 0, ball(B, 20)) + g(36, 0, ball(R, 20)) + f'<rect x="-4" y="-34" width="8" height="68" rx="4" fill="#DDF3FA" {W}/>')

# 天びん
def scale(t):
    h = 11 * t
    pan = lambda x, y, c: f'<path d="M{x} {y}L{x-15} {y+24}M{x} {y}L{x+15} {y+24}" stroke="#fff" stroke-width="2"/><path d="M{x-18} {y+24}H{x+18}Q{x+14} {y+34} {x} {y+34}Q{x-14} {y+34} {x-18} {y+24}Z" fill="{GY}" {W}/>' + g(x, y + 14, ball(c, 9.500, "", 2))
    return f'<path d="M60 12V84M42 86H78" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M22 {14+h}L98 {14-h}" stroke="#fff" stroke-width="4.500" stroke-linecap="round"/><circle cx="60" cy="13" r="5" fill="{Y}" {W}/>' + pan(22, 14 + h, B) + pan(98, 14 - h, R)
FIG["scale_even"] = ("0 0 120 90", scale(0)); FIG["scale_tilt"] = ("0 0 120 90", scale(1))
FIG["dots500"] = ("-4 -4 154 124", "".join(g((i % 25) * 6.100, (i // 25) * 6.100, f'<circle r="2.100" fill="{Y if i==287 else GY}" opacity="{1 if i==287 else .7}"/>') for i in range(500)) + f'<circle cx="{(287%25)*6.1:.1f}" cy="{(287//25)*6.1:.1f}" r="7" fill="none" stroke="{Y}" stroke-width="2.200"/>')
FIG["cond1"] = ("-14 -14 104 28", ball(R, 11) + arr(18, 44, 0) + g(62, 0, ball(B, 11)))
coin = lambda sx=1: f'<g transform="scale({sx} 1)"><circle r="22" fill="{Y}" {W}/><circle r="16" fill="none" stroke="#C99A2E" stroke-width="2.500"/></g>' + txt(0, 7, "表", 19, "#8A6414")
FIG["coin"] = ("-26 -26 52 52", coin())
FIG["coin_bent"] = ("-26 -26 52 52", f'<path d="M-20 -8Q-16 -24 3 -22Q23 -20 21 0Q22 20 2 19Q-8 25 -16 15Q-24 6 -20 -8Z" fill="{Y}" {W}/><path d="M-14 -6Q-11 -17 2 -16Q16 -14 15 0Q15 13 2 13Q-7 17 -11 10Q-17 3 -14 -6Z" fill="none" stroke="#C99A2E" stroke-width="2.500"/>' + txt(0, 6, "表", 17, "#8A6414"))
face = f'<circle cx="-6" cy="-2" r="2.400" fill="{INK}"/><circle cx="6" cy="-2" r="2.400" fill="{INK}"/><path d="M-4 6Q0 10 4 6" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/>'
FIG["twin"] = ("-52 -24 104 48", g(-26, 0, f'<circle r="20" fill="{B}" {W}/>' + face) + g(26, 0, f'<circle r="20" fill="{R}" {W}/>' + face + f'<circle cx="11" cy="7" r="2.200" fill="{INK}"/>'))

# クォーク(記号 u d s c b t)
QC = dict(u=OR, d=GN, s=PU, c="#7FD8D0", b="#F6A5C8", t=Y)
qk = lambda k, r=13: ball(QC[k], r, "", 2.2) + txt(0, r * .42, k, r * 1.35)
row = lambda ks, d=31: "".join(g(i * d, 0, qk(k)) for i, k in enumerate(ks))
FIG["q3"] = ("-15 -15 92 30", row("uds")); FIG["q4"] = ("-15 -15 123 30", row("udsc"))
FIG["q6"] = ("-15 -15 92 63", row("uct") + g(0, 33, row("dsb")))
unk = lambda: f'<circle r="13" fill="{INK}" fill-opacity=".7" stroke="#fff" stroke-width="2.200" stroke-dasharray="5 4"/>' + txt(0, 6.500, "?", 18, "#fff")
FIG["q6q"] = ("-15 -15 92 63", row("uds") + g(0, 33, "".join(g(i * 31, 0, unk()) for i in range(3))))
for n, k in (("qc", "c"), ("qb", "b"), ("qt", "t")): FIG[n] = ("-15 -15 30 30", qk(k))
def net(up, dn, d=42):
    s = "".join(f'<path d="M{i*d} 0L{j*d} 52" stroke="{Y}" stroke-width="2.200" opacity=".9"/>' for i in range(len(up)) for j in range(len(dn)))
    return s + "".join(g(i * d, 0, qk(k)) for i, k in enumerate(up)) + "".join(g(i * d, 52, qk(k)) for i, k in enumerate(dn))
FIG["q6net"] = ("-15 -15 114 82", net("uct", "dsb")); FIG["q4net"] = ("-15 -15 72 82", net("uc", "ds"))
FIG["proton_in"] = ("-34 -34 68 68", f'<circle r="31" fill="{B}" fill-opacity=".4" stroke="#fff" stroke-width="2.500"/>' + g(-11, -9, qk("u", 11)) + g(12, -8, qk("u", 11)) + g(0, 13, qk("d", 11)))
three = lambda c: f'<circle r="26" fill="{c}" {W}/>' + g(-9, -7, ball("#fff", 7.500, "", 0)) + g(10, -6, ball("#fff", 7.500, "", 0)) + g(0, 10, ball(OR, 8.500, "", 0))
FIG["lb"] = (C, three(B)); FIG["lb_bar"] = (C, three(R))

# 水のタンク(今の装置 直径39・高さ41、新しい装置 直径68・高さ71 を同じ縮尺で)
def tank(w, h, sensors):
    e = w * .14; s = f'<path d="M0 {e}V{h}A{w/2} {e} 0 0 0 {w} {h}V{e}" fill="#2E7FC2" fill-opacity=".9" {W}/><ellipse cx="{w/2}" cy="{e}" rx="{w/2}" ry="{e}" fill="#8FD3F5" {W}/>'
    n, m = sensors
    for j in range(m):
        for i in range(n):
            x = w * (i + .5) / n; y = e * 2.300 + (h - e * 2.300) * (j + .5) / m + e * (1 - ((x - w / 2) / (w / 2)) ** 2) ** .5 * .8
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.700" fill="{OR}"/>'
    return s
FIG["sk"] = ("-3 -3 45 52", tank(39, 41, (6, 5))); FIG["hk"] = ("-3 -3 74 85", tank(68, 71, (10, 9)))
FIG["cavity"] = ("0 0 90 104", f'<path d="M0 0H90V104H0Z" fill="#6E5B4B"/><path d="M12 98V32Q14 7 45 7Q76 7 78 32V98Z" fill="#1B1E2A" {W}/><path d="M45 14V92" stroke="{Y}" stroke-width="2.500"/><path d="M40 20L45 12L50 20M40 86L45 94L50 86" stroke="{Y}" stroke-width="2.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
FIG["ring"] = ("0 0 170 96", f'<rect x="2" y="2" width="166" height="92" rx="7" fill="#1E5E99" fill-opacity=".92" {W}/>' + "".join(f'<circle cx="{160}" cy="{y}" r="3.800" fill="{OR}"/>' for y in range(11, 92, 10)) + f'<path d="M78 48L146 18M78 48L146 78" stroke="{Y}" stroke-width="2.500" stroke-linecap="round"/><ellipse cx="146" cy="48" rx="9" ry="30" fill="{Y}" fill-opacity=".35" stroke="{Y}" stroke-width="3"/>' + f'<path d="M34 48H62" stroke="{B}" stroke-width="2.500" stroke-dasharray="5 5"/>' + g(8, 34, ghost(B), .5) + g(74, 48, star(Y, 11, 5, 8)))
mag = lambda a: g(0, 0, f'<path d="M-11 0V-15H11V0" fill="none" stroke="{R}" stroke-width="8"/><path d="M-15 0H-7M7 0H15" stroke="#fff" stroke-width="6"/>', 1, a)
FIG["trap"] = ("-50 -44 100 88", f'<rect x="-46" y="-40" width="92" height="80" rx="10" fill="{INK}" fill-opacity=".8" {W}/>' + g(0, -20, mag(0)) + g(0, 20, mag(180)) + g(0, 0, ball(R, 6.500, "-", 1.500)) + g(-30, 0, ball(R, 5, "", 1.2)) + g(30, 0, ball(R, 5, "", 1.2)))


# ---- 地図(海岸線は Natural Earth) ----
def geo(ext, size, extra):
    """ext=(西,東,南,北) を size幅のSVGの中に描く。extra(px) は (経度,緯度)→(x,y) を受け取って足す物を返す"""
    import cartopy.io.shapereader as sh
    from shapely.geometry import box
    w, e, so, n = ext; k = math.cos(math.radians((so + n) / 2)); H = size * (n - so) / ((e - w) * k)
    px = lambda lo, la: (round((lo - w) / (e - w) * size, 1), round((n - la) / (n - so) * H, 1))
    s = f'<rect width="{size}" height="{H:.1f}" fill="#20507E"/>'
    for r in sh.Reader(sh.natural_earth("10m", "physical", "land")).geometries():
        i = r.intersection(box(*(w, so, e, n)))
        for p in getattr(i, "geoms", [i]):
            if p.is_empty or p.geom_type != "Polygon": continue
            s += '<path fill-rule="evenodd" d="' + "".join("M" + "L".join("%s %s" % px(*c[:2]) for c in ring.coords) + "Z" for ring in [p.exterior, *p.interiors]) + '" fill="#7E9A78" stroke="#fff" stroke-width="1"/>'
    return f"0 0 {size} {H:.1f}", s + extra(px) + f'<rect x="1.500" y="1.500" width="{size-3}" height="{H-3:.1f}" fill="none" stroke="#fff" stroke-width="3"/>'
def lab(x, y, t, c="#fff", a="start"): return f'<text x="{x}" y="{y}" font-family="Noto Sans CJK JP" font-weight="900" font-size="15" text-anchor="{a}" fill="{c}" stroke="#111" stroke-width="3.500" paint-order="stroke">{t}</text>'
def atami(px):
    a, b = px(139.767, 35.681), px(139.078, 35.104)
    return f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{Y}" stroke-width="4" stroke-dasharray="7 5"/><circle cx="{a[0]}" cy="{a[1]}" r="6" fill="#fff" stroke="#111" stroke-width="1.500"/><circle cx="{b[0]}" cy="{b[1]}" r="6" fill="{Y}" stroke="#111" stroke-width="1.500"/>' + lab(a[0] + 10, a[1] - 6, "東京")
def t2k(px):
    a, b = px(140.6, 36.45), px(137.31, 36.426)
    return f'<path d="M{a[0]} {a[1]}L{b[0]+12} {b[1]}" stroke="{Y}" stroke-width="4" stroke-dasharray="7 5"/><circle cx="{a[0]}" cy="{a[1]}" r="6" fill="{B}" stroke="#111" stroke-width="1.500"/><circle cx="{b[0]}" cy="{b[1]}" r="6" fill="{Y}" stroke="#111" stroke-width="1.500"/>' + g((a[0] + b[0]) / 2 - 9, a[1] - 12, ghost(B), .42) + lab(a[0] - 4, a[1] - 13, "東海村", "#fff", "middle") + lab(b[0], b[1] + 23, "岐阜県", "#fff", "middle")
FIG["atami"] = geo((138.7, 140.7, 34.75, 35.95), 300, atami)
FIG["t2k_map"] = geo((136.2, 141.4, 34.7, 37.8), 340, t2k)


if __name__ == "__main__":
    os_.main()
