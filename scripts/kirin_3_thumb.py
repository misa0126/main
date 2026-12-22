"""キリンの首の回(企画台帳 2026年12月版 No.2)のサムネの3回目。文字は台帳の「サムネ案」のまま(首の骨は ／ 人間と同じ7個、赤: 7個)。
記録のいちばん新しい回(死海)の型4・6・8を外し、「同じ7個」がいちばん伝わる3つを選んだ。
  案1 型1 比べ: キリン ＝ 人間(台帳の比べ図の案) ← いちばんのおすすめ
  案2 型3 並べる: 人間・ネズミ・クジラ・キリン、みんな7個
  案3 型5 目盛りと境目: 長い7個と短い7個を、骨だけで上下に

    PYTHONPATH=. python scripts/kirin_3_thumb.py <出力フォルダ>
人は顔を描かず、つるっとした形だけにする。ネズミとクジラは平らなアイコン(Fluent Emoji Flat。scripts/nezumi_icon.png・kujira_icon.png)。
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
import kirin_thumb as kt  # noqa: E402
from kirin_2_thumb import T, giraffe, sized  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402

HERE = Path(__file__).parent


def bone(L, width):
    """短い骨も同じ形で描く"""
    b = kt.bone(max(L, int(width * 1.3)), width, "")
    return b.resize((b.width, L), Image.LANCZOS)


def human(h, bones=7):
    """顔のない人の胸から上。首に骨7個"""
    im = Image.new("RGBA", (1000, 1000), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    d.ellipse((300, 10, 700, 400), fill=255)                                   # 頭
    d.polygon([(302, 220), (698, 220), (640, 430), (560, 500), (440, 500), (360, 430)], fill=255)   # あご
    for x in (268, 672):
        d.ellipse((x, 215, x + 60, 335), fill=255)                             # 耳
    d.rectangle((385, 420, 615, 830), fill=255)
    d.polygon([(385, 690), (615, 690), (850, 790), (930, 1000), (70, 1000), (150, 790)], fill=255)   # なで肩
    m = m.filter(ImageFilter.GaussianBlur(22)).point(lambda v: max(0, min(255, (v - 118) * 12)))   # つなぎ目を丸くする
    g = Image.new("RGBA", (1, 1000))
    for y in range(1000):
        t = y / 999
        g.putpixel((0, y), (int(120 - 60 * t), int(190 - 70 * t), int(240 - 40 * t), 255))
    im.paste(g.resize(im.size), (0, 0), m)
    L = 48
    for i in range(bones):
        b = bone(L, 104)
        im.alpha_composite(b, (500 - b.width // 2, 452 + i * (L + 7)))
    return sized(im.crop(im.getchannel("A").getbbox()), h)


def icon(name, h):
    im = Image.open(HERE / f"{name}_icon.png").convert("RGBA")
    return sized(im.crop(im.getchannel("A").getbbox()), h)


def spine(length, width, n=7, gap=5):
    """横に並べた首の骨 n 個。長さだけ変えて、1個1個の形は同じ"""
    L = (length - gap * (n - 1)) // n
    parts = [bone(L, width).rotate(90, expand=True) for _ in range(n)]
    out = Image.new("RGBA", (length + 20, max(p.height for p in parts)), (0, 0, 0, 0))
    for i, b in enumerate(parts):
        out.alpha_composite(b, (i * (L + gap), 0))
    return k.outlined(out.crop(out.getchannel("A").getbbox()), 4, (0, 0, 0))


def with_bones(im, w=270, h=218):
    """絵の下に、骨7個を1列"""
    out = Image.new("RGBA", (w, h + 48), (0, 0, 0, 0))
    out.alpha_composite(im, ((w - im.width) // 2, h - im.height))
    s = spine(236, 24, gap=5)
    out.alpha_composite(s, ((w - s.width) // 2, h + 10))
    return out


def plans():
    a1 = k.versus(haikei("風景", "夕焼け", 5), (sized(giraffe(2.7, 7, num=False), 352), "キリン"), (human(320), "人間"), sign="＝", **T, art_y=270)
    a2 = k.lineup(haikei("斑点紙", "青緑", 8),
                  [(with_bones(human(195)), "人間"), (with_bones(icon("nezumi", 185)), "ネズミ"),
                   (with_bones(icon("kujira", 185)), "クジラ"), (with_bones(sized(giraffe(2.3), 208)), "キリン")], 3, **T, art_y=268)
    a3 = k.bg_layers(haikei("もや", "紫", 3))
    ln = Image.new("RGBA", (k.W, 16), (255, 255, 255, 255))
    ImageDraw.Draw(ln).rectangle((0, 3, k.W, 12), fill=k.RED + (255,))
    a3.append(("境目の線", ln, 0, 316, ""))
    k.named(a3, sized(giraffe(2.3), 200), "", 112, 200)
    long, short = spine(770, 58, gap=8), spine(230, 46, gap=6)
    k.named(a3, long, "キリン", 215 + long.width / 2, 234, 60, answer=True, side=True)
    k.named(a3, human(152), "", 112, 416)
    k.named(a3, short, "人間", 215 + short.width / 2, 420, 60, side=True)
    k.headline(a3, **T, font=k.MINCHO)
    k.chars(a3, "右上", 146)
    return [("案1_型1_キリン＝人間", k.corners(a1)), ("案2_型3_みんな7個", k.corners(a2)), ("案3_型5_長い7個と短い7個", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "kirin3_")
