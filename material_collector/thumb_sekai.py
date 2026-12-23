"""伸びているゆっくり解説のサムネの字(縦長の極太明朝・白に黒ふち・赤い1語だけ特大)と、白く光る絵。
ユーザーの希望(2026年12月23日「フォントとかニュアンスを合わせるってこと　伸びてるゆっくり解説を真似して」)。
チャンネルのアイコンの字も明朝なので、字のふんいきがそろう。型は thumb_kata のまま。実例: scripts/naze_osu_2_thumb.py"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import thumb_kata as k, thumb_rui as tr

COL = {"白": ((255, 255, 255), (222, 224, 230)), "赤": ((255, 46, 34), (196, 4, 14)), "黄": ((255, 236, 60), (250, 190, 10)),
       "水色": ((150, 240, 255), (50, 190, 235)), "桃": ((255, 150, 150), (240, 80, 90))}


def text(segs, tall=1.1, edge=0.085, max_w=k.W - 40):
    """大小をまぜた1行。segs=[(文字, 大きさ, 色)]。下の線をそろえ、縦に tall 倍のばす"""
    big = max(s for _, s, _ in segs)
    m, S = int(big * 0.4), 1
    fs = {s: ImageFont.truetype(str(tr.font_path()), s) for _, s, _ in segs}
    x, base, runs = m, int(m + big), []
    for t, s, c in segs:
        for ch in t:
            f = fs[s]
            w = f.getlength(ch) * (0.84 if ch in "？！" else 0.95)
            runs.append((x - (s * 0.06 if ch in "？！" else 0), ch, f, s, c))
            x += w
    size = (int(x + m), int(big * 1.25 + m * 2))
    ol, out = Image.new("L", size, 0), Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ol)
    w = max(5, int(big * edge))
    for x0, ch, f, s, _ in runs:
        d.text((x0, base), ch, font=f, fill=255, anchor="ls", stroke_width=max(5, int(w * max(0.6, s / big))), stroke_fill=255)
    sh = ol.filter(ImageFilter.GaussianBlur(w * 1.3)).point(lambda v: min(255, int(v * 1.7)))
    out.paste((0, 0, 0, 255), (0, 0), sh)
    out.paste((0, 0, 0, 255), (0, 0), ol)
    for x0, ch, f, s, c in runs:
        mask = Image.new("L", size, 0)
        ImageDraw.Draw(mask).text((x0, base), ch, font=f, fill=255, anchor="ls", stroke_width=max(1, round(s * 0.014)), stroke_fill=255)
        t = np.clip((np.arange(size[1]) - (base - s * 0.88)) / (s * 0.95), 0, 1)[:, None]
        g = np.array(COL[c][0]) + (np.array(COL[c][1]) - np.array(COL[c][0])) * t
        out.paste(Image.fromarray(np.repeat(g[:, None], size[0], 1).astype(np.uint8)), (0, 0), mask)
    out = out.crop(out.getchannel("A").getbbox())
    q = min(1, max_w / out.width)
    return out.resize((int(out.width * q), int(out.height * q * tall)), Image.LANCZOS)


def white(im, lo=0.16, hi=1.0, gamma=0.55):
    """色の付いた絵を、白い絵(形の線だけ濃い灰色)にする"""
    a = np.asarray(im.convert("RGBA"), np.float32)
    g = a[..., :3] @ np.array([.34, .5, .16], np.float32) / 255
    s = g[a[..., 3] > 200]
    p, q = np.percentile(s, (1, 55))
    if q - p < .08:              # ほぼ1色の絵は、全体を白に
        p = q - .4
    v = (lo + (hi - lo) * np.clip((g - p) / max(.01, q - p), 0, 1) ** gamma) * 255
    return Image.fromarray(np.dstack([v, v, v, a[..., 3]]).clip(0, 255).astype(np.uint8), "RGBA")


def lit(parts, name, im, cx, cy, color=(255, 255, 255), radius=26, strength=1.5, edge=6):
    """黒い線・白いふち・ぼんやりした光を付けて置く"""
    im = k.outlined(k.outlined(im, 2, (0, 0, 0)), edge)
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    k.glow(parts, im, x, y, color, radius, strength)
    parts.append((name, im, x, y, ""))
