"""盲腸(虫垂)の回の自作の絵(区切り表の英語が「fig 〜」の番号)。つるっとした簡単な絵で、色の意味は全部の絵でそろえる:
大腸=ピンク、盲腸=オレンジ、虫垂=黄、良い菌=水色、悪い菌=赤紫。
PYTHONPATH=. python scripts/naze_mouchou_figs.py <区切り表> <作業フォルダ>
PYTHONPATH=. python scripts/naze_mouchou_figs.py 見本 <出力.png>   … 全部の絵を1枚に並べる"""
import json
import math
import random
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

from material_collector.auto_images import numbered_keywords, safe_name
from functools import lru_cache

from material_collector.flat_icon import icons as _icons

icons = lru_cache(_icons)
LINE = "#5A2430"
PINK, PINK_IN = "#F29A97", "#FFD9D2"
ORANGE, ORANGE_IN = "#FFA63D", "#FFE3B8"
YELLOW, YELLOW_IN = "#FFDD3C", "#FFF6BF"
RED, RED_IN = "#E8394A", "#FF9AA0"
GOOD, BAD = "#35C6F4", "#C2347F"


def svg(box, body, w=1200):
    x, y, bw, bh = box
    h = round(w * bh / bw)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {bw} {bh}" width="{w}" height="{h}">{body}</svg>', w, h


def icon(name, x, y, s):
    return f'<g transform="translate({x} {y}) scale({s / 32})">{icons()[name]["body"]}</g>'


def germ(x, y, r=8, good=True, face=True):
    c = GOOD if good else BAD
    s = ""
    if not good:
        s += "".join(f'<line x1="{x}" y1="{y}" x2="{x + r * 1.45 * math.cos(a):.1f}" y2="{y + r * 1.45 * math.sin(a):.1f}" stroke="{c}" stroke-width="{r * 0.28:.1f}" stroke-linecap="round"/>'
                     for a in [k * math.pi / 4 + 0.2 for k in range(8)])
    s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#fff" stroke-width="{r * 0.16:.1f}"/>'
    if face:
        e = r * 0.34
        s += f'<circle cx="{x - e}" cy="{y - r * .12}" r="{r * .13:.2f}" fill="#13232E"/><circle cx="{x + e}" cy="{y - r * .12}" r="{r * .13:.2f}" fill="#13232E"/>'
        k = 0.32 if good else -0.3
        yy = y + r * (0.24 if good else 0.46)
        s += f'<path d="M{x - e:.1f} {yy:.1f}Q{x} {yy + r * k:.1f} {x + e:.1f} {yy:.1f}" stroke="#13232E" stroke-width="{r * .13:.2f}" fill="none" stroke-linecap="round"/>'
    return s


def blobs(cs, fill, grow=0):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx + grow}" ry="{ry + grow}" fill="{fill}"/>' for x, y, rx, ry in cs)


def tube(d, w, fill):
    return f'<path d="{d}" stroke="{fill}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def shiny(cs):
    return "".join(f'<ellipse cx="{x - rx * .55}" cy="{y - ry * .3}" rx="{rx * .12}" ry="{ry * .36}" fill="#fff" fill-opacity="0.550"/>' for x, y, rx, ry in cs)


def arrow(x0, y0, x1, y1, c, w=9):
    a = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - w * 1.6 * math.cos(a), y1 - w * 1.6 * math.sin(a)
    p = lambda r, t: f"{x1 + r * math.cos(a + t):.1f},{y1 + r * math.sin(a + t):.1f}"
    return (f'<line x1="{x0}" y1="{y0}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x1},{y1} {p(w * 2.7, math.pi - .55)} {p(w * 2.7, math.pi + .55)}" fill="{c}" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>')


# ---- 大腸の終わりの所の拡大: 右から小腸、上へ大腸、下の行き止まりが盲腸、その先が虫垂
def cecum(kind):
    big = kind in ("big", "rabbit")
    none = kind == "wombat"
    cut = kind in ("haven", "flood", "empty", "return", "block", "keep", "flow")
    colon = [(110, 30, 47, 34), (110, 86, 50, 36), (110, 142, 50, 36)]
    cec = [] if none else [(110, 208, 54, 42)]
    ay = 246
    if big:
        cec = [(110, 205, 62, 44), (112, 262, 66, 46), (118, 320, 58, 44)]
        ay = 358
    if none:
        ay = 172
    ap = f"M112 {ay}C104 {ay + 34} 116 {ay + 56} 150 {ay + 62}C176 {ay + 66} 186 {ay + 52} 204 {ay + 58}"
    if kind == "stuck":
        ap = f"M112 {ay}C108 {ay + 30} 60 {ay + 26} 48 {ay - 4}C40 {ay - 26} 46 {ay - 44} 58 {ay - 58}"
    ileum = "M292 168C250 150 214 186 130 166"
    sick = kind in ("sick", "block", "burst", "stuck")
    af, ai = (RED, RED_IN) if sick else (YELLOW, YELLOW_IN)
    aw = 34 if sick else 26
    s = ""
    has_ap = kind != "noapp"
    # ふち → 色 の順に全部重ねる(つなぎ目に線が出ない)
    s += tube(ileum, 46, LINE) + blobs(colon + cec, LINE, 5)
    if has_ap and kind != "stuck":
        s += tube(ap, aw + 9, LINE)
    s += tube(ileum, 37, PINK) + blobs(colon, PINK)
    if has_ap and kind != "stuck":
        s += tube(ap, aw, af)
    s += blobs(cec, ORANGE)
    if has_ap and kind == "stuck":
        s += tube(ap, aw + 9, LINE) + tube(ap, aw, "#A33A3F") + tube(ap, aw * .3, "#6E2430")
    if cut:   # 中が見える切り口
        s += tube(ileum, 23, PINK_IN) + blobs([(x, y, rx - 13, ry - 2) for x, y, rx, ry in colon], PINK_IN)
        s += blobs([(x, y - 4, rx - 13, ry - 8) for x, y, rx, ry in cec], ORANGE_IN)
        s += tube(f"M112 {ay - 16}L112 {ay + 2}", 11, ORANGE_IN) + tube(ap, aw * .56, ai)
    else:
        s += shiny(colon + cec)
        if kind != "stuck" and has_ap:
            s += f'<path d="{ap}" stroke="#fff" stroke-opacity="0.500" stroke-width="4" fill="none" stroke-linecap="round" transform="translate(-3 -6)" stroke-dasharray="34 400" stroke-dashoffset="-26"/>'
    top = f'<ellipse cx="110" cy="2" rx="40" ry="9" fill="{PINK_IN}" stroke="{LINE}" stroke-width="5"/>'
    s += top
    along = [(108, ay + 20), (120, ay + 45), (141, ay + 58), (165, ay + 61), (189, ay + 56)]
    if cut and kind != "block":
        s += "".join(germ(x, y, 7.2) for x, y in along) if kind != "return" else "".join(germ(x, y, 7.2) for x, y in along[2:])
    if kind in ("haven", "keep"):
        for x, y, g in [(92, 34, 1), (128, 46, 0), (96, 84, 1), (130, 98, 1), (94, 132, 0), (126, 146, 1), (88, 204, 1), (128, 212, 1)]:
            s += germ(x, y, 9, bool(g))
    if kind in ("flood", "flow"):
        w = "#7B5A35" if kind == "flood" else "#A9713F"
        s += f'<path d="M292 168C250 150 214 186 132 166C112 160 110 146 110 120L110 14" stroke="{w}" stroke-width="{26 if kind == "flood" else 14}" fill="none" stroke-linecap="round" stroke-opacity="{.85 if kind == "flood" else .75}"/>'
        s += arrow(110, 60, 110, -34, "#FFFFFF", 8)
        s += arrow(262, 163, 196, 170, "#FFFFFF", 7)
        if kind == "flood":
            for x, y, g in [(86, 40, 1), (132, 26, 0), (92, 92, 0), (134, 84, 1), (88, 138, 1), (138, 134, 0)]:
                s += germ(x, y, 9, bool(g))
    if kind == "empty":
        for x, y in [(94, 38), (128, 58), (96, 96), (126, 132)]:
            s += germ(x, y, 11, False)
    if kind == "return":
        for x, y in [(110, 226), (96, 196), (126, 184), (104, 146), (124, 112), (94, 84), (120, 54), (102, 24)]:
            s += germ(x, y, 9.5)
        s += arrow(166, 232, 166, 192, GOOD, 8)
    if kind == "block":
        s += f'<ellipse cx="109" cy="{ay + 12}" rx="13" ry="12" fill="#6B4423" stroke="#2E1B0C" stroke-width="3"/><ellipse cx="105" cy="{ay + 8}" rx="4" ry="3" fill="#A67A4E"/>'
        for x, y in along[1:]:
            s += germ(x, y + 1, 8, False)
    if kind == "burst":
        pts = " ".join(f"{178 + r * math.cos(a):.1f},{ay + 58 + r * math.sin(a):.1f}" for k in range(18) for a, r in [(k * math.pi / 9, 44 if k % 2 else 24)])
        s += f'<polygon points="{pts}" fill="#FFE14D" stroke="#E8394A" stroke-width="6" stroke-linejoin="round"/>'
        for x, y in [(178, ay + 58), (226, ay + 40), (222, ay + 84), (150, ay + 104)]:
            s += germ(x, y, 9, False)
    h = ay + (112 if kind == "burst" else 86) + 42
    x0 = 24 if kind in ("stuck",) else 40
    return svg((x0, -42, 262, h), s, 900)


def colon(kind):
    """お腹の中の全体: 大腸がぐるっと囲み、右下(絵では左下)に盲腸と虫垂"""
    pts = [(52, 172), (50, 140), (50, 108), (56, 76), (84, 60), (116, 66), (148, 70), (180, 66), (212, 58), (238, 76), (244, 108), (244, 140), (240, 172), (220, 200), (190, 208), (164, 222)]
    cs = [(x, y, 21, 21) for x, y in pts]
    cec, ap = [(54, 202, 24, 22)], "M58 222C56 240 66 252 84 250"
    small = "M200 108C160 84 120 96 96 108S110 134 150 126S208 134 196 148S120 142 100 156S130 180 168 172S190 190 150 190S96 184 76 196"
    s = f'<path d="M158 222L158 262" stroke="{LINE}" stroke-width="33" stroke-linecap="round"/>'
    s += tube(small, 25, LINE) + tube(small, 18, "#FFC2B8")
    s += blobs(cs + cec, LINE, 4) + tube(ap, 19, LINE)
    s += f'<path d="M158 222L158 262" stroke="{PINK}" stroke-width="25" stroke-linecap="round"/>' + tube(ap, 12, YELLOW)
    s += blobs(cs, PINK) + blobs(cec, ORANGE)
    if kind == "germs":
        s += blobs([(x, y, 14, 14) for x, y in pts], PINK_IN)
        random.seed(4)
        for i, (x, y) in enumerate(pts):
            s += germ(x, y, 10, i % 4 != 2)
    elif kind == "send":
        s += shiny(cs + cec)
        s += arrow(98, 246, 140, 212, GOOD, 8) + arrow(40, 236, 14, 236, GOOD, 0.01) + arrow(70, 232, 104, 176, GOOD, 8)
    else:
        s += shiny(cs + cec)
    return svg((18, 26, 258, 256), s, 1000)


def torso(kind):
    body = ("M96 0C96 26 60 30 40 40C18 52 14 78 14 110L14 190C14 200 34 200 36 190L42 120C50 150 50 180 46 214C42 246 40 270 42 300L218 300C220 270 218 246 214 214C210 180 210 150 218 120"
            "L224 190C226 200 246 200 246 190L246 110C246 78 242 52 220 40C200 30 164 26 164 0Z")
    s = f'<path d="{body}" fill="#FFD9BC" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
    s += '<path d="M41 270Q130 288 219 270L218 300L42 300Z" fill="#5B8DB8"/>'
    if kind == "inside":
        inner, w, h = colon("plain")
        g = inner[inner.index(">") + 1:-6]
        s += f'<g transform="translate(54 118) scale(0.580)">{g}</g>'
    else:
        s += '<ellipse cx="130" cy="206" rx="4" ry="7" fill="#C98A68"/>'
        n, r = (130, 200), (86, 246)
        c = "#E8394A"
        ring = lambda x, y, o: "".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="{c}" fill-opacity="{o}"/>' for k in (30, 21, 12))
        if kind == "navel":
            s += ring(*n, .33)
        elif kind == "right":
            s += ring(*n, .1) + ring(*r, .42) + arrow(122, 210, 99, 233, "#fff", 5)
        elif kind == "haven":
            s += "".join(f'<circle cx="86" cy="246" r="{k}" fill="{GOOD}" fill-opacity="0.260"/>' for k in (40, 30, 20)) + tube("M78 232C76 250 84 258 102 256", 17, LINE) + tube("M78 232C76 250 84 258 102 256", 11, YELLOW)
    return svg((8, 0, 244, 302), s, 900)


def street():
    """上から見た商店街: 大通り(大腸)・はしの袋小路(盲腸)・奥の細い路地(虫垂)"""
    s = '<rect x="0" y="0" width="400" height="206" rx="14" fill="#7FA886"/>'
    road = lambda d, w, c: f'<path d="{d}" stroke="#4A5560" stroke-width="{w + 5}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>', lambda d, w, c: f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    parts = [("M400 92L150 92", 52, "#F9C4BF"), ("M146 92L78 92L78 128", 46, "#FFC67A"), ("M78 146L78 186L172 186", 15, "#FFE35C")]
    for f in road:
        s += "".join(f(*p) for p in parts)
    for i, n in enumerate(["convenience-store", "department-store", "bank", "post-office"]):
        s += icon(n, 152 + i * 62, 8, 52)
    s += icon("house", 196, 124, 46) + icon("house-with-garden", 262, 124, 50) + icon("hotel", 330, 124, 50)
    s += icon("house", 8, 112, 40) + icon("derelict-house", 100, 128, 44) + icon("red-paper-lantern", 180, 171, 30)
    for x, n in ((220, "person-walking-light"), (300, "woman-walking-light"), (364, "man-walking-light")):
        if n in icons():
            s += icon(n, x, 74, 34)
    return svg((0, 0, 400, 206), s, 1400)


def tree(dots):
    """動物の家系図(64本の枝)。dots: 別々の32本の枝に虫垂が生まれた印"""
    W, n = 400, 64
    lev = 6
    s, xs = "", [(i + .5) * W / n for i in range(n)]
    ys = [214, 180, 148, 116, 84, 52, 20]
    random.seed(11)
    for k in range(lev):
        nx = []
        for i in range(0, len(xs), 2):
            a, b = xs[i], xs[i + 1]
            w = 1.5 + k * .55
            s += f'<path d="M{a:.1f} {ys[k]}V{ys[k + 1]}H{b:.1f}V{ys[k]}" stroke="#fff" stroke-width="{w:.1f}" fill="none" stroke-linejoin="round"/>'
            nx.append((a + b) / 2)
        xs = nx
    s += f'<path d="M{xs[0]} {ys[-1]}V4" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    if dots:   # となり合う2本の枝のうち片方だけ = 別々に生まれた32か所
        for i in range(32):
            x = (2 * i + random.randint(0, 1) + .5) * W / n
            s += f'<circle cx="{x:.1f}" cy="{198 + random.choice((-6, 0, 6))}" r="5.600" fill="{YELLOW}" stroke="{LINE}" stroke-width="1.500"/>'
    return svg((-4, 0, 408, 220), s, 1500)


def grid361():
    random.seed(3)
    on = set(random.sample(range(361), 50))
    s = "".join(f'<circle cx="{i % 19 * 10 + 5}" cy="{i // 19 * 10 + 5}" r="{4.2}" fill="{YELLOW if i in on else "#8E9AA6"}"/>' for i in range(361))
    return svg((0, 0, 190, 190), s, 1000)


def people(n, bad, color=RED, cols=10):
    s, px = "", 30 if cols > 5 else 38
    for i in range(n):
        x, y = i % cols * px + px / 2, i // cols * 46
        c = color if i < bad else "#F4F1EA"
        s += f'<circle cx="{x}" cy="{y + 11}" r="8.500" fill="{c}" stroke="#2B2B2B" stroke-width="1.500"/><path d="M{x - 11} {y + 41}V{y + 32}Q{x - 11} {y + 22} {x} {y + 22}Q{x + 11} {y + 22} {x + 11} {y + 32}V{y + 41}Z" fill="{c}" stroke="#2B2B2B" stroke-width="1.500" stroke-linejoin="round"/>'
    rows = (n + cols - 1) // cols
    return svg((0, 0, px * cols, 46 * rows - 2), s, 1300)


def appx(kind):
    """虫垂の中の拡大: 免疫の粒(緑の盾)が壁に、良い菌の膜が内側に"""
    out = "M40 60C40 26 70 14 110 14H300C352 14 372 44 372 74S352 134 300 134H110C70 134 40 122 40 88Z"
    s = f'<path d="M0 44H60V104H0Z" fill="{YELLOW_IN}"/><path d="{out}" fill="{YELLOW}" stroke="{LINE}" stroke-width="6"/>'
    s += '<path d="M0 50H70C80 40 94 38 112 38H296C330 38 346 54 346 74S330 110 296 110H112C94 110 80 108 70 98H0Z" fill="#FFF6D0"/>'
    for i in range(9):
        for y in (26, 122):
            s += f'<circle cx="{106 + i * 26}" cy="{y}" r="7.500" fill="#4CC38A" stroke="#fff" stroke-width="1.500"/>'
    if kind == "film":
        for i in range(12):
            for y in (50, 98):
                s += germ(104 + i * 18.4, y, 8)
        for y in (62, 74, 86):
            s += germ(332, y - 0, 7)
        for i in range(6):
            s += germ(122 + i * 32, 74, 9.5)
    s += f'<path d="M0 47V101" stroke="{LINE}" stroke-width="0"/>'
    return svg((0, 8, 378, 132), s, 1500)


def cell(kind):
    y = lambda x, yy, a, c=GOOD: f'<g transform="translate({x} {yy}) rotate({a})"><path d="M0 12V0L-9 -11M0 0L9 -11" stroke="{LINE}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M0 12V0L-9 -11M0 0L9 -11" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    if kind == "iga":
        return svg((-16, -18, 32, 36), y(0, 0, 0), 500)
    s = f'<circle cx="60" cy="60" r="34" fill="#B9A3F2" stroke="{LINE}" stroke-width="4"/><circle cx="54" cy="64" r="14" fill="#6F54C4"/><ellipse cx="46" cy="42" rx="9" ry="5" fill="#fff" fill-opacity="0.600"/>'
    s += "".join(y(60 + 50 * math.sin(a), 60 - 50 * math.cos(a), math.degrees(a)) for a in [k * math.pi / 3 for k in range(6)])
    return svg((-10, -10, 140, 140), s, 700)


def tank():
    s = f'<rect x="10" y="22" width="150" height="100" rx="14" fill="#D9A05B" stroke="{LINE}" stroke-width="5"/><rect x="22" y="58" width="126" height="54" rx="8" fill="#7DB34A"/>'
    s += "".join(f'<circle cx="{36 + i * 20}" cy="{76 + (i % 3) * 11}" r="{4 + i % 3 * 2}" fill="#CBE8A0"/>' for i in range(6))
    s += f'<rect x="66" y="6" width="38" height="18" rx="5" fill="#B87A3C" stroke="{LINE}" stroke-width="5"/>'
    return svg((4, 2, 162, 126), s, 1000)


def germs(kind):
    return svg((-13, -13, 26, 26), germ(0, 0, 8, kind == "good"), 600)


def build(spec):
    k, *a = spec.split()
    return {"cecum": lambda: cecum(a[0] if a else "plain"), "colon": lambda: colon(a[0] if a else "plain"), "torso": lambda: torso(a[0]),
            "street": street, "tree": lambda: tree(bool(a)), "grid361": grid361, "tank": tank,
            "people": lambda: people(int(a[0]), int(a[1]), cols=int(a[2]) if len(a) > 2 else 10),
            "appx": lambda: appx(a[0] if a else ""), "cell": lambda: cell("cell"), "iga": lambda: cell("iga"), "germ": lambda: germs(a[0])}[k]()


def render(specs):
    js = """const {chromium}=require('playwright');(async()=>{const J=JSON.parse(require('fs').readFileSync(process.argv[2]));const b=await chromium.launch();
for(const j of J){const p=await b.newPage({viewport:{width:j[1],height:j[2]}});await p.setContent('<body style="margin:0;background:transparent">'+j[0]);await p.screenshot({path:j[3],omitBackground:true});await p.close()}await b.close()})()"""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "j.json").write_text(json.dumps([[*build(s), str(t / f"{i}.png")] for i, s in enumerate(specs)]), encoding="utf-8")
        (t / "r.js").write_text(js, encoding="utf-8")
        subprocess.run(["node", t / "r.js", t / "j.json"], check=True)
        out = {}
        for i, s in enumerate(specs):
            im = Image.open(t / f"{i}.png").convert("RGBA")
            out[s] = im.crop(im.getbbox())
        return out


SAMPLE = ["cecum", "cecum haven", "cecum flood", "cecum empty", "cecum return", "cecum block", "cecum sick", "cecum stuck", "cecum burst", "cecum big", "cecum wombat", "cecum flow", "cecum noapp",
          "colon", "colon germs", "colon send", "torso inside", "torso navel", "torso right", "torso haven", "street", "tree", "tree dots", "grid361", "people 20 1", "people 10 4 5",
          "appx", "appx film", "cell", "iga", "tank", "germ good", "germ bad"]

if __name__ == "__main__":
    if sys.argv[1] == "見本":
        ims = render(SAMPLE)
        sheet = Image.new("RGB", (7 * 300, 5 * 300), (62, 70, 80))
        d = ImageDraw.Draw(sheet)
        for i, (s, im) in enumerate(ims.items()):
            im.thumbnail((285, 270))
            sheet.paste(im, (i % 7 * 300 + 8, i // 7 * 300 + 18), im)
            d.text((i % 7 * 300 + 8, i // 7 * 300 + 3), s, fill="white")
        sheet.save(sys.argv[2])
        raise SystemExit
    out = Path(sys.argv[2]) / "選んだ画像"
    out.mkdir(parents=True, exist_ok=True)
    rows = [r for r in numbered_keywords(Path(sys.argv[1]).read_text(encoding="utf-8")) if r["en"].startswith("fig ")]
    ims = render(sorted({r["en"][4:].strip() for r in rows}))
    for r in rows:
        for old in out.glob(f"{r['no']:03d}_*"):
            old.unlink()
        ims[r["en"][4:].strip()].save(out / f"{r['no']:03d}_{safe_name(r['ja'])}.png")
    print("自作の絵:", len(ims), "種類", len(rows), "枚")
