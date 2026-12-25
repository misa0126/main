"""4色の地図の回(台帳ニッチ版 No.142)のサムネの作り直し。前の3案(scripts/naze_yonshoku_thumb.py)は、ユーザーの「気にいらないから背景変えて」で替えた。
前は4色を画面いっぱいに使ってうるさかったので、暗めの深い色にして、主役を1つにしぼる。文字は台帳の「4色で足りる地図」のまま
  案1 デルタ風: こちらをにらむ老学者の版画(Wellcome Collection V0024842、著作権切れ)。うしろは4色にぬり分けた世界地図
  案2 るーい風: 暗い部屋の壁いっぱいに光る、4色の世界地図を見上げる人(AIの絵は大陸が2つずつになったので、人の影だけ使い、地図は本物の国の形で描く)
  案3: 古い世界地図の前に立つ、4本だけの色鉛筆(地図は1600年ごろ。Wellcome Collection L0034555)
PYTHONPATH=.:scripts python scripts/naze_yonshoku_2_thumb.py <出力フォルダ> <老学者.jpg> <人の影の絵.png> <古い地図.jpg>"""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise
from naze_yonshoku_thumb import blur, fuchi, kuni

W, H = 1280, 720
MOJI = "4色で足りる地図"
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
FUKAI = np.array([(178, 44, 40), (26, 92, 138), (38, 116, 84), (206, 146, 44)], np.float32)      # 赤・青・緑・黄の深い色
HITO = [(215, 335), (203, 290), (250, 262), (310, 258), (360, 212), (420, 162), (480, 176), (560, 181), (622, 222), (672, 310), (658, 362), (626, 395), (660, 440), (654, 500), (626, 532), (645, 580),
        (686, 660), (696, 738), (765, 768), (828, 830), (900, 880), (1008, 900), (1008, 1165), (88, 1165), (88, 740), (228, 650), (246, 560), (230, 500), (240, 440), (285, 405), (238, 392)]


def gakusha(path):
    im = Image.open(path).convert("L").resize((1100, 1395), Image.LANCZOS)
    q, dx, dy = 1.4, -88, -512
    im = im.crop((88, 152, 1006, 1166))
    c = Image.new("L", (W, H), 40)
    c.paste(im.resize((int(918 * q), int(1014 * q)), Image.LANCZOS), (int(88 * q + dx), int(152 * q + dy)))
    g = np.asarray(c.filter(ImageFilter.GaussianBlur(.9)).filter(ImageFilter.UnsharpMask(14, 90, 0)), np.float32)
    lo, hi = np.percentile(g, (3, 98))
    v = np.clip(((g - lo) / (hi - lo) - .5) * 1.25 + .5, 0, 1)[..., None]
    a, b, d = (np.array(p, np.float32) for p in ((14, 5, 6), (206, 92, 34), (255, 232, 180)))
    man = np.where(v < .5, a * (1 - 2 * v) + b * 2 * v, b * (2 - 2 * v) + d * (2 * v - 1))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(x * q + dx, y * q + dy) for x, y in HITO], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    m *= np.clip((xx - 20) / 110, 0, 1)
    lab0, col = kuni()
    s = 7200 / 330 / (W / 1.0)                                        # 横いっぱいに経度330度ぶんの半分
    lon = -62 + (xx / W) * 200
    lat = 78 - (yy / H) * 112
    lab = lab0[np.clip(((90 - lat) * 20).astype(int), 0, 3599), ((lon + 180) * 20).astype(int) % 7200]
    land = lab >= 0
    n = noise(6, 14, 5, .65)
    bg = np.where(land[..., None], FUKAI[col[np.maximum(lab, 0)]] * .8, np.array((8, 20, 30), np.float32)) * (.6 + .75 * n)[..., None]
    e = fuchi(lab, 3)[..., None]
    bg = bg * (1 - e * .85) + np.array((4, 8, 12)) * e * .85
    bg *= (1 - .6 * blur(m, 26))[..., None]                          # 人のまわりを暗くして浮かせる
    img = bg * (1 - m[..., None]) + man * m[..., None]
    v = 1 - .5 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H * .4) / (H * .8)) - .35, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * v[..., None], 11), 0, 255).astype(np.uint8)).convert("RGBA")


def enpitsu(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    im = im.crop((int(w * .02), int(h * .12), int(w * .98), int(h * .12 + w * .96 * 9 / 16)))
    bg = np.asarray(t.hanga(im, (4, 9, 18), (120, 104, 78), (30, 40, 50), contrast=1.2, vig=.6).convert("RGB"), np.float32)
    S = 2
    Y, X = np.mgrid[0:H * S, 0:W * S].astype(np.float32) / S
    bg = np.asarray(Image.fromarray(bg.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)).resize((W * S, H * S), Image.BICUBIC), np.float32)
    gr = np.asarray(Image.fromarray(noise(5, 40, 3, .6)).resize((W * S, H * S), Image.BICUBIC))
    iro = np.array([(214, 38, 40), (24, 104, 206), (22, 150, 84), (246, 184, 30)], np.float32)
    R = 74.0
    big = lambda a, r: np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r * S)), np.float32) / 255
    for i, (cx, top, ang) in enumerate(((330, 62, -7), (535, 26, -2.4), (745, 26, 2.4), (950, 62, 7))):
        a = np.deg2rad(ang)
        px, py = X - cx, Y - top
        u, s = px * np.cos(a) + py * np.sin(a), -px * np.sin(a) + py * np.cos(a)   # u=横、s=先からの長さ
        f = np.clip(u / R, -1, 1)
        cone = 215.0
        half = np.where(s < cone, 5 + (R - 5) * np.clip(s, 0, cone) / cone, R)
        al = np.clip((half - np.abs(u)) * S + .5, 0, 1) * np.clip((s + 3) * S, 0, 1)
        ur = np.clip(u / np.maximum(half, 1), -1, 1)
        # 木の部分と、ぬってある部分の境目は、六角の面ごとに弓なり
        face = np.where(f < -.5, (f + .75) / .25, np.where(f > .5, (f - .75) / .25, f / .5))
        edge = cone - 4 - 26 * (1 - face ** 2) * np.where(np.abs(f) > .5, .6, 1)
        core = s < 74
        paint = s > edge + 0
        lac = np.where(f < -.5, .62, np.where(f > .5, .42, 1.0)) + np.where(np.abs(f) <= .5, -.10 * f, 0)
        ridge = np.exp(-((f + .5) / .035) ** 2) * .55 + np.exp(-((f - .5) / .03) ** 2) * .25
        gloss = np.exp(-((f + .22) / .07) ** 2) * .55
        c_p = iro[i] * lac[..., None] + ((ridge + gloss) * 150)[..., None]
        rnd = np.clip(1.08 - .75 * (ur + .3) ** 2, .25, 1.1)
        c_w = np.array((226, 178, 122), np.float32) * (rnd * (.82 + .34 * gr))[..., None]
        c_c = iro[i] * (rnd * 1.05)[..., None] + (np.exp(-((ur + .35) / .2) ** 2) * 90)[..., None]
        c = np.where(core[..., None], c_c, np.where(paint[..., None], c_p, c_w))
        sh = big(np.roll(al, (10 * S, 16 * S), (0, 1)), 16)
        bg = bg * (1 - .7 * sh[..., None]) + (big(al * core, 26) * 1.1)[..., None] * iro[i] * .8      # 影と、芯の光
        bg = bg * (1 - al[..., None]) + c * al[..., None]
    img = np.asarray(Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32)
    v = 1 - .55 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H * .38) / (H * .8)) - .4, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * v[..., None], 6), 0, 255).astype(np.uint8)).convert("RGBA")


def kabe(path):
    """暗い部屋の壁いっぱいに光る、4色の世界地図と、見上げる人。人の影だけAIの絵から切り抜く"""
    lab0, col = kuni()
    hy = 590.0                                                        # 壁と床の境目
    def chizu(px, py):
        d = 1 + ((px - W / 2) / W) ** 2 * .5                          # まるくカーブした壁
        lon, lat = 12 + (px - W / 2) / W * 318, 84 - (py - hy / 2) * d / hy * 142 - 71
        lab = lab0[np.clip(((90 - lat) * 20).astype(int), 0, 3599), ((lon + 180) % 360 * 20).astype(int) % 7200]
        land = ((lab >= 0) & (lat > -58) & (lat < 84)).astype(np.float32)
        lab = np.where(land > 0, lab, -1)
        c = NEON[col[np.maximum(lab, 0)]]
        e = fuchi(lab, 3) * land
        fill = c * (land * (.34 + .3 * noise(3, 40, 3, .6)))[..., None] + c * (e * .95)[..., None] + (e * 45)[..., None]
        grid = (np.minimum(lon % 15, 15 - lon % 15) < .13) | (np.minimum(lat % 15, 15 - lat % 15) < .13)
        sea = np.array((5, 17, 34), np.float32) + grid[..., None] * np.array((10, 34, 56), np.float32) * (1 - land[..., None])
        return sea + fill
    im = chizu(xx, yy)
    glow = lambda a, r: np.stack([np.asarray(Image.fromarray(np.clip(a[..., i], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) for i in range(3)], -1)
    im = im + glow(im, 7) * .45 + glow(im, 34) * .55
    wall = yy < hy
    mir = im[np.clip((2 * hy - yy - 1 - (yy - hy) * 1.9).astype(int), 0, H - 1), xx.astype(int)]   # ぬれた床にうつる光
    mir = glow(mir, 7) * np.clip(1 - (yy - hy) / 175, 0, 1)[..., None] * .75 * (.65 + .7 * noise(8, 30, 3, .6))[..., None]
    img = np.where(wall[..., None], im, mir + 3)
    img *= (1 - .85 * np.exp(-((yy - hy) / 5) ** 2))[..., None]
    g = np.asarray(Image.open(path).convert("L").crop((258, 176, 352, 432)), np.float32)
    f = Image.fromarray(((g < 38) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))
    q = Image.new("L", f.size, 0)
    ImageDraw.Draw(q).polygon([(36, 6), (58, 6), (60, 28), (84, 40), (86, 92), (80, 128), (74, 128), (72, 246), (26, 246), (28, 128), (12, 128), (10, 92), (14, 42), (36, 28)], fill=255)
    f = Image.fromarray(np.minimum(np.asarray(f), np.asarray(q))).resize((94, 256), Image.LANCZOS)
    h = 290
    f = f.resize((round(94 * h / 256), h), Image.LANCZOS)
    m = Image.new("L", (W, H), 0)
    m.paste(f, (W // 2 - f.width // 2, 482))
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(.8)), np.float32) / 255
    rim = np.clip(m - blur(m, 3), 0, 1)
    img = img * (1 - m[..., None]) + (np.array((3, 5, 10)) + rim[..., None] * np.array((60, 130, 170)) * 1.4) * m[..., None]
    v = 1 - .55 * np.clip(np.hypot((xx - W / 2) / (W * .6), (yy - H * .4) / (H * .85)) - .4, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * v[..., None], 5), 0, 255).astype(np.uint8)).convert("RGBA")


NEON = np.array([(255, 62, 72), (40, 140, 255), (40, 225, 130), (255, 196, 50)], np.float32)


def plans():
    return [("案1_にらむ老学者", t.ichigyou(gakusha(sys.argv[2]), MOJI)), ("案2_光る地図を見上げる人", t.ichigyou(kabe(sys.argv[3]), MOJI)), ("案3_4本の色鉛筆", t.ichigyou(enpitsu(sys.argv[4]), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "yonR")
