# 「ゼンメルワイス」の自作の図(5枚)を作るスクリプト。使い方: python scripts/semmelweis_figs.py <出力フォルダ>
# 紺の背景、白と黄色の文字、IPAゴシック、1600×1000。数字は台本にあるものだけ。
import glob
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
F = glob.glob("/usr/share/fonts/**/ipag.ttf", recursive=True)[0]
W, H = 1600, 1000
BG = (18, 28, 48); CARD = (30, 44, 72); WHITE = (245, 245, 245); YEL = (255, 214, 80)
RED = (240, 96, 80); BLUE = (110, 180, 255); GRAY = (175, 185, 205)


def font(s):
    return ImageFont.truetype(F, s)


def txt(d, xy, s, size, fill=WHITE, anchor="la"):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=(2 if size >= 60 else 1), stroke_fill=fill)


def base(title):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    txt(d, (W // 2, 80), title, 66, YEL, "mm")
    d.line([(160, 140), (W - 160, 140)], fill=YEL, width=4)
    return im, d


def hbars(d, rows, top, gap, vmax, x0=180, full=1180, label_size=50, num_size=64):
    """横棒グラフ。rows = [(名前, 値, 数字の文字, 色)]"""
    for i, (name, v, s, c) in enumerate(rows):
        y = top + i * gap
        txt(d, (x0, y), name, label_size)
        w = max(8, int(full * v / vmax))
        d.rounded_rectangle([x0, y + 70, x0 + w, y + 170], radius=14, fill=c)
        txt(d, (x0 + w + 28, y + 120), s, num_size, c, "lm")


# 011: 二つの産科の死者
im, d = base("二つの産科　産婦1000人あたりの死者")
hbars(d, [("医者の産科(第一産科)", 98.4, "98.4人", RED),
          ("助産師の産科(第二産科)", 36.2, "36.2人", BLUE)], 220, 280, 98.4, full=1000)
d.rounded_rectangle([500, 800, 1100, 920], radius=20, fill=CARD, outline=YEL, width=4)
txt(d, (W // 2, 860), "およそ3倍", 70, YEL, "mm")
im.save(f"{OUT}/011_二つの産科.png")

# 028: 手洗いの前と後
im, d = base("第一産科　手洗いの前と後")
x0, full, vmax = 180, 1000, 521
y = 210
txt(d, (x0, y), "手洗いを始める前(毎年)", 50)
d.rounded_rectangle([x0, y + 70, x0 + int(full * 238 / vmax), y + 170], radius=14, fill=RED)
d.rounded_rectangle([x0 + int(full * 238 / vmax), y + 70, x0 + full, y + 170], radius=14, fill=(150, 60, 55))
txt(d, (x0 + full + 28, y + 120), "238〜521人", 60, RED, "lm")
y = 500
txt(d, (x0, y), "1848年(1年通して手洗い)", 50)
d.rounded_rectangle([x0, y + 70, x0 + int(full * 45 / vmax), y + 170], radius=14, fill=BLUE)
txt(d, (x0 + int(full * 45 / vmax) + 28, y + 120), "45人", 64, BLUE, "lm")
d.rounded_rectangle([330, 800, 1270, 920], radius=20, fill=CARD, outline=YEL, width=4)
txt(d, (W // 2, 860), "1000人あたり 12.7人", 66, YEL, "mm")
im.save(f"{OUT}/028_手洗いの前と後.png")

# 058: 二つのチーム
im, d = base("なぜ受け入れられなかった？　二つのチーム")
for i, (head, who, items, c) in enumerate([
        ("① 当時の医学の側", "カダールとクロフト", ["流行の波と見分けられない", "原因はただ一つと言い切る"], BLUE),
        ("② 本人の振る舞い", "ラウドン、ヌーランドほか", ["何年も論文を書かなかった", "批判への激しい攻撃"], RED)]):
    x = 120 + i * 700
    d.rounded_rectangle([x, 190, x + 660, 900], radius=24, fill=CARD, outline=c, width=6)
    txt(d, (x + 330, 270), head, 60, c, "mm")
    txt(d, (x + 330, 360), who, 42, GRAY, "mm")
    for j, it in enumerate(items):
        txt(d, (x + 40, 500 + j * 150), "・" + it, 40, WHITE, "lm")
im.save(f"{OUT}/058_二つのチーム.png")

# 077: 2010年の論文
im, d = base("手洗いの決まりを守れた割合(2010年の論文)")
hbars(d, [("医師", 32, "32％", RED), ("看護師", 48, "48％", BLUE),
          ("患者に触れる前", 21, "21％", RED), ("患者に触れた後", 47, "47％", BLUE)], 180, 195, 60, full=1000,
      label_size=44, num_size=56)
im.save(f"{OUT}/077_守れた割合2010.png")

# 078: 2010年以降の高所得国
im, d = base("2010年以降の高所得国の研究")
hbars(d, [("医師", 45, "", RED), ("看護師", 52, "", BLUE)], 230, 290, 60, full=1000)
xh = 180 + int(1000 * 50 / 60)
for i, (s_, c) in enumerate([("45％", RED), ("52％", BLUE)]):
    txt(d, (xh + 230, 230 + i * 290 + 120), s_, 64, c, "lm")
d.line([(xh, 230), (xh, 800)], fill=YEL, width=5)
txt(d, (xh, 840), "半分(50％)", 52, YEL, "mm")
im.save(f"{OUT}/078_高所得国.png")
print("ok")
