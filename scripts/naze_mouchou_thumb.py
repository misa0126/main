"""盲腸(虫垂)の回のサムネ(伸びている雑学サムネの型。docs/zatsugaku_thumb_mane.md)。

企画台帳(2026年12月版)No.3 のサムネ案「いらないはずの ／ 盲腸の正体」(赤: 盲腸)をそのまま使う。
大腸・盲腸・虫垂は写真ではなく自分で描く(虫垂の形がはっきり分かるように)。
  案1 A型 主役1つ: 大腸を描いて、盲腸と虫垂だけ光らせる。文字は上と下
  案2 B型 比べ: 同じ虫垂を2つ並べ、左「いらない？」⇔ 右「菌の避難所」(右だけ光らせ、中に菌の玉)
  案3 C型 並べる: 虫垂を持つ動物(サル・ウサギ・カンガルー・ウォンバット・人間)を並べ、人間を黄色の枠で囲む

    PYTHONPATH=. python scripts/naze_mouchou_thumb.py <出力フォルダ> <動物のアイコンのフォルダ>
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from material_collector import thumb_rui as tr

W, H = tr.W, tr.H
SANS = str(Path(tr.__file__).parent / "zukai_assets" / "NotoSansJP-Black.ttf")
TOP = "いらないはずの"
MAIN = "盲腸の正体"
ICONS = Path(".")

PINK = (226, 128, 120)
PINK_D = (120, 46, 44)
YEL = (255, 214, 60)


def radial(size, c_in, c_out, power=1.0):
    w, h = size
    g = Image.new("RGB", (w, h))
    px = g.load()
    for y in range(h):
        for x in range(w):
            d = min(1.0, math.hypot((x / w - 0.5) / 0.5, (y / h - 0.5) / 0.5)) ** power
            px[x, y] = tuple(int(a + (b - a) * d) for a, b in zip(c_in, c_out))
    return g


def bg(c_in, c_out):
    return radial((W // 4, H // 4), c_in, c_out, power=1.3).resize((W, H), Image.BICUBIC).convert("RGBA")


def glow(im, color=(255, 255, 255), radius=40, strength=1.0):
    a = im.getchannel("A")
    pad = radius * 2
    g = Image.new("L", (im.width + pad * 2, im.height + pad * 2), 0)
    g.paste(a, (pad, pad))
    g = g.filter(ImageFilter.GaussianBlur(radius)).point(lambda v: min(255, int(v * strength)))
    out = Image.new("RGBA", g.size, color + (0,))
    out.putalpha(g)
    return out, pad


def tube(d, pts, width, fill, edge, bumps=True):
    """太い管(ふち付き)を折れ線で描く。bumps で大腸のふくらみ(ひだ)"""
    for col, wd in ((edge, width + width // 6), (fill, width)):
        d.line(pts, fill=col, width=wd, joint="curve")
        for p in pts:
            r = wd / 2
            d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col)
    if bumps:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(1, int(math.hypot(x1 - x0, y1 - y0) / (width * 0.7)))
            for i in range(1, n):
                t = i / n
                x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                nx, ny = -(y1 - y0), (x1 - x0)
                L = math.hypot(nx, ny) or 1
                nx, ny = nx / L * width * 0.42, ny / L * width * 0.42
                d.line((x - nx, y - ny, x + nx, y + ny), fill=edge, width=max(2, width // 14))


def smooth(pts, n=12):
    """折れ線をなめらかに(Catmull-Rom)"""
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in range(2)))
    out.append(pts[-1])
    return out


def appendix_pts(x, y, s):
    """盲腸の下から垂れる虫垂(くるっと曲がった細い管)の点"""
    return smooth([(x, y), (x - 0.05 * s, y + 0.18 * s), (x - 0.02 * s, y + 0.36 * s),
                   (x + 0.12 * s, y + 0.44 * s), (x + 0.22 * s, y + 0.38 * s)], 10)


def colon(size):
    """大腸の全体。盲腸と虫垂は別の画像で返す(光らせるため)"""
    S = 3
    w = h = size * S
    body = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(body)
    tw = int(w * 0.13)
    path = smooth([(0.24 * w, 0.66 * h), (0.22 * w, 0.40 * h), (0.24 * w, 0.20 * h), (0.40 * w, 0.17 * h),
                   (0.60 * w, 0.17 * h), (0.76 * w, 0.20 * h), (0.79 * w, 0.42 * h), (0.76 * w, 0.66 * h),
                   (0.68 * w, 0.76 * h), (0.58 * w, 0.80 * h)], 10)
    tube(d, path, tw, PINK, PINK_D)
    # 盲腸(右下のふくろ)と虫垂
    hot = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(hot)
    cx, cy = 0.245 * w, 0.71 * h
    r = tw * 0.62
    d2.ellipse((cx - r - tw // 12, cy - r - tw // 12, cx + r + tw // 12, cy + r + tw // 12), fill=PINK_D)
    d2.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(240, 170, 110))
    ap = appendix_pts(cx - r * 0.1, cy + r * 0.75, w * 0.42)
    tube(d2, ap, int(tw * 0.34), YEL, (150, 100, 10), bumps=False)
    k = (size, size)
    return body.resize(k, Image.LANCZOS), hot.resize(k, Image.LANCZOS)


def appendix_only(size, inner_bugs=False, seed=1):
    """盲腸の下の部分+虫垂だけを大きく描く"""
    S = 3
    w, h = size * S, int(size * 1.2) * S
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    tw = int(w * 0.42)
    cx, cy = 0.42 * w, 0.24 * h
    d.ellipse((cx - tw * 0.62, cy - tw * 0.62, cx + tw * 0.62, cy + tw * 0.62), fill=PINK_D)
    d.ellipse((cx - tw * 0.55, cy - tw * 0.55, cx + tw * 0.55, cy + tw * 0.55), fill=PINK)
    ap = appendix_pts(cx - tw * 0.05, cy + tw * 0.45, w * 1.15)
    tube(d, ap, int(tw * 0.40), YEL if inner_bugs else (230, 200, 170), (150, 100, 10) if inner_bugs else PINK_D, bumps=False)
    if inner_bugs:   # 虫垂の中に、水色の菌の玉
        rnd = random.Random(seed)
        for i in range(0, len(ap) - 2, 3):
            x, y = ap[i]
            rr = tw * 0.07
            x += rnd.uniform(-tw * 0.05, tw * 0.05)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(120, 240, 255), outline=(20, 90, 110), width=6)
    return im.resize((size, int(size * 1.2)), Image.LANCZOS)


def label(text, size, color="白"):
    if color == "白":
        lay = tr.text_layer(text, size, W, font=SANS)
    else:
        lay = tr.text_layer(text, size, W, emph=text, emph_color=color, font=SANS)
    return lay.crop(lay.getchannel("A").getbbox())


def center(parts, name, im, cy, txt="", cx=W // 2):
    bb = im.getchannel("A").getbbox()
    im = im.crop(bb)
    parts.append((name, im, int(cx - im.width / 2), int(cy - im.height / 2), txt))


def big(size, max_w, font):
    return tr.text_layer(MAIN, size, max_w, emph="盲腸", font=font, kana_px=int(size * 0.85))


def chars(parts, h=120):
    re_ = tr.face("reimu", "驚き", h, flip=False)
    ma = tr.face("marisa", "驚き", h, flip=False)
    parts.append(("霊夢", re_, 10, H - re_.height - 8, ""))
    parts.append(("魔理沙", ma, W - ma.width - 10, H - ma.height - 8, ""))


def white_icon(path, h):
    im = Image.open(path).convert("RGBA")
    a = im.getchannel("A").point(lambda v: 255 if v > 60 else 0)
    im = Image.new("RGBA", im.size, (255, 255, 255, 0))
    im.putalpha(a)
    im = im.crop(a.getbbox())
    k = h / im.height
    return im.resize((max(1, int(im.width * k)), h), Image.LANCZOS)


def human(h):
    S = 3
    w = int(h * 0.55) * S
    hh = h * S
    im = Image.new("RGBA", (w, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = hh * 0.12
    d.ellipse((w / 2 - r, 0, w / 2 + r, 2 * r), fill="white")
    d.rounded_rectangle((w * 0.22, 2.3 * r, w * 0.78, hh * 0.62), radius=int(r * 0.8), fill="white")
    d.rounded_rectangle((w * 0.26, hh * 0.55, w * 0.47, hh), radius=int(r * 0.4), fill="white")
    d.rounded_rectangle((w * 0.53, hh * 0.55, w * 0.74, hh), radius=int(r * 0.4), fill="white")
    d.rounded_rectangle((w * 0.04, 2.5 * r, w * 0.2, hh * 0.58), radius=int(r * 0.4), fill="white")
    d.rounded_rectangle((w * 0.8, 2.5 * r, w * 0.96, hh * 0.58), radius=int(r * 0.4), fill="white")
    return im.resize((w // S, h), Image.LANCZOS)


def plan1(parts, font):   # A型 主役1つ
    parts.append(("背景", bg((40, 22, 26), (4, 2, 3)), 0, 0, ""))
    body, hot = colon(420)
    x, y = (W - body.width) // 2 + 30, 118
    parts.append(("大腸", body, x, y, ""))
    g, pad = glow(hot, color=(255, 230, 120), radius=34, strength=1.3)
    parts.append(("光", g, x - pad, y - pad, ""))
    parts.append(("盲腸と虫垂", hot, x, y, ""))
    lb = label("虫垂", 54, "黄")
    parts.append(("名前_虫垂", lb, x - lb.width + int(420 * 0.12), y + int(420 * 0.66), "虫垂"))
    lb2 = label("大腸", 46)
    parts.append(("名前_大腸", lb2, x + int(420 * 0.5) - lb2.width // 2, y + int(420 * 0.40), "大腸"))
    center(parts, "上の文字", tr.text_layer(TOP, 92, 900, font=font), 70, TOP)
    center(parts, "文字", big(190, 980, font), 628, MAIN)
    chars(parts, 118)


def plan2(parts, font):   # B型 比べ
    parts.append(("背景", bg((30, 30, 38), (4, 4, 6)), 0, 0, ""))
    center(parts, "上の文字", tr.text_layer(TOP, 90, 900, font=font), 66, TOP)
    cy = 255
    for cx, bugs, name, col in ((330, False, "いらない？", "白"), (950, True, "菌の避難所", "黄")):
        a = appendix_only(205, inner_bugs=bugs, seed=cx)
        a = a.crop(a.getchannel("A").getbbox())
        ax, ay = cx - a.width // 2, cy - a.height // 2 - 20
        if bugs:
            g, pad = glow(a, color=(255, 230, 120), radius=36, strength=1.1)
            parts.append(("光", g, ax - pad, ay - pad, ""))
        parts.append((f"虫垂_{name}", a, ax, ay, ""))
        lb = label(name, 60, col)
        parts.append((f"名前_{name}", lb, cx - lb.width // 2, ay + a.height + 14, name))
    vs = label("⇔", 100)
    parts.append(("比べの記号", vs, W // 2 - vs.width // 2, cy - vs.height // 2, ""))
    center(parts, "文字", big(200, 1240, font), 615, MAIN)


def plan3(parts, font):   # C型 並べる
    parts.append(("背景", bg((22, 30, 52), (4, 6, 12)), 0, 0, ""))
    center(parts, "上の文字", tr.text_layer(TOP, 84, 900, font=font), 58, TOP)
    cap = label("どれも虫垂あり・別々に32回", 50, "黄")
    parts.append(("ヒント", cap, (W - cap.width) // 2, 118, "どれも虫垂あり・別々に32回"))
    row = [("サル", "048_*.png"), ("ウサギ", "026_*.png"), ("カンガルー", "027_*.png"),
           ("ウォンバット", "030_*.png"), ("人間", None)]
    base = 380
    for i, (name, pat) in enumerate(row):
        cx = 150 + i * 245
        ic = human(200) if pat is None else white_icon(next(ICONS.glob(pat)), 170 if name != "ウォンバット" else 120)
        if pat is not None and ic.width > 210:
            k = 210 / ic.width
            ic = ic.resize((210, int(ic.height * k)), Image.LANCZOS)
        if name == "人間":
            fr = Image.new("RGBA", (220, 300), (0, 0, 0, 0))
            ImageDraw.Draw(fr).rounded_rectangle((4, 4, 215, 295), radius=18, outline=(255, 225, 40, 255), width=8)
            parts.append(("枠", fr, cx - 110, base - 236, ""))
        parts.append((f"絵_{name}", ic, cx - ic.width // 2, base - ic.height - 10, ""))
        lb = label(name, 40 if name != "人間" else 50, "黄" if name == "人間" else "白")
        parts.append((f"名前_{name}", lb, cx - lb.width // 2, base + 8, name))
    center(parts, "文字", big(175, 960, font), 590, MAIN)
    chars(parts, 112)


PLANS = [("案1_主役_大腸と光る虫垂", plan1, SANS),
         ("案2_比べ_いらない⇔菌の避難所", plan2, ""),
         ("案3_並べ_虫垂を持つ動物", plan3, SANS)]


def main(out: str, icons: str) -> int:
    global ICONS
    ICONS = Path(icons)
    out_dir = Path(out)
    out_dir.mkdir(parents=True, exist_ok=True)
    for i, (name, fn, font) in enumerate(PLANS, 1):
        def render(plan, base_dir, parts=None, fn=fn, font=font):
            ps = [] if parts is None else parts
            fn(ps, font)
            img = Image.new("RGBA", (W, H))
            for _, im, x, y, _t in ps:
                tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                tmp.paste(im, (x, y))
                img.alpha_composite(tmp)
            return img.convert("RGB")
        tr.render = render
        jpg = out_dir / f"{name}.jpg"
        render({}, out_dir).save(jpg, quality=93)
        zp = tr.export_ymm4({}, out_dir, out_dir / "YMM4用", f"mouchou{i}")
        print(jpg, zp)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
