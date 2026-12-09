# 「事故も工事もないのに、なぜ渋滞は起きるのか」の自作の図(7枚)を作るスクリプト。使い方: python scripts/shizen_jutai_figs.py <出力フォルダ>
# 紺の背景に白と黄色の文字(IPAゴシック)、1600×1000 で描き、左右に紺を足して 2040×1000(図解の回の画像の枠 1520×745 と同じ形)で保存。文字は台本の言葉・数字だけ。
import glob
import math
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
F = (glob.glob("/usr/share/fonts/**/ipag.ttf", recursive=True)
     + glob.glob("/usr/share/fonts/**/ipag*.ttf", recursive=True))[0]
W, H = 1600, 1000
BG = (18, 28, 48); CARD = (30, 44, 72); WHITE = (245, 245, 245); YEL = (255, 214, 80)
RED = (240, 96, 80); BLUE = (110, 180, 255); GRAY = (175, 185, 205); GREEN = (110, 210, 130)


def font(s):
    return ImageFont.truetype(F, s)


def txt(d, xy, s, size, fill=WHITE, anchor="la"):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=(2 if size >= 60 else 1), stroke_fill=fill)


def save(im, path):
    # 図解の回は画像の枠が横79%(1520×745)なので、左右に紺を足して枠の形にそろえる
    wide = Image.new("RGB", (2040, H), BG)
    wide.paste(im, ((2040 - W) // 2, 0))
    wide.save(path)


def base(title):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    txt(d, (W // 2, 80), title, 66, YEL, "mm")
    d.line([(160, 140), (W - 160, 140)], fill=YEL, width=4)
    return im, d


def arrow(d, x1, y1, x2, y2, c=YEL, w=8, L=28):
    d.line([(x1, y1), (x2, y2)], fill=c, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    d.polygon([(x2, y2), (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45)),
               (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))], fill=c)


# A: 車間と通れる台数の山(イメージ図)
im, d = base("車間と1時間に通れる台数（イメージ図）")
gx0, gy0, gx1, gy1 = 250, 230, 1400, 800
d.line([(gx0, gy0), (gx0, gy1), (gx1, gy1)], fill=GRAY, width=5)
arrow(d, gx0, gy1, gx1 + 40, gy1, GRAY, 5, 22)
arrow(d, gx0, gy1, gx0, gy0 - 40, GRAY, 5, 22)
txt(d, (gx0 + 20, gy0 - 60), "通れる台数", 36, GRAY, "lm")
txt(d, (gx0, gy1 + 50), "狭い", 40, GRAY, "mm")
txt(d, ((gx0 + gx1) // 2, gy1 + 60), "車間", 46, WHITE, "mm")
txt(d, (gx1, gy1 + 50), "広い", 40, GRAY, "mm")
px = 560
pts = []
for i in range(0, 401):
    x = gx0 + 40 + (gx1 - gx0 - 60) * i / 400
    if x <= px:
        t = (x - (gx0 + 40)) / (px - gx0 - 40)
        y = gy1 - 20 - (gy1 - 20 - 300) * math.sin(t * math.pi / 2) ** 1.4
    else:
        t = (x - px) / (gx1 - 20 - px)
        y = 300 + (gy1 - 150 - 300) * (1 - math.exp(-2.2 * t)) / (1 - math.exp(-2.2))
    pts.append((x, y))
d.line(pts, fill=YEL, width=10, joint="curve")
d.ellipse([px - 18, 300 - 18, px + 18, 300 + 18], fill=YEL)
d.line([(px, 320), (px, gy1)], fill=YEL, width=3)
d.rounded_rectangle([px + 50, 190, px + 610, 370], radius=18, fill=CARD, outline=YEL, width=4)
txt(d, (px + 80, 235), "およそ2000台", 60, YEL, "lm")
txt(d, (px + 80, 300), "車間およそ40メートル", 40, WHITE, "lm")
txt(d, (px + 80, 345), "時速およそ70キロ", 40, WHITE, "lm")
txt(d, (262, 262), "詰めすぎ", 48, RED, "lm")
txt(d, (262, 318), "渋滞で減る", 40, RED, "lm")
txt(d, (1020, 690), "空けすぎ", 48, BLUE, "lm")
txt(d, (1020, 745), "すかすかで減る", 40, BLUE, "lm")
d.rounded_rectangle([330, 905, 1270, 980], radius=18, fill=CARD)
txt(d, (W // 2, 942), "通れる台数 ＝ 車の多さ × 速さ", 50, YEL, "mm")
save(im, f"{OUT}/A_通れる台数の山.png")

# すごろくの輪
CX, CY, R, S = 520, 570, 300, 120


def cell(i):
    a = -math.pi / 2 + 2 * math.pi * i / 10      # 上から時計回り
    return CX + R * math.cos(a), CY + R * math.sin(a)


def ring(d, cars=(), stopped=(), moves=True):
    for i in range(10):
        x, y = cell(i)
        d.rounded_rectangle([x - S / 2, y - S / 2, x + S / 2, y + S / 2], radius=16, fill=CARD, outline=GRAY, width=4)
    # 進む向き(時計回り)
    arrow(d, CX - 70, CY - 20, CX + 40, CY - 80, GRAY, 6, 22)
    txt(d, (CX, CY + 40), "進む向き", 38, GRAY, "mm")
    for i in cars:
        x, y = cell(i)
        c = RED if i in stopped else YEL
        d.ellipse([x - 42, y - 42, x + 42, y + 42], fill=c)
        txt(d, (x, y), "車", 44, BG, "mm")
        if moves and i not in stopped:
            nx, ny = cell((i + 1) % 10)
            mx, my = (x + nx) / 2, (y + ny) / 2
            ox, oy = (mx - CX) * 0.25, (my - CY) * 0.25
            arrow(d, x + ox * 0.6, y + oy * 0.6, nx + ox * 0.6, ny + oy * 0.6, GREEN, 6, 20)


# B: ルール
im, d = base("輪になった10マスのすごろく")
ring(d, moves=False)
rx = 960
d.rounded_rectangle([rx - 30, 250, 1480, 820], radius=20, fill=CARD)
txt(d, (rx, 300), "ルール", 56, YEL, "lm")
txt(d, (rx, 400), "全員いっせいに動く", 44, WHITE, "lm")
txt(d, (rx, 520), "前のマスが空いている", 44, WHITE, "lm")
txt(d, (rx + 40, 585), "→ 1マス進む", 48, GREEN, "lm")
txt(d, (rx, 690), "前のマスが埋まっている", 44, WHITE, "lm")
txt(d, (rx + 40, 755), "→ その場で待つ", 48, RED, "lm")
save(im, f"{OUT}/B_すごろくのルール.png")

# C: 5個
im, d = base("コマ5個（10マスの半分）")
ring(d, cars=(0, 2, 4, 6, 8))
rx = 960
d.rounded_rectangle([rx - 30, 330, 1480, 720], radius=20, fill=CARD)
txt(d, (rx, 410), "みんな前が空いている", 44, WHITE, "lm")
txt(d, (rx, 540), "全員進める", 72, YEL, "lm")
txt(d, (rx, 650), "何回やっても同じ", 40, GRAY, "lm")
save(im, f"{OUT}/C_コマ5個.png")

# D: 6個
im, d = base("コマを1個足して6個")
ring(d, cars=(0, 2, 4, 6, 7, 8), stopped=(6, 7))
# 固まりは後ろ(反時計回り)へずれる
x6, y6 = cell(6); x5, y5 = cell(5)
arrow(d, x6 - 60, y6 + 95, x5 - 20, y5 + 95, RED, 8, 26)
rx = 960
d.rounded_rectangle([rx - 30, 250, 1480, 840], radius=20, fill=CARD)
d.ellipse([rx, 300, rx + 60, 360], fill=YEL); txt(d, (rx + 85, 330), "進める", 44, WHITE, "lm")
d.ellipse([rx + 260, 300, rx + 320, 360], fill=RED); txt(d, (rx + 345, 330), "待つ", 44, WHITE, "lm")
txt(d, (rx, 450), "平均で", 44, WHITE, "lm")
txt(d, (rx, 530), "3個に1個が止まる", 60, YEL, "lm")
txt(d, (rx, 660), "止まった固まりは", 44, WHITE, "lm")
txt(d, (rx, 730), "後ろへずれていく", 56, RED, "lm")
save(im, f"{OUT}/D_コマ6個.png")

# E: コマの数と進めるコマ
im, d = base("コマの数と進めるコマ（10マス）")
rows = [("5個", 1.0, "全員進める", YEL), ("6個", 2 / 3, "3個に1個が止まる", YEL),
        ("7個", 0.45, "半分を切る", RED), ("8個", 0.25, "4個に1個ほど", RED)]
x0, full = 330, 1000
txt(d, (x0, 200), "進めるコマの割合", 40, GRAY, "lm")
for i, (n, v, lab, c) in enumerate(rows):
    y = 260 + i * 140
    txt(d, (x0 - 40, y + 50), n, 60, WHITE, "rm")
    w = int(full * v)
    d.rounded_rectangle([x0, y, x0 + w, y + 100], radius=14, fill=c)
    if w > 600:
        txt(d, (x0 + 30, y + 50), lab, 50, BG, "lm")
    else:
        txt(d, (x0 + w + 30, y + 50), lab, 50, c, "lm")
d.rounded_rectangle([230, 850, 1370, 950], radius=18, fill=CARD, outline=YEL, width=4)
txt(d, (W // 2, 900), "半分を1個でも超えると固まりが生まれる", 54, YEL, "mm")
save(im, f"{OUT}/E_コマの数.png")
# F・G: 円いコースの実験(22台)
def big_ring(d, angles, stopped=()):
    cx, cy, r = 520, 575, 300
    d.ellipse([cx - r - 45, cy - r - 45, cx + r + 45, cy + r + 45], outline=GRAY, width=4)
    d.ellipse([cx - r + 45, cy - r + 45, cx + r - 45, cy + r - 45], outline=GRAY, width=4)
    for i, a in enumerate(angles):
        t = math.radians(a - 90)
        x, y = cx + r * math.cos(t), cy + r * math.sin(t)
        d.ellipse([x - 25, y - 25, x + 25, y + 25], fill=(RED if i in stopped else YEL))
    arrow(d, cx - 80, cy - 10, cx + 50, cy - 80, GRAY, 6, 22)
    txt(d, (cx, cy + 40), "進む向き", 38, GRAY, "mm")
    return cx, cy, r


im, d = base("2008年 円いコースの実験")
big_ring(d, [360 / 22 * i for i in range(22)])
rx = 960
d.rounded_rectangle([rx - 30, 220, 1480, 900], radius=20, fill=CARD)
txt(d, (rx, 290), "1周", 44, WHITE, "lm"); txt(d, (rx + 100, 290), "230メートル", 64, YEL, "lm")
txt(d, (rx, 400), "車", 44, WHITE, "lm"); txt(d, (rx + 100, 400), "22台", 64, YEL, "lm")
txt(d, (rx, 480), "同じ間隔で並べる", 40, GRAY, "lm")
txt(d, (rx, 580), "時速30キロくらいで", 44, WHITE, "lm")
txt(d, (rx, 640), "一定の速さで走る", 44, WHITE, "lm")
d.line([(rx, 715), (1450, 715)], fill=GRAY, width=2)
txt(d, (rx, 780), "信号・合流・上り坂", 44, WHITE, "lm")
txt(d, (rx, 845), "どれもない", 52, YEL, "lm")
save(im, f"{OUT}/F_円いコース.png")

im, d = base("ひとりでにできた固まり")
ang = []
for i in range(17):                         # 広がって走る17台
    ang.append(40 + i * (300 / 16))
ang = [a % 360 for a in ang]
cl = [0, 6, 12, 18, 24]                     # 詰まった5台(真上の少し右)
angles = [a for a in ang] + [(352 + c) % 360 for c in cl]
cx, cy, r = big_ring(d, angles, stopped=range(17, 22))
t = math.radians(5 - 90)
x, y = cx + (r + 70) * math.cos(t), cy + (r + 70) * math.sin(t)
txt(d, (x + 60, y + 10), "止まった固まり", 40, RED, "lm")
rx = 960
d.rounded_rectangle([rx - 30, 300, 1480, 880], radius=20, fill=CARD)
txt(d, (rx, 360), "最初は 同じ速さ", 48, WHITE, "lm")
arrow(d, rx + 60, 400, rx + 60, 470)
txt(d, (rx, 520), "間隔のムラが大きく", 48, WHITE, "lm")
arrow(d, rx + 60, 560, rx + 60, 630)
txt(d, (rx, 690), "止まる固まりができた", 48, RED, "lm")
txt(d, (rx, 800), "3分後の時点で5台", 40, GRAY, "lm")
save(im, f"{OUT}/G_固まり.png")
print("ok")
