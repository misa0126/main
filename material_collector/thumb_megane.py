"""霊夢・魔理沙の立ち絵に眼鏡をかけた画像(背景は透明)を作る。

    python -m material_collector.thumb_megane 出力フォルダ

眼鏡の形ごとに、7つの表情の「眼鏡をかけた霊夢・魔理沙」と、眼鏡だけの透明PNGを書き出す。
どちらも元の <キャラ>_<表情>.png と同じ大きさなので、同じ位置に重ねればぴったり合う。
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from .thumb_faces import ASSETS, EXPRESSIONS

S = 8
SIZE = (460, 385)
EYES = [(148, 273), (242, 273)]  # レンズの中心(marisa_*.png の座標)

# キャラ: 名前, 眼鏡の位置のずれ(魔理沙が基準。目の間隔は2人とも同じ)
CHARS = {"reimu": ("霊夢", 21, -81), "marisa": ("魔理沙", 0, 0)}

# 形: 半分の幅, 半分の高さ, 角の丸み(None は丸), ふちの太さ, 色, つやの色, 上のふちを付けるか
STYLES = {
    "黒ぶち": (41, 31, 15, 6.0, (38, 34, 40), (120, 115, 130), True),
    "丸メガネ": (39, 39, None, 4.5, (92, 52, 30), (190, 130, 85), True),
    "赤い下ぶち": (40, 28, 17, 5.5, (196, 34, 48), (255, 140, 145), False),
    "金の細ぶち": (39, 36, None, 3.0, (176, 124, 30), (255, 225, 130), True),
}


def glasses(style: str) -> Image.Image:
    hw, hh, radius, width, color, shine, top = STYLES[style]
    big = (SIZE[0] * S, SIZE[1] * S)

    def shape(cx, cy, grow):
        mask = Image.new("L", big, 0)
        box = [(cx - hw - grow) * S, (cy - hh - grow) * S, (cx + hw + grow) * S, (cy + hh + grow) * S]
        d = ImageDraw.Draw(mask)
        if radius is None:
            d.ellipse(box, fill=255)
        else:
            d.rounded_rectangle(box, radius=(radius + grow) * S, fill=255)
        return mask

    frame, lens = Image.new("L", big, 0), Image.new("L", big, 0)
    for cx, cy in EYES:
        inner = shape(cx, cy, -width / 2)
        ring = ImageChops.subtract(shape(cx, cy, width / 2), inner)
        if not top:  # 上のふちは消す(下ぶち眼鏡)
            ImageDraw.Draw(ring).rectangle((0, 0, big[0], (cy - hh * 0.35) * S), fill=0)
            r = width / 2
            for sx in (-1, 1):  # 切り口を丸くする
                x, y = cx + sx * hw, cy - hh * 0.35
                ImageDraw.Draw(ring).ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
        frame, lens = ImageChops.lighter(frame, ring), ImageChops.lighter(lens, inner)
    # 鼻の上の橋と、耳へ向かう短いつる
    d = ImageDraw.Draw(frame)
    (lx, y), (rx, _) = EYES
    mid = (lx + rx) / 2
    d.arc([(mid - 13) * S, (y - 9) * S, (mid + 13) * S, (y + 11) * S], 205, 335, fill=255, width=int(width * S))
    for x, sx in ((lx - hw, -1), (rx + hw, 1)):
        ty = y - 7
        d.polygon([(x * S, (ty - width / 2) * S), ((x + sx * 13) * S, (ty - 3 - width / 3) * S),
                   ((x + sx * 13) * S, (ty - 3 + width / 3) * S), (x * S, (ty + width / 2) * S)], fill=255)

    out = Image.new("RGBA", big, (0, 0, 0, 0))
    if top:  # レンズのうすい色と、ななめの光
        out.paste((225, 240, 255, 34), mask=lens)
    glow = Image.new("L", big, 0)
    g = ImageDraw.Draw(glow)
    for cx, cy in EYES:
        for a, b in ((-0.80, -0.56), (-0.46, -0.38)):
            g.polygon([((cx + (a + 0.3) * hw) * S, (cy - hh) * S), ((cx + (b + 0.3) * hw) * S, (cy - hh) * S),
                       ((cx + (b - 0.3) * hw) * S, (cy + hh) * S), ((cx + (a - 0.3) * hw) * S, (cy + hh) * S)], fill=95)
    if top:
        out = Image.alpha_composite(out, Image.composite(
            Image.new("RGBA", big, (255, 255, 255, 95)), Image.new("RGBA", big, (0, 0, 0, 0)), ImageChops.multiply(glow.point(lambda v: 255 if v else 0), lens)))
    # ふち: 暗い輪郭 → 本体の色 → 上側の細いつや
    dark = tuple(int(c * 0.45) for c in color)
    edge = frame.filter(ImageFilter.GaussianBlur(S * 0.6)).point(lambda v: 255 if v > 40 else 0)
    out.paste((*dark, 255), mask=edge)
    out.paste((*color, 255), mask=frame.filter(ImageFilter.MinFilter(5)))
    lit = ImageChops.subtract(frame, ImageChops.offset(frame, 0, int(S * width * 0.28)))
    lit = ImageChops.multiply(ImageChops.offset(lit, 0, int(S * width * 0.22)), frame).filter(ImageFilter.GaussianBlur(S * 0.3))
    out.paste((*shine, 255), mask=lit.point(lambda v: int(v * 0.7)))
    return out.resize(SIZE, Image.LANCZOS)


def main() -> int:
    out = Path(sys.argv[1])
    for style in STYLES:
        folder = out / style
        folder.mkdir(parents=True, exist_ok=True)
        g = glasses(style)
        for name, (label, dx, dy) in CHARS.items():
            for expr in EXPRESSIONS:
                base = Image.open(ASSETS / f"{name}_{expr}.png").convert("RGBA")
                layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
                layer.paste(g, (dx, dy))
                Image.alpha_composite(base, layer).save(folder / f"{label}_{expr}.png", optimize=True)
            layer.save(folder / f"眼鏡だけ_{label}.png")
        print("作成しました:", folder)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
