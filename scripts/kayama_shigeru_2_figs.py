# 香山滋の解説その2の自作の図(5歳のサバ読み)を作るスクリプト。使い方: python scripts/kayama_shigeru_2_figs.py <出力ファイル>
# 色はほかの自作の図と同じ(紺の背景、白と黄色の文字、IPAゴシック、1600×1000)。台本にある言葉・数字だけを使う。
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


def arrow(d, x1, y1, x2, y2, c=YEL, w=10):
    d.line([(x1, y1), (x2, y2)], fill=c, width=w)
    a = math.atan2(y2 - y1, x2 - x1); L = 34
    d.polygon([(x2, y2), (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45)),
               (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))], fill=c)


im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)
txt(d, (W // 2, 90), "香山滋の生まれ年", 70, YEL)
d.line([(160, 155), (W - 160, 155)], fill=YEL, width=4)

d.rounded_rectangle([150, 260, 700, 600], 28, fill=CARD)
txt(d, (425, 320), "本当の生まれ年", 46, GRAY)
txt(d, (425, 440), "1904年", 120, WHITE)
txt(d, (425, 550), "7月1日・東京の牛込", 40, GRAY)

arrow(d, 740, 430, 860, 430)
txt(d, (800, 370), "5歳若く", 44, YEL)

d.rounded_rectangle([900, 260, 1450, 600], 28, fill=CARD, outline=YEL, width=6)
txt(d, (1175, 320), "名乗っていた生まれ年", 46, GRAY)
txt(d, (1175, 440), "1909年", 120, YEL)
txt(d, (1175, 550), "国の図書館の記録にも", 40, GRAY)

txt(d, (W // 2, 730), "本当より5歳も若く言っていた", 60, WHITE)
txt(d, (W // 2, 850), "少しでも若い新人として見てほしかった", 46, GRAY)
im.save(OUT)
