# 香山滋の解説の自作の図(ペンネームのしくみ)を作るスクリプト。使い方: python scripts/kayama_shigeru_figs.py <出力ファイル>
# 色はほかの自作の図と同じ(紺の背景、白と黄色の文字、IPAゴシック、1600×1000)。台本にある言葉だけを使う。
import glob
import math
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
F = (glob.glob("/usr/share/fonts/**/ipag.ttf", recursive=True)
     + glob.glob("/usr/share/fonts/**/ipag*.ttf", recursive=True))[0]
W, H = 1600, 1000
BG = (18, 28, 48); CARD = (30, 44, 72); WHITE = (245, 245, 245); YEL = (255, 214, 80); GRAY = (175, 185, 205)


def font(s):
    return ImageFont.truetype(F, s)


def txt(d, xy, s, size, fill=WHITE, anchor="mm"):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=(2 if size >= 60 else 0), stroke_fill=fill)


def arrow(d, x1, y1, x2, y2, c=YEL, w=8):
    d.line([(x1, y1), (x2, y2)], fill=c, width=w)
    a = math.atan2(y2 - y1, x2 - x1); L = 30
    d.polygon([(x2, y2), (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45)),
               (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))], fill=c)


im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)
txt(d, (W // 2, 80), "「香山滋」というペンネーム", 66, YEL)
d.line([(160, 140), (W - 160, 140)], fill=YEL, width=4)

# 上: 本名 → 筆名
d.rounded_rectangle([170, 200, 700, 400], 24, fill=CARD)
txt(d, (435, 245), "本名", 40, GRAY)
txt(d, (435, 330), "山田 鉀治", 96, WHITE)
arrow(d, 740, 300, 860, 300, w=10)
d.rounded_rectangle([900, 200, 1430, 400], 24, fill=CARD, outline=YEL, width=5)
txt(d, (1165, 245), "ペンネーム", 40, GRAY)
txt(d, (1165, 330), "香山 滋", 96, YEL)

# 下: 字の置きかえ
rows = [("鉀", "香", "同じ音で置きかえ"), ("治", "滋", "同じ音で置きかえ"), ("山", "山", "そのまま残す")]
for i, (a, b, note) in enumerate(rows):
    y = 500 + i * 120
    txt(d, (420, y), a, 84, WHITE)
    arrow(d, 490, y, 610, y)
    txt(d, (680, y), b, 84, YEL)
    txt(d, (760, y), note, 46, WHITE, "lm")

# 読み方
txt(d, (W // 2, 900), "読み方は「コウヤマ」ではなく「カヤマ」", 52, WHITE)
im.save(OUT)
