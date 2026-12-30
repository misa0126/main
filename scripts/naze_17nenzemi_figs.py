"""17年ゼミの回の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_17nenzemi_figs.py scripts/naze_17nenzemi_scenes.txt <作業フォルダ>
色: 黄=13と17、水色=関所(4)、薄赤=消える・危ない。部品は naze_majogari_figs.py、書き出しは naze_osu_figs.py、州の形は Natural Earth"""
import importlib.util, json, math, urllib.request
from pathlib import Path

spec = importlib.util.spec_from_file_location("my", Path(__file__).with_name("naze_myouji_figs.py"))
my = importlib.util.module_from_spec(spec)
my.lines_only = True
spec.loader.exec_module(my)
os_, P, L, CI, g, T, R = my.os_, my.P, my.L, my.CI, my.g, my.T, my.R
Y, RD, INK = my.Y, my.RD, my.INK
YE, PK, BL, OR = "#FFE45C", "#FF8082", "#7FE0FF", "#FFB04D"
W2 = 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round"'


def cic(body="#23232C", wing="#FFE3B0", vein="#F08A24", eye="#F0302E", tail=None, k=1):
    """上から見た周期ゼミ(黒い体・赤い目・オレンジの羽のすじ)"""
    s = "".join(L(d, "#fff", 6) + L(d, vein, 3.5) for d in ("M32 34L16 22", "M68 34L84 22", "M32 46L12 44", "M68 46L88 44"))
    s += P("M38 58Q36 90 50 104Q64 90 62 58Z", body, W2)
    s += "".join(L(f"M{40+i} {68+i*8}Q50 {73+i*8} {60-i} {68+i*8}", vein if tail is None else "#777", 2) for i in range(4))
    if tail:
        s += P("M37 78Q34 104 50 110Q66 104 63 78Q50 86 37 78Z", tail, W2) + "".join(CI(x, y, 2.6, "#E3DDCB", "") for x, y in ((44, 92), (52, 98), (57, 90), (47, 103)))
    for m in (0, 1):
        w = P("M36 36Q10 52 8 92Q9 108 22 108Q40 92 44 52Z", wing, f'opacity=".93" stroke="{vein}" stroke-width="3"') + L("M38 42Q20 66 16 100M34 60L14 74M30 76L16 92", vein, 1.8)
        s += w if not m else f'<g transform="translate(100 0) scale(-1 1)">{w}</g>'
    s += P("M28 34Q28 16 50 16Q72 16 72 34Q72 54 50 56Q28 54 28 34Z", body, W2) + P("M32 20Q34 6 50 6Q66 6 68 20Q60 26 50 26Q40 26 32 20Z", body, W2)
    return s + CI(30, 15, 6.5, eye, W2) + CI(70, 15, 6.5, eye, W2) + CI(28.5, 13, 1.8, "#fff", "") + CI(68.5, 13, 1.8, "#fff", "") + g(0, 0, "", k)


CV = "4 0 92 114"
GR = dict(body="#7A808C", wing="#C9CDD6", vein="#8D94A1", eye="#A7ADB8")


def plate(s, c="#fff"):
    return R(4, 114, 92, 40, c, 9, 'stroke="#2B2B33" stroke-width="2.5"') + T(50, 144, s, 30)


def num(n, gray=False):
    c = "#C9CDD6" if gray else YE if n in (13, 17) else "#fff"
    return ("1 0 98 158", (cic(**GR) if gray else cic()) + plate(f"{n}年", c))


def grid(n, per, dx=70, dy=62, k=.62, draw=cic):
    return (f"-2 -2 {per*dx+4} {math.ceil(n/per)*dy+14}", "".join(g(i % per * dx, i // per * dy, draw(), k) for i in range(n)))


def group(n):
    s = "".join(g(x, y, cic(), .5) for x, y in ((0, 0), (46, 0), (92, 0), (23, 50), (69, 50)))
    return ("-2 -2 146 160", s + g(20, 0, plate(f"{n}年", YE if n in (13, 17) else "#fff")))


def kid(eye="#F4F1E8", c="#B9793F", sleep=False):
    """土の中の幼虫(横向き。大きな前足)"""
    d = "#8A5426"
    s = "".join(L(p, d, 7) for p in ("M58 78L48 100L36 102", "M78 82L76 104L64 107", "M98 78L106 100L118 103"))
    s += P("M56 40Q92 22 128 44Q150 62 138 80Q112 98 70 88Q48 78 56 40Z", c, W2)
    s += "".join(L(f"M{92+i*13} {34+i*4}Q{100+i*12} 62 {90+i*13} {90-i*3}", d, 3) for i in range(4)) + P("M70 38Q96 34 100 62Q84 72 72 60Z", "#D79A5C", f'stroke="{d}" stroke-width="2.5"')
    s += P("M66 34Q30 24 20 54Q22 84 58 86Q74 64 66 34Z", "#CB8A4C", W2)
    s += P("M36 78Q14 84 8 104L22 108Q26 96 48 90Z", d, W2) + L("M10 104L4 112M18 107L16 115", d, 4)
    if sleep:
        return s + L("M28 55Q35 62 42 55", INK, 4) + T(20, 20, "Z", 26, "#fff") + T(42, 6, "Z", 18, "#fff")
    return s + CI(35, 52, 10, eye, 'stroke="#2B2B33" stroke-width="2.5"') + CI(33, 49, 2.6, "#fff", "") + L("M26 72Q33 77 40 73", INK, 3)


KV = "0 16 150 102"


def ground(w, h, top, inside):
    return R(0, top, w, h - top, "#6B4A2E", 10) + P(f"M0 {top+12}V{top}Q{w/2} {top-7} {w} {top}V{top+12}Q{w/2} {top+4} 0 {top+12}Z", "#6E9A55") + inside


def kid_root():
    s = P("M106 -2H132V34H106Z", "#8A5A36", W2) + "".join(L(d, "#C99A66", w) for d, w in (("M112 34Q104 60 80 74", 9), ("M126 34Q134 66 168 84", 9), ("M119 36Q122 70 112 108", 8), ("M92 66Q80 88 74 112", 5), ("M150 72Q152 94 164 112", 5)))
    return ("-3 -5 206 136", ground(200, 128, 28, s) + g(8, 60, kid(), .56))


def hole():
    s = P("M44 40Q42 80 56 112H96Q88 74 92 40Z", "#2E2016", "") + P("M140 40Q138 70 146 96H176Q170 66 176 40Z", "#2E2016", "")
    return ("-3 -8 226 134", ground(220, 122, 40, s) + g(36, -2, f'<g transform="rotate(-0)">{kid()}</g>', .5) + g(118, 44, kid(), .42))


def bird(mode=""):
    c, bl = "#4F7FB0", "#F4E3C6"
    r = 52 if mode == "full" else 38
    s = P("M104 66L150 44L144 78Z", c, W2) + L("M62 118V136H52M78 118V136H68", OR, 5)
    s += CI(70, 82, r, c, W2) + CI(64, 90, r * .7, bl, "") + CI(48, 38, 27, c, W2)
    s += (P("M24 32L-6 22L22 40ZM22 44L-2 60L28 50Z", OR, W2) if mode == "hungry" else P("M24 34L-2 42L25 49Z", OR, W2))
    s += L("M36 34Q42 40 48 34", INK, 4) if mode == "full" else CI(41, 34, 6.5, "#fff", "") + CI(39, 34, 3.6, INK, "")
    if mode == "hungry":
        s += L("M32 24L48 21", INK, 4) + T(106, 30, "!", 34, PK)
    else:
        s += P("M84 66Q116 70 112 100Q92 104 82 86Z", "#37608C", "")
    return ("-12 4 168 136", s)


def enemy(n, q=False):
    c = "#6C7280" if q else "#8E5FA8"
    s = P("M14 40L22 6L42 24Q50 21 58 24L78 6L86 40Q94 92 50 94Q6 92 14 40Z", c, W2)
    if q:
        return ("2 0 96 98", s + T(50, 74, "?", 52, "#fff"))
    s += P("M26 42L46 50L28 58ZM74 42L54 50L72 58Z", "#fff", "") + CI(37, 51, 3.5, INK, "") + CI(63, 51, 3.5, INK, "") + P("M34 72H66L60 82L54 73L50 82L46 73L40 82Z", "#fff", "")
    return ("2 0 96 140", s + R(8, 100, 84, 36, "#fff", 8, 'stroke="#2B2B33" stroke-width="2.5"') + T(50, 128, f"{n}年", 27))


def tatami():
    s = R(0, 0, 360, 180, "#B9C27A", 3) + R(0, 0, 360, 13, "#3F5B3A", 0, "") + R(0, 167, 360, 13, "#3F5B3A", 0, "")
    return ("-3 -3 366 186", s + "".join(f'<ellipse cx="{9+c*11.8:.1f}" cy="{20+r*7.4:.1f}" rx="3.9" ry="2.7" fill="#23232C"/><circle cx="{6+c*11.8:.1f}" cy="{20+r*7.4:.1f}" r="1.1" fill="#F0302E"/>' for r in range(20) for c in range(30)))


def eggs():
    s = L("M-4 66Q90 46 200 26", "#fff", 21) + L("M-4 66Q90 46 200 26", "#8A5A36", 16) + L("M150 36Q170 60 190 66", "#8A5A36", 6) + P("M188 62Q212 56 220 78Q198 86 188 62Z", "#6E9A55", W2)
    for i in range(3):
        s += g(26 + i * 42, 48 - i * 9, L("M0 6L26 -1", "#4A2E1A", 12) + "".join(f'<ellipse cx="{4+j*6}" cy="{5-j*1.6}" rx="2.6" ry="5.4" transform="rotate(20 {4+j*6} {5-j*1.6})" fill="#FFF6DC"/>' for j in range(4)))
    return ("-8 0 232 92", s)


def gate():
    s = R(4, 14, 18, 96, "#4E8FB3", 4) + R(118, 14, 18, 96, "#4E8FB3", 4) + R(-4, 0, 148, 22, BL, 6) + CI(70, 11, 6, "#fff", "")
    s += R(22, 56, 44, 11, "#fff", 3) + R(74, 56, 44, 11, "#fff", 3) + "".join(R(x, 56, 9, 11, PK, 0, "") for x in (30, 48, 80, 98))
    return ("-8 -4 156 118", s)


def scale():
    s = R(10, 108, 150, 26, "#D9DEE7", 8) + R(0, 128, 170, 16, "#9AA3B2", 6) + R(56, 113, 58, 16, "#fff", 4, "") + L("M85 128L96 116", RD, 4)
    return ("-4 -4 178 152", s + g(10, -8, kid(), 1))


def dots666():
    hot = {101, 260, 433, 590}
    s = "".join(CI(6 + i % 37 * 11, 6 + i // 37 * 11, 6.5 if i in hot else 3.8, "#FF4B4B" if i in hot else "#D6D2C4", "") for i in sorted(range(666), key=lambda i: i in hot))
    return ("-2 -2 412 204", s)


def tile(n, on=True, q=False):
    c = YE if n in (13, 17, 19) and on else "#fff" if on else "#6C7280"
    return R(0, 0, 92, 92, c, 12, 'stroke="#2B2B33" stroke-width="3"' + ("" if on else ' opacity=".6"')) + T(46, 62, "?" if q else n, 46, INK if on else "#A7ADB8")


def tiles(ns, off=(), q=(), plain=False):
    s = "".join(g(i * 102, 0, tile(n, n not in off, n in q) if not plain else tile(n).replace(YE, "#fff")) for i, n in enumerate(ns))
    return (f"-3 -3 {len(ns)*102-4} 98", s)


def meet(a, b):
    """0〜80年の目もり。a年ごと・b年ごとに出る年に印、重なる年は赤い輪"""
    X, s = lambda t: 70 + t * 11, ""
    for y, n in ((34, a), (104, b)):
        c = YE if n in (13, 17) else "#fff"
        s += L(f"M70 {y}H960", "#ffffff99", 4) + T(30, y + 13, f"{n}年", 34, c)
        s += "".join(g(X(t) - 24, y - 28, cic(), .48) for t in range(n, 80, n))
    s += "".join(f'<ellipse cx="{X(t)}" cy="69" rx="38" ry="74" fill="none" stroke="{PK}" stroke-width="7"/>' for t in range(1, 80) if t % a == 0 and t % b == 0)
    return ("-8 -8 980 156", s)


def fork():
    return L("M40 92V58M40 58Q40 34 14 28M40 58Q40 34 66 28", "#fff", 8) + CI(40, 58, 9, PK, W2) + g(-8, -10, tile(13), .42) + g(50, -10, tile(17), .42)


def spores():
    s = "".join(CI(x, y, 15, "#F3EEDC", 'stroke="#C9BF9F" stroke-width="3"') + CI(x - 4, y - 4, 4, "#fff", "") for x, y in ((44, 84), (84, 104), (126, 82), (164, 104), (104, 66)))
    return ("-3 -8 206 142", ground(200, 130, 30, s) + T(150, 60, "Z", 24, "#fff") + T(172, 46, "Z", 17, "#fff"))


def start(ok):
    s = L("M54 -4V164", "#fff", 7)
    for i, n in enumerate((12, 13, 15, 17)):
        s += g(8 if ok else (8, 96, 44, 150)[i], i * 41, f'<g transform="rotate(90 24 24)">{g(0, 0, cic(), .4)}</g>') + T(-24, i * 41 + 32, n, 26, YE if n in (13, 17) else "#fff") + (L(f"M66 {i*41+22}H120M120 {i*41+22}l-10 -8M120 {i*41+22}l-10 8", "#fff", 4) if ok else "")
    return ("-46 -8 250 180", s)


def map_us(path_dir):
    """アメリカ東部。17年が多い州=黄、13年が多い州=オレンジ(資料の群れの分布を、多いほうで塗り分けた)"""
    f = path_dir / "ne_50m_admin_1_states_provinces.geojson"
    if not f.exists():
        urllib.request.urlretrieve("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/" + f.name, f)
    n17 = set("New York|Pennsylvania|New Jersey|Delaware|Maryland|West Virginia|Virginia|Ohio|Indiana|Illinois|Kentucky|Iowa|Kansas|Nebraska|Michigan|Wisconsin|Connecticut|Massachusetts".split("|"))
    n13 = set("Alabama|Arkansas|Georgia|Louisiana|Mississippi|Missouri|South Carolina|Tennessee|North Carolina|Oklahoma".split("|"))
    s = ""
    for ft in json.loads(f.read_text(encoding="utf-8"))["features"]:
        p, ge = ft["properties"], ft["geometry"]
        if p.get("admin") != "United States of America" or p["name"] in ("Alaska", "Hawaii"):
            continue
        c = YE if p["name"] in n17 else OR if p["name"] in n13 else "#7C8594"
        d = ""
        for po in ([ge["coordinates"]] if ge["type"] == "Polygon" else ge["coordinates"]):
            if max(x for x, _ in po[0]) > -101.5:
                d += "M" + "L".join(f"{(x+104)*8:.1f} {(49.5-y)*10:.1f}" for x, y in po[0]) + "Z"
        if d:
            s += P(d, c, 'stroke="#2B2B33" stroke-width="1.6"')
    return ("-4 -4 300 252", s)


ALL = list(range(10, 21))
two = ("-2 0 196 116", g(0, 0, cic()) + g(96, 0, cic("#3C2A4A", "#D9C7F2", "#8E5FA8")))
one = lambda s, vb=CV: (vb, s)
F = os_.FIG
F.clear()
F.update({
    "cic": one(cic()), "cic_gray": one(cic(**GR)), "cic_b": one(cic(vein="#D9601F")), "cic_s": one(cic(vein="#FFC23C")), "cic_mold": one(cic(tail="#FFFDF4")),
    **{f"c{n}": num(n) for n in (9, 12, 13, 15, 16, 17, 18, 21)}, "c16_gray": num(16, True), **{f"g{n}": group(n) for n in (12, 13, 15, 17)},
    "cics12": grid(12, 4), "c_two": two, "pair": ("1 0 200 158", num(13)[1] + g(102, 0, num(17)[1])),
    "kid": one(kid(), KV), "kid_white": one(kid(), KV), "kid_red": one(kid("#F0302E"), KV), "kid_sleep": one(kid(sleep=True), "0 -16 150 134"), "kid_root": kid_root(), "hole": hole(),
    "bird": bird(), "bird_full": bird("full"), "bird_hungry": bird("hungry"), **{f"e{n}": enemy(n) for n in (2, 3, 4, 6)}, "e_q": enemy(0, True),
    "tatami": tatami(), "eggs": eggs(), "gate": gate(), "scale": scale(), "dots666": dots666(), "spores": spores(),
    "sim0": tiles(ALL, plain=True), "sim1": tiles(ALL, [n for n in ALL if n not in (13, 17, 19)], (19,)), "sim2": tiles(ALL, [n for n in ALL if n not in (13, 17)]), "sim3": tiles(ALL, [n for n in ALL if n not in (13, 17, 19)]),
    "tiles": tiles((13, 17)), "meet_a": meet(12, 18), "meet_b": meet(13, 17), "forks5": ("-14 -16 522 114", "".join(g(i * 102, 0, fork()) for i in range(5))),
    "start_ok": start(True), "start_ng": start(False),
})
# ---- 2026年12月30日の組み直しで足した大きな図 ----
cor = lambda w, h: f'<path d="M0 0h1v1H0ZM{w-1} {h-1}h1v1h-1Z" fill="#fff" fill-opacity=".02"/>'
box = lambda w, h, s: (f"-3 -3 {w+6} {h+6}", cor(w, h) + s)
tip = lambda x, y, a, c="#fff", w=6: L("".join(f"M{x} {y}L{x-14*math.cos(a+d):.1f} {y-14*math.sin(a+d):.1f}" for d in (.6, -.6)), c, w)
AR = lambda x1, y1, x2, y2, c="#fff", w=6: L(f"M{x1} {y1}L{x2} {y2}", c, w) + tip(x2, y2, math.atan2(y2 - y1, x2 - x1), c, w)


def cal17():
    """17年分の升目。1年目だけセミがいっぱい、あとの16年は空っぽ"""
    s = ""
    for i in range(17):
        x, y = (i % 6) * 66, i // 6 * 66
        s += R(x, y, 60, 60, "#FFF6DC" if i == 0 else "#2B3246", 8, 'stroke="#fff" stroke-width="2.5"')
        if i == 0:
            s += "".join(g(x + 4 + (j % 3) * 17, y + 6 + j // 3 * 25, cic(), .19) for j in range(6))
        else:
            s += T(x + 30, y + 41, i + 1, 27, "#8D94A1")
    return box(390, 192, s)


def div17():
    """17個のケーキは、2人でも3人でも…きれいに分けられない(13も同じ)"""
    s = ""
    for r, n in enumerate((13, 17)):
        s += T(30, r * 92 + 50, n, 42, YE)
        for i in range(n):
            s += CI(84 + (i % 9) * 34, r * 92 + 18 + i // 9 * 36, 13, YE if i < n - 1 else PK, W2)
    return box(380, 172, s)


def life():
    """17年の輪。土の上はほんのすこし"""
    C, r = 110, 88
    pt = lambda a, k=r: (C + k * math.sin(a), C - k * math.cos(a))
    x1, y1 = pt(.24); x0, y0 = pt(-.24)
    s = f'<path d="M{x1:.1f} {y1:.1f}A{r} {r} 0 1 1 {x0:.1f} {y0:.1f}" stroke="#8A5A36" stroke-width="26" fill="none"/>' + f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" stroke="{YE}" stroke-width="26" fill="none"/>'
    s += "".join(L(f"M{pt(2*math.pi*i/17+.18,76)[0]:.1f} {pt(2*math.pi*i/17+.18,76)[1]:.1f}L{pt(2*math.pi*i/17+.18,100)[0]:.1f} {pt(2*math.pi*i/17+.18,100)[1]:.1f}", "#2B2B33", 2.5) for i in range(17))
    return box(220, 220, s + g(62, 74, kid(), .62))


def siege():
    """まわりの敵がみんなセミをねらう"""
    s = g(150, 58, cic(), .9)
    s += g(8, 4, bird(), .56) + g(16, 128, enemy(0)[1].split("<rect")[0], .8) + g(306, 6, bird("hungry"), .56).replace(T(106, 30, "!", 34, PK), "") + g(300, 128, enemy(0)[1].split("<rect")[0], .8)
    return box(390, 216, s + AR(104, 50, 142, 76, PK) + AR(104, 164, 142, 138, PK) + AR(290, 50, 252, 76, PK) + AR(290, 164, 252, 138, PK))


def onigiri600():
    s = ""
    for i in range(600):
        x, y, on = i % 40 * 9.6, i // 40 * 12.6, i < 10
        s += f'<path d="M{x+4:.1f} {y}L{x+8.4:.1f} {y+9}H{x-.4:.1f}Z" fill="{"#FF5A5A" if on else "#fff"}" stroke="{"#FF5A5A" if on else "#fff"}" stroke-width="1.6" stroke-linejoin="round"/>' + ("" if on else R(round(x + 2.4, 1), y + 5, 3.2, 4.2, "#2B2B33", 0, ""))
    return box(384, 190, s)


def swarm(late=False):
    """群れ。上の8匹は食べられ、残りは助かる / late=1匹だけ遅れてきた"""
    s = ""
    if not late:
        for i in range(48):
            s += g(i % 12 * 32, i // 12 * 44, cic(**GR) if i < 7 else cic(), .32)
        return box(384, 184, s)
    s += "".join(g(i % 6 * 30, i // 6 * 42, cic(), .3) for i in range(24)) + L("M196 -2V176", "#ffffff88", 4)
    return box(390, 180, s + g(220, 60, cic(), .62) + g(290, 26, bird("hungry"), .72))


def hits(a, foes):
    """0〜40年の目もり。セミの年と、敵の年。重なる年を赤い輪で囲む"""
    X, H, s = lambda t: 62 + t * 8, 46, ""
    for r, n in enumerate((a, *foes)):
        y, c = 24 + r * H, YE if n in (13, 17) else "#fff"
        s += L(f"M62 {y}H384", "#ffffff66", 3) + T(24, y + 9, f"{n}年", 25, c)
        for t in range(n, 41, n):
            s += g(X(t) - 15, y - 18, cic(), .3) if r == 0 else CI(X(t), y, 6.5, "#B98AD6", W2)
            if r and t % a == 0:
                s += CI(X(t), y, 14, "none", f'stroke="{PK}" stroke-width="5"')
    return box(390, 24 + len(foes) * H + 24, s)


def child16(step):
    """15年のお父さんと17年のお母さん → 16年の子"""
    n = lambda x, y, m: g(x, y, num(m)[1], .72)
    s = cor(380, 226) + n(60, 0, 15) + n(248, 0, 17) + P("M190 60Q168 42 176 30Q184 22 190 34Q196 22 204 30Q212 42 190 60Z", PK, W2)
    if step:
        s += L("M190 70V104", "#fff", 6) + tip(190, 106, math.pi / 2) + g(154, 112, num(16)[1], .72)
    return ("-3 -3 386 232", s)


def sap(twice):
    """根の汁の栄養。1年ごとに山が1つ(実験は1年に2つ)"""
    s = L("M10 4V166H376", "#fff", 5)
    years = 3
    for i in range(years):
        x = 14 + i * 120
        s += L(f"M{x+120} 158V174", "#fff", 4) + T(x + 60, 204, f"{i+1}年目", 26, "#fff")
        for j in ((0,) if not (twice and i == 1) else (0, 1)):
            w = 120 if not (twice and i == 1) else 60
            a = x + j * w
            s += P(f"M{a} 150C{a+w*.18} 150 {a+w*.2} 30 {a+w*.38} 30C{a+w*.58} 30 {a+w*.62} 150 {a+w} 150Z", YE if not (twice and i == 1) else PK, "")
    return box(384, 210, s)


def blocks(n):
    """13=4×3+1、17=4×4+1 を積み木で"""
    s, k = "", (n - 1) // 4
    for i in range(k):
        s += "".join(R(i * 82 + (j % 2) * 34, j // 2 * 34, 31, 31, BL, 4, W2) for j in range(4))
    return box(376, 70, s + R(k * 82, 17, 31, 31, YE, 4, W2))


def gates(marks=()):
    """0〜17年の道と、4年ごとの関所"""
    X, s = lambda t: 10 + t * 21.5, L("M4 150H384", "#C99A66", 9)
    for t in (4, 8, 12, 16):
        s += g(X(t) - 26, 100, gate()[1], .37) + T(X(t), 190, f"{t}年", 24, BL)
    s += g(-2, 108, kid(), .36)
    for t, c in marks:
        s += L(f"M{X(t)} 92V60", c, 5) + tip(X(t), 60, -math.pi / 2, c, 5) + g(X(t) - 23, 0, cic(), .46)
    return box(390, 196, s)


def eyes3():
    """白い目が、次の春の前に赤くなる"""
    s = g(0, 40, kid(), 1.1) + g(216, 40, kid("#F0302E"), 1.1) + AR(172, 100, 206, 100)
    return box(382, 172, s)


def height():
    """関所の身長制限。線にとどかない子ととどく子"""
    s = L("M0 176H380", "#fff", 5) + g(206, 40, gate()[1], 1.12) + L("M20 78H190", PK, 5) + g(20, 116, kid(), .5) + g(98, 68, kid("#F0302E"), .92)
    return box(384, 180, s)


def coldrow(step):
    """寒い年が続いて土の中で足止め → 暖かい年にそろって出る"""
    w = "#9FC7E8" if not step else "#FFE2A0"
    s = R(0, 0, 380, 88, w, 0, "") + P("M0 84Q190 72 380 84V200H0Z", "#6B4A2E", "") + P("M0 84Q190 72 380 84V98Q190 86 0 98Z", "#fff" if not step else "#6E9A55", "")
    if not step:
        s += "".join(L(f"M{x} {y-9}V{y+9}M{x-8} {y-4.5}L{x+8} {y+4.5}M{x-8} {y+4.5}L{x+8} {y-4.5}", "#fff", 3) for x, y in ((40, 30), (110, 52), (176, 24), (246, 50), (320, 28)))
        s += "".join(g(24 + i * 88, 118, kid(sleep=True), .5) for i in range(4))
    else:
        s += CI(334, 36, 20, YE, "") + "".join(g(14 + i * 74, 14 + (i % 2) * 8, cic(), .54) for i in range(4))
        s += "".join(P(f"M{40+i*74} 86h20q-4 40 2 62h-24q6 -22 2 -62Z", "#2E2016", "") for i in range(4))
    return box(380, 200, f'<clipPath id="cr{step}"><rect width="380" height="200" rx="10"/></clipPath><g clip-path="url(#cr{step})">{s}</g>')


def tree390():
    """1つの先祖から3つの仲間へ。どの仲間にも13年と17年"""
    s = CI(190, 196, 10, "#fff", "") + L("M190 196V150M190 150H64V112M190 150V112M190 150H316V112", "#fff", 7)
    for i, v in enumerate(("#D9601F", "#F08A24", "#FFC23C")):
        x = 64 + i * 126
        s += g(x - 27, 48, cic(vein=v), .54) + g(x - 48, 0, tile(13), .46) + g(x + 6, 0, tile(17), .46)
    return box(384, 206, s)


def fate():
    """いろいろな群れのうち、早すぎた者・混ざった者が消えて、13と17が残る"""
    s = ""
    for i, n in enumerate(ALL):
        x, y = i % 6 * 66 + (33 if i > 5 else 0), i // 6 * 104
        s += g(x, y, num(n, n not in (13, 17))[1], .62)
    return box(392, 206, s)


F.update({"cal17": cal17(), "div17": div17(), "life": life(), "siege": siege(), "onigiri600": onigiri600(), "swarm": swarm(), "late": swarm(True), "hits12": hits(12, (2, 3, 4, 6)), "hits13": hits(13, (3,)),
          "child0": child16(0), "child1": child16(1), "sap1": sap(False), "sap2": sap(True), "blk13": blocks(13), "blk17": blocks(17), "gates": gates(), "gates13": gates(((13, YE),)), "gates17": gates(((13, YE), (17, YE))),
          "early": gates(((13, PK), (17, "#fff"))), "eyes3": eyes3(), "height": height(), "cold0": coldrow(0), "cold1": coldrow(1), "tree390": tree390(), "fate": fate()})
if __name__ == "__main__":
    import sys
    F["map_us"] = map_us(Path(sys.argv[2]))
    os_.main()
