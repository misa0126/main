# 「事故も工事もないのに、なぜ渋滞は起きるのか」の自作の図(7枚)を作るスクリプト。
# 使い方: python scripts/shizen_jutai_figs.py <出力フォルダ> [作業フォルダの「選んだ画像」(背景に暗くぼかして敷く写真)]
# 見た目は material_collector/fig_style.py(図解と同じ丸ゴシック・暗い写真の背景・ガラスの板・光る線・車の形)。
# 2040×1000(図解の回の画像の枠 1520×745 と同じ形)。文字は台本の言葉・数字だけ。
import glob
import math
import sys

from material_collector.fig_style import Fig

OUT = sys.argv[1]
PHOTOS = sys.argv[2] if len(sys.argv) > 2 else ""


def photo(no):
    hit = sorted(glob.glob(f"{PHOTOS}/{no:03d}_*")) if PHOTOS else []
    return hit[0] if hit else None


# ---- 輪の道 ----
def road_ring(f, cx, cy, r, width=96):
    # アスファルトの輪と、まん中の白い破線
    f.line([(cx + r * math.cos(t / 90 * math.pi), cy + r * math.sin(t / 90 * math.pi)) for t in range(181)],
           color=(62, 68, 82), width=width)
    for k in range(36):
        a0, a1 = k / 36 * 2 * math.pi, (k + 0.45) / 36 * 2 * math.pi
        f.line([(cx + r * math.cos(a0 + (a1 - a0) * j / 6), cy + r * math.sin(a0 + (a1 - a0) * j / 6)) for j in range(7)],
               color=(235, 235, 225), width=4, alpha=170)


def ring_cars(f, cx, cy, r, degs, red=()):
    for i, deg in enumerate(degs):
        t = math.radians(deg - 90)
        f.car((cx + r * math.cos(t), cy + r * math.sin(t)), angle=deg, color=("赤" if i in red else "黄"), length=62)


def direction(f, cx, cy):
    f.arrow((cx - 70, cy + 40), (cx + 60, cy - 50), color="灰", width=7, glow=False)
    f.text((cx, cy + 95), "進む向き", 34, color="灰", anchor="mm")


# F: 円いコースの実験
f = Fig("2008年　円いコースの実験", photo=photo(24))
cx, cy, r = 600, 560, 300
road_ring(f, cx, cy, r)
ring_cars(f, cx, cy, r, [360 / 22 * i for i in range(22)])
direction(f, cx, cy)
f.panel((1110, 170, 1930, 920), accent="黄")
f.text((1170, 255), "1周　【230メートル】", 46)
f.text((1170, 370), "車　【22台】", 46)
f.text((1170, 450), "同じ間隔で並べる", 36, color="灰")
f.text((1170, 560), "時速30キロくらいで\n一定の速さで走る", 42)
f.line([(1170, 665), (1870, 665)], color="灰", width=2, alpha=120)
f.text((1170, 745), "信号・合流・上り坂", 42)
f.text((1170, 835), "【どれもない】", 46)
f.save(f"{OUT}/F_円いコース.png")

# G: ひとりでにできた固まり
f = Fig("ひとりでにできた固まり", photo=photo(24))
road_ring(f, cx, cy, r)
spread = [(40 + i * (300 / 16)) % 360 for i in range(17)]
cluster = [(350 + c) % 360 for c in (0, 9, 18, 27, 36)]
ring_cars(f, cx, cy, r, spread + cluster, red=range(17, 22))
direction(f, cx, cy)
f.text((cx + 300, 150), "止まった固まり", 42, color="赤", anchor="lm")
f.arrow((cx + 290, 160), (cx + 120, 215), color="赤", width=7)
f.panel((1110, 190, 1930, 900), accent="赤")
f.text((1170, 290), "最初は　【同じ速さ】", 46)
f.arrow((1215, 345), (1215, 425), color="黄", width=8)
f.text((1170, 490), "間隔のムラが【大きく】", 46)
f.arrow((1215, 545), (1215, 625), color="黄", width=8)
f.text((1170, 690), "止まる固まりが【できた】", 46, emph="赤")
f.text((1170, 810), "3分後の時点で5台", 38, color="灰")
f.save(f"{OUT}/G_固まり.png")

# A: 車間と通れる台数の山(イメージ図)
f = Fig("車間と1時間に通れる台数（イメージ図）", photo=photo(21))
gx0, gy0, gx1, gy1 = 300, 230, 1560, 790
f.arrow((gx0, gy1), (gx1 + 60, gy1), color="灰", width=5, glow=False)
f.arrow((gx0, gy1), (gx0, gy0 - 50), color="灰", width=5, glow=False)
f.text((gx0 + 20, gy0 - 40), "通れる台数", 34, color="灰")
f.text((gx0 + 30, gy1 + 50), "狭い", 38, color="灰", anchor="mm")
f.text(((gx0 + gx1) / 2, gy1 + 60), "車間", 46, anchor="mm")
f.text((gx1, gy1 + 50), "広い", 38, color="灰", anchor="mm")
px, py = 640, 330
pts = []
for i in range(401):
    x = gx0 + 30 + (gx1 - gx0 - 50) * i / 400
    if x <= px:
        t = (x - (gx0 + 30)) / (px - gx0 - 30)
        y = gy1 - 15 - (gy1 - 15 - py) * math.sin(t * math.pi / 2) ** 1.4
    else:
        t = (x - px) / (gx1 - 20 - px)
        y = py + (gy1 - 170 - py) * (1 - math.exp(-2.2 * t)) / (1 - math.exp(-2.2))
    pts.append((x, y))
f.line([(px, py + 20), (px, gy1)], color="黄", width=3, alpha=150)
f.line(pts, color="黄", width=11, glow=True)
f.dot((px, py), 20, color="黄")
f.panel((px + 70, 175, px + 700, 395), accent="黄")
f.text((px + 120, 235), "【およそ2000台】", 44)
f.text((px + 120, 310), "車間およそ40メートル\n時速およそ70キロ", 34, line_gap=1.3)
f.text((gx0 + 40, 300), "詰めすぎ\n(渋滞で減る)", 48, color="赤", small="赤")
f.text((1180, 700), "空けすぎ\n(すかすかで減る)", 48, color="水色", small="水色")
f.panel((1640, 330, 1960, 700), accent="水色")
f.text((1800, 515), "通れる台数\n＝\n【車の多さ】\n×\n【速さ】", 40, anchor="mm", line_gap=1.15)
f.save(f"{OUT}/A_通れる台数の山.png")

# すごろくの輪
CX, CY, R, S = 600, 560, 300, 124


def cell(i):
    a = -math.pi / 2 + 2 * math.pi * i / 10      # 上から時計回り
    return CX + R * math.cos(a), CY + R * math.sin(a)


def board(f, cars=(), red=(), moves=True):
    for i in range(10):
        x, y = cell(i)
        f.tile((x - S / 2, y - S / 2, x + S / 2, y + S / 2))
    direction(f, CX, CY)
    for i in cars:
        x, y = cell(i)
        f.car((x, y), angle=36 * i, color=("赤" if i in red else "黄"), length=92)
    if moves:
        for i in cars:
            if i in red:
                continue
            a0, a1 = -math.pi / 2 + 2 * math.pi * (i + 0.22) / 10, -math.pi / 2 + 2 * math.pi * (i + 0.78) / 10
            rr = R + 110
            f.arrow((CX + rr * math.cos(a0), CY + rr * math.sin(a0)), (CX + rr * math.cos(a1), CY + rr * math.sin(a1)),
                    color="緑", width=7)


# B: ルール
f = Fig("輪になった10マスのすごろく", photo=photo(21))
board(f, moves=False)
f.panel((1110, 190, 1930, 900), accent="黄")
f.text((1170, 280), "【ルール】", 46)
f.text((1170, 390), "全員いっせいに動く", 44)
f.text((1170, 520), "前のマスが空いている", 42)
f.text((1210, 595), "→ 1マス進む", 48, color="緑")
f.text((1170, 715), "前のマスが埋まっている", 42)
f.text((1210, 790), "→ その場で待つ", 48, color="赤")
f.save(f"{OUT}/B_すごろくのルール.png")

# C: 5個
f = Fig("コマ5個（10マスの半分）", photo=photo(21))
board(f, cars=(0, 2, 4, 6, 8))
f.panel((1110, 300, 1930, 780), accent="緑")
f.text((1170, 390), "みんな前が空いている", 44)
f.text((1170, 530), "【全員進める】", 62)
f.text((1170, 670), "何回やっても同じ", 38, color="灰")
f.save(f"{OUT}/C_コマ5個.png")

# D: 6個
f = Fig("コマを1個足して6個", photo=photo(21))
board(f, cars=(0, 2, 4, 6, 7, 8), red=(6, 7))
a0, a1 = -math.pi / 2 + 2 * math.pi * 6.6 / 10, -math.pi / 2 + 2 * math.pi * 5.4 / 10
rr = R - 120
f.arrow((CX + rr * math.cos(a0), CY + rr * math.sin(a0)), (CX + rr * math.cos(a1), CY + rr * math.sin(a1)), color="赤", width=8)
f.panel((1110, 190, 1930, 900), accent="赤")
f.car((1200, 270), color="黄", length=70)
f.text((1260, 270), "進める", 40)
f.car((1480, 270), color="赤", length=70)
f.text((1540, 270), "待つ", 40)
f.text((1170, 400), "平均で", 42)
f.text((1170, 490), "【3個に1個】が止まる", 50)
f.text((1170, 640), "止まった固まりは", 42)
f.text((1170, 730), "【後ろへずれていく】", 46, emph="赤")
f.save(f"{OUT}/D_コマ6個.png")

# E: コマの数と進めるコマ
f = Fig("コマの数と進めるコマ（10マス）", photo=photo(21))
rows = [("5個", 1.0, "全員進める", "緑"), ("6個", 2 / 3, "3個に1個が止まる", "黄"),
        ("7個", 0.45, "半分を切る", "オレンジ"), ("8個", 0.25, "4個に1個ほど", "赤")]
x0, full = 420, 1150
f.text((x0, 175), "進めるコマの割合", 36, color="灰")
for i, (n, v, lab, c) in enumerate(rows):
    y = 230 + i * 150
    f.text((x0 - 40, y + 55), n, 58, anchor="rm")
    w = full * v
    f.bar((x0, y, x0 + w, y + 110), color=c)
    f.text((x0 + w + 36, y + 55), lab, 50, color=c)
f.panel((420, 860, 1640, 960), accent="黄")
f.text((1030, 910), "半分を1個でも超えると【固まりが生まれる】", 46, anchor="mm")
f.save(f"{OUT}/E_コマの数.png")
print("ok")
