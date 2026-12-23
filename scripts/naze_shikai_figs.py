"""死海の回の自作の下地と絵(地図・断面図・湖の形)。
PYTHONPATH=. python scripts/naze_shikai_figs.py <出力フォルダ> <Natural Earth の geojson を置く(なければ取ってくる)フォルダ>
下地は画像リストが下地の枠(画面の横11〜89%・縦0〜71.8%)に入れるので、画面の%で描けるように換算している。
地図・湖の形は Natural Earth(パブリックドメイン)。"""
import json, math, sys, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

W, H, Q = 1920, 993, 2
BASE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
sx = lambda x: (x - 11) / 78 * W * Q
sy = lambda y: y / 71.8 * H * Q
P = lambda pts: [(sx(x), sy(y)) for x, y in pts]


def load(d, name):
    p = d / f"{name}.geojson"
    if not p.exists():
        urllib.request.urlretrieve(BASE + p.name, p)
    return json.loads(p.read_text(encoding="utf-8"))["features"]


def polys(g):
    return [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]


def lines(g):
    return [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]


def new(top, bottom):
    img = Image.new("RGB", (W * Q, H * Q))
    d = ImageDraw.Draw(img)
    for y in range(H * Q):
        t = y / (H * Q)
        d.line([(0, y), (W * Q, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    return img, d


def save(img, path):
    img.resize((W, H), Image.LANCZOS).save(path, quality=95)


def smooth(pts, n=16):
    """点をなめらかな線でつなぐ(Catmull-Rom)。"""
    q = [pts[0], *pts, pts[-1]]
    out = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for i in range(n):
            t = i / n
            out.append(tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [pts[-1]]


def make_map(d, path, lon0, lat0, deg_h):
    """lon0,lat0 = 画面の真ん中、deg_h = 枠の縦に入る緯度"""
    img, dr = new((22, 48, 74), (22, 48, 74))
    s = H * Q / deg_h
    k = math.cos(math.radians(lat0))
    pt = lambda p: ((p[0] - lon0) * k * s + W * Q / 2, (lat0 - p[1]) * s + H * Q / 2)
    span = deg_h * 1.3
    near = lambda r: any(abs(p[0] - lon0) < span * 2 and abs(p[1] - lat0) < span for p in r)
    for f in load(d, "ne_10m_admin_0_countries"):
        for po in polys(f["geometry"]):
            if near(po[0]):
                dr.polygon([pt(p) for p in po[0]], fill=(92, 80, 58))
    for f in load(d, "ne_10m_admin_0_boundary_lines_land"):
        for ln in lines(f["geometry"]):
            if near(ln):
                q = [pt(p) for p in ln]
                # 点線
                acc = 0
                for a, b in zip(q, q[1:]):
                    L = math.hypot(b[0] - a[0], b[1] - a[1])
                    m = max(1, int(L / 6))
                    for i in range(m):
                        if int(acc / 22) % 2 == 0:
                            dr.line([(a[0] + (b[0] - a[0]) * i / m, a[1] + (b[1] - a[1]) * i / m), (a[0] + (b[0] - a[0]) * (i + 1) / m, a[1] + (b[1] - a[1]) * (i + 1) / m)], fill=(205, 195, 170), width=6)
                        acc += L / m
    for f in load(d, "ne_10m_rivers_lake_centerlines"):
        if (f["properties"].get("name") or "") == "Jordan":
            for ln in lines(f["geometry"]):
                dr.line([pt(p) for p in ln], fill=(90, 180, 235), width=9, joint="curve")
    for f in load(d, "ne_10m_lakes"):
        for po in polys(f["geometry"]):
            if near(po[0]):
                dr.polygon([pt(p) for p in po[0]], fill=(70, 200, 235) if f["properties"]["name"] == "Dead Sea" else (90, 180, 235))
    save(img, path)
    return lambda lon, lat: (11 + 78 * pt((lon, lat))[0] / (W * Q), 71.8 * pt((lon, lat))[1] / (H * Q))


def lake_shapes(d, out):
    """琵琶湖と死海(北の湖)を同じ縮尺で。"""
    shp = {}
    for f in load(d, "ne_10m_lakes"):
        n = f["properties"]["name"]
        if n in ("Biwa Ko", "Dead Sea"):
            for po in polys(f["geometry"]):
                r = po[0]
                la = sum(p[1] for p in r) / len(r)
                if n == "Dead Sea" and la < 31.3:
                    continue
                k = math.cos(math.radians(la))
                shp[n] = [(p[0] * k * 111.32, -p[1] * 110.9) for p in r]
    box = max(max(max(p[i] for p in r) - min(p[i] for p in r) for i in (0, 1)) for r in shp.values())
    for n, r in shp.items():
        S = 900
        cx, cy = [(max(p[i] for p in r) + min(p[i] for p in r)) / 2 for i in (0, 1)]
        img = Image.new("RGBA", (S, S))
        ImageDraw.Draw(img).polygon([((x - cx) / box * S * 0.96 + S / 2, (y - cy) / box * S * 0.96 + S / 2) for x, y in r], fill=(120, 225, 245, 255) if n == "Biwa Ko" else (255, 130, 132, 255))
        img.save(out / f"{n}.png")


def tofu(path):
    """白い豆腐1丁(平らな絵)。"""
    k, img = 8, Image.new("RGBA", (960, 720))
    dr = ImageDraw.Draw(img)
    q = lambda *a: [(x * k, y * k) for x, y in a]
    dr.ellipse([4 * k, 58 * k, 116 * k, 88 * k], fill=(96, 150, 200, 255), outline=(40, 40, 44, 255), width=16)
    dr.polygon(q((22, 30), (62, 40), (62, 76), (22, 64)), fill=(240, 238, 228, 255))
    dr.polygon(q((62, 40), (98, 28), (98, 62), (62, 76)), fill=(218, 215, 202, 255))
    dr.polygon(q((22, 30), (58, 19), (98, 28), (62, 40)), fill=(255, 254, 248, 255))
    dr.line(q((22, 30), (58, 19), (98, 28), (98, 62), (62, 76), (22, 64), (22, 30)), fill=(40, 40, 44, 255), width=18, joint="curve")
    img.save(path)


SKY = ((34, 58, 92), (58, 84, 112))
SOIL, SOIL2 = (104, 80, 56), (78, 58, 42)


def water(img, pts, col, a=235):
    lay = Image.new("RGBA", img.size)
    ImageDraw.Draw(lay).polygon(pts, fill=col + (a,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB"))


def soil(dr, top):
    dr.polygon(P(top + [(90, 73), (10, 73)]), fill=SOIL)
    dr.line(P(top), fill=(150, 122, 86), width=14, joint="curve")


def sea_section(path):
    """海の水面と死海の水面(縦 14%→56% が 430m)。"""
    img, dr = new(*SKY)
    water(img, P([(10, 14), (27, 14), (27, 73), (10, 73)]), (52, 140, 205))
    dr = ImageDraw.Draw(img)
    top = smooth([(10, 40), (17, 36), (23, 18), (27, 9), (31, 7), (36, 12), (42, 28), (48, 46), (53, 55), (57, 60), (63, 63.5), (69, 62), (73, 56), (77, 44), (81, 26), (85, 12), (90, 7)])
    soil(dr, top)
    water(img, P([p for p in top if 53 <= p[0] <= 73.2 and p[1] >= 55.9]), (80, 205, 235))
    save(img, path)


def two_lakes(path):
    """ガリラヤ湖 → ヨルダン川 → 死海 の断面(左から右へ下る)。"""
    img, dr = new(*SKY)
    top = smooth([(10, 14), (15, 20), (19, 27), (24, 35), (30, 37), (35, 34), (38, 28.5), (43, 31), (50, 38), (56, 45), (60, 51), (64, 59), (70, 63), (76, 61), (80, 52), (84, 34), (90, 16)])
    soil(dr, top)
    water(img, P([p for p in top if 19 < p[0] < 38.2 and p[1] >= 28.2]), (90, 180, 240))
    # 川(ガリラヤ湖のふちから死海へ)
    dr = ImageDraw.Draw(img)
    river = [(x, y - 0.6) for x, y in top if 37.6 <= x <= 61]
    dr.line(P(river), fill=(90, 180, 240), width=26, joint="curve")
    water(img, P([p for p in top if 59 < p[0] < 82 and p[1] >= 51]), (80, 205, 235))
    save(img, path)


def sinkhole(path, open_):
    img, dr = new(*SKY)
    g = 24
    top = [(10, g), (56, g), (62, 28), (70, 38), (90, 42)]
    soil(dr, top)
    # 塩の層
    salt = [(10, 44), (56, 44), (66, 46), (90, 47), (90, 56), (66, 55), (56, 54), (10, 54)]
    dr.polygon(P(salt), fill=(232, 232, 226))
    for i in range(420):
        x, y = 10 + (i * 0.61803 % 1) * 80, 45.5 + (i * 0.7548 % 1) * 8
        dr.rectangle([sx(x), sy(y), sx(x) + 12, sy(y) + 12], fill=(205, 210, 212))
    if open_:
        hole = smooth([(31, 24), (32, 32), (30, 44), (31, 52), (36, 56), (44, 56), (49, 52), (50, 44), (48, 32), (49, 24)])
        m = Image.new("L", img.size)
        ImageDraw.Draw(m).polygon(P(hole), fill=255)
        dark = Image.new("RGB", img.size, (24, 20, 20))
        img.paste(dark, (0, 0), m)
        # 落ちた土
        ImageDraw.Draw(img).polygon(P(smooth([(31, 53), (35, 50), (40, 48.5), (45, 50.5), (49, 53), (46, 58), (34, 58)])), fill=SOIL)
    water(img, P([(70, 36.5), (90, 36.5), (90, 42), (70, 38)]), (80, 205, 235))
    water(img, P([(66.5, 36.5), (90, 36.5), (90, 42), (70, 38), (68, 36.5)]), (80, 205, 235))
    save(img, path)


if __name__ == "__main__":
    out, ne = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    ne.mkdir(parents=True, exist_ok=True)
    q = make_map(ne, out / "地図_死海.jpg", 35.45, 31.7, 1.75)
    for n, a in {"死海": (35.49, 31.5), "ガリラヤ湖": (35.6, 32.8), "パレスチナ": (35.2, 32.1), "イスラエル": (34.85, 31.3), "ヨルダン": (36.2, 31.6)}.items():
        print("死海の地図", n, [round(v, 1) for v in q(*a)])
    q = make_map(ne, out / "地図_紅海.jpg", 35.4, 29.9, 5.2)
    for n, a in {"死海": (35.49, 31.5), "紅海の北の端": (34.98, 29.5), "紅海": (34.6, 28.2)}.items():
        print("紅海の地図", n, [round(v, 1) for v in q(*a)])
    lake_shapes(ne, out)
    tofu(out / "豆腐.png")
    sea_section(out / "断面_海と死海.jpg")
    two_lakes(out / "断面_2つの湖.jpg")
    sinkhole(out / "陥没穴_前.jpg", False)
    sinkhole(out / "陥没穴_後.jpg", True)
