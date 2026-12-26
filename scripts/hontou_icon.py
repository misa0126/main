"""「本当は知らない物語【ゆっくり解説】」のチャンネルアイコン3案。丸く切り取られ、小さく出るので、主役は1つだけ。
python scripts/hontou_icon.py <出力フォルダ> <広重の月に兎> <古邨の踊る狐> <しっぽり明朝800.ttf>
絵は昔の版画。骸骨・狼の顔は「きもい」と言われたので使わない(前の案は git の履歴の monogatari_icon.py)"""
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

N = 1600  # 描く大きさ。保存は800


def ao(p, c1, c2):
    """版画の青い所の布目を使った背景。"""
    t = Image.open(p).convert("L").crop((480, 300, 640, 460))
    t = np.asarray(t.resize((N // 2, N // 2), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1)), float)
    t = np.block([[t, t[:, ::-1]], [t[::-1], t[::-1, ::-1]]])
    low = cv2.GaussianBlur(t, (0, 0), 60)
    g = (np.mgrid[0:N, 0:N][0] / N)[..., None]
    return np.clip((np.array(c1) * (1 - g) + np.array(c2) * g) * (1 + (t - low) / 330)[..., None], 0, 255)


def tsuki(bg, cx, cy, r, col):
    yy, xx = np.mgrid[0:N, 0:N] / N
    d = np.hypot(xx - cx, yy - cy)
    glow = np.exp(-np.clip(d - r, 0, None) / .05)[..., None] * .30
    bg = bg * (1 - glow) + np.array(col) * glow
    m = np.clip((r - d) * N / 2 + .5, 0, 1)[..., None]
    return bg * (1 - m) + np.array(col) * m


def usagi_mask(size):
    """兎の輪かく(手でなぞったもの。800の画面での位置)。"""
    pts = [(243, 802), (243, 740), (236, 705), (222, 684), (206, 664), (188, 648), (184, 632), (194, 614), (212, 600), (236, 590),
           (254, 582), (257, 560), (252, 520), (254, 500), (262, 495), (272, 503), (282, 526), (289, 550), (294, 548), (298, 518), (306, 503), (314, 505), (317, 520),
           (317, 552), (316, 584), (326, 600), (334, 630), (350, 652), (380, 668), (412, 682), (442, 700), (468, 724), (486, 752), (496, 780), (499, 802)]
    m = np.zeros((size[1], size[0]), np.uint8)
    q = np.array([((x * 2 - int(N * -.16)), (y * 2 - int(N * .60))) for x, y in pts], np.int32)
    cv2.fillPoly(m, [q], 255)
    m = np.clip((cv2.GaussianBlur(m.astype(float), (0, 0), 9) / 255 - .5) * 5 + .5, 0, 1)
    return cv2.GaussianBlur(m, (0, 0), 1.5)


def moji(p, font):
    """金の月に「物語」、下に兎2羽。"""
    im = Image.fromarray(tsuki(ao(p, (18, 62, 110), (38, 112, 156)), .5, .40, .345, (252, 214, 112)).astype("uint8"))
    f = ImageFont.truetype(font, int(N * .292))
    ImageDraw.Draw(im).text((N * .5, N * .37), "物語", font=f, fill=(22, 38, 66), anchor="mm", stroke_width=5, stroke_fill=(22, 38, 66))
    src = Image.open(p).convert("RGB").crop((430, 285, 1010, 800))
    k = N / 580 * 1.02
    src = src.resize((int(src.width * k), int(src.height * k)), Image.LANCZOS)
    m = usagi_mask(src.size)
    a = np.asarray(src, float)
    a = np.clip(a * np.array([1.06, 1.08, 1.16]) + 6, 0, 255)
    # ふちに残った青を兎の色にする
    blue = np.clip((a[..., 2] - a[..., 0] + 4) / 16, 0, 1)
    blue = cv2.dilate(blue, np.ones((7, 7)))[..., None]
    a = a * (1 - blue) + np.array([240, 232, 210]) * blue
    out = np.asarray(im, float).copy()
    x0, y0 = int(N * -.16), int(N * .60)
    h = min(N - y0, a.shape[0])
    w = min(N, a.shape[1] + x0)
    out[y0:y0 + h, :w] = out[y0:y0 + h, :w] * (1 - m[:h, -x0:w - x0, None]) + a[:h, -x0:w - x0] * m[:h, -x0:w - x0, None]
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"))


def genga(p):
    """広重の絵をそのまま、月と兎に寄せる。"""
    im = Image.open(p).convert("RGB").crop((330, 60, 990, 720)).resize((N, N), Image.LANCZOS)
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.35)).enhance(1.12)


def kitsune(p, ao_p):
    """踊る狐を切り抜いて、月の前に置く。"""
    im = Image.open(p).convert("RGB")
    a = np.asarray(im)[..., ::-1].copy()
    poly = np.array([(32, 455), (60, 402), (150, 392), (200, 345), (280, 330), (350, 400), (450, 430), (490, 500), (480, 540), (516, 640),
                     (512, 800), (560, 950), (630, 980), (610, 1032), (540, 1025), (490, 960), (470, 860), (440, 900), (440, 960), (390, 1050), (325, 1050),
                     (330, 1000), (390, 960), (360, 850), (225, 865), (235, 815), (300, 805), (262, 740), (275, 700), (335, 680),
                     (235, 560), (180, 592), (140, 520), (140, 490), (80, 505)])
    mk = np.full(a.shape[:2], cv2.GC_BGD, np.uint8)
    pm = cv2.fillPoly(np.zeros_like(mk), [poly], 1)
    mk[cv2.dilate(pm, np.ones((9, 9))) > 0] = cv2.GC_PR_BGD
    mk[pm > 0] = cv2.GC_PR_FGD
    mk[cv2.erode(pm, np.ones((25, 25))) > 0] = cv2.GC_FGD
    cv2.grabCut(a, mk, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    m = ((mk == 1) | (mk == 3)).astype(np.uint8)
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    soto = (yy > 850) | ((yy > 366) & (yy < 470)) | ((yy > 770) & (xx < 300)) | ((xx > 440) & (yy < 600))
    m[soto & (hsv[..., 1] < 66) & (hsv[..., 0] < 32) & (hsv[..., 2] > 95)] = 0  # まわりに残る灰色
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8) * 255
    fx = im.copy()
    fx.putalpha(Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: max(0, min(255, (v - 110) * 5 // 2))))
    fx = fx.crop((25, 325, 640, 1060))
    k = N * .80 / fx.height
    fx = fx.resize((int(fx.width * k), int(fx.height * k)), Image.LANCZOS)
    al = fx.getchannel("A")
    rgb = ImageEnhance.Color(fx.convert("RGB")).enhance(1.25)
    bg = Image.fromarray(tsuki(ao(ao_p, (14, 40, 82), (24, 78, 118)), .5, .47, .36, (250, 236, 196)).astype("uint8"))
    bg.paste(rgb, (int(N * .5 - fx.width * .5), int(N * .105)), al)
    return bg


def itiran(ims, out):
    """丸く切り取った見本。大きい物と、YouTubeで実際に出る小ささ。"""
    W = Image.new("RGB", (1500, 860), "white")
    d = ImageDraw.Draw(W)
    d.rectangle((0, 640, 1500, 860), fill=(15, 15, 15))
    f = ImageFont.truetype(sys.argv[4], 40)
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
    o, usagi, fox, font = sys.argv[1:5]
    ims = [moji(usagi, font), genga(usagi), kitsune(fox, usagi)]
    for i, (im, n) in enumerate(zip(ims, ("月に物語", "月とうさぎ", "おどる狐")), 1):
        im.resize((800, 800), Image.LANCZOS).save(f"{o}/アイコン案{i}_{n}.png")
    itiran(ims, f"{o}/アイコン一覧.png")
