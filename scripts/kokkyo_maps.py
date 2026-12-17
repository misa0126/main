# 「国境は誰が決めたのか？」の自作の地図(9枚)を作るスクリプト。
# ネットの今の地図(ほかのサイトが作ったと分かるもの)の代わりに作った(ユーザーの希望。2026年12月7日)。
# 見た目は図解と同じ(material_collector/fig_style.py の Fig: 暗い背景・見出しの帯・M PLUS Rounded の字・光る線)。
# 使い方: PYTHONPATH=. python scripts/kokkyo_maps.py <出力フォルダ>
#   要るもの: pip install cartopy(初回に Natural Earth の国境・海岸線を自動でダウンロードする)
import sys
from pathlib import Path

import cartopy.crs as ccrs
import cartopy.io.shapereader as shpreader
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from shapely.geometry import LineString, box

from material_collector.fig_style import Fig, SS, col

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
PC = ccrs.PlateCarree()

COUNTRIES = {}
for rec in shpreader.Reader(shpreader.natural_earth("10m", "cultural", "admin_0_countries")).records():
    COUNTRIES[rec.attributes["NAME"]] = rec.geometry
DISPUTED = {}
for rec in shpreader.Reader(shpreader.natural_earth("10m", "cultural", "admin_0_disputed_areas")).records():
    DISPUTED[rec.attributes["NAME"]] = rec.geometry

LAND = "#3b4a63"
EDGE = "#c9d3e3"
SEA = "#101a2c"


class MapFig:
    """Fig(見出し付き)の下に地図を描き、経度・緯度から画素の位置を出す"""

    def __init__(self, title, extent, top_pad=10):
        # 見出しは左に寄せる(右上には章の印が重なるため)
        self.f = Fig(None)
        _orig = self.f.text
        self.f.text = lambda xy, t, *a, **k: _orig((40, xy[1]), t, *a, **dict(k, anchor="lm")) if k.get("anchor") == "mm" and xy[1] < 60 else _orig(xy, t, *a, **k)
        self.f.header(title)
        self.f.text = _orig
        self.extent = extent  # (西, 東, 南, 北)
        self.x0, self.y0 = 40, self.f.top + top_pad
        self.w, self.h = self.f.w - 80, self.f.h - self.y0 - 30
        self.fig = plt.figure(figsize=(self.w / 100, self.h / 100), dpi=100 * SS)
        self.fig.patch.set_alpha(0)
        self.ax = self.fig.add_axes([0, 0, 1, 1], projection=PC)
        self.ax.set_extent(extent, crs=PC)
        self.ax.set_aspect("auto")
        self.ax.set_facecolor(SEA)
        self.ax.spines["geo"].set_edgecolor("#7f8aa0")
        self.ax.spines["geo"].set_linewidth(2 * SS)
        clip = box(extent[0] - 5, extent[2] - 5, extent[1] + 5, extent[3] + 5)
        geoms = [g.intersection(clip) for g in COUNTRIES.values() if g.intersects(clip)]
        self.ax.add_geometries(geoms, PC, facecolor=LAND, edgecolor=EDGE, linewidth=1.2 * SS, zorder=1)

    def fill(self, geom, color, alpha=0.85, z=2):
        self.ax.add_geometries([geom], PC, facecolor=col(color) if isinstance(color, str) and not color.startswith("#") else color,
                               edgecolor="white", linewidth=1.5 * SS, alpha=alpha, zorder=z)

    def line(self, pts, color="黄", width=5, z=5, dashes=None):
        c = tuple(v / 255 for v in col(color))
        xs, ys = zip(*pts)
        self.ax.plot(xs, ys, color=c, linewidth=(width + 6) * SS, alpha=0.25, transform=PC, zorder=z, solid_capstyle="round")
        kw = {"dashes": dashes} if dashes else {}
        self.ax.plot(xs, ys, color=c, linewidth=width * SS, transform=PC, zorder=z + 1, solid_capstyle="round", **kw)

    def dot(self, lon, lat, color="黄", r=9):
        c = tuple(v / 255 for v in col(color))
        self.ax.plot(lon, lat, "o", color=c, markersize=r * 2 * SS, markeredgecolor="white", markeredgewidth=1.5 * SS,
                     transform=PC, zorder=8)

    def px(self, lon, lat):
        w, e, s, n = self.extent
        return (self.x0 + (lon - w) / (e - w) * self.w, self.y0 + (n - lat) / (n - s) * self.h)

    def save(self, name, labels):
        tmp = OUT / f"_{name}_map.png"
        self.fig.savefig(tmp, transparent=True)
        plt.close(self.fig)
        m = Image.open(tmp).convert("RGBA").resize((self.w * SS, self.h * SS), Image.LANCZOS)
        self.f.im.alpha_composite(m, (self.x0 * SS, self.y0 * SS))
        tmp.unlink()
        for lon, lat, text, size, color in labels:
            x, y = self.px(lon, lat)
            self.f.text((x, y), text, size, color=color, anchor="mm", emph="黄")
        self.f.save(OUT / f"{name}.png")
        print("saved", OUT / f"{name}.png")


# 1. アフリカの国境(4行)
def shared(a, b):
    g = COUNTRIES[a].boundary.intersection(COUNTRIES[b].buffer(0.05))
    return [list(x.coords) for x in getattr(g, "geoms", [g]) if isinstance(x, LineString) and len(x.coords) > 1]


m = MapFig("アフリカの国境 … 【まっすぐな線】が多い", (-20, 54, -36, 38))
for a, b in (("Egypt", "Libya"), ("Egypt", "Sudan"), ("Libya", "Chad"), ("Libya", "Sudan"), ("Algeria", "Mali"),
             ("Algeria", "Mauritania"), ("Mali", "Mauritania"), ("Algeria", "Niger"), ("Libya", "Niger"),
             ("Namibia", "Botswana"), ("Namibia", "South Africa")):
    for pts in shared(a, b):
        m.line(pts, "黄", 4)
m.save("map_africa", [(5, 23, "サハラ砂漠", 40, "白"), (33, 25.5, "まっすぐな線", 36, "黄")])

# 2. リビア(104行)
m = MapFig("フランスに囲まれた【スペインの町】", (1.72, 2.22, 42.33, 42.57))
spain = COUNTRIES["Spain"]
llivia = [g for g in spain.geoms if g.bounds[0] > 1.9 and g.bounds[2] < 2.1 and g.bounds[1] > 42.44]
for g in llivia:
    m.fill(g, "#ff9a3c", alpha=1, z=3)
m.fill(spain.intersection(box(1.5, 42.0, 2.5, 42.6)), "#c77a3a", alpha=0.75, z=2)
m.fill(COUNTRIES["France"].intersection(box(1.5, 42.3, 2.5, 42.8)), "#4a6fa5", alpha=0.75, z=2)
m.line([(1.958, 42.448), (1.946, 42.434)], "黄", 6)   # 道(約1.8km)
m.save("map_llivia", [(1.86, 42.53, "フランス", 46, "白"), (1.88, 42.37, "スペイン", 46, "白"),
                      (1.993, 42.488, "【リビア】", 46, "白"), (2.07, 42.43, "道1本 約1.8km", 34, "黄")])

# 3. 教皇の線(1493年)と、西へずらした線(1494年)(252行)
m = MapFig("1493年の線 → 1494年に【西へ】", (-95, 15, -45, 30))
m.fill(COUNTRIES["Brazil"], "#3f9a6a", alpha=0.55, z=2)
m.line([(-38, 29), (-38, -44)], "灰", 5, dashes=(3, 2))
m.line([(-46.6, 29), (-46.6, -44)], "黄", 7)
m.save("map_tordesillas", [(-30.5, 24, "1493年 教皇の線", 32, "灰"), (-58, 24, "【1494年】", 40, "黄"),
                           (-75, 5, "スペイン", 46, "白"), (-15, 5, "ポルトガル", 46, "白"),
                           (-45, -13, "今のブラジル", 36, "白")])

# 4. 地球の反対側の線(1529年)(268行)
m = MapFig("1529年 地球の反対側の線", (110, 170, 15, 55))
m.line([(144.5, 54), (144.5, 16)], "黄", 7)
m.save("map_zaragoza", [(139, 37, "日本", 46, "白"), (156, 30, "【1529年】の線", 40, "黄"),
                        (124, 22, "ポルトガル側", 40, "白"), (160, 46, "スペイン側", 40, "白")])

# 5. アメリカとカナダの北緯49度(282行)
m = MapFig("アメリカとカナダの【北緯49度】", (-132, -58, 26, 62))
m.line([(-95.15, 49), (-114.06, 49)], "黄", 6)
m.line([(-114.06, 49), (-123.3, 49)], "オレンジ", 6)
m.save("map_49", [(-100, 56, "カナダ", 50, "白"), (-100, 40, "アメリカ", 50, "白"),
                  (-104, 51.2, "1818年", 34, "黄"), (-119, 51.2, "1846年", 34, "オレンジ"),
                  (-108, 46.4, "約2,030km", 36, "黄")])

# 6. 樺太の北緯50度(320行)
m = MapFig("樺太の【北緯50度】(1905年)", (130, 158, 41, 56))
m.line([(141.6, 50), (144.4, 50)], "黄", 7)
m.save("map_karafuto", [(148, 52.5, "ロシア", 44, "白"), (148, 47.5, "日本(1905年〜)", 40, "白"),
                        (151, 50, "北緯50度", 40, "黄"), (142.5, 43.2, "北海道", 36, "白")])

# 7. エジプトとスーダンの北緯22度(378行)
m = MapFig("【1899年】 北緯22度の線", (22, 40, 15, 30))
m.line([(25, 22), (36.9, 22)], "黄", 7)
m.save("map_22", [(30, 26, "エジプト", 54, "白"), (30, 18, "スーダン", 54, "白"), (38.6, 22, "北緯22度", 30, "黄")])

# 8. 2本の線とすき間(389行)
m = MapFig("線が2本 → 【すき間】ができた", (31.2, 38.2, 20.3, 24.3))
m.fill(DISPUTED["Halayib Triangle"], "#e05a5a", alpha=0.85, z=3)
m.fill(DISPUTED["Bir Tawil"], "#f0d050", alpha=0.95, z=3)
m.line([(31.2, 22), (37.5, 22)], "白", 4, dashes=(3, 2))
m.save("map_bir_tawil", [(32.3, 23.6, "エジプト", 44, "白"), (32.3, 20.8, "スーダン", 44, "白"),
                         (35.6, 22.85, "両方が\n『うちのもの』", 30, "白"), (33.63, 21.35, "どの国も\n『いらない』", 30, "黄"),
                         (37.6, 21.7, "1本目の線", 24, "灰")])

# 9. ケニアとタンザニア(537行)
m = MapFig("ケニアとタンザニアの国境", (29, 43, -8.5, 3.5))
ke, tz = COUNTRIES["Kenya"], COUNTRIES["Tanzania"]
m.fill(ke, "#4a6fa5", alpha=0.7, z=2)
m.fill(tz, "#c77a3a", alpha=0.7, z=2)
shared = ke.boundary.intersection(tz.buffer(0.03))
for g in getattr(shared, "geoms", [shared]):
    if isinstance(g, LineString) and len(g.coords) > 1:
        m.line(list(g.coords), "黄", 5)
m.dot(37.355, -3.066, "白", 10)
m.dot(39.67, -4.04, "水色", 8)
m.save("map_kilimanjaro", [(38.5, 1.5, "ケニア", 48, "白"), (35, -6, "タンザニア", 48, "白"),
                           (36.3, -2.2, "キリマンジャロ", 30, "白"), (41.3, -4.6, "モンバサ", 30, "水色"),
                           (32.9, -1.0, "大きな湖", 28, "水色")])
