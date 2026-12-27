"""「本当は知らない物語」のアイコン 別案4つ(案4〜7)。月と青の案1〜3(hontou_icon.py)とは色も絵も変えたもの。
python scripts/hontou_icon_2.py <出力フォルダ> <鳥獣戯画> <テニエルの白うさぎ> <神奈川沖浪裏> <しっぽり明朝800.ttf>"""
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

N = 1600
CREAM = (255, 247, 228)


def kaeru(p):
    """鳥獣戯画の蛙。墨の線をそのまま取り、体の中だけ緑に塗る。"""
    g = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2GRAY)[255:645, 838:1200].astype(np.float32)
    s = 1240 / g.shape[0]
    g = cv2.resize(g, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    g = cv2.GaussianBlur(g, (0, 0), 2.2)
    ink = np.clip((138 - g) / 40, 0, 1)
    n, lab, st, _ = cv2.connectedComponentsWithStats((ink > .02).astype(np.uint8))
    for i in range(1, n):  # 紙のしみを消す
        if (st[i, 4] < 700 or ink[lab == i].max() < .6) and not (60 < st[i, 0] < 300 and 300 < st[i, 1] < 520 and ink[lab == i].max() > .6):
            ink[lab == i] = 0
    # 線のすき間をふさいで、外側から届かない所を体の中とみなす
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))
    w = cv2.copyMakeBorder(cv2.dilate((ink > .25).astype(np.uint8), k), 60, 60, 60, 60, cv2.BORDER_CONSTANT)
    cv2.floodFill(w, None, (0, 0), 2)
    body = cv2.erode((w != 2).astype(np.uint8), k)[60:-60, 60:-60].astype(np.float32)
    ox, oy = (N - ink.shape[1]) // 2, (N - ink.shape[0]) // 2
    ashi = [(500, 440), (520, 482), (552, 515), (574, 548), (577, 572), (560, 592), (540, 607), (515, 618), (492, 634), (488, 670), (468, 670), (453, 655),
            (457, 636), (485, 604), (515, 570), (524, 554), (490, 545), (464, 530), (468, 500)]  # 線が切れている後ろ足(800の画面での位置)
    cv2.fillPoly(body, [np.array([(a * 2 - ox, b * 2 - oy) for a, b in ashi], np.int32)], 1)
    body = cv2.GaussianBlur(body, (0, 0), 2)
    out = np.full((N, N, 3), (250, 193, 40), np.float32)
    h, wd = ink.shape
    y, x = (N - h) // 2, (N - wd) // 2
    v = out[y:y + h, x:x + wd]
    v[:] = v * (1 - body[..., None]) + np.array((150, 196, 112)) * body[..., None]
    v[:] = v * (1 - ink[..., None]) + np.array((28, 26, 30)) * ink[..., None]
    return Image.fromarray(out.astype("uint8"))


def shirousagi(p):
    """『不思議の国のアリス』の、時計を見る白うさぎ。"""
    im = Image.open(p).convert("RGB")
    W = im.width
    x, y, w = .455 * W, .515 * W, .80 * W
    im = im.crop((int(x - w / 2), int(y - w / 2), int(x + w / 2), int(y + w / 2))).resize((N, N), Image.LANCZOS)
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.35)).enhance(1.08)


def hatena(p, font):
    """「？」の形の中に北斎の波。"""
    im = Image.new("RGB", (N, N), (204, 48, 36))
    f = ImageFont.truetype(font, int(N * .98))
    at = (N * .5, N * .5)
    d = ImageDraw.Draw(im)
    b = d.textbbox(at, "？", font=f, anchor="mm", stroke_width=34)
    at = (at[0] + N / 2 - (b[0] + b[2]) / 2, at[1] + N / 2 - (b[1] + b[3]) / 2)
    d.text(at, "？", font=f, fill=CREAM, anchor="mm", stroke_width=60, stroke_fill=CREAM)
    m = Image.new("L", (N, N), 0)
    ImageDraw.Draw(m).text(at, "？", font=f, fill=255, anchor="mm", stroke_width=34, stroke_fill=255)
    w = Image.open(p).convert("RGB")
    W = w.width
    w = w.crop((int(.04 * W), int(.02 * W), int(.70 * W), int(.68 * W))).resize((N, N), Image.LANCZOS)
    im.paste(ImageEnhance.Color(w).enhance(1.35), (0, 0), m)
    return im


def namae(font):
    """チャンネル名そのもの。"""
    im = Image.new("RGB", (N, N), (178, 34, 34))
    d = ImageDraw.Draw(im)
    for s, y, z, c in (("本当は", .195, .135, CREAM), ("知らない", .345, .175, CREAM), ("物語", .605, .350, (255, 214, 92))):
        d.text((N / 2, N * y), s, font=ImageFont.truetype(font, int(N * z)), fill=c, anchor="mm", stroke_width=6, stroke_fill=c)
    return im


if __name__ == "__main__":
    o, giga, alice, wave, font = sys.argv[1:6]
    ims = [kaeru(giga), shirousagi(alice), hatena(wave, font), namae(font)]
    W = Image.new("RGB", (1840, 860), "white")
    d = ImageDraw.Draw(W)
    d.rectangle((0, 640, 1840, 860), fill=(15, 15, 15))
    f = ImageFont.truetype(font, 40)
    for i, (im, n) in enumerate(zip(ims, ("かえる", "白うさぎ", "はてな", "名前")), 4):
        im.resize((800, 800), Image.LANCZOS).save(f"{o}/アイコン案{i}_{n}.png")
        x = 240 + (i - 4) * 453
        d.text((x, 38), f"案{i}", font=f, fill="black", anchor="mm")
        for s, a, b in [(400, 0, 280)] + [(s, dx, y) for y in (560, 750) for s, dx in ((120, -130), (72, 0), (40, 90))]:
            m = Image.new("L", (s * 4, s * 4), 0)
            ImageDraw.Draw(m).ellipse((0, 0, s * 4 - 1, s * 4 - 1), fill=255)
            W.paste(im.resize((s, s), Image.LANCZOS), (x + a - s // 2, b - s // 2), m.resize((s, s), Image.LANCZOS))
    W.save(f"{o}/アイコン別案_一覧.png")
