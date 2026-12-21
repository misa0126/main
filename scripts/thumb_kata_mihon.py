"""サムネの型10個の見本を作る(docs/thumb_kata.jpg)。題材と文字は企画台帳(2026年12月版)のサムネ案から。

    PYTHONPATH=. python scripts/thumb_kata_mihon.py <出力フォルダ> <素材フォルダ>
素材フォルダ: shikai.jpg(死海) kilimanjaro.jpg wolf.jpg dog.jpg panda.jpg octopus.png blackbird.png
型1〜3は白目の回(shirome_thumb.py)をそのまま使う。
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import shirome_thumb as st  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402

W, H = k.W, k.H


def old(fn, font):
    ps = []
    fn(ps, font)
    return ps


def png(p, w):
    im = Image.open(p).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)


def wires(bird, two):
    """電線にとまる鳥。two なら体が2本の線にさわる"""
    im = Image.new("RGBA", (430, 290), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in (70, 236):
        d.line((0, y, 430, y), fill=(25, 25, 30, 255), width=12)
    if two:
        b = bird.resize((int(bird.width * 1.42), int(bird.height * 1.42)), Image.LANCZOS)
        im.alpha_composite(b, (215 - b.width // 2, 246 - b.height))
        d = ImageDraw.Draw(im)
        for x, y in ((330, 40), (80, 205)):        # バチッ
            d.polygon([(x, y), (x + 34, y + 2), (x + 18, y + 26), (x + 44, y + 28), (x - 6, y + 76), (x + 8, y + 40), (x - 16, y + 38)],
                      fill=(255, 230, 40, 255), outline=(120, 60, 0, 255))
    else:
        im.alpha_composite(bird, (215 - bird.width // 2, 244 - bird.height))
    return im


def plans(m: Path):
    bird = png(m / "blackbird.png", 145)
    p4 = k.photo_arrow(m / "shikai.jpg", "なぜ人が沈まない？", "沈まない", "塩分は海の約10倍",
                       (560, 270), (735, 345), (370, 215), crop=(0.5, 0.45, 1.0), top="死海では")
    p5 = k.scale_line(k.tone(k.cover(m / "kilimanjaro.jpg", cx=1.0, cy=0.35, zoom=1.12), 0.95, 1.35), [(90, "5895m"), (410, "3000m"), (665, "1000m")],
                      250, "なぜか雪", "赤道の近く", "雪", size=135, text_x=960, lower_y=420)
    p6 = k.maru_batsu(k.plain_bg("空"), wires(bird, False), wires(bird, True), "1本なら平気", "2本さわると危険",
                      "なぜ鳥は感電しない？", "感電")
    p7 = k.before_after(m / "wolf.jpg", m / "dog.jpg", "オオカミ", "イヌ", "なぜイヌだけなつく？", "イヌ")
    p8 = k.only_here((40, -28, 210), {"Japan"}, "面積は世界の約0.3%なのに", "0.3%", "大地震の2割が日本", "2割", at=(138, 37))
    p9 = k.big_number(k.plain_bg("海"), [("人間の心臓は1つ", "白"), ("タコの血は青い", "青")], "3つ",
                      png(m / "octopus.png", 400), "タコの心臓の謎", "")
    p10 = k.four_hints(m / "panda.jpg", ["体はクマの仲間", "うま味を感じない", "1日の半分は食事", "偽の親指"],
                       "笹しか食べない", "笹", top="肉食なのに", crop=(0.5, 0.2, 1.0), main_y=500)
    k.chars(p4, "右上", 105)
    k.chars(p6, "右上", 95)
    return [("型1_比べ", old(st.plan1, st.SANS)), ("型2_主役1つ", old(st.plan2, "")), ("型3_並べる", old(st.plan3, st.SANS)),
            ("型4_写真と矢印", p4), ("型5_目盛りと境目", p5), ("型6_○×", p6), ("型7_昔→今", p7),
            ("型8_地図でここだけ", p8), ("型9_数字が主役", p9), ("型10_四隅のヒント", p10)]


def backgrounds(m: Path) -> list:
    """同じ型・同じ文字のまま、背景だけ変えた見比べ"""
    kinds = [("黒", None), ("ジャンル色", "g"), ("写真", "p"), ("空", ""), ("夕焼け", ""), ("海", ""), ("黄", ""), ("赤", ""), ("紙", "")]
    out = []
    for name, how in kinds:
        ps = old(st.plan2, k.SANS)
        ps[0] = ("背景", st.bg((40, 40, 46), (4, 4, 6)) if how is None else ps[0][1] if how == "g" else
                 k.tone(k.cover(m / "kilimanjaro.jpg"), 0.8, 1.2) if how == "p" else k.plain_bg(name), 0, 0, "")
        out.append((name, k.compose(ps), None))
    return out


def grid(items, dst, cw=620):
    ch, lab, g = cw * 9 // 16, 50, 14
    rows = -(-len(items) // 3)
    sheet = Image.new("RGB", (cw * 3 + g * 4, (ch + lab + g) * rows + g), (30, 32, 40))
    d, f = ImageDraw.Draw(sheet), ImageFont.truetype(k.SANS, 30)
    for i, (name, im, _z) in enumerate(items):
        x, y = g + (i % 3) * (cw + g), g + (i // 3) * (ch + lab + g)
        sheet.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
        d.text((x + 4, y + ch + 2), name.replace("_", " "), font=f, fill="white")
    sheet.save(dst, quality=90)


def main(out, mat):
    made = k.build(plans(Path(mat)), out, "kata", ymm4="--zip" in sys.argv)
    grid(made, Path(out) / "型の一覧.jpg")
    grid(backgrounds(Path(mat)), Path(out) / "背景の見比べ.jpg")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
