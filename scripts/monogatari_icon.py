"""「ゆっくり物語の裏側」のチャンネルアイコン3案。YouTubeでは丸く切り取られ、小さく出るので、丸の中に主役1つだけ。
python scripts/monogatari_icon.py <出力フォルダ> <波の絵> <こはだ小平二の絵> <ドレの赤ずきんの絵(白黒)> <しっぽり明朝800.ttf>
絵(どれも昔の版画): 1 北斎「神奈川沖浪裏」/ 2 北斎『百物語 こはだ小平二』/ 3 ドレ「赤ずきん」"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

N = 1600  # 描く大きさ。保存は800


def crop(p, cx, cy, w):
    """中心(cx,cy)・幅w(どれも絵の幅に対する割合)の正方形を切り取る。"""
    im = Image.open(p).convert("RGB")
    W = im.width
    x, y, w = cx * W, cy * W, w * W
    return im.crop((int(x - w / 2), int(y - w / 2), int(x + w / 2), int(y + w / 2))).resize((N, N), Image.LANCZOS)


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mekuru(wave, font, box):
    """絵がめくれて、下から「裏」が出る。"""
    pic = np.asarray(crop(wave, *box), float)
    back = Image.new("RGB", (N, N), (150, 22, 24))
    d = ImageDraw.Draw(back)
    f = ImageFont.truetype(font, int(N * .50))
    d.text((N * .685, N * .48), "裏", font=f, fill=(255, 248, 232), anchor="mm", stroke_width=10, stroke_fill=(255, 248, 232))
    out = np.asarray(back, float)
    yy, xx = np.mgrid[0:N, 0:N] / N
    a = np.deg2rad(17)
    # t: めくれの線からの距離(+が右下=めくれた側)
    t = (xx - .36) * np.cos(a) + (yy - .5) * np.sin(a)
    w = .085  # 巻いた紙の太さ
    out *= (1 - .6 * np.exp(-np.clip(t - w * .5, 0, None) / .035))[..., None]
    left = t < 0
    out[left] = (pic * (1 - .45 * np.exp(-np.clip(-t - w * .5, 0, None) / .03))[..., None])[left]
    u = t / (w / 2)
    roll = np.abs(u) < 1
    h = np.sqrt(np.clip(1 - u ** 2, 0, 1))
    shade = np.clip(.58 + .5 * (h * .8 - u * .35), .4, 1.04)
    out[roll] = (np.array([246, 234, 208]) * shade[..., None])[roll]
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"))


def nozoku(p, box):
    im = ImageEnhance.Contrast(crop(p, *box)).enhance(1.18)
    im = ImageEnhance.Color(im).enhance(1.25)
    return vignette(ImageEnhance.Brightness(im).enhance(1.12), .35)


def vignette(im, k):
    yy, xx = np.mgrid[0:N, 0:N] / N - .5
    r = np.hypot(xx, yy)
    return Image.fromarray((np.asarray(im, float) * (1 - k * smooth(.3, .52, r))[..., None]).astype("uint8"))


def ookami(p, box, zukin):
    """白黒の版画のまま、狼がかぶった帽子のリボンだけ赤くする。zukin はリボンの輪かく(絵の横%,縦%)。"""
    im = Image.open(p).convert("L")
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).polygon([(x * im.width, y * im.height) for x, y in zukin], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(im.width * .0012)), float)[..., None] / 255
    g = np.asarray(im, float)[..., None] / 255
    base = g * np.array([255, 246, 226])
    red = np.clip(g * 1.25 + .1, 0, 1) * np.array([196, 34, 34])
    t = Image.fromarray(np.clip(base * (1 - m) + red * m, 0, 255).astype("uint8"))
    t.save(sys.argv[1] + "/_dore.png")
    return vignette(ImageEnhance.Contrast(crop(sys.argv[1] + "/_dore.png", *box)).enhance(1.15), .3)


def itiran(ims, out):
    """丸く切り取った見本。大きい物と、YouTubeで実際に出る小ささ。"""
    W = Image.new("RGB", (1500, 860), "white")
    d = ImageDraw.Draw(W)
    d.rectangle((0, 640, 1500, 860), fill=(15, 15, 15))
    f = ImageFont.truetype(sys.argv[5], 40)
    for i, im in enumerate(ims):
        def maru(s, x, y):
            m = Image.new("L", (s * 4, s * 4), 0)
            ImageDraw.Draw(m).ellipse((0, 0, s * 4 - 1, s * 4 - 1), fill=255)
            W.paste(im.resize((s, s), Image.LANCZOS), (int(x - s / 2), int(y - s / 2)), m.resize((s, s), Image.LANCZOS))
        x = 250 + i * 500
        d.text((x, 38), f"案{i + 1}", font=f, fill="black", anchor="mm")
        maru(400, x, 280)
        for y in (560, 750):
            for s, dx in ((120, -130), (72, 0), (40, 90)):
                maru(s, x + dx, y)
    W.save(out)


if __name__ == "__main__":
    o, wave, kohada, dore, font = sys.argv[1:6]
    ims = [mekuru(wave, font, (.40, .335, .60)),
           nozoku(kohada, (.53, .43, .80)),
           ookami(dore, (.345, .272, .41), [(x / 894, y / 600) for x, y in (
               (243, 92), (262, 84), (300, 90), (318, 96), (345, 78), (372, 74), (443, 98), (388, 108), (384, 124), (424, 150), (448, 215),
               (408, 194), (374, 157), (345, 152), (318, 140), (285, 136), (262, 130), (243, 124))])]
    for i, (im, n) in enumerate(zip(ims, ("めくる", "のぞく", "おおかみ")), 1):
        im.resize((800, 800), Image.LANCZOS).save(f"{o}/アイコン案{i}_{n}.png")
    itiran(ims, f"{o}/アイコン一覧.png")
