"""チャンネルのアイコン(深い青緑・白い明朝・オレンジの輪と玉)に合わせたサムネの部品。
ユーザーの希望(2026年12月23日、アイコンとサムネが合っていないと言って「逆　サムネを合わせにいってほしい」)。
字は源ノ明朝の極太、太い黒ふちは付けない。色は 青緑・白・オレンジ の3色だけ。型(thumb_kata)はそのまま使う。
実例: scripts/naze_osu_2_thumb.py"""
from __future__ import annotations

import math

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import thumb_kata as k, thumb_rui as tr
from .thumb_haikei import egaku

TEAL, DEEP, CREAM, ORANGE = "#114E5C", "#0A333E", "#F5F0E6", "#E8853A"
W, H = k.W, k.H


def bg(base=TEAL, body="", seed=2):
    """1色に、ごく弱い紙のざらつき。body に話に合わせた薄い線画(SVG)を足す"""
    return egaku(f'<rect width="1280" height="720" fill="{base}"/>{body}', seed, wash=0.10, grain=5, dark=0.22, blur=0.5)


def text(t, size, color=CREAM, hot="", hot_color=ORANGE, edge=DEEP, kana=0.86, max_w=W - 60):
    """明朝の文字。hot の言葉だけ hot_color。ふちは背景となじむ色で細く、うしろに弱い影"""
    f = {True: ImageFont.truetype(str(tr.font_path()), int(size * kana)), False: ImageFont.truetype(str(tr.font_path()), size)}
    at = t.find(hot) if hot else -1
    x, base, m = size // 3, int(size * 1.25), size // 3
    runs = []
    for i, c in enumerate(t):
        ft = f["ぁ" <= c <= "ゖ"]
        runs.append((x, c, ft, hot_color if at <= i < at + len(hot) and at >= 0 else color))
        x += ft.getlength(c)
    size_ = (int(x + m), int(size * 1.7))
    out, sh = Image.new("RGBA", size_, (0, 0, 0, 0)), Image.new("RGBA", size_, (0, 0, 0, 0))
    fat = max(1, round(size * 0.012))                       # 字と同じ色で少し太らせる
    w = max(3, round(size * 0.05))
    d, ds = ImageDraw.Draw(out), ImageDraw.Draw(sh)
    for x0, c, ft, _ in runs:
        ds.text((x0, base), c, font=ft, fill=edge, stroke_width=w + 2, stroke_fill=edge, anchor="ls")
        d.text((x0, base), c, font=ft, fill=edge, stroke_width=w, stroke_fill=edge, anchor="ls")
    for x0, c, ft, col in runs:
        d.text((x0, base), c, font=ft, fill=col, stroke_width=fat, stroke_fill=col, anchor="ls")
    sh = sh.filter(ImageFilter.GaussianBlur(size * 0.05))
    sh.alpha_composite(out)
    im = sh.crop(sh.getchannel("A").getbbox())
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    return im


def ring(rx, ry, tilt=-14, width=11, color=ORANGE, ball=22, ball_at=-38, edge=""):
    """アイコンの輪と玉。edge に色を書くと細いふちが付く(絵の前を通るとき)。(うしろ半分, 前半分, 真ん中からのずれ) を同じ大きさの画像で返す"""
    S, m = 2, ball + width + 6
    half = int(max(rx, ry) + m)
    out = []
    a = math.radians(tilt)
    pt = lambda t: ((half + rx * math.cos(t) * math.cos(a) - ry * math.sin(t) * math.sin(a)) * S,
                    (half + rx * math.cos(t) * math.sin(a) + ry * math.sin(t) * math.cos(a)) * S)
    for t0, t1 in ((180, 360), (0, 180)):
        im = Image.new("RGBA", (half * 2 * S,) * 2, (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        ps = [pt(math.radians(t0 + (t1 - t0) * i / 160)) for i in range(161)]
        if edge:
            d.line(ps, fill=edge, width=(width + 10) * S, joint="curve")
        d.line(ps, fill=color, width=width * S, joint="curve")
        if t0 <= ball_at % 360 <= t1:
            x, y = pt(math.radians(ball_at))
            if edge:
                q = (ball + 5) * S
                d.ellipse((x - q, y - q, x + q, y + q), fill=edge)
            d.ellipse((x - ball * S, y - ball * S, x + ball * S, y + ball * S), fill=color)
        out.append(im.resize((half * 2,) * 2, Image.LANCZOS))
    return out[0], out[1], half


def disc(d, fill, line=None, lw=7):
    S = 3
    im = Image.new("RGBA", (d * S,) * 2, (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse((2, 2, d * S - 3, d * S - 3), fill=fill, outline=line, width=lw * S)
    return im.resize((d, d), Image.LANCZOS)


def flat(im, color):
    """1色のシルエットにする"""
    out = Image.new("RGBA", im.size, color)
    out.putalpha(im.getchannel("A"))
    return out
