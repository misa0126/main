# 中島春雄の解説の自作の図(1枚)を作るスクリプト。使い方: python scripts/nakajima_haruo_figs.py <出力フォルダ>
# 178行「コングの大きさは約10メートル、ゴジラは50メートルの設定だ」「戦艦大和とほぼ同じ高さ」(54行: 水面から50〜60メートル)。
# 数字は台本にあるものだけ。
import glob
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
F = (glob.glob("/usr/share/fonts/**/ipag.ttf", recursive=True)
     + glob.glob("/usr/share/fonts/**/ipag*.ttf", recursive=True))[0]
W, H = 1600, 1000
BG = (18, 28, 48); CARD = (30, 44, 72); WHITE = (245, 245, 245); YEL = (255, 214, 80)
RED = (240, 96, 80); BLUE = (110, 180, 255); GRAY = (175, 185, 205)


def font(s):
    return ImageFont.truetype(F, s)


def txt(d, xy, s, size, fill=WHITE, anchor="la"):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=(2 if size >= 60 else 1), stroke_fill=fill)


im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)
txt(d, (W // 2, 80), "怪獣の大きさくらべ", 66, YEL, "mm")
d.line([(160, 140), (W - 160, 140)], fill=YEL, width=4)

ground = 880
top = 250                       # 60メートルの高さ
scale = (ground - top) / 60     # 1メートルあたりの画素
d.line([(120, ground), (W - 120, ground)], fill=GRAY, width=4)
for m in (10, 20, 30, 40, 50, 60):
    y = ground - m * scale
    d.line([(160, y), (W - 160, y)], fill=(45, 60, 92), width=2)
    txt(d, (150, y), f"{m}m", 30, GRAY, "rm")

bars = [("キングコング", "約10メートル", 10, 10, GRAY, 330),
        ("ゴジラ", "50メートル", 50, 50, YEL, 800),
        ("戦艦大和", "水面から50〜60メートル", 50, 60, BLUE, 1270)]
for name, label, lo, hi, c, cx in bars:
    bw = 240
    y_hi = ground - hi * scale
    y_lo = ground - lo * scale
    d.rectangle([cx - bw // 2, y_lo, cx + bw // 2, ground], fill=c)
    if hi != lo:  # 幅のある所はうすく
        d.rectangle([cx - bw // 2, y_hi, cx + bw // 2, y_lo], fill=tuple(int(v * 0.55 + b * 0.45) for v, b in zip(c, BG)))
    txt(d, (cx, ground + 50), name, 50, WHITE, "mm")
    txt(d, (cx, y_hi - 40), label, 40 if len(label) < 8 else 34, c, "mm")

im.save(f"{OUT}/図_大きさくらべ.png")
print(f"{OUT}/図_大きさくらべ.png")
