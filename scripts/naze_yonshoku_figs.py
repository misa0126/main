"""四色定理の回の自作の図。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_yonshoku_figs.py scripts/naze_yonshoku_scenes.txt <作業フォルダ> <ne_10m_admin_1 の geojson>
ぬり分けた図は全部、となりどうしが同じ色でないことをプログラムで確かめてから描く。
色: 赤・青・緑・黄=4つの色、紫=5色目・部品、灰=まだぬっていない国。書き出しは naze_osu_figs.py を使う"""
import importlib.util, json, math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import MultiPoint, Point, Polygon, box, shape
from shapely.ops import unary_union, voronoi_diagram

spec = importlib.util.spec_from_file_location("osu_figs", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
g, INK = os_.g, os_.INK
R, B, G, Y, PU, GY, OR = "#FF6B6B", "#4DB8F0", "#6BCB6B", "#FFE066", "#B98BF0", "#C9D0DA", "#FFA64D"
C4 = [R, B, G, Y]
C6 = [R, B, G, Y, PU, OR]


def path(geom, f=lambda x, y: (x, y)):
    d = ""
    for p in getattr(geom, "geoms", [geom]):
        if p.geom_type != "Polygon":
            continue
        for ring in [p.exterior, *p.interiors]:
            d += "M" + "L".join("%.1f %.1f" % f(*c[:2]) for c in ring.coords) + "Z"
    return d


def cell(geom, c, f=lambda x, y: (x, y), w=2.6, extra=""):
    return f'<path d="{path(geom, f)}" fill="{c}" fill-rule="evenodd" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def adjacency(cells, eps=1e-3):
    n = len(cells)
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i):
            if cells[i].distance(cells[j]) < eps and cells[i].buffer(eps).intersection(cells[j].buffer(eps)).area > 40 * eps * eps + eps * .5:
                adj[i].add(j), adj[j].add(i)
    return adj


def coloring(adj, k=4, fixed=None):
    n, col = len(adj), dict(fixed or {})

    def go():
        left = [i for i in range(n) if i not in col]
        if not left:
            return True
        i = max(left, key=lambda i: (len({col[j] for j in adj[i] if j in col}), len(adj[i])))
        for c in range(k):
            if all(col.get(j) != c for j in adj[i]):
                col[i] = c
                if go():
                    return True
                del col[i]
        return False
    assert go(), "ぬれない"
    assert all(col[i] != col[j] for i in range(n) for j in adj[i])
    return [col[i] for i in range(n)]


# ---- ひとつの島の地図(ボロノイ図)。点を1つ抜くと、まわりの国がすき間をうめる=しぼませて消した地図 ----
ISLAND = Polygon([(100 + (88 + 7 * math.sin(3 * t) + 5 * math.sin(5 * t + 1)) * math.cos(t), 80 + (68 + 5 * math.sin(4 * t)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)[:-1]])


def sites(seed, n):
    rng, pts = np.random.default_rng(seed), []
    while len(pts) < n:
        p = rng.uniform([10, 10], [190, 150])
        if ISLAND.buffer(-7).contains(Point(p)) and all(np.hypot(*(p - q)) > 20 for q in pts):
            pts.append(p)
    return [tuple(p) for p in pts]


def cells_of(pts):
    v = voronoi_diagram(MultiPoint(pts), envelope=box(-200, -200, 400, 400))
    return [next(c for c in v.geoms if c.covers(Point(p))).intersection(ISLAND) for p in pts]


def pick(deg):
    """中の国で、となりがちょうど deg 個のものがある地図。その国を最後の点にして返す"""
    for seed in range(4000):
        pts = sites(seed, 15)
        cs = cells_of(pts)
        if any(c.geom_type != "Polygon" for c in cs):
            continue
        adj = adjacency(cs)
        for i, c in enumerate(cs):
            if len(adj[i]) == deg and c.distance(ISLAND.boundary) > 12 and c.area > (420 if deg > 3 else 150) and Point(pts[i]).distance(Point(100, 80)) < 45:
                return pts[:i] + pts[i + 1:] + [pts[i]]
    raise SystemExit("見つからない")


def island(cs, cols, mark=None, dot=None, mw=6):
    s = "".join(cell(c, k) for c, k in zip(cs, cols)) + f'<path d="{path(ISLAND)}" fill="none" stroke="#fff" stroke-width="3.5"/>'
    if mark is not None:
        s += f'<path d="{path(mark)}" fill="none" stroke="#fff" stroke-width="{mw+3}" stroke-linejoin="round"/><path d="{path(mark)}" fill="none" stroke="{PU}" stroke-width="{mw}" stroke-linejoin="round"/>'
    if dot:
        s += f'<circle cx="{dot[0]:.1f}" cy="{dot[1]:.1f}" r="4.5" fill="{PU}" stroke="#fff" stroke-width="2"/>'
    return s


FIG = {}
VI = "1 2 198 156"
P3, P5 = pick(3), pick(5)
for tag, P in (("a", P3), ("e", P5)):
    full, less = cells_of(P), cells_of(P[:-1])
    af, al = adjacency(full), adjacency(less)
    k = 4 if tag == "a" else 6
    col = coloring(al, 4 if tag == "a" else 5)
    if tag == "e":  # となり5つが5色になるぬり方(6色目が余る)
        nb = sorted(af[-1] if isinstance(af, dict) else af[len(P) - 1])
        import itertools
        for perm in itertools.permutations(range(5)):
            fx = dict(zip(nb, perm))
            try:
                col = coloring(al, 5, fx)
                break
            except AssertionError:
                continue
        assert len({col[i] for i in nb}) == 5
    pal = C4 if tag == "a" else C6
    assert all(col[i] != col[j] for i in range(len(col)) for j in af[i] if j < len(col))
    free = next(c for c in range(k) if c not in {col[j] for j in af[len(P) - 1]})
    grey = [GY] * len(full)
    FIG[tag + "_grey"] = (VI, island(full, grey))
    FIG[tag + "_mark"] = (VI, island(full, grey[:-1] + ["#fff"], full[-1]))
    FIG[tag + "_gone"] = (VI, island(less, grey[:-1], None, P[-1]))
    FIG[tag + "_rest"] = (VI, island(less, [pal[c] for c in col], None, P[-1]))
    FIG[tag + "_back"] = (VI, island(full, [pal[c] for c in col] + ["#fff"], full[-1]))
    FIG[tag + "_done"] = (VI, island(full, [pal[c] for c in col] + [pal[free]], full[-1], None, 4))
full = cells_of(P5)
FIG["map4"] = (VI, island(full, [C4[c] for c in coloring(adjacency(full), 4)]))
for n in (10, 6, 2):
    cs = cells_of(P5[-n:])
    FIG[f"step{n}"] = (VI, island(cs, [GY] * n))
    FIG[f"step{n}c"] = (VI, island(cs, [C6[c] for c in coloring(adjacency(cs), 6)]))
# 部品(となり合う4つの国)が入った地図
af = adjacency(full)
part = [14, *sorted(af[14])[:3]]
FIG["parts_in"] = (VI, island(full, [PU if i in part else GY for i in range(15)], unary_union([full[i].buffer(.05) for i in part]), None, 4))
# 110か国くらいのごちゃごちゃした地図
rng = np.random.default_rng(3)
big = []
while len(big) < 110:
    p = rng.uniform([10, 10], [190, 150])
    if ISLAND.buffer(-3).contains(Point(p)) and all(np.hypot(*(p - q)) > 8.6 for q in big):
        big.append(p)
bc = cells_of([tuple(p) for p in big])
thin = lambda cs, cols: "".join(cell(c, k, w=1.1) for c, k in zip(cs, cols)) + f'<path d="{path(ISLAND)}" fill="none" stroke="#fff" stroke-width="3"/>'
FIG["big_grey"] = (VI, thin(bc, ["#F2F4F7"] * 110))
FIG["big4"] = (VI, thin(bc, [C4[c] for c in coloring(adjacency(bc), 4)]))


# ---- 輪の図 ----
def sector(r0, r1, a0, a1, cx=80, cy=80):
    t = np.radians(np.linspace(a0, a1, max(3, int(abs(a1 - a0) / 3))))
    out = [(cx + r1 * math.cos(x), cy - r1 * math.sin(x)) for x in t]
    inn = [(cx + r0 * math.cos(x), cy - r0 * math.sin(x)) for x in t[::-1]] if r0 else [(cx, cy)]
    return Polygon(out + inn)


disc = lambda r, cx=80, cy=80: Point(cx, cy).buffer(r, 48)


def draw(regs, check=True, outer=None):
    """regs: (図形, 色) の列。色のついた国どうしが同じ色でとなり合っていないか確かめる"""
    if check:
        for i, (a, ca) in enumerate(regs):
            for b, cb in regs[:i]:
                if ca == cb and ca not in ("#fff", GY, PU):
                    assert a.buffer(.05).intersection(b.buffer(.05)).area < .3, ("同じ色がとなり合う", ca)
    return "".join(cell(a, c, w=3) for a, c in regs) + (f'<circle cx="80" cy="80" r="{outer}" fill="none" stroke="#fff" stroke-width="3.5"/>' if outer else "")


V = "0 0 160 160"
FIG["corner"] = ("-3 -3 166 166", draw([(box(0, 0, 80, 80), R), (box(80, 80, 160, 160), R), (box(80, 0, 160, 80), B), (box(0, 80, 80, 160), B)]) + f'<circle cx="80" cy="80" r="13" fill="none" stroke="#fff" stroke-width="9"/><circle cx="80" cy="80" r="13" fill="none" stroke="{PU}" stroke-width="5"/>')
FIG["border"] = ("-3 -3 166 106", draw([(box(0, 0, 80, 100), R), (box(80, 0, 160, 100), B)]) + f'<path d="M80 0V100" stroke="#fff" stroke-width="9"/><path d="M80 0V100" stroke="{PU}" stroke-width="5"/>')
hue = ["#FF6B6B", "#FFA64D", "#FFE066", "#A8D94F", "#6BCB6B", "#4FD0B8", "#4DB8F0", "#6C8CF5", "#B98BF0", "#F28BC5"]
FIG["pizza10"] = (V, draw([(sector(0, 74, i * 36, i * 36 + 36), hue[i]) for i in range(10)], outer=74))
FIG["exclave"] = ("-3 -3 206 126", draw([(Polygon([(0, 0), (70, 0), (80, 60), (60, 120), (0, 120)]), R), (Polygon([(70, 0), (140, 0), (130, 70), (80, 60)]), B), (Polygon([(80, 60), (130, 70), (150, 120), (60, 120)]), G)]) + draw([(box(150, 0, 200, 50), R)]) + f'<path d="M36 40Q90 -18 172 24" stroke="#fff" stroke-width="8" fill="none"/><path d="M36 40Q90 -18 172 24" stroke="{PU}" stroke-width="5" fill="none" stroke-dasharray="9 7"/>')
FIG["k2"] = (V, draw([(sector(0, 74, 90, 270), R), (sector(0, 74, -90, 90), B)], outer=74))
T = [(90, 210), (210, 330), (330, 450)]
FIG["k3"] = (V, draw([(sector(0, 74, a, b), c) for (a, b), c in zip(T, (R, B, G))], outer=74))
k4 = [(sector(26, 74, a, b), c) for (a, b), c in zip(T, (R, B, G))] + [(disc(26), Y)]
FIG["k4"] = (V, draw(k4, outer=74))
cross = lambda x, y, k=1: f'<g transform="translate({x} {y}) scale({k})"><path d="M-11 -11L11 11M11 -11L-11 11" stroke="#fff" stroke-width="13" stroke-linecap="round"/><path d="M-11 -11L11 11M11 -11L-11 11" stroke="#E23B3B" stroke-width="7" stroke-linecap="round"/></g>'
FIG["k5out"] = ("-16 -16 192 192", draw([(disc(92).difference(disc(74)), PU)] + k4, outer=92) + f'<path d="M80 -4V46" stroke="#fff" stroke-width="9"/><path d="M80 -4V46" stroke="{INK}" stroke-width="5"/>' + cross(80, 24, .9))
inn = disc(30)
FIG["k5in"] = (V, draw([(sector(30, 74, a, b), c) for (a, b), c in zip(T, (R, B, G))] + [(sector(0, 30, 90, 270), Y), (sector(0, 30, -90, 90), PU)], outer=74) + f'<path d="M92 80H42" stroke="#fff" stroke-width="9"/><path d="M92 80H36" stroke="{INK}" stroke-width="5"/>' + cross(52, 80, .8))


def wheel(cols, mid, n=5, r=30):
    a = 360 / n
    return (V, draw([(sector(r, 74, 90 - (i + 1) * a, 90 - i * a), c) for i, c in enumerate(cols)] + [(disc(r), mid)], outer=74))


FIG["w0"] = wheel([GY] * 5, "#fff")
FIG["w1"] = wheel([R, B, R, B, "#fff"], "#fff")
FIG["w2"] = wheel([R, B, R, B, Y], "#fff")
FIG["w3"] = wheel([R, B, R, B, Y], G)
tri = [(sector(30, 74, 90 - (i + 1) * 72, 90 - i * 72), PU if i in (0, 1) else GY) for i in range(5)]
FIG["w_tri"] = (V, draw(tri + [(disc(30), PU)], outer=74))
FIG["n3"] = (V, draw(k4[:3] + [(disc(26), "#fff")], outer=74))
q4 = [(135, 225, R), (45, 135, B), (-45, 45, G), (225, 315, Y)]
FIG["n4"] = (V, draw([(sector(26, 74, a, b), c) for a, b, c in q4] + [(disc(26), "#fff")], outer=74))
FIG["n5"] = wheel([R, B, R, G, Y], "#fff")
FIG["clash"] = ("-3 -3 166 106", draw([(box(0, 0, 80, 100), R), (box(80, 0, 160, 100), R)], False) + cross(80, 50, 1.6))
FIG["n5g"] = wheel([GY] * 5, PU, r=30)
FIG["n4g"] = wheel([GY] * 4, PU, 4)
FIG["n3g"] = wheel([GY] * 3, PU, 3)


# ---- ケンペの色の入れかえ ----
def kempe(outer, mid="#fff", left=R, top=B, glow=(), wall=()):
    ring1 = [(sector(24, 50, a, b), {"R": left, "B": top}.get(k, c)) for (a, b, c), k in zip(q4, "RBGY")]
    regs = ring1 + [(sector(50, 78, a, b), c) for a, b, c in outer] + [(disc(24), mid)]
    s = draw(regs, outer=78)
    for i in glow:
        s += f'<path d="{path(regs[i][0].buffer(-2.500))}" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
    return s


O1 = [(135, 185, G), (100, 135, R), (45, 100, Y), (-45, 45, B), (185, 225, B), (225, 270, G), (270, 315, R)]
FIG["kem0"] = (V, kempe(O1))
FIG["kem1"] = (V, kempe(O1, glow=(0, 4, 5)))
O1s = [(135, 185, R), (100, 135, G)] + O1[2:]
FIG["kem2"] = (V, kempe(O1s, left=G, glow=(0, 4, 5)))
FIG["kem3"] = (V, kempe(O1s, mid=R, left=G))
O2 = [(135, 225, G), (105, 135, R), (75, 105, G), (30, 75, R), (-45, 30, B), (225, 270, B), (270, 315, R)]
FIG["loop1"] = (V, kempe(O2, glow=(0, 4, 5, 6, 7, 2)))
FIG["loop2"] = (V, kempe(O2, mid=B, top=Y, glow=(1,)))


# ---- ひし形の部品(となりが5つの国が4つ)と、まわりの6か国 ----
def diamond(ring, inner, w=1):
    e = lambda pts: Polygon(pts)
    D = disc(42)
    L_, R_ = D.intersection(e([(0, 0), (58, 0), (66, 80), (58, 160), (0, 160)])), D.intersection(e([(160, 0), (102, 0), (94, 80), (102, 160), (160, 160)]))
    mid = D.difference(L_).difference(R_)
    parts = [L_, mid.intersection(box(0, 0, 160, 80)), R_, mid.intersection(box(0, 80, 160, 160))]
    rg = [sector(42, 76, 30 + 60 * i, 90 + 60 * i) for i in range(6)]
    regs = list(zip(rg, ring)) + list(zip(parts, inner))
    s = draw(regs, outer=76)
    return s + f'<circle cx="80" cy="80" r="42" fill="none" stroke="#fff" stroke-width="8"/><circle cx="80" cy="80" r="42" fill="none" stroke="{PU}" stroke-width="4.5"/>', regs


_, regs = diamond([GY] * 6, [PU] * 4)
dadj = adjacency([r[0] for r in regs])
assert [len(dadj[i]) for i in range(6, 10)] == [5, 5, 5, 5], [len(x) for x in dadj]
FIG["dia0"] = (V, diamond([GY] * 6, [PU] * 4)[0])
goods = []
import itertools
for rc in itertools.product(range(4), repeat=6):
    if any(rc[i] == rc[(i + 1) % 6] for i in range(6)) or len({*rc}) < 3:
        continue
    try:
        c = coloring(dadj, 4, dict(enumerate(rc)))
        if all(rc != h[:6] for h in goods):
            goods.append(tuple(c))
    except AssertionError:
        pass
show = [goods[len(goods) * i // 5 + 3] for i in range(4)]
FIG["dia1"] = (V, diamond([C4[c] for c in show[1][:6]], ["#fff"] * 4)[0])
FIG["dia2"] = (V, diamond([C4[c] for c in show[1][:6]], [C4[c] for c in show[1][6:]])[0])
FIG["dia_row"] = ("0 0 520 160", "".join(g(i * 175, 0, diamond([C4[c] for c in show[j][:6]], [C4[c] for c in show[j][6:]])[0]) for i, j in enumerate((0, 2, 3))))


# ---- 部品の一覧(国を点、となり合う所を線にした形) ----
def blob(rng, n):
    hexs = [(0, 0)]
    dirs = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
    while len(hexs) < n:
        a = hexs[rng.integers(len(hexs))]
        d = dirs[rng.integers(6)]
        q = (a[0] + d[0], a[1] + d[1])
        if q not in hexs and max(map(abs, (q[0], q[1], sum(q)))) < 3:
            hexs.append(q)
    s = ""
    for a, b in hexs:
        cx, cy = 9 * (a + b / 2) * math.sqrt(3) / 1.0, 9 * b * 1.5
        s += '<path d="M' + "L".join(f"{cx+9*math.sin(math.radians(60*k)):.1f} {cy+9*math.cos(math.radians(60*k)):.1f}" for k in range(6)) + f'Z" fill="{PU}" stroke="#fff" stroke-width="1.8" stroke-linejoin="round"/>'
    return s


def grid(cols, rows, seed, lo, hi, k=.42, step=36):
    rng = np.random.default_rng(seed)
    return (f"-20 -20 {cols*step+4} {rows*step+4}", "".join(g(i * step, j * step, blob(rng, int(rng.integers(lo, hi))), k) for j in range(rows) for i in range(cols)))


FIG["part1"], FIG["parts4"], FIG["parts_big"], FIG["parts_few"] = grid(1, 1, 5, 5, 6), grid(4, 2, 2, 4, 8), grid(16, 8, 4, 5, 12), grid(7, 4, 9, 4, 9)
FIG["partL"] = grid(1, 1, 12, 12, 13)


# ---- サッカーボール・ハチの巣 ----
hx = lambda cx, cy, c, r=20, n=6, o=30: '<path d="M' + "L".join(f"{cx+r*math.cos(math.radians(o+360/n*k)):.1f} {cy+r*math.sin(math.radians(o+360/n*k)):.1f}" for k in range(n)) + f'Z" fill="{c}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
FIG["honey"] = ("-20 -22 212 142", "".join(hx(i * 34.64 + (j % 2) * 17.32, j * 30, "#fff") for j in range(4) for i in range(5)))


def ball():
    """正二十面体を切ったボール(五角形12・六角形20)を正しく投影して描く"""
    ph = (1 + 5 ** .5) / 2
    ico = np.array([(0, s1, s2 * ph) for s1 in (1, -1) for s2 in (1, -1)] + [(s1, s2 * ph, 0) for s1 in (1, -1) for s2 in (1, -1)] + [(s2 * ph, 0, s1) for s1 in (1, -1) for s2 in (1, -1)], float)
    ed = [(i, j) for i in range(12) for j in range(12) if i != j and abs(np.linalg.norm(ico[i] - ico[j]) - 2) < 1e-6]
    vt = {(i, j): (2 * ico[i] + ico[j]) / 3 for i, j in ed}
    faces = [([vt[i, j] for a, j in ed if a == i], "#2B2B33") for i in range(12)]
    for i in range(12):
        for j in range(i):
            for k in range(j):
                if (i, j) in vt and (j, k) in vt and (i, k) in vt:
                    faces.append(([vt[p] for p in ((i, j), (j, i), (j, k), (k, j), (k, i), (i, k))], "#fff"))
    assert len(faces) == 32
    a, b = .35, .5
    rot = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]) @ np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    s = '<circle cx="80" cy="80" r="75" fill="#fff"/>'
    for pts, c in faces:
        q = np.array(pts) @ rot.T
        m = q.mean(0)
        if m[2] < .1:
            continue
        u = q[0] - m; u /= np.linalg.norm(u); v = np.cross(m / np.linalg.norm(m), u)
        q = q[np.argsort([math.atan2((p - m) @ v, (p - m) @ u) for p in q])]
        fine = [x * (1 - t) + y * t for x, y in zip(q, np.roll(q, -1, 0)) for t in np.linspace(0, 1, 8)[:-1]]
        fine = [p / np.linalg.norm(p) for p in fine]
        s += '<path d="M' + "L".join(f"{80+74*p[0]:.1f} {80-74*p[1]:.1f}" for p in fine) + f'Z" fill="{c}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    return s + f'<circle cx="80" cy="80" r="75" fill="none" stroke="#fff" stroke-width="3"/>'


FIG["ball"] = (V, ball())
sea = ISLAND.buffer(26, 40)
FIG["island_sea"] = ("-28 -26 256 212", cell(sea, "#2F7FB8") + island(full, [GY] * 15))
globe = Point(100, 80).buffer(100, 60)
FIG["globe"] = ("-4 -24 208 208", cell(globe, "#2F7FB8") + island(full, [GY] * 15))


# ---- 使い道 ----
def text(x, y, t, s=15, c=INK):
    return f'<text x="{x}" y="{y}" font-family="Noto Sans CJK JP" font-weight="900" font-size="{s}" text-anchor="middle" fill="{c}">{t}</text>'


def sudoku():
    cols = hue[:9]
    s = ""
    for r in range(9):
        for c in range(9):
            v = (r * 3 + r // 3 + c) % 9
            s += f'<rect x="{c*18}" y="{r*18}" width="18" height="18" fill="{cols[v]}" stroke="{INK}" stroke-width=".8"/>' + text(c * 18 + 9, r * 18 + 14, v + 1, 12.5)
    return s + "".join(f'<path d="M{i*54} 0V162M0 {i*54}H162" stroke="{INK}" stroke-width="3.2"/>' for i in range(4))


FIG["sudoku"] = ("-2 -2 166 166", sudoku())
SUB = [("国語", 40, 30, R), ("数学", 150, 20, B), ("理科", 205, 85, R), ("英語", 110, 90, Y), ("社会", 30, 125, B), ("音楽", 160, 145, G)]
LINK = [(0, 1), (0, 3), (0, 4), (1, 2), (1, 3), (3, 2), (3, 4), (3, 5), (2, 5), (4, 5)]
assert all(SUB[a][3] != SUB[b][3] for a, b in LINK)


def subj(colored):
    s = "".join(f'<path d="M{SUB[a][1]} {SUB[a][2]}L{SUB[b][1]} {SUB[b][2]}" stroke="#fff" stroke-width="6"/>' for a, b in LINK)
    return s + "".join(f'<circle cx="{x}" cy="{y}" r="21" fill="{c if colored else GY}" stroke="{INK}" stroke-width="2.6"/>' + text(x, y + 5.500, n, 15) for n, x, y, c in SUB)


FIG["subj0"], FIG["subj1"] = ("6 -4 224 174", subj(False)), ("6 -4 224 174", subj(True))


def antennas():
    s, c3 = "", [R, B, Y]
    cs = []
    for j in range(3):
        for i in range(4):
            x, y = i * 51.96 + (j % 2) * 25.98, j * 45
            cs.append((x, y, (i - j // 2 - j) % 3))
    for a, (x, y, c) in enumerate(cs):
        for x2, y2, d in cs[:a]:
            assert not (math.hypot(x - x2, y - y2) < 53 and c == d), (a, c)
        s += hx(x, y, c3[c], 30)
        s += f'<path d="M{x} {y-2}L{x-8} {y+17}M{x} {y-2}L{x+8} {y+17}M{x-5} {y+9}H{x+5}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><circle cx="{x}" cy="{y-5}" r="3.6" fill="{INK}"/><path d="M{x-8} {y-13}Q{x-13} {y-5} {x-8} {y+3}M{x+8} {y-13}Q{x+13} {y-5} {x+8} {y+3}" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    return s


FIG["antenna"] = ("-28 -32 236 156", antennas())
pent = [(80 + 62 * math.cos(math.radians(-90 + 72 * i)), 80 + 62 * math.sin(math.radians(-90 + 72 * i))) for i in range(5)]
FIG["k5net"] = ("0 0 160 150", "".join(f'<path d="M{pent[i][0]:.1f} {pent[i][1]:.1f}L{pent[j][0]:.1f} {pent[j][1]:.1f}" stroke="#fff" stroke-width="5"/>' for i in range(5) for j in range(i)) + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{c}" stroke="{INK}" stroke-width="2.6"/>' for (x, y), c in zip(pent, (R, B, G, Y, PU))))


def donut():
    """7つの国が全部となり合うドーナツ(トーラスを7つの点で分けた六角形)。画像にして埋めこむ"""
    import base64, io
    from PIL import Image
    k = np.arange(7)
    su, sv = k / 7, (3 * k % 7) / 7

    def who(u, v):
        du = np.abs((u[..., None] - su + .5) % 1 - .5); dv = np.abs((v[..., None] - sv + .5) % 1 - .5)
        return np.sort(du ** 2 + dv ** 2, -1), np.argmin(du ** 2 + dv ** 2, -1)
    n = 700
    U, VV = np.meshgrid(np.arange(n) / n, np.arange(n) / n)
    _, w = who(U, VV)
    pairs = {frozenset(p) for a in (0, 1) for p in set(zip(w.ravel(), np.roll(w, 1, a).ravel())) if p[0] != p[1]}
    assert len(pairs) == 21, len(pairs)
    S, big = 900, 2600
    u, v = np.meshgrid(np.arange(big) / big, np.arange(big) / big)
    d2, w = who(u, v)
    edge = (np.sqrt(d2[..., 1]) - np.sqrt(d2[..., 0])) < .012
    a, b, tilt = 2 * np.pi * u, 2 * np.pi * v, math.radians(-50)
    x, y, z = (2 + np.cos(b)) * np.cos(a), (2 + np.cos(b)) * np.sin(a), np.sin(b)
    nx, ny, nz = np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)
    Yy, Z = y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)
    Ny, Nz = ny * math.cos(tilt) - nz * math.sin(tilt), ny * math.sin(tilt) + nz * math.cos(tilt)
    pal = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (R, B, G, Y, PU, OR, "#F7A8CF")], float)
    lit = np.clip(.62 + .42 * (Nz * .8 + Ny * .35), .45, 1.08)[..., None]
    rgb = np.where(edge[..., None], 43, pal[w] * lit).clip(0, 255)
    px, py = ((x / 3.1 + 1) * S / 2).astype(int), ((1 - Yy / 3.1) * S / 2).astype(int)
    order = np.argsort(Z.ravel())
    im = np.zeros((S, S, 4), np.uint8)
    for ox in (0, 1):
        im[py.ravel()[order], np.clip(px.ravel()[order] + ox, 0, S - 1)] = np.c_[rgb.reshape(-1, 3)[order], np.full(order.size, 255)].astype(np.uint8)
    f = io.BytesIO(); Image.fromarray(im).save(f, "PNG")
    return f'<image href="data:image/png;base64,{base64.b64encode(f.getvalue()).decode()}" x="0" y="0" width="160" height="160"/>'


FIG["donut"] = (V, donut())
pen = lambda x, c, h=0: f'<g transform="translate({x} {h})"><path d="M0 18L6 0L12 18V92H0Z" fill="#F5DDB8" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><path d="M4 6L6 0L8 6Z" fill="{c}"/><path d="M0 20Q3 15 6 20Q9 15 12 20V96H0Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/></g>'
import colorsys
rainbow = lambda i, n=20: "#%02x%02x%02x" % tuple(int(255 * v) for v in colorsys.hsv_to_rgb(i / n, .45, .85))
FIG["pencils"] = ("-3 -3 390 104", "".join(pen(i * 14, rainbow(i)) for i in range(20)) + "".join(g(300 + i * 20, 48, pen(0, c), 1, 0).replace('V92', 'V40').replace('V96', 'V46') for i, c in enumerate(C4)))


# ---- 本物の地図 ----
def real(names_country, keep=None, colors=None, lon=None, lat=None, mark=None, simp=.02, wh=300, by=None, fixed=None, w=1.4, hi=None):
    fs = [f for f in WORLD if f["properties"]["admin"] == names_country and (keep is None or f["properties"]["name"] in keep)]
    grp = {}
    for f in fs:
        grp.setdefault(f["properties"][by or "name"], []).append(shape(f["geometry"]).buffer(0))
    names = list(grp)
    win = box(lon[0], lat[0], lon[1], lat[1])
    gs = [unary_union(v).intersection(win) for v in grp.values()]
    adj = [set() for _ in gs]
    for i in range(len(gs)):
        for j in range(i):
            if gs[i].distance(gs[j]) < .01 and gs[i].buffer(.01).intersection(gs[j].buffer(.01)).area > .0012:
                adj[i].add(j), adj[j].add(i)
    fx = {names.index(k): v for k, v in (fixed or {}).items()}
    col = coloring(adj, 4, fx)
    k = math.cos(math.radians(sum(lat) / 2))
    s = wh / (lat[1] - lat[0])
    f = lambda x, y: ((x - lon[0]) * k * s, (lat[1] - y) * s)
    body = "".join(cell(a.simplify(simp), (colors or C4)[c], f, w) for a, c in zip(gs, col))
    sil = unary_union([a.buffer(.02) for a in gs]).simplify(simp)
    body = f'<path d="{path(sil, f)}" fill="none" stroke="#fff" stroke-width="{w*3.4:.1f}" stroke-linejoin="round"/>' + body
    if mark:
        x, y = f(*mark)
        body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="none" stroke="#fff" stroke-width="9"/><circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="none" stroke="{PU}" stroke-width="5"/>'
    return (f"-6 -6 {(lon[1]-lon[0])*k*s+12:.0f} {wh+12}", body), dict(zip(names, col)), adj


if __name__ == "__main__":
    WORLD = json.load(open(sys.argv[3]))["features"]
    WORLD = [f for f in WORLD if f["properties"]["admin"] in ("Japan", "United States of America", "United Kingdom")]
    FIG["japan4"], cj, aj = real("Japan", None, None, (128.3, 146), (30.8, 45.7), wh=420, simp=.02, w=1.2)
    print("都道府県", len(cj))
    FIG["usa4"], cu, _ = real("United States of America", {f["properties"]["name"] for f in WORLD if f["properties"]["admin"] == "United States of America"} - {"Alaska", "Hawaii"}, None, (-125, -66.5), (24.3, 49.6), (-109.045, 37.0), .05, 320, fixed={"Utah": 0, "New Mexico": 0, "Colorado": 1, "Arizona": 1})
    N8 = ["Niigata", "Gunma", "Saitama", "Yamanashi", "Shizuoka", "Aichi", "Gifu", "Toyama"]
    FIG["nagano"], cn, an = real("Japan", {"Nagano", *N8}, None, (136.1, 140.1), (34.4, 38.7), None, .008, 420, fixed={"Nagano": 3, **{n: i % 2 for i, n in enumerate(N8)}}, w=2.6)
    print("長野のとなり", len(an[list(cn).index("Nagano")]))
    FIG["nagano0"] = (FIG["nagano"][0], FIG["nagano"][1].replace(R, GY).replace(B, GY).replace(Y, PU))
    print("ひし形: ぬれるまわりのぬり方", len(goods))
    os_.FIG.clear(); os_.FIG.update(FIG)
    if len(sys.argv) > 4:  # 見本を1枚に並べる
        Path(sys.argv[2]).mkdir(parents=True, exist_ok=True)
        Path(sys.argv[2], "t_scenes.txt").write_text("".join(f"{i+1}: {n} 自作={n} @-\n" for i, n in enumerate(FIG)), encoding="utf-8")
        sys.argv[1] = str(Path(sys.argv[2], "t_scenes.txt"))
    os_.main()
