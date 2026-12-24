"""魔女狩りの回(台帳ニッチ版 No.189)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「魔女が生まれた理由」。
  案1 デルタ風: 1720年の本の木版画の魔女2人(Wellcome Collection V0025811ETC、著作権切れ)。魔女だけ赤、まわりは暗い青緑
  案2 るーい風: 色の煙がはじける中の、魔女の後ろ姿(AIの絵。scripts/naze_majogari_bg.py)
  案3: 開いた本から文字がまい上がり、月の前を飛ぶ魔女になる(答えのヒント = 本の印刷)。魔女の形は game-icons の witch-flight
PYTHONPATH=. python scripts/naze_majogari_thumb.py <出力フォルダ> <版画.jpg> <AIの絵.png> <魔女の形.png> <UnifrakturMaguntia.ttf>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "魔女が生まれた理由"
Q, X0, Y0 = .92, 120, 60                                     # 版画(横1200に縮めた座標)→画面
MAJO = [[(300, 72), (322, 100), (345, 150), (365, 195), (420, 190), (466, 216), (400, 248), (392, 290), (402, 352), (385, 362), (400, 460), (440, 452), (456, 468), (430, 494), (392, 520), (420, 640), (450, 750), (470, 850),
         (340, 856), (150, 858), (104, 808), (150, 730), (195, 640), (212, 580), (190, 515), (215, 465), (240, 440), (240, 360), (232, 345), (270, 262), (205, 232), (288, 212), (290, 110)],
        [(655, 72), (672, 130), (692, 222), (752, 240), (760, 270), (715, 292), (716, 330), (728, 380), (712, 400), (715, 470), (690, 560), (715, 660), (750, 790), (690, 830), (690, 938), (600, 910), (480, 935), (510, 868),
         (466, 850), (490, 720), (520, 600), (535, 540), (470, 560), (425, 565), (415, 520), (470, 470), (530, 430), (555, 378), (550, 330), (580, 285), (522, 250), (600, 222), (630, 130)]]


def hanga():
    im = Image.open(sys.argv[2]).convert("RGB")
    im = im.resize((1200, round(1200 * im.height / im.width)), Image.LANCZOS)
    a = np.asarray(im)[Y0:Y0 + int(H / Q) + 2]
    kami = a[130 - Y0 + 20:255 - Y0, 775:960]                # 右は紙の地で広げる
    r = int(W / Q) - (1136 - 68) - X0 + 4
    tile = np.concatenate([kami, kami[::-1]], 0)
    tile = np.concatenate([tile, tile[:, ::-1]], 1)
    tile = np.tile(tile, (a.shape[0] // tile.shape[0] + 1, r // tile.shape[1] + 1, 1))[:a.shape[0], :r]
    a = a.astype(np.float32)
    sora = np.tile(np.concatenate([kami, kami[::-1]], 0), (1, 3, 1))[:75, :536]     # 空の線は、右へ行くほど紙に溶かす
    al = np.clip((np.arange(600, 1136) - 700) / 260, 0, 1)[None, :, None]
    a[:75, 600:1136] = a[:75, 600:1136] * (1 - al) + sora * al
    a = np.concatenate([a[:, 68:68 + X0][:, ::-1], a[:, 68:1136], tile], 1).clip(0, 255).astype(np.uint8)     # 左は木を鏡にして広げる
    im = Image.fromarray(a).resize((round(a.shape[1] * Q), round(a.shape[0] * Q)), Image.LANCZOS).crop((0, 0, W, H))
    pos = dict(contrast=1.35, vig=.55)
    b = t.hanga(im, (2, 8, 14), (46, 112, 122), (18, 52, 62), **pos)
    f = t.hanga(im, (150, 10, 14), (255, 232, 176), (232, 62, 30), **{**pos, "vig": .2})
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for p in MAJO:
        d.polygon([((x - 68 + X0) * Q, (y - Y0) * Q) for x, y in p], fill=255)
    glow = np.asarray(m.filter(ImageFilter.GaussianBlur(45)), np.float32)[..., None] / 255
    b = Image.fromarray(np.clip(np.asarray(b.convert("RGB"), np.float32) + glow * np.array((95, 22, 6)), 0, 255).astype(np.uint8)).convert("RGBA")
    b.paste(f, (0, 0), m.filter(ImageFilter.GaussianBlur(1.6)))
    return b


def hon(seed=5):
    rnd = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = noise(8, 3, 6, .6)[..., None]
    bg = np.array((8, 16, 62), np.float32) + n ** 2 * np.array((40, 70, 170), np.float32)
    star = Image.fromarray(((rnd.random((H, W)) > .999) * rnd.uniform(90, 255, (H, W))).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))
    bg += np.asarray(star, np.float32)[..., None] * 1.6
    mx, my, mr = 640, 225, 290                               # 大きな月
    d = np.hypot(xx - mx, yy - my)
    bg += (np.exp(-np.clip(d - mr, 0, None) / 90) * .75)[..., None] * np.array((190, 130, 50), np.float32)
    al = np.clip(mr - d, 0, 1)[..., None]
    mn = noise(77, 5, 6, .6)[..., None]
    moon = np.array((255, 214, 104), np.float32) * (.72 + .5 * mn) - np.clip(d / mr - .6, 0, 1)[..., None] * np.array((30, 70, 60))
    bg = bg * (1 - al) + moon * al
    hx, hy = 640, 640                                        # 本からの光
    bg += (np.exp(-np.hypot((xx - hx) / 260, (yy - hy) / 130) * 1.3))[..., None] * np.array((255, 150, 50), np.float32) * .9
    img = Image.fromarray(np.clip(t.zara(bg, 7), 0, 255).astype(np.uint8)).convert("RGBA")
    # 開いた本
    S = 2
    b = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    q = ImageDraw.Draw(b)
    side = np.linspace(0, 1, 40)
    for sg in (-1, 1):
        top = [(hx + sg * 290 * s, 600 - 44 * np.sin(np.pi * min(1, s * 1.15) ** .8) + 26 * s) for s in side]
        bot = [(hx + sg * 340 * s, 694 - 40 * np.sin(np.pi * min(1, s * 1.15) ** .8) + 20 * s) for s in side]
        P = lambda L, dy=0: [(x * S, (y + dy) * S) for x, y in L]
        q.polygon(P(top, 16) + P(bot, 24)[::-1], fill=(74, 26, 14, 255))
        for j in range(12, 0, -2):
            q.polygon(P(top, j) + P(bot, j)[::-1], fill=((196, 160, 104, 255) if j % 4 else (150, 112, 66, 255)))
        q.polygon(P(top) + P(bot)[::-1], fill=(255, 236, 186, 255))
        for r in np.linspace(.14, .88, 8):                   # 文字の行(読めない)
            L = [(x0 * (1 - r) + x1 * r, y0 * (1 - r) + y1 * r) for (x0, y0), (x1, y1) in zip(top, bot)][4:36]
            for i in range(0, len(L) - 1):
                if rnd.random() < .86:
                    q.line([(L[i][0] * S, L[i][1] * S), ((L[i][0] * .2 + L[i + 1][0] * .8) * S, (L[i][1] * .2 + L[i + 1][1] * .8) * S)], fill=(92, 52, 30, 255), width=4 * S)
    img.alpha_composite(b.resize((W, H), Image.LANCZOS))
    # 魔女の形(右向き→左上へ飛ぶ)。ほうきの先のほうほど、文字にほどける
    w = Image.open(sys.argv[4]).getchannel("A")              # この絵は月のほうが塗られているので、月の丸から引くと魔女になる
    w = w.crop(w.getbbox())
    ww = 500
    w = np.asarray(w.resize((ww, ww), Image.LANCZOS), np.float32)
    e = np.mgrid[0:ww, 0:ww] - ww / 2
    w = np.where(np.hypot(*e) < ww / 2 - 5, 255 - w, 0).astype(np.uint8)
    m = Image.new("L", (W, H), 0); m.paste(Image.fromarray(w), (640 - ww // 2, 0 - 12))
    img.paste((16, 8, 26), (0, 0), m)
    a = np.asarray(m) > 128
    font = lambda s: ImageFont.truetype(sys.argv[5], s)
    ABC = "ABCDEGHKLMNRSTWabdefghkmnrstuw"
    def ji(x, y, s, col, rot, al=255):
        g = Image.new("L", (s * 2, s * 2), 0)
        ImageDraw.Draw(g).text((s, s), rnd.choice(list(ABC)), font=font(s), fill=al, anchor="mm")
        g = g.rotate(rot, Image.BICUBIC)
        lay = Image.new("RGBA", g.size, col + (255,)); lay.putalpha(g)
        x, y = int(x - s), int(y - s)
        if x >= 0 and y >= 0 and x + s * 2 <= W and y + s * 2 <= H:
            img.alpha_composite(lay, (x, y))
    use = np.zeros((H, W), bool)                             # 魔女の体は、びっしり並んだ活字
    for _ in range(9000):
        x, y = int(rnd.integers(300, 1000)), int(rnd.integers(5, 420))
        if a[y, x] and not use[max(0, y - 8):y + 9, max(0, x - 7):x + 8].any():
            use[y, x] = True
            ji(x, y, 19, (214, 128, 48), rnd.uniform(-25, 25), 120)
    for i in range(330):                                     # 本から魔女へ、うずをまいて上がる文字
        u = rnd.random() ** .8
        th = u * 2.3 * np.pi + rnd.choice((0, np.pi))
        r = (60 + 330 * np.sin(np.pi * u) ** .8)
        x = 640 + r * np.cos(th) + rnd.normal(0, 26)
        y = 620 - 420 * u + 26 * np.sin(th) + rnd.normal(0, 18)
        s = int(rnd.uniform(20, 46))
        on = np.hypot(x - mx, y - my) < mr and y < 500
        if 0 <= int(y) < H and 0 <= int(x) < W and a[int(y), int(x)]:
            continue
        ji(x, y, s, (40, 16, 30) if on else (255, 206, 110), rnd.uniform(-50, 50))
    return img


def plans():
    b = Image.open(sys.argv[3]).convert("RGB").resize((W, H), Image.LANCZOS)
    b.paste(b.crop((0, 540, W, 662)).resize((W, H - 540), Image.LANCZOS), (0, 540))      # 下のはしの縦じまを外す
    h = np.asarray(b.convert("HSV")).copy()                 # 肩の炎は火あぶりに見えるので、青緑の煙に変える
    yy, xx = np.mgrid[0:H, 0:W]
    on = (h[..., 0] < 62) | (h[..., 0] > 235)
    ao = Image.fromarray(np.where(on, 120 + (h[..., 0].astype(int) + 20) % 256 // 6, h[..., 0]).astype(np.uint8))
    c = Image.merge("HSV", (ao, Image.fromarray(h[..., 1]), Image.fromarray((h[..., 2] * .85).astype(np.uint8)))).convert("RGB")
    m = np.clip((yy - 500) / 30, 0, 1) * np.clip((xx - 230) / 60, 0, 1) * np.clip((1060 - xx) / 60, 0, 1) * ~((xx > 545) & (xx < 790))    # 髪はそのまま
    b.paste(c, (0, 0), Image.fromarray((m * 255).astype(np.uint8)))
    b = ImageEnhance.Contrast(b).enhance(1.08).convert("RGBA")
    return [("案1_昔の版画の魔女", t.ichigyou(hanga(), MOJI)), ("案2_色の煙と魔女", t.ichigyou(b, MOJI)), ("案3_本から生まれる魔女", t.ichigyou(hon(), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "majoK")
