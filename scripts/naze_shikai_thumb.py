"""「なぜ死海では人がプカプカ浮くのか？」のサムネ3案(2026年12月21日)。

    PYTHONPATH=. python scripts/naze_shikai_thumb.py <出力フォルダ>
文字は企画台帳No.4のサムネ案「なぜ死海では ／ 人が沈まない？」(赤 = 沈まない)。数字と言葉は scripts/naze_shikai.txt から。
外した型: 1・2・3(前回の盲腸の回)。作った型:
  案1 型5 目盛りと境目 … 水面の線の上に「死海で浮く人」、下に「プールで沈む人」。答えの差が1秒で分かる
  案2 型9 数字が主役   … 海 約3% ⇔ 死海 約30%。いちばん驚く数字
  案3 型10 四隅のヒント … 本編の4つの不思議を四隅に
いちばんのおすすめ: 案1
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402
from thumb_kata_mihon import oval, paint  # noqa: E402

T = dict(top="なぜ死海では", main="人が沈まない？", red="沈まない")
SKIN, HAIR, LINE = (246, 200, 162), (60, 40, 34), (60, 36, 28)


def limb(w, *pts):
    """太い線でつないだ腕・足・胴"""
    def f(d, S):
        p = [(x * S, y * S) for x, y in pts]
        d.line(p, fill=255, width=int(w * S), joint="curve")
        for x, y in p:
            d.ellipse((x - w * S / 2, y - w * S / 2, x + w * S / 2, y + w * S / 2), fill=255)
    return f


def poly(*pts):
    return lambda d, S: d.polygon([(x * S, y * S) for x, y in pts], fill=255)


def floater(w):
    """あお向けで浮きながら新聞を読む人(900×400)"""
    rules = [(limb(5, (432 + i * 0, 118 + i * 24), (540, 128 + i * 24)), (120, 120, 120)) for i in range(4)]
    im = paint((900, 400), [
        (limb(50, (440, 318), (620, 300), (770, 246)), (226, 176, 138)),           # おくの足
        (oval(792, 206, 24, 46), (226, 176, 138)),
        (limb(104, (262, 262), (430, 312)), SKIN),                                  # 胴
        (limb(58, (440, 322), (640, 318), (800, 270)), SKIN),                       # 手前の足
        (oval(826, 232, 27, 50), SKIN),
        (limb(96, (420, 312), (540, 318)), (225, 70, 50)),                          # 海パン
        (oval(182, 160, 84, 88), HAIR),                                             # 頭
        (oval(200, 176, 72, 76), SKIN),
        (oval(140, 184, 17, 22), SKIN),
        (poly((410, 60), (590, 78), (572, 242), (396, 226)), (246, 242, 230)),      # 新聞
        (poly((430, 82), (570, 95), (568, 116), (428, 103)), (70, 70, 74)),
        *rules,
        (limb(40, (300, 262), (372, 268), (402, 196)), SKIN),                       # 手前の腕
        (oval(404, 186, 24, 24), SKIN),
    ], 4)
    d = ImageDraw.Draw(im)
    d.arc((194, 178, 252, 226), 15, 150, fill=(170, 60, 56, 255), width=7)
    d.rounded_rectangle((196, 144, 232, 174), 10, fill=(25, 28, 40, 255))
    d.rounded_rectangle((240, 146, 272, 176), 10, fill=(25, 28, 40, 255))
    d.line((150, 158, 270, 156), fill=(25, 28, 40, 255), width=7)
    return im.resize((w, w * 400 // 900), Image.LANCZOS)


def sinker(h):
    """沈んでいく人(420×400)"""
    im = paint((420, 400), [
        (limb(36, (180, 240), (100, 170), (70, 84)), SKIN), (limb(36, (240, 240), (320, 170), (350, 84)), SKIN),
        (oval(68, 72, 23, 23), SKIN), (oval(352, 72, 23, 23), SKIN),
        (limb(42, (192, 320), (168, 376)), SKIN), (limb(42, (228, 320), (252, 376)), SKIN),
        (limb(92, (210, 250), (210, 300)), SKIN),
        (limb(62, (192, 318), (228, 318)), (45, 120, 215)),
        (oval(210, 128, 82, 82), HAIR), (oval(210, 144, 70, 70), SKIN),
        (oval(210, 180, 17, 20), (120, 36, 40)),
    ], 6)
    d = ImageDraw.Draw(im)
    for x in (182, 238):
        d.ellipse((x - 17, 120, x + 17, 154), fill="white", outline=LINE + (255,), width=4)
        d.ellipse((x - 5, 132, x + 5, 142), fill=LINE + (255,))
    for x, y, r in ((290, 60, 15), (312, 26, 10), (128, 34, 12)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 235, 255, 150), outline=(255, 255, 255, 255), width=4)
    return im.resize((h * 420 // 400, h), Image.LANCZOS)


def water(y, sky, color):
    """y から下を、描いた水(haikei の水中に色をのせる)にした背景"""
    sea = Image.blend(haikei("水中", seed=3).convert("RGB").resize((k.W, k.H)), Image.new("RGB", (k.W, k.H), color), 0.42)
    out = sky.convert("RGB").copy()
    out.paste(sea.crop((0, 0, k.W, k.H - y)), (0, y))
    return out.convert("RGBA")


def dip(im, at, color, alpha=165):
    """at(0〜1)より下を、水につかった色にする"""
    y = int(im.height * at)
    veil = Image.new("RGBA", im.size, (0, 0, 0, 0))
    veil.paste(color + (alpha,), (0, y, im.width, im.height))
    out = Image.alpha_composite(im, veil)
    out.putalpha(im.getchannel("A"))
    return out


def plans():
    LY = 300
    man1 = dip(floater(560), 0.80, (10, 90, 170))
    a1 = k.scale_line(water(LY, haikei("風景", "昼", 2).resize((k.W, k.H)), (0, 120, 190)),
                      [(212, "浮く"), (404, "沈む")], LY,
                      [(man1, "死海", 500, 226, True), (sinker(200), "", 640, 416, False)],
                      top=T["top"], main=T["main"], red=T["red"], font=k.SANS, line_color=(0, 150, 230))
    k.put(a1, "名前_プール", k.text("プール", 56), 850, 404, "プール")
    a2 = k.big_number(haikei("しぶき", "青", 8), [("海の塩分", "白"), ("死海の塩分", "白")], "3%⇔30%", red="30%",
                      top=T["top"], main=T["main"], main_red=T["red"])
    k.chars(a2, avoid=("右上",))          # 右上だと「死海の塩分」に触れる
    a3 = k.four_hints(water(300, haikei("風景", "夕焼け", 5).resize((k.W, k.H)), (70, 40, 90)),
                      ["真水が注ぐのに塩辛い", "魚がいない", "湖が縮んでいる", "でも、おぼれる"],
                      art=(dip(floater(640), 0.80, (60, 50, 110)), 600, 214), top=T["top"], main=T["main"], red=T["red"])
    return [("案1_浮く沈む_型5目盛りと境目", a1), ("案2_塩分の数字_型9数字が主役", a2), ("案3_4つの不思議_型10四隅のヒント", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "shikai")
