# 「中世の人は、本当に地球が平らだと思っていたのか」の自作の図(5枚)を作るスクリプト。使い方: python scripts/flat_earth_myth_figs.py <出力フォルダ>
# 文字が重ならない・言葉は短く・字は大きく(ユーザーの希望。2026年12月7日「文字被らないように 簡潔に 分かりやすく見やすく」)。
import glob
import math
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
    # 太さは細い縁取りで出す(太すぎるとつぶれる)
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=(2 if size >= 60 else 1), stroke_fill=fill)


def width(s, size):
    return font(size).getlength(s) + (4 if size >= 60 else 2)


def base(title):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    txt(d, (W // 2, 80), title, 66, YEL, "mm")
    d.line([(160, 140), (W - 160, 140)], fill=YEL, width=4)
    return im, d


def arrow(d, x1, y1, x2, y2, c=YEL, w=8):
    d.line([(x1, y1), (x2, y2)], fill=c, width=w)
    a = math.atan2(y2 - y1, x2 - x1); L = 28
    d.polygon([(x2, y2), (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45)),
               (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))], fill=c)


# A: 距離のくらべ
im, d = base("見積もりと実際の距離")
x0, full = 170, 1260
for i, (name, v, big, small, c) in enumerate([
        ("コロンブスの見積もり", 2400, "約2400海里", "（約4500キロ）", RED),
        ("実際の距離", 10600, "約1万600海里", "（約1万9600キロ）", BLUE)]):
    y = 210 + i * 300
    txt(d, (x0, y), name, 50, WHITE)
    w = int(full * v / 10600)
    d.rounded_rectangle([x0, y + 75, x0 + w, y + 195], radius=16, fill=c)
    if w < 600:   # 短い棒は、棒の右に数字
        txt(d, (x0 + w + 30, y + 115), big, 62, c, "lm")
        txt(d, (x0 + w + 30, y + 172), small, 40, GRAY, "lm")
    else:         # 長い棒は、棒の中に数字
        txt(d, (x0 + 40, y + 135), big, 62, BG, "lm")
        txt(d, (x0 + 40 + width(big, 62) + 20, y + 140), small, 40, BG, "lm")
d.rounded_rectangle([400, 820, 1200, 930], radius=20, fill=CARD, outline=YEL, width=4)
txt(d, (W // 2, 875), "実際の4分の1以下", 64, YEL, "mm")
im.save(f"{OUT}/A_距離.png")

# B: 年表
im, d = base("「平らな地球」の話が広まった流れ")
items = [("1828年", "アーヴィング", "『コロンブスの生涯と航海の歴史』", "名場面を作った"),
         ("1834年", "ルトロンヌ", "雑誌『両世界評論』の論文", "教父を「平ら」派に"),
         ("1874年", "ドレイパー", "『宗教と科学の闘争史』", "教会の教えとして書く"),
         ("1896年", "ホワイト", "『科学と神学の戦いの歴史』", "歴史の事実として書く")]
y = 180
for i, (yr, who, book, note) in enumerate(items):
    d.rounded_rectangle([150, y, 1450, y + 160], radius=18, fill=CARD, outline=(YEL if i == 3 else GRAY), width=4)
    txt(d, (190, y + 80), yr, 56, YEL, "lm")
    txt(d, (450, y + 52), who, 52, WHITE, "lm")
    txt(d, (1410, y + 52), note, 44, YEL, "rm")
    txt(d, (450, y + 118), book, 36, GRAY, "lm")
    assert 450 + width(who, 52) + 40 < 1410 - width(note, 44), who
    if i < 3:
        arrow(d, 800, y + 162, 800, y + 198)
    y += 200
im.save(f"{OUT}/B_流れ.png")

# C: 反対の理由
im, d = base("アーヴィングの本に書かれた反対の理由")
items = ["赤道は暑すぎて、船で越えられない", "地球の南半分には、人が住めない", "航海には、3年もかかる"]
y = 210
for i, s in enumerate(items):
    d.rounded_rectangle([150, y, 1450, y + 160], radius=18, fill=CARD)
    d.ellipse([195, y + 30, 295, y + 130], fill=YEL)
    txt(d, (245, y + 80), str(i + 1), 60, BG, "mm")
    txt(d, (350, y + 80), s, 56, WHITE, "lm")
    y += 200
txt(d, (W // 2, 875), "「地球が平ら」という理由はない", 64, YEL, "mm")
im.save(f"{OUT}/C_反対の理由.png")

# D: ラッセルとヘイトン
im, d = base("ラッセルとヘイトンの見方")
cx = [150, 820]; cw = 630
for j, (name, c) in enumerate([("ラッセル", RED), ("ヘイトン", BLUE)]):
    d.rounded_rectangle([cx[j], 180, cx[j] + cw, 280], radius=16, fill=c)
    txt(d, (cx[j] + cw // 2, 230), name, 60, WHITE, "mm")
cells = [["始まりは", "アーヴィングの名場面"], ["アーヴィングの本には", "丸いと知る人もいた"]], \
        [["広めたのは", "「科学と宗教の戦い」の本"], ["書き手が変わるたび", "話が平らになった"]]
y = 305
for row in cells:
    for j in range(2):
        d.rounded_rectangle([cx[j], y, cx[j] + cw, y + 190], radius=16, fill=CARD)
        txt(d, (cx[j] + cw // 2, y + 60), row[j][0], 40, GRAY, "mm")
        txt(d, (cx[j] + cw // 2, y + 130), row[j][1], 46, WHITE, "mm")
        assert width(row[j][1], 46) < cw - 40, row[j][1]
    y += 215
d.rounded_rectangle([150, 760, 1450, 930], radius=18, fill=(60, 52, 20), outline=YEL, width=4)
txt(d, (W // 2, 805), "2人とも同じ", 40, YEL, "mm")
txt(d, (W // 2, 875), "アーヴィング → ホワイトの流れが神話を育てた", 50, WHITE, "mm")
im.save(f"{OUT}/D_比較.png")

# E: くり返しの実験(イメージ図)
im, d = base("くり返しの実験（イメージ図）")
gx0, gy0, gx1, gy1 = 330, 220, 1080, 760
d.line([(gx0, gy0), (gx0, gy1), (gx1, gy1)], fill=GRAY, width=5)
txt(d, (gx0 - 25, gy0 + 20), "本当らしい", 40, GRAY, "rm")
txt(d, (gx0 - 25, gy1 - 30), "低い", 40, GRAY, "rm")
xs = [460, 720, 980]
for i, x in enumerate(xs):
    txt(d, (x, gy1 + 50), f"{i + 1}回目", 46, WHITE, "mm")
up = [580, 430, 290]; flat = [580, 575, 580]
d.line(list(zip(xs, up)), fill=RED, width=10)
d.line(list(zip(xs, flat)), fill=BLUE, width=10)
for x, y1, y2 in zip(xs, up, flat):
    d.ellipse([x - 16, y1 - 16, x + 16, y1 + 16], fill=RED)
    d.ellipse([x - 16, y2 - 16, x + 16, y2 + 16], fill=BLUE)
txt(d, (1030, 270), "くり返し出た文", 46, RED, "lm")
txt(d, (1030, 325), "嘘の文でも上がる", 38, RED, "lm")
txt(d, (1030, 580), "1回だけの文", 46, BLUE, "lm")
txt(d, (1030, 635), "ほぼ変わらない", 38, BLUE, "lm")
txt(d, (W // 2, 905), "くり返すほど「本当らしい」と感じる", 60, YEL, "mm")
im.save(f"{OUT}/E_実験.png")
print("ok")
