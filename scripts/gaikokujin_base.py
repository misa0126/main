"""ゆっくり人物歴史学【外国人】の白い画面の型(テロップベース・ボードベース・背景)を作る。

python scripts/gaikokujin_base.py 出力フォルダ [日本人向けの画面.jpg]
どれも1920x1080なので、YMM4では X 0・Y 0・100% で置けば日本人向けの型と同じ位置になる。
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "material_collector/zukai_assets/NotoSansJP-Black.ttf"
W, H = 1920, 1080
BOARD = (316, 0, 1604, 762)     # 下はテロップのふちに少しもぐらせる
TELOP = (0, 755, 1920, 1080)    # 日本人向けの型の実測
LINE = 7

# 紙の色, 模様の色, ふちの色, 背景の色
STYLES = {
    "1_漆喰": dict(base=(248, 247, 245), dark=(186, 184, 181), edge=(58, 58, 60), back=(206, 205, 202)),
    "2_大理石": dict(base=(246, 246, 247), dark=(142, 147, 156), edge=(48, 54, 66), back=(198, 202, 208)),
    "3_アイボリー": dict(base=(251, 247, 237), dark=(214, 198, 166), edge=(84, 60, 38), back=(214, 200, 172)),
}


def noise(rng, scale, sx=1.0):
    """なめらかなむら(平均0・ばらつき1)。"""
    w, h = max(3, int(W / scale / sx)), max(3, int(H / scale))
    n = cv2.resize(rng.standard_normal((h, w)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    return (n - n.mean()) / n.std()


def cloud(rng, start=420, octaves=7):
    n = sum(noise(rng, start / 2 ** i) * 0.62 ** i for i in range(octaves))
    return (n - n.mean()) / n.std()


def mix(a, b, t):
    t = np.clip(t, 0, 1)[..., None]
    return np.array(a, np.float32) * (1 - t) + np.array(b, np.float32) * t


def texture(name, st, rng):
    if "大理石" in name:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        t = 0.10 + 0.07 * cloud(rng)
        for period, width, power in ((620, 0.020, 0.50), (410, 0.008, 0.30)):
            v = (xx * 0.55 + yy) / period + (noise(rng, 480) * 0.24 + noise(rng, 170) * 0.055 + noise(rng, 60) * 0.014 + noise(rng, 22) * 0.004)
            d = np.abs(v - np.round(v))
            fade = np.clip(0.5 + 0.5 * cloud(rng, 380, 3), 0, 1)
            t += power * fade * (np.exp(-d / width) + 0.25 * np.exp(-d / (width * 5)))
        return mix(st["base"], st["dark"], t)
    t = 0.30 + 0.20 * cloud(rng)
    if "アイボリー" in name:    # 紙の繊維
        t += 0.05 * noise(rng, 1.5, 14) + 0.03 * noise(rng, 1.5)
    else:                       # 日本人向けの黒板のような、まだらなむら
        c = cloud(rng, 260, 7)
        t += 0.13 * np.sign(c) * np.abs(c) ** 1.3 + 0.03 * noise(rng, 2)
    return mix(st["base"], st["dark"], t)


def vignette(box, power):
    """枠のふちほど暗くする倍率。"""
    x0, y0, x1, y1 = box
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u, v = (xx - (x0 + x1) / 2) / (x1 - x0) * 2, (yy - (y0 + y1) / 2) / (y1 - y0) * 2
    return 1 - power * np.clip(u ** 4 + v ** 4, 0, 1.6)[..., None]


def rect_mask(box):
    m = np.zeros((H, W), np.float32)
    m[box[1]:box[3], box[0]:box[2]] = 1
    return m


def rgba(rgb, alpha):
    a = np.dstack([np.clip(rgb, 0, 255), np.clip(alpha, 0, 1) * 255])
    return Image.fromarray(a.round().astype(np.uint8), "RGBA")


def make_board(tex, st):
    m = rect_mask(BOARD)
    rgb = tex * vignette((BOARD[0], -200, BOARD[2], 780), 0.10)
    line = m - rect_mask((BOARD[0] + 3, 0, BOARD[2] - 3, BOARD[3]))
    rgb = rgb * (1 - line[..., None]) + np.array(st["edge"], np.float32) * line[..., None]
    shadow = cv2.GaussianBlur(m, (0, 0), 9) * 0.55
    alpha = np.maximum(m, shadow)
    rgb = np.where(m[..., None] > 0, rgb, np.array(st["edge"], np.float32) * 0.4)
    return rgba(rgb, alpha)


def make_telop(st, rng):
    # 細かいざらつき(日本人向けの型と同じ感じ)。字が読めるよう、模様は弱くする
    grain = 0.12 + 0.10 * noise(rng, 3) + 0.05 * noise(rng, 1.5)
    rgb = mix(st["base"], st["dark"], grain)
    x0, y0, x1, y1 = TELOP
    inner = (x0 + LINE, y0 + LINE, x1 - LINE, y1 - LINE)
    im = rect_mask(inner)
    soft = 1 - cv2.GaussianBlur(im, (0, 0), 7)      # ふちの内側のうすい影
    rgb = rgb * (1 - 0.35 * soft[..., None])
    rgb = np.where(im[..., None] > 0, rgb, np.array(st["edge"], np.float32))
    return rgba(rgb, rect_mask(TELOP))


def make_back(st, rng):
    t = 0.35 + 0.18 * cloud(rng)
    return rgba(mix(st["back"], [c * 0.8 for c in st["back"]], t), np.ones((H, W)))


def cut_characters(path):
    """見本用: 日本人向けの画面から、白いふちごと2人を切り抜く。"""
    src = np.array(Image.open(path).convert("RGB"))
    out = np.zeros((H, W), np.uint8)
    for x0, y0, x1, y1 in ((0, 495, 300, 754), (1540, 450, 1920, 754)):
        part = src[y0:y1, x0:x1]
        white = (part.min(axis=2) > 170).astype(np.uint8)
        xs = np.where(white[-12:].any(axis=0))[0]
        white[-1, xs.min():xs.max() + 1] = 1    # テロップで切れた下の端を閉じる
        cs, _ = cv2.findContours(white, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        m = np.zeros(white.shape, np.uint8)
        cv2.drawContours(m, [max(cs, key=cv2.contourArea)], -1, 255, -1)
        out[y0:y1, x0:x1] = m
    return Image.fromarray(np.dstack([src, cv2.GaussianBlur(out, (3, 3), 0)]), "RGBA")


def sample(layers, chars, dark_text):
    img = Image.new("RGBA", (W, H), "black")
    for p in layers:
        img.alpha_composite(p)
    if chars:
        img.alpha_composite(chars)
    d = ImageDraw.Draw(img)
    fill, stroke = ("#1c1c1e", "white") if dark_text else ("white", "black")
    d.multiline_text((W / 2, 917), "今回は外国人の生涯を\n詳しく見ていくぜ！", font=ImageFont.truetype(str(FONT), 72),
                     fill=fill, stroke_width=6, stroke_fill=stroke, anchor="mm", align="center", spacing=24)
    return img.convert("RGB")


def main():
    out = Path(sys.argv[1])
    chars = cut_characters(sys.argv[2]) if len(sys.argv) > 2 else None
    for i, (name, st) in enumerate(STYLES.items()):
        rng = np.random.default_rng(100 + i)
        folder = out / name
        folder.mkdir(parents=True, exist_ok=True)
        board, telop, back = make_board(texture(name, st, rng), st), make_telop(st, rng), make_back(st, rng)
        board.save(folder / "ボードベース.png")
        telop.save(folder / "テロップベース.png")
        back.convert("RGB").save(folder / "背景.png")
        sample([back, board, telop], chars, True).save(out / f"見本_{name}_背景あり.jpg", quality=93)
        sample([board, telop], chars, False).save(out / f"見本_{name}_背景なし.jpg", quality=93)


if __name__ == "__main__":
    main()
