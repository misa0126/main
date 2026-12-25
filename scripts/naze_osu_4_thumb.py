"""オスの回(台帳ニッチ版 No.1)のサムネ、4回目。「気にいらないから背景変えて」で、ライオンと♂をやめ、題(なぜオスがいる？)が絵だけで伝わる場面にした。文字は台帳のまま。
  案1 デルタ風: 古代ローマの妻と夫の像の版画(Wellcome Collection V0042575、著作権切れ)。妻は冷たい青、夫だけ金色に光って砕けて消える
  案2 るーい風: 赤い服の女性の大群の中に男が1人(AIの絵。scripts/naze_osu_4_bg.py)。みんな同じ = コピー
  案3: 金色に光る卵へ向かう、無数の精子
PYTHONPATH=. python scripts/naze_osu_4_thumb.py <出力フォルダ> <版画.jpg> <群衆.png> <男.png>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.spatial import cKDTree

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "オスの存在理由"
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def bokashi(a, r):
    return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32)


def fufu(seed=3):
    q, ox, oy = .555, 135, -116                                       # 版画(横1800)→画面。顔が文字の上に出る
    im = Image.open(sys.argv[2]).convert("L")
    im = im.resize((round(im.width * q), round(im.height * q)), Image.LANCZOS)
    g = np.full((H, W), 235, np.float32)
    s = np.asarray(im, np.float32)[-oy:-oy + H, 8:-8]
    g[:s.shape[0], ox:ox + s.shape[1]] = s
    # 像の形: 明るい地を、画面のふちからつながる所だけ抜く
    b = Image.fromarray((bokashi(g, 2.2) > 196).astype(np.uint8) * 255)
    b = b.filter(ImageFilter.MinFilter(3))
    for p in ((2, 2), (W - 3, 2), (560, 20)):
        if b.getpixel(p) == 255:
            ImageDraw.floodfill(b, p, 128)
    zou = np.asarray(Image.fromarray((np.asarray(b) != 128).astype(np.uint8) * 255).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1)), np.float32) / 255
    zou = np.maximum(bokashi(np.asarray(Image.fromarray((zou * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)), np.float32), 1) / 255, 0)
    kata = Image.new('L', (W, H), 0)                                # 左肩の明るい所は抜けるので、形で埋める
    ImageDraw.Draw(kata).polygon([(300, 255), (400, 250), (560, 330), (640, 420), (640, 720), (170, 720), (172, 560), (185, 440), (225, 345)], fill=255)
    zou = np.maximum(zou, bokashi(np.asarray(kata), 1.5) / 255)
    # 夫の側(右)と妻の側(左)の境目
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(700, 0), (700, 240), (622, 302), (630, 385), (604, 478), (640, 590), (640, H), (W, H), (W, 0)], fill=255)
    otto = np.asarray(m.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255 * zou
    v = np.clip((g / 255 - .5) * 1.35 + .52, 0, 1)[..., None]
    def iro(c0, c1, c2):
        c0, c1, c2 = (np.array(c, np.float32) for c in (c0, c1, c2))
        return np.where(v < .5, c0 + (c1 - c0) * v * 2, c1 + (c2 - c1) * (v * 2 - 1))
    tsuma, kin = iro((4, 14, 34), (38, 92, 140), (178, 220, 240)), iro((44, 8, 4), (232, 96, 18), (255, 236, 160))
    n = noise(21, 3, 6, .6)[..., None]
    bg = np.array((8, 12, 30), np.float32) + n ** 2 * np.array((20, 60, 90), np.float32)
    bg += np.exp(-np.hypot((xx - 960) / 330, (yy - 200) / 260) ** 1.5)[..., None] * np.array((190, 62, 14), np.float32)
    a = (zou * (1 - otto / np.maximum(zou, 1e-3)))[..., None]
    out = bg * (1 - a) + tsuma * a
    # 夫: かけらに分け、右ほど遠くへ飛ばす
    rnd = np.random.default_rng(seed)
    N = 2600
    c = rnd.uniform((0, 0), (W, H), (N, 2))
    dist, idx = cKDTree(c).query(np.dstack([xx, yy]).reshape(-1, 2), k=2)
    lab, hibi = idx[:, 0].reshape(H, W), (dist[:, 1] - dist[:, 0]).reshape(H, W)
    go = np.clip((c[:, 0] - 890) / 220 + (260 - c[:, 1]) / 1500 + rnd.normal(0, .1, N), 0, 1.3)
    lay = np.zeros((H, W, 4), np.float32)
    for i in np.argsort(go):
        x0, y0 = c[i]
        r = 34
        ya, yb, xa, xb = int(max(0, y0 - r)), int(min(H, y0 + r)), int(max(0, x0 - r)), int(min(W, x0 + r))
        al = (lab[ya:yb, xa:xb] == i) * otto[ya:yb, xa:xb]
        if al.max() < .4:
            continue
        e = go[i]
        if e > .05:
            al = al * np.clip((hibi[ya:yb, xa:xb] - .8) / 1.5, 0, 1)
        z = max(.3, 1 - .5 * e)
        p = Image.fromarray(np.dstack([np.clip(kin[ya:yb, xa:xb] * (1 + .5 * min(e, 1)), 0, 255), al * 255]).astype(np.uint8), "RGBA")
        if e > .05:
            p = p.resize((max(1, int(p.width * z)), max(1, int(p.height * z))), Image.LANCZOS).rotate(rnd.uniform(-80, 80) * e, Image.BICUBIC)
        X = int((xa + xb) / 2 + e ** 1.7 * rnd.uniform(40, 330) - p.width / 2)
        Y = int((ya + yb) / 2 - e ** 1.7 * rnd.uniform(-110, 190) - p.height / 2)
        x1, y1, x2, y2 = max(0, X), max(0, Y), min(W, X + p.width), min(H, Y + p.height)
        if x2 <= x1 or y2 <= y1:
            continue
        pa = np.asarray(p, np.float32)[y1 - Y:y2 - Y, x1 - X:x2 - X]
        A = pa[..., 3:] / 255
        reg = lay[y1:y2, x1:x2]
        reg[..., :3] = reg[..., :3] * (1 - A) + pa[..., :3] * A
        reg[..., 3:] = np.maximum(reg[..., 3:], A)
    A = lay[..., 3:]
    hikari = bokashi(A[..., 0] * 255, 26) / 255 * .5 + bokashi(A[..., 0] * 255, 6) / 255 * .35
    out = out + hikari[..., None] * np.array((255, 110, 25), np.float32) * (.35 + .65 * np.clip((xx - 640) / 400, 0, 1))[..., None]
    out = out * (1 - A) + lay[..., :3] * A
    return Image.fromarray(np.clip(t.zara(out, 14), 0, 255).astype(np.uint8)).convert("RGBA")


def gunshu():
    a = np.asarray(Image.open(sys.argv[3]).convert("RGB"), np.float32)
    im = Image.open(sys.argv[4]).convert("RGB")
    m = Image.new("L", (W, H), 0)
    P = [(396, 62), (404, 42), (420, 36), (434, 44), (438, 64), (434, 84), (462, 98), (470, 130), (474, 232), (468, 262), (456, 262), (450, 350), (440, 372),
         (424, 352), (417, 292), (411, 352), (396, 352), (382, 300), (378, 262), (360, 258), (362, 130), (370, 102), (402, 86)]
    ImageDraw.Draw(m).polygon([(x * 1.6, y * 1.6) for x, y in P], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    q, dx, dy = 1.16, 640 - 668 * 1.16, -28                                                   # 男を真ん中に、少し大きく
    oku = lambda p: p.transform((W, H), Image.AFFINE, (1 / q, 0, -dx / q, 0, 1 / q, -dy / q), Image.BICUBIC)
    otoko, o = np.asarray(oku(im), np.float32), np.asarray(oku(m), np.float32)[..., None] / 255
    d = np.hypot((xx - 640) / 640, (yy - 330) / 420)
    a = a * (1.15 - .6 * np.clip(d, 0, 1.15))[..., None]                                      # 男のまわりだけ明るく
    glow = (bokashi(o[..., 0] * 255, 40) / 255 + bokashi(o[..., 0] * 255, 10) / 255 * .7)[..., None]
    a = a * (1 - .35 * glow) + glow * np.array((20, 150, 255), np.float32) * .9
    fuchi = np.clip(o[..., 0] - bokashi(o[..., 0] * 255, 9) / 255, 0, 1)[..., None]            # 体のふちに当たる青い光
    otoko = otoko * 1.5 + np.array((6, 26, 62), np.float32) + fuchi * np.array((120, 330, 480), np.float32)
    a = a * (1 - o) + otoko * o
    mae = Image.new("L", (W, H), 0)                                # 足もとの人の頭が隠れるので、同じ絵の女性を手前に1人立たせる
    q = ImageDraw.Draw(mae)
    q.ellipse((394, 531, 455, 604), fill=255)
    q.polygon([(410, 596), (440, 596), (474, 612), (482, 650), (480, H), (364, H), (358, 650), (372, 612)], fill=255)
    mae = np.roll(np.asarray(mae.filter(ImageFilter.GaussianBlur(1.5)), np.float32), 229, 1)[..., None] / 255
    a = a * (1 - mae) + np.roll(np.asarray(Image.open(sys.argv[3]).convert("RGB"), np.float32), 229, 1) * mae * .95
    return Image.fromarray(np.clip(t.zara(a, 8), 0, 255).astype(np.uint8)).convert("RGBA")


def tamago(seed=8):
    rnd = np.random.default_rng(seed)
    cx, cy, R = 640, 372, 262
    n, n2 = noise(5, 3, 6, .6), noise(40, 7, 5, .6)
    r = np.hypot(xx - cx, yy - cy)
    bg = np.array((3, 14, 40), np.float32) + (n ** 2)[..., None] * np.array((10, 90, 140), np.float32)
    bg += np.exp(-np.clip(r - R, 0, None) / 120)[..., None] * np.array((150, 62, 20), np.float32)
    # 卵: 外の透明な膜 + 中身
    maku = np.exp(-((r - R * 1.13) / 11) ** 2) * .5 + np.clip((R * 1.13 - r) / 30, 0, 1) * .22
    bg += maku[..., None] * np.array((255, 170, 90), np.float32)
    al = np.clip((R - r) / 2, 0, 1)[..., None]
    z = np.sqrt(np.clip(1 - (r / R) ** 2, 0, 1))
    li = np.clip(.42 + .55 * z - (xx - cx) / R * .2 - (yy - cy) / R * .28 + (n2 - .5) * .12, 0, 1.25)[..., None]
    egg = np.array((120, 24, 6), np.float32) * (1 - li) + np.array((255, 196, 74), np.float32) * li + np.clip(li - .85, 0, 1) * np.array((0, 150, 330), np.float32)
    egg += (np.exp(-((r - R) / 9) ** 2))[..., None] * np.array((160, 110, 50), np.float32)
    kaku = np.hypot(xx - cx - 95, yy - cy + 150)                    # 中の核
    egg += (np.clip((58 - kaku) / 10, 0, 1) * .55 + np.exp(-kaku / 70) * .5)[..., None] * np.array((60, 90, 130), np.float32)
    bg = bg * (1 - al) + egg * al
    S = 2
    def oyogu(lst, col, blur=0, kira=1.0):
        nonlocal bg
        L = Image.new("L", (W * S, H * S), 0)
        d = ImageDraw.Draw(L)
        for x, y, th, sz, ph in lst:
            ux, uy = np.cos(th), np.sin(th)                      # 頭の向き
            s = np.linspace(0, 1, 46)
            nami = np.sin(s * 9.5 + ph) * sz * (.12 + .75 * s)
            px, py = x - ux * (sz * .9 + s * sz * 8.5) - uy * nami, y - uy * (sz * .9 + s * sz * 8.5) + ux * nami
            for i in range(45):
                d.line([(px[i] * S, py[i] * S), (px[i + 1] * S, py[i + 1] * S)], fill=int(255 - 150 * s[i]), width=max(1, round(sz * S * (.36 - .29 * s[i]))))
            e = np.linspace(0, 2 * np.pi, 30)
            hx, hy = np.cos(e) * sz * 1.25, np.sin(e) * sz * .78 * (1 - .2 * np.cos(e))
            d.polygon([((x + ux * a - uy * b) * S, (y + uy * a + ux * b) * S) for a, b in zip(hx, hy)], fill=255)
        L = L.resize((W, H), Image.LANCZOS)
        if blur:
            L = L.filter(ImageFilter.GaussianBlur(blur))
        a = np.asarray(L, np.float32) / 255
        q = bokashi(a * 255, 3) / 255
        gy, gx = np.gradient(q)
        kage = np.clip(-(gx + gy) * 5, -.45, .5)
        bg = bg + (bokashi(a * 255, 12) / 255 * .75 * kira)[..., None] * np.array((20, 130, 230), np.float32)
        bg = bg * (1 - a[..., None]) + np.clip(np.array(col, np.float32) * (1 - kage[..., None]), 0, 255) * a[..., None]
    def mawari(m, r0, r1, s0, s1, hako=None):
        L = []
        for i in range(m * 30):
            if len(L) >= m:
                break
            th = rnd.uniform(0, 2 * np.pi)
            q = rnd.uniform(r0, r1)
            x, y = cx + np.cos(th) * q, cy + np.sin(th) * q
            sz = rnd.uniform(s0, s1)
            if all(np.hypot(x - a, y - b) > (sz + c) * 2.6 for a, b, _, c, _ in L):
                L.append((x, y, th + np.pi + rnd.normal(0, .16), sz, rnd.uniform(0, 6)))
        return L
    oyogu(mawari(60, 330, 800, 5, 8), (40, 105, 150), 1.6, .3)
    oyogu(mawari(34, 300, 690, 11, 15), (120, 205, 240))
    oyogu(mawari(13, 285, 300, 15, 18), (205, 244, 255))
    v = np.clip(np.hypot((xx - 640) / 900, (yy - 360) / 560), 0, 1)[..., None]
    return Image.fromarray(np.clip(t.zara(bg * (1.08 - .5 * v ** 2), 8), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    return [("案1_消えていく夫", t.ichigyou(fufu(), MOJI)), ("案2_大群の中の1人", t.ichigyou(gunshu(), MOJI)), ("案3_卵と精子", t.ichigyou(tamago(), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "osuI")
