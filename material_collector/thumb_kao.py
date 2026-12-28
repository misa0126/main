"""人物サムネ「シド・バレットの形」: 白黒の顔のアップ、上に赤い一言、下に黄色の名前、すみに小さいゆっくり。

ユーザーが送った完成サムネ(2026年12月27日、シド・バレット)の字と色に合わせたもの。
字は Noto Sans JP Black、文字 → 黒いふち → 白いふち の順で、文字の内側に立体のかげが付く。

    from material_collector.thumb_kao import make
    make(写真, "一言", "大塚 周夫", 出力.jpg, eye=(目の真ん中の横, 縦), scale=倍率)
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
FONT = HERE / "zukai_assets" / "NotoSansJP-Black.ttf"
W, H = 1280, 720
RED, YELLOW = (255, 28, 28), (255, 212, 0)


def _grow(mask: Image.Image, r: int) -> Image.Image:
    """文字の形を r 画素ふくらませる(角は丸い)。"""
    import cv2
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    return Image.fromarray(cv2.dilate(np.array(mask), k))


def text_layer(text: str, box: tuple[int, int, int, int], color, black=9, white=9) -> Image.Image:
    """box(左, 上, 右, 下)にぴったり入る大きさの文字。2倍で描いて縮める。"""
    x0, y0, x1, y1 = (v * 2 for v in box)
    font = ImageFont.truetype(str(FONT), 400)
    l, t, r, b = font.getbbox(text)
    m = Image.new("L", (r - l, b - t))
    ImageDraw.Draw(m).text((-l, -t), text, font=font, fill=255)
    m = m.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    mask = Image.new("L", (W * 2, H * 2))
    mask.paste(m, (x0, y0))
    fill = Image.new("RGB", mask.size, color)
    inv = ImageChops.invert(mask)
    # 右下の内側に暗いかげ、左上の内側にうすい光
    dark = ImageChops.offset(inv, -7, -9).filter(ImageFilter.GaussianBlur(9))
    light = ImageChops.offset(inv, 7, 7).filter(ImageFilter.GaussianBlur(8))
    fill = Image.composite(Image.new("RGB", mask.size, "white"), fill, light.point(lambda v: int(v * 0.38)))
    fill = Image.composite(Image.new("RGB", mask.size, "black"), fill, dark.point(lambda v: int(v * 0.55)))
    out = Image.new("RGBA", mask.size)
    out.paste((255, 255, 255, 255), (0, 0), _grow(mask, (black + white) * 2))
    out.paste((0, 0, 0, 255), (0, 0), _grow(mask, black * 2))
    out.paste(fill.convert("RGBA"), (0, 0), mask)
    return out.resize((W, H), Image.LANCZOS)


def background(photo: Image.Image, eye, scale: float, eye_at=(640, 290), contrast=1.15, side=0.55, grain=5) -> Image.Image:
    """白黒にして、目が eye_at に来るように置く。写真が足りない左右は、ふちの色をのばす。"""
    g = photo.convert("L")
    g = g.resize((round(g.width * scale), round(g.height * scale)), Image.LANCZOS)
    a = np.array(g).astype(np.float32)
    ox, oy = round(eye_at[0] - eye[0] * scale), round(eye_at[1] - eye[1] * scale)
    xs, ys = np.arange(W) - ox, np.arange(H) - oy
    out = a[np.clip(ys, 0, a.shape[0] - 1)][:, np.clip(xs, 0, a.shape[1] - 1)]
    blur = np.array(Image.fromarray(out.astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)
    lo, hi = ox, ox + a.shape[1]
    d = np.maximum(lo + 30 - np.arange(W), np.arange(W) - (hi - 30))
    k = np.clip(d / 30, 0, 1)[None, :]
    out = out * (1 - k) + blur * k
    out = (out - 118) * contrast + 118
    # 左右を暗くして、顔を目立たせる
    e = np.clip((np.abs(np.arange(W) - eye_at[0]) - 230) / 410, 0, 1)[None, :]
    out *= 1 - side * e
    out += np.random.default_rng(1).normal(0, grain, out.shape)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGB")


def make(photo, text: str, name: str, out, eye, scale: float, reimu="驚き", marisa="驚き", chibi=76, **bg) -> None:
    im = background(Image.open(photo), eye, scale, **bg).convert("RGBA")
    im.alpha_composite(text_layer(text, (24, 34, 1260, 192), RED))
    font = ImageFont.truetype(str(FONT), 400)
    l, t, r, b = font.getbbox(name)
    nw = min(1000, round((r - l) / (b - t) * 108 * 1.05))
    im.alpha_composite(text_layer(name, (640 - nw // 2, 586, 640 + nw // 2, 694), YELLOW, 8, 8))
    for who, face, right in (("reimu", reimu, False), ("marisa", marisa, True)):
        c = Image.open(HERE / "thumb_assets" / f"{who}_{face}.png").convert("RGBA")
        c = c.crop(c.getbbox())
        c = c.resize((chibi, round(c.height * chibi / c.width)), Image.LANCZOS)
        im.alpha_composite(c, (W - chibi - 3 if right else 3, H - c.height - 2))
    im.convert("RGB").save(out, quality=95)
