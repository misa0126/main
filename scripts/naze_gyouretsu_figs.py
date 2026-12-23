"""行列の回の自作の下地と絵(店・行列・見上げる人・札束・煙の部屋など)。
PYTHONPATH=. python scripts/naze_gyouretsu_figs.py <区切り表> <選んだ画像フォルダ>
SVG で描いて Chromium で画像にする。X() Y() は画面の%で書ける(naze_tori_densen_figs.py と同じ形)。
行列の人は15人。ハンバーガー店の絵だけ、15人のうち1人が黄色(1万5000人のうち約1000人)。"""
import json, math, random, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from material_collector.auto_images import numbered_keywords, safe_name
from naze_tori_densen_figs import H, W, X, Y, circ, line, poly, rect, sky

YEL, RED, BLU = "#ffd257", "#ff8082", "#80e6ff"
WEAR = ["#5b7fa6", "#c26d5c", "#6f9a72", "#8a74a8", "#d9a15b", "#5f8f96", "#a85f78", "#7c8794", "#4f6d8f"]
HAIR = ["#3b2a22", "#2a2422", "#5a3e2c", "#20201f", "#6b5a50"]


def body(c, i=0, up=False):
    """丸い人(点の目・店のある左を向く。足もとが 0,0。高さ約170)。up=上を見上げる"""
    h = HAIR[i % len(HAIR)]
    hair = f'<path d="M-31 -138 a31 31 0 0 1 62 0 q-14 -12 -31 -12 q-17 0 -31 12 Z" fill="{h}"/>'
    head = f'<circle cx="0" cy="-136" r="30" fill="#ffdcbd"/>{hair}<circle cx="-17" cy="-131" r="3.6" fill="#33251c"/><circle cx="1" cy="-131" r="3.6" fill="#33251c"/><ellipse cx="-22" cy="-121" rx="5" ry="3" fill="#f5a58f"/><ellipse cx="8" cy="-121" rx="5" ry="3" fill="#f5a58f"/>'
    if up:
        head = f'<g transform="rotate(38 0 -120)">{head}</g>'
    return (f'<path d="M-11 -30 V-6 M11 -30 V-6" stroke="#38404c" stroke-width="16" stroke-linecap="round"/>'
            f'<rect x="-30" y="-108" width="60" height="88" rx="28" fill="{c}"/>'
            f'<path d="M-22 -84 V-48 M22 -84 V-48" stroke="#000" stroke-opacity=".16" stroke-width="6" stroke-linecap="round"/>{head}')


def at(sym, x, y, s=1.0, flip=False):
    return f'<g transform="translate({X(x):.1f},{Y(y):.1f}) scale({-s if flip else s},{s})">{sym}</g>'


def queue(x, y, n, step=2.5, s=.8, special=None, up=False, start=0):
    return "".join(at(body(YEL if i == special else WEAR[(i + start) % len(WEAR)], i + start, up), x + i * step, y, s) for i in reversed(range(n)))


def text(x, y, t, size, c="#fff"):
    return f'<text x="{X(x):.0f}" y="{Y(y):.0f}" font-size="{size}" text-anchor="middle" font-family="NJ" fill="{c}">{t}</text>'


def shop(x1, x2, g, awn, name, top=10, lit=True, icon=""):
    w = x2 - x1
    o = rect(x1, top, x2, g, "#c9ad8a") + rect(x1 - .6, top - 2.4, x2 + .6, top, "#5b4332", 6)
    o += rect(x1 + 1.5, top + 2, x2 - 1.5, top + 9, "#fff7e6", 10) + text((x1 + x2) / 2, top + 7.4, name, 62, "#33251c")
    n = 8
    for i in range(n):
        a, b = x1 - .4 + (w + .8) * i / n, x1 - .4 + (w + .8) * (i + 1) / n
        o += f'<path d="M{X(a):.0f} {Y(top+11):.0f} H{X(b):.0f} V{Y(top+15):.0f} a{(X(b)-X(a))/2:.1f} 22 0 0 1 -{X(b)-X(a):.1f} 0 Z" fill="{awn if i % 2 == 0 else "#fff"}"/>'
    glass = "#ffe9a8" if lit else "#8fa9b8"
    o += rect(x1 + 2, top + 19, x1 + w * .55, g - 4, glass, 8, 'stroke="#5b4332" stroke-width="8"')
    o += rect(x1 + w * .64, top + 19, x2 - 2, g, "#7a5238", 6) + rect(x1 + w * .68, top + 21, x2 - 3.2, g - 8, glass, 5)
    return o + icon


def street(g, a="#7fb6d9", b="#dbeef5", road="#6d7680"):
    return sky(a, b) + rect(10, g, 90, 73, road) + rect(10, g, 90, g + 1.4, "#b9c0c6")


def stools(x1, y, n):
    return "".join(circ(x1 + i * 2.6, y, 17, "#b5503f") + line(x1 + i * 2.6, y + 1, x1 + i * 2.6, y + 4, "#5b4332", 7) for i in range(n))


def f_two():
    g = 39
    return street(g) + shop(12, 29, g, "#4f86b5", "ラーメン", 4) + stools(15.4, 30.5, 3) + shop(33, 50, g, "#d1503f", "ラーメン", 4) + queue(52.5, g + 3.6, 15, 2.45, .95)


def f_seafood():
    g = 40
    o = sky("#7fb6d9", "#dbeef5") + rect(10, g, 90, 73, "#c3c7c9") + poly([(46, g), (55, g), (61, 73), (40, 73)], "#59626c")
    o += "".join(line(50.5, y, 50.5, y + 4, "#f4f0dc", 10) for y in (43, 52, 61))
    o += shop(12, 30, g, "#d1503f", "シーフード", 6) + shop(68, 86, g, "#4f86b5", "シーフード", 6) + stools(71, 31.5, 3)
    return o + queue(31.5, g + 3, 6, 2.5, .86) + queue(19, g + 14, 9, 2.5, .95, start=3)


def f_burger(sp=True):
    g = 38
    b = f'<g transform="translate({X(22)-150:.0f},{Y(21):.0f}) scale(1)"></g>'
    return street(g, "#6f8fb0", "#d9dfe6") + shop(12, 32, g, "#e0a53a", "ハンバーガー", 4) + queue(35, g + 4.6, 15, 3.35, 1.05, 6 if sp else None) + b


def f_ranks():
    o = sky("#1c2740", "#31415f")
    for x0, hit, c in ((36, 1, YEL), (64, 40, RED)):
        o += rect(x0 - 10, 9, x0 + 10, 70.5, "#121a2c", 14)
        for r in range(1, 49):
            y = 10.4 + (r - 1) * 1.235
            on = r == hit
            if on:
                continue
            o += rect(x0 - 8.8, y, x0 + 8.8, y + .8, "#6d7f9f", 3)
        y = 10.4 + (hit - 1) * 1.235
        o += rect(x0 - 11.4, y - .8, x0 + 11.4, y + 1.7, c, 10)
        o += text(x0, 7.4, "グループA" if hit == 1 else "グループB", 56)
    return o + line(47.8, 11, 52.2, 59, "#fff", 6, 'stroke-dasharray="3 18"')


def umbrella(c, s=1.0, i=0, w=None):
    return (f'<path d="M26 -70 V-222" stroke="#e8e8e8" stroke-width="7"/><path d="M-62 -212 a88 84 0 0 1 176 0 q-15 -13 -29 0 q-15 -13 -29 0 q-15 -13 -30 0 q-15 -13 -29 0 q-15 -13 -29 0 q-15 -13 -30 0 Z" fill="{c}"/>'
            + body(w or WEAR[(i * 2) % 9], i) + '<circle cx="26" cy="-70" r="10" fill="#ffdcbd"/>')


UMB = ["#e0574a", "#4f86b5", "#e8b23c", "#5aa07a", "#8d6bb0", "#e58aa5", "#3f6e9a"]


def f_umb():
    g = 47
    o = sky("#4d9fd6", "#cdeaf7") + circ(80, 11, 74, "#ffe27a") + rect(10, g, 90, 73, "#8c8f8c") + rect(10, g, 90, g + 1.3, "#d6d8d2")
    for i, (x, h) in enumerate(((11, 24), (23, 28), (34, 22), (46, 27), (57, 23), (68, 28), (79, 25))):
        o += rect(x, h, x + 11, g, "#b7cbd4" if i % 2 else "#a4bcc8") + "".join(rect(x + 1.5 + k * 3, h + 3, x + 3.3 + k * 3, h + 7, "#e8f3f7", 4) for k in range(3))
    return o + "".join(at(umbrella(UMB[i % 7], i=i), 18 + i * 9, g + 3.5, 1.25, i % 3 == 1) for i in range(8))


def f_window(n):
    g = 48
    o = sky("#8fa3b5", "#dfe5e8") + rect(10, g, 90, 73, "#a9adb0") + rect(10, g, 90, g + 1.3, "#d6d9db")
    x1, x2, top = 60, 88, 3
    o += rect(x1, top, x2, g, "#9a6b55")
    for f in range(6):
        for k in range(5):
            y = top + 2 + f * 7.3
            six = f == 0 and k == 1
            o += rect(x1 + 2 + k * 5.2, y, x1 + 5.4 + k * 5.2, y + 5, "#ffe27a" if six else "#51606c", 4, 'stroke="#efe3d6" stroke-width="5"')
    o += rect(65.9, 3.7, 71.9, 11.3, "none", 8, f'stroke="{YEL}" stroke-width="9"')
    xs = [44] if n == 1 else [18 + i * 2.55 for i in range(15)] if n == 15 else [22 + i * 5.6 for i in range(n)]
    for i, x in reversed(list(enumerate(xs))):
        o += at(body(WEAR[i % 9], i, True), x, g + (4 if n < 15 else 2 + (i % 2) * 2.6), {1: 1.9, 15: 1.02}.get(n, 1.7), True)
    if n == 1:
        o += line(48, 26, 65, 9, "#fff", 7, 'stroke-dasharray="4 20"')
    else:
        for x in (22, 32, 42, 52):
            o += line(x + 2, 30 if n == 15 else 24, 65, 8.5, "#fff", 5, 'stroke-dasharray="4 20" opacity=".8"')
    return o


def f_front():
    g = 42
    return street(g) + shop(12, 34, g, "#d1503f", "ラーメン", 6)


def f_snow():
    o = sky("#4d7fb0", "#dcecf5") + poly([(9, 22), (91, 62), (91, 74), (9, 74)], "#f3f8fb") + poly([(9, 22), (91, 62), (91, 64.5), (9, 24.5)], "#fff")
    for x, r in ((16, 24), (27, 46), (42, 84), (63, 142)):
        y = 22 + (x - 9) * 40 / 82
        cy = Y(y) - r * .9
        o += f'<circle cx="{X(x):.0f}" cy="{cy:.0f}" r="{r}" fill="#fff" stroke="#a9c6da" stroke-width="7"/><path d="M{X(x)-r*.72:.0f} {cy-r*.1:.0f} a{r*.74:.0f} {r*.74:.0f} 0 0 0 {r*.62:.0f} {r*.8:.0f}" stroke="#c4d9e7" stroke-width="{max(5,r*.12):.0f}" fill="none" stroke-linecap="round"/>'
    return o


def f_bank():
    g = 39
    o = street(g, "#7e8a96", "#d5d9dc")
    o += rect(12, 11, 38, g, "#d8d2c4") + poly([(11, 11), (25, 2.5), (39, 11)], "#bdb5a3") + rect(14, 12.2, 36, 18, "#5b6b7a", 6) + text(25, 17, "信用金庫", 58)
    o += "".join(rect(x, 20, x + 2.4, g, "#efeae0", 4) for x in (13.6, 19, 28.6, 34)) + rect(22.4, 22, 27.6, g, "#4a5a68", 4)
    return o + queue(41, g + 4, 14, 3.1, 1.05)


def f_cash():
    o = rect(10, 0, 90, 73, "#6d5a48") + rect(10, 53, 90, 73, "#4a3a2e") + rect(12, 4, 90, 40, "#7f6b57") + rect(24, 5, 78, 13, "#5b6b7a", 10) + text(51, 11, "信用金庫", 62)
    # 幅5m×高さ1m。1m = 9.2%(横) = 横の画素で226px
    m = X(9.2) - X(0)
    left, base, bw, bh = X(28), Y(53), m / 5.5, m / 10
    for r in range(10):
        for c in range(27):
            x = left + c * bw + (bw / 2 if r % 2 else 0)
            if x + bw > left + 5 * m + 2:
                continue
            y = base - (r + 1) * bh
            o += f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw-2:.1f}" height="{bh-2:.1f}" rx="3" fill="{"#d9e2c4" if (r+c)%2 else "#cdd8b4"}"/><rect x="{x+bw*.4:.1f}" y="{y:.1f}" width="{bw*.18:.1f}" height="{bh-2:.1f}" fill="#f7f4ea"/>'
    s = 1.6 * m / 168
    return o + at(body("#4f6d8f", 1), 81, 53, s) + line(26, 53, 26, 53 - m / H * 71.8, "#ffd257", 9)


def desk(x, y, who, c):
    return at(body(c, who), x, y - 2, 1.5) + rect(x - 6.5, y - 9, x + 6.5, y - 6.5, "#a9794f", 6) + rect(x - 5.6, y - 6.5, x - 4.6, y + 3, "#80593a") + rect(x + 4.6, y - 6.5, x + 5.6, y + 3, "#80593a") + rect(x - 2.5, y - 9.8, x + 2.5, y - 9, "#fff", 2)


def smoke(seed=3):
    r = random.Random(seed)
    o = '<filter id="bl"><feGaussianBlur stdDeviation="20"/></filter><g filter="url(#bl)">'
    for i in range(46):
        t = i / 46
        o += circ(19 + t * 62 + r.uniform(-3, 3), 14 + 5 * math.sin(i) + t * 6 + r.uniform(-4, 6), int(60 + 50 * t), "#e9ebec", f'opacity="{.62-.3*t:.2f}"')
    return o + "</g>"


def f_smoke(n):
    o = rect(10, 0, 90, 73, "#7d8c86") + rect(10, 50, 90, 73, "#5a5048") + rect(10, 48.6, 90, 50, "#d9d6cb")
    o += rect(14, 9, 21, 17, "#3b4246", 6) + "".join(line(14.8, 10.7 + k * 1.6, 20.2, 10.7 + k * 1.6, "#aab2b6", 6) for k in range(4))
    if n == 1:
        o += desk(50, 50, 0, WEAR[1])
    else:
        o += desk(31, 50, 0, WEAR[1]) + desk(52, 50, 1, "#7c8794") + desk(70, 50, 3, "#7c8794")
    return o + smoke()


def corn(c1, c2):
    o = '<path d="M150 40 C205 60 215 250 150 330 C85 250 95 60 150 40 Z" fill="%s"/>' % c1
    for r in range(12):
        w = 62 * math.sin(math.pi * (r + 2.2) / 14.5)
        o += "".join(f'<circle cx="{150 + k*w/2.4:.0f}" cy="{74+r*20}" r="10" fill="{c2}"/>' for k in (-2, -1, 0, 1, 2))
    return (300, 400), o + '<path d="M150 385 C60 360 60 230 78 170 C110 230 140 290 150 385 Z" fill="#6fa655"/><path d="M150 385 C240 360 240 230 222 170 C190 230 160 290 150 385 Z" fill="#86bd66"/>'


def g_at(sym, x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">{sym}</g>'


def q_icon(n, step=62, up=False):
    w = step * (n - 1) + 90
    return (w, 190), "".join(g_at(body(WEAR[i % 9], i, up), 45 + i * step, 184) for i in reversed(range(n)))


def crowd_umb():
    o = ""
    for r in range(2):
        o += "".join(g_at(umbrella(UMB[(i + r * 3) % 7], i=i + r), 90 + i * 118 + r * 55, 330 + r * 150, 1.1) for i in range(10))
    return (1300, 495), o


def card(title):
    o = '<rect x="20" y="20" width="360" height="440" rx="22" fill="#fff8e8" stroke="#8b5a35" stroke-width="12"/>'
    if title:
        o += f'<rect x="50" y="48" width="300" height="78" rx="14" fill="#d1503f"/><text x="200" y="106" font-size="54" text-anchor="middle" font-family="NJ" fill="#fff">{title}</text>'
    y0 = 150 if title else 90
    for i in range(5):
        y = y0 + i * (58 if title else 70)
        o += f'<circle cx="82" cy="{y+20}" r="20" fill="{["#d98a4b","#c9503f","#7fa65a","#e8b23c","#a8694a"][i]}"/><rect x="122" y="{y+9}" width="{[210,170,190,150,200][i]}" height="20" rx="10" fill="#8f7d6b"/>'
    return (400, 480), o


FIGS = {
    "下地 となり同士の2軒 自作": f_two, "下地 続きの2軒 自作": f_two, "下地 向かい合うシーフードの店 自作": f_seafood,
    "下地 ハンバーガー店の行列 自作": f_burger, "下地 名札のない行列 自作": lambda: f_burger(False),
    "下地 48曲の順位表 自作": f_ranks, "下地 48曲の順位表その2 自作": f_ranks, "下地 傘を持って歩く人たち 自作": f_umb,
    "下地 見上げる人だかり 自作": lambda: f_window(6),
    "下地 窓を見上げる1人 自作": lambda: f_window(1), "下地 窓を見上げる15人 自作": lambda: f_window(15),
    "下地 店の前の道 自作": f_front, "下地 坂を転がる雪の玉 自作": f_snow, "下地 信用金庫の行列 自作": f_bank,
    "下地 積み上げた札束 自作": f_cash, "下地 煙の部屋に1人 自作": lambda: f_smoke(1), "下地 煙の部屋に3人 自作": lambda: f_smoke(3),
}
def groups8():
    """3人ずつの8グループ(4×2)"""
    o = ""
    for g in range(8):
        x, y = (g % 4) * 215, (g // 4) * 215
        o += f'<rect x="{x+5}" y="{y+5}" width="200" height="200" rx="26" fill="#fff" fill-opacity=".9"/>' + "".join(g_at(body(WEAR[(g * 3 + i) % 9], g + i), x + 50 + i * 55, y + 190) for i in reversed(range(3)))
    return (860, 430), o


ICONS = {
    "8つのグループ 自作": groups8,
    "周りの人たち 自作": lambda: q_icon(5, 70), "不思議の行列 自作": lambda: q_icon(4, 66), "答えの行列 自作": lambda: q_icon(4, 66),
    "見られる人たち 自作": lambda: q_icon(4, 66), "並んでいる人 自作": lambda: q_icon(4, 66), "それでも並ぶ人 自作": lambda: q_icon(4, 66), "最初の数人 自作": lambda: q_icon(3, 78),
    "15人の行列 自作": lambda: q_icon(15), "16人目 自作": lambda: ((90, 190), g_at(body("#e8433c", 1), 45, 184)),
    "17人目 自作": lambda: ((90, 190), g_at(body(YEL, 2), 45, 184)),
    "傘の1人 自作": lambda: ((190, 320), g_at(umbrella(UMB[0]), 68, 312)), "傘の20人 自作": crowd_umb,
    "青いトウモロコシ 自作": lambda: corn("#2f62b5", "#6fa3ea"), "桃色のトウモロコシ 自作": lambda: corn("#d45a8c", "#ffb0cd"),
    "人気の札 自作": lambda: card("人気"), "ただの札 自作": lambda: card(""),
}

if __name__ == "__main__":
    table, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for r in numbered_keywords(table.read_text(encoding="utf-8")):
        ja = r["ja"]
        if "自作" not in ja:
            continue
        size, svgbody = ((W, H), FIGS[ja]()) if ja in FIGS else ICONS[ja]()
        ext = "jpg" if ja in FIGS else "png"
        k = 1 if ext == "jpg" else 900 / max(size)
        for old in out.glob(f"{r['no']:03d}_*"):
            old.unlink()
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{size[0]*k:.0f}" height="{size[1]*k:.0f}" viewBox="0 0 {size[0]} {size[1]}">{svgbody}</svg>'
        jobs.append({"svg": svg, "w": round(size[0] * k), "h": round(size[1] * k), "path": str(out.resolve() / f"{r['no']:03d}_{safe_name(ja)}.{ext}"), "jpg": ext == "jpg"})
    font = Path("material_collector/zukai_assets/NotoSansJP-Black.ttf").resolve().as_uri()
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "j.json").write_text(json.dumps(jobs), encoding="utf-8")
        (Path(d) / "p.html").write_text("<body></body>", encoding="utf-8")
        (Path(d) / "r.js").write_text('''const {chromium}=require('playwright');const jobs=JSON.parse(require('fs').readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto(process.argv[3]);for(const j of jobs){await p.setViewportSize({width:j.w,height:j.h});
await p.evaluate(async([s,f])=>{document.body.innerHTML='<style>@font-face{font-family:NJ;src:url("'+f+'")}*{margin:0}svg{display:block}</style>'+s;await document.fonts.load('40px NJ','あ人');await document.fonts.ready},[j.svg,process.argv[4]]);
await p.screenshot(j.jpg?{path:j.path,type:'jpeg',quality:95}:{path:j.path,omitBackground:true});}await b.close();})();''', encoding="utf-8")
        subprocess.run(["node", str(Path(d) / "r.js"), str(Path(d) / "j.json"), (Path(d) / "p.html").as_uri(), font], check=True)
    print(len(jobs), "枚の自作の絵")
