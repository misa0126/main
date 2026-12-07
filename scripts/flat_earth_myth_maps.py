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


import matplotlib.patheffects as pe


def title(fig, text):
    fig.text(0.5, 0.92, text, color=YEL, fontsize=48, ha="center", va="center", weight="bold",
             path_effects=[pe.withStroke(linewidth=1.5, foreground=YEL)])
    fig.add_artist(plt.Line2D([0.1, 0.9], [0.86, 0.86], color=YEL, lw=3))


def map_axes(fig, rect, extent, central):
    ax = fig.add_axes(rect, projection=ccrs.PlateCarree(central_longitude=central))
    ax.set_extent(extent, crs=ccrs.PlateCarree())
    ax.set_facecolor(BG)
    ax.add_feature(cfeature.LAND.with_scale("50m"), facecolor=LAND, edgecolor=COAST, linewidth=0.8)
    ax.spines["geo"].set_edgecolor(GRAY)
    ax.spines["geo"].set_linewidth(2)
    return ax


def dot(ax, lon, lat, color, size=18):
    ax.plot(lon, lat, "o", color=color, markersize=size, markeredgecolor=WHITE, markeredgewidth=3,
            transform=ccrs.PlateCarree(), zorder=6)


def label(ax, lon, lat, text, color=WHITE, size=32, ha="center", va="center"):
    # 地図の上でも読めるように、紺のふちを付ける
    ax.text(lon, lat, text, color=color, fontsize=size, ha=ha, va=va, weight="bold",
            transform=ccrs.PlateCarree(), zorder=7,
            path_effects=[pe.withStroke(linewidth=7, foreground=BG)])


def legend(fig, y, items):
    """地図の下に「線の色 = 意味」を並べる(地図の上に長い文字を置かない)。"""
    n = len(items)
    for i, (color, text) in enumerate(items):
        x = (i + 0.5) / n
        fig.add_artist(plt.Line2D([x - 0.19, x - 0.13], [y, y], color=color, lw=10, solid_capstyle="round"))
        fig.text(x - 0.11, y, text, color=WHITE, fontsize=34, ha="left", va="center", weight="bold")


# ---------- 1. コロンブスの見積もりと実際の距離(カナリア諸島から日本まで) ----------
fig = new_fig()
title(fig, "コロンブスが考えた日本の位置")
ax = map_axes(fig, [0.03, 0.15, 0.94, 0.69], [-228, 12, -12, 70], central=-108)
canary = (-15.5, 28.2)
japan = (139.7 - 360, 35.7)    # 東京あたり(地図では西へ回る)
# 見積もり: 約2400海里。北緯28度で経度1度はおよそ 60*cos(28°)≒53海里 → 約45度西
est_lon = canary[0] - 2400 / (60 * math.cos(math.radians(canary[1])))
ax.plot([canary[0], japan[0]], [canary[1] - 1.2, japan[1]], color=BLUE, lw=8, solid_capstyle="round",
        transform=ccrs.PlateCarree(), zorder=4)
ax.plot([canary[0], est_lon], [canary[1] + 1.2, canary[1] + 1.2], color=RED, lw=10, solid_capstyle="round",
        transform=ccrs.PlateCarree(), zorder=5)
dot(ax, *canary, WHITE)
dot(ax, *japan, BLUE)
dot(ax, est_lon, canary[1] + 1.2, RED)
label(ax, canary[0] + 2, canary[1] - 7, "カナリア諸島", WHITE, 30, ha="right")
label(ax, japan[0] + 4, japan[1] + 8, "本当の日本", BLUE, 34, ha="left")
label(ax, est_lon, canary[1] + 11, "コロンブスの日本", RED, 34)
label(ax, -100, 50, "アメリカ大陸", GRAY, 30)
label(ax, -150, 5, "太平洋", GRAY, 32)
legend(fig, 0.075, [(RED, "見積もり 約2400海里"), (BLUE, "実際 約1万600海里")])
fig.savefig(f"{OUT}/地図_コロンブスの計算.png", facecolor=BG)
plt.close(fig)

# ---------- 2. 1498年 コロンブスの3回目の航海 ----------
fig = new_fig()
title(fig, "1498年　コロンブスの3回目の航海")
ax = map_axes(fig, [0.03, 0.15, 0.94, 0.69], [-80, 2, 0, 42], central=-39)
route = [(-6.35, 36.8), (-16.9, 32.7), (-17.2, 28.1), (-23.5, 15.0), (-40, 9.5),
         (-61.0, 10.1), (-62.4, 10.6), (-64.0, 11.2), (-69.9, 18.5)]
lons, lats = zip(*route)
ax.plot(lons, lats, color=YEL, lw=7, transform=ccrs.Geodetic(), zorder=5)
ax.annotate("", xy=route[-1], xytext=route[-2], xycoords=ccrs.PlateCarree()._as_mpl_transform(ax),
            arrowprops=dict(arrowstyle="-|>,head_length=1.4,head_width=0.8", color=YEL, lw=7), zorder=6)
dot(ax, *route[0], RED)
label(ax, -6.5, 40.0, "スペイン", WHITE, 34)
label(ax, -62, 3.5, "南アメリカ大陸", WHITE, 34)
label(ax, -69.5, 23.0, "イスパニョーラ島", WHITE, 30)
label(ax, -36, 26, "大西洋", GRAY, 36)
label(ax, -9, 16, "アフリカ大陸", GRAY, 32)
fig.text(0.5, 0.075, "この航海の報告で「地球は洋梨の形」と書いた", color=YEL, fontsize=38,
         ha="center", va="center", weight="bold", path_effects=[pe.withStroke(linewidth=1.2, foreground=YEL)])
fig.savefig(f"{OUT}/地図_3回目の航海.png", facecolor=BG)
plt.close(fig)

# ---------- 3. 船は下から水平線に隠れていく(PILで描く) ----------
im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)


def f(size):
    return ImageFont.truetype(FONT, size)


def text(xy, s, size, fill=WHITE, anchor="mm"):
    d.text(xy, s, font=f(size), fill=fill, anchor=anchor, stroke_width=(2 if size >= 60 else 1), stroke_fill=fill)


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


text((W // 2, 80), "船は下のほうから隠れていく", 66, YEL)
d.line([(160, 140), (W - 160, 140)], fill=YEL, width=4)

# 上: 横から見た図(海の表面が丸くふくらんでいる)。下のこまと重ならないよう y=560 で切る
cxE, cyE, R = 800, 2100, 1700
sea = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(sea).ellipse([cxE - R, cyE - R, cxE + R, cyE + R], fill=(40, 86, 140, 255), outline=BLUE, width=5)
sea = sea.crop((0, 0, W, 560))
im.paste(sea, (0, 0), sea)
top = cyE - R                            # 円のいちばん上 = 400
def sea_y(x):
    return cyE - math.sqrt(max(R * R - (x - cxE) ** 2, 0))
eye = (230, top)
d.ellipse([eye[0] - 26, eye[1] - 26, eye[0] + 26, eye[1] + 26], fill=WHITE)
d.ellipse([eye[0] - 10, eye[1] - 10, eye[0] + 10, eye[1] + 10], fill=BG)
d.rectangle([eye[0] - 6, eye[1] + 26, eye[0] + 6, 560], fill=WHITE)
text((eye[0], eye[1] - 70), "見る人", 44)
d.line([eye, (1560, top)], fill=YEL, width=5)
ship(560, sea_y(560), 0.85)
ship(1150, sea_y(1150), 0.85, clip_y=top, ghost=55)
ship(1420, sea_y(1420), 0.85, clip_y=top, ghost=55)
text((1300, 210), "線より下は見えない", 44, YEL)

# 下: 見え方(3つのこま)
panel_y0, panel_y1 = 600, 960
labels = ["近い", "遠い", "もっと遠い"]
notes = ["全部見える", "船体が隠れる", "帆柱の先だけ"]
hidden = [0, 50, 125]
for i in range(3):
    x0 = 110 + i * 480
    x1 = x0 + 420
    d.rounded_rectangle([x0, panel_y0, x1, panel_y1], radius=18, fill=CARD, outline=GRAY, width=3)
    horizon = panel_y0 + 230
    d.rectangle([x0 + 6, horizon, x1 - 6, panel_y1 - 70], fill=(40, 86, 140))
    d.line([(x0 + 6, horizon), (x1 - 6, horizon)], fill=BLUE, width=3)
    ship((x0 + x1) // 2, horizon + hidden[i], 1.0, clip_y=horizon)
    text(((x0 + x1) // 2, panel_y0 + 40), labels[i], 44, YEL)
    text(((x0 + x1) // 2, panel_y1 - 36), notes[i], 42)
im.save(f"{OUT}/図_船が隠れていく.png")
print("ok")
