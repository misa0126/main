# 「中世の人は、本当に地球が平らだと思っていたのか」の自作の地図・図(3枚)を作るスクリプト。
# ネットの地図・図解(ほかのサイトが作ったと分かるもの)の代わりに作った(ユーザーの希望。2026年12月7日)。
# 使い方: python scripts/flat_earth_myth_maps.py <出力フォルダ>
#   要るもの: pip install cartopy(初回に Natural Earth の海岸線を自動でダウンロードする)
import glob
import math
import sys

import cartopy.crs as ccrs
import cartopy.feature as cfeature
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
FONT = (glob.glob("/usr/share/fonts/**/ipag.ttf", recursive=True)
        + glob.glob("/usr/share/fonts/**/ipag*.ttf", recursive=True))[0]
font_manager.fontManager.addfont(FONT)
JP = font_manager.FontProperties(fname=FONT).get_name()
plt.rcParams["font.family"] = JP

# flat_earth_myth_figs.py の図と同じ色
BG = "#121c30"; CARD = "#1e2c48"; WHITE = "#f5f5f5"; YEL = "#ffd650"; RED = "#f06050"
BLUE = "#6eb4ff"; GRAY = "#aab4c8"; LAND = "#56607a"; COAST = "#8a95ad"
W, H, DPI = 1600, 1000, 100


def new_fig():
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor=BG)
    return fig


def title(fig, text, sub=None):
    fig.text(0.5, 0.93, text, color=YEL, fontsize=44, ha="center", va="center", weight="bold")
    fig.add_artist(plt.Line2D([0.1, 0.9], [0.878, 0.878], color=YEL, lw=3))
    if sub:
        fig.text(0.5, 0.05, sub, color=WHITE, fontsize=30, ha="center", va="center", weight="bold")


def map_axes(fig, rect, extent, central):
    ax = fig.add_axes(rect, projection=ccrs.PlateCarree(central_longitude=central))
    ax.set_extent(extent, crs=ccrs.PlateCarree())
    ax.set_facecolor(BG)
    ax.add_feature(cfeature.LAND.with_scale("50m"), facecolor=LAND, edgecolor=COAST, linewidth=0.8)
    ax.spines["geo"].set_edgecolor(GRAY)
    ax.spines["geo"].set_linewidth(2)
    return ax


def dot(ax, lon, lat, color, size=14):
    ax.plot(lon, lat, "o", color=color, markersize=size, markeredgecolor=WHITE, markeredgewidth=2,
            transform=ccrs.PlateCarree(), zorder=6)


def label(ax, lon, lat, text, color=WHITE, size=26, ha="center", va="center", box=False):
    kw = dict(color=color, fontsize=size, ha=ha, va=va, weight="bold", transform=ccrs.PlateCarree(), zorder=7)
    if box:
        kw["bbox"] = dict(boxstyle="round,pad=0.35", facecolor=CARD, edgecolor=color, linewidth=2)
    ax.text(lon, lat, text, **kw)


# ---------- 1. コロンブスの見積もりと実際の距離(カナリア諸島から日本まで) ----------
fig = new_fig()
title(fig, "コロンブスの計算：カナリア諸島から日本まで")
ax = map_axes(fig, [0.03, 0.13, 0.94, 0.72], [-232, 2, -22, 72], central=-115)
canary = (-15.5, 28.2)
japan = (139.7, 35.7)          # 東京あたり
lat_line = 28.2
# 見積もり: 約2400海里。北緯28度で経度1度はおよそ 60*cos(28°)≒53海里 → 約45度西
est_lon = canary[0] - 2400 / (60 * math.cos(math.radians(lat_line)))
# 実際: カナリア諸島から西へ日本まで(地図では西へ回る線で表す)
ax.plot([canary[0], japan[0] - 360], [canary[1], japan[1]], color=BLUE, lw=7, solid_capstyle="round",
        transform=ccrs.PlateCarree(), zorder=4)
ax.plot([canary[0], est_lon], [lat_line, lat_line], color=RED, lw=9, transform=ccrs.PlateCarree(), zorder=5)
ax.annotate("", xy=(est_lon, lat_line), xytext=(est_lon + 3, lat_line),
            xycoords=ccrs.PlateCarree()._as_mpl_transform(ax),
            arrowprops=dict(arrowstyle="-|>,head_length=1.2,head_width=0.7", color=RED, lw=0), zorder=5)
dot(ax, *canary, RED)
dot(ax, japan[0] - 360, japan[1], BLUE)
dot(ax, est_lon, lat_line, RED, size=12)
label(ax, -11, 21, "カナリア諸島", WHITE, 24)
label(ax, japan[0] - 360, japan[1] + 7, "日本", WHITE, 30)
label(ax, est_lon, lat_line + 9, "コロンブスが考えた日本の位置", RED, 23, box=True)
label(ax, -42, 8, "見積もり：約2400海里（約4500キロ）", RED, 23, box=True)
label(ax, -150, 42, "実際の距離：約1万600海里（約1万9600キロ）", BLUE, 25, box=True)
label(ax, -40, 52, "大西洋", GRAY, 28)
label(ax, -165, 8, "太平洋", GRAY, 28)
label(ax, -100, 55, "アメリカ大陸", WHITE, 24)
fig.text(0.5, 0.06, "見積もりは、実際の4分の1以下だった", color=YEL, fontsize=34, ha="center", va="center", weight="bold")
fig.savefig(f"{OUT}/地図_コロンブスの計算.png", facecolor=BG)
plt.close(fig)

# ---------- 2. 1498年 コロンブスの3回目の航海 ----------
fig = new_fig()
title(fig, "1498年　コロンブスの3回目の航海")
ax = map_axes(fig, [0.03, 0.12, 0.94, 0.74], [-80, 0, 2, 42], central=-40)
route = [(-6.35, 36.8), (-16.9, 32.7), (-17.2, 28.1), (-23.5, 15.0), (-40, 9.5),
         (-61.0, 10.1), (-62.4, 10.6), (-64.0, 11.2), (-69.9, 18.5)]
lons, lats = zip(*route)
ax.plot(lons, lats, color=YEL, lw=6, transform=ccrs.Geodetic(), zorder=5)
for (x1, y1), (x2, y2) in zip(route[2:4], route[3:5]):
    pass
ax.annotate("", xy=route[-1], xytext=route[-2], xycoords=ccrs.PlateCarree()._as_mpl_transform(ax),
            arrowprops=dict(arrowstyle="-|>,head_length=1.2,head_width=0.7", color=YEL, lw=6), zorder=6)
dot(ax, *route[0], RED)
label(ax, -4.5, 39.5, "スペイン", WHITE, 28)
label(ax, -24, 29.5, "カナリア諸島", WHITE, 22, ha="right")
label(ax, -26, 17.5, "カーボベルデ諸島", WHITE, 22, ha="right")
label(ax, -58.5, 7.0, "トリニダード島", WHITE, 22)
label(ax, -62, 3.5, "南アメリカ大陸", WHITE, 26)
label(ax, -69.5, 21.5, "イスパニョーラ島", WHITE, 22)
label(ax, -36, 26, "大西洋", GRAY, 30)
label(ax, -10, 15, "アフリカ大陸", WHITE, 26)
fig.text(0.5, 0.06, "この航海の報告に「地球は洋梨のような形」と書いた", color=YEL, fontsize=32,
         ha="center", va="center", weight="bold")
fig.savefig(f"{OUT}/地図_3回目の航海.png", facecolor=BG)
plt.close(fig)

# ---------- 3. 船は下から水平線に隠れていく(PILで描く) ----------
im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)


def f(size):
    return ImageFont.truetype(FONT, size)


def text(xy, s, size, fill=WHITE, anchor="mm"):
    d.text(xy, s, font=f(size), fill=fill, anchor=anchor, stroke_width=(2 if size >= 50 else 0), stroke_fill=fill)


def ship(cx, base_y, scale, clip_y=None, target=None, ghost=0):
    """帆船を描く。clip_y より下(海の向こう)は描かない。"""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(layer)
    s = scale
    hull = [(cx - 60 * s, base_y - 22 * s), (cx + 70 * s, base_y - 22 * s), (cx + 48 * s, base_y), (cx - 44 * s, base_y)]
    g.polygon(hull, fill=(150, 98, 60))
    g.line([(cx, base_y - 22 * s), (cx, base_y - 150 * s)], fill=(120, 80, 50), width=max(2, int(5 * s)))
    g.polygon([(cx + 4 * s, base_y - 140 * s), (cx + 4 * s, base_y - 34 * s), (cx + 62 * s, base_y - 40 * s)], fill=(240, 236, 220))
    g.polygon([(cx - 4 * s, base_y - 120 * s), (cx - 4 * s, base_y - 38 * s), (cx - 50 * s, base_y - 44 * s)], fill=(225, 220, 200))
    g.polygon([(cx, base_y - 150 * s), (cx + 22 * s, base_y - 143 * s), (cx, base_y - 136 * s)], fill=(240, 96, 80))
    if clip_y is not None:
        alpha = layer.split()[3]
        mask = Image.new("L", (W, H), 255)
        ImageDraw.Draw(mask).rectangle([0, clip_y, W, H], fill=ghost)
        layer.putalpha(Image.composite(alpha, alpha.point(lambda v: v * ghost // 255), mask))
    (target or im).paste(layer, (0, 0), layer)


text((W // 2, 70), "船は下のほうから水平線に隠れていく", 58, YEL)
d.line([(160, 120), (W - 160, 120)], fill=YEL, width=4)

# 上: 横から見た図(海の表面が丸くふくらんでいる)
cxE, cyE, R = 800, 1900, 1500           # 大きな円の一部を海に見立てる
d.ellipse([cxE - R, cyE - R, cxE + R, cyE + R], fill=(40, 86, 140), outline=BLUE, width=5)
top = cyE - R                            # 円のいちばん上 = 400
def sea_y(x):
    return cyE - math.sqrt(max(R * R - (x - cxE) ** 2, 0))
eye = (300, top)                         # 見ている人の目の高さ = 海のいちばん高い所(x=800)と同じ
d.ellipse([eye[0] - 26, eye[1] - 26, eye[0] + 26, eye[1] + 26], fill=WHITE)
d.ellipse([eye[0] - 10, eye[1] - 10, eye[0] + 10, eye[1] + 10], fill=BG)
d.rectangle([eye[0] - 6, eye[1] + 26, eye[0] + 6, sea_y(eye[0])], fill=WHITE)
text((eye[0], eye[1] - 60), "見ている人", 34)
# 目から海面にふれる線(x=800 より先は、この線より下が見えない)
d.line([eye, (1560, top)], fill=YEL, width=4)
ship(560, sea_y(560), 0.85)
ship(1100, sea_y(1100), 0.85, clip_y=top, ghost=70)
ship(1350, sea_y(1350), 0.85, clip_y=top, ghost=70)
text((1050, 230), "黄色い線より下（うすい所）は、海のふくらみで見えない", 32, YEL)

# 下: 見え方(3つのこま)
panel_y0, panel_y1 = 640, 940
labels = ["近いとき", "遠くなると", "もっと遠くなると"]
notes = ["船全体が見える", "船体が隠れる", "帆柱のてっぺんだけ"]
hidden = [0, 50, 125]
for i in range(3):
    x0 = 180 + i * 430
    x1 = x0 + 380
    d.rounded_rectangle([x0, panel_y0, x1, panel_y1], radius=18, fill=CARD, outline=GRAY, width=3)
    horizon = panel_y0 + 190
    d.rectangle([x0 + 6, horizon, x1 - 6, panel_y1 - 70], fill=(40, 86, 140))
    d.line([(x0 + 6, horizon), (x1 - 6, horizon)], fill=BLUE, width=3)
    ship((x0 + x1) // 2, horizon + hidden[i], 0.95, clip_y=horizon)
    text(((x0 + x1) // 2, panel_y0 + 30), labels[i], 30, YEL)
    text(((x0 + x1) // 2, panel_y1 - 35), notes[i], 32)
im.save(f"{OUT}/図_船が隠れていく.png")
print("ok")
