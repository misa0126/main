"""白目の回のサムネ(伸びている雑学サムネのマネ。docs/zatsugaku_thumb_mane.md)。

2026年12月21日、ユーザー「白目サムネを作り直す」。今の型(重厚・光る・比べ図)は使わず、
伸びているサムネの A・B・C の型で3案を作る。目は写真ではなく自分で描く(白目の色がはっきり分かるように)。
  案1 B型 比べ: チンパンジーの目 ⇔ 人間の目を同じ大きさで並べる
  案2 A型 主役1つ: 人間の目を1つだけ大きく。文字は目に重ねず上と下に
  案3 C型 並べる: 類人猿3種と人間の目を並べ、人間だけ黄色で囲む

    PYTHONPATH=. python scripts/shirome_thumb.py <出力フォルダ>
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
TOP = "なぜ人間だけ"
MAIN = "白目が目立つ？"
GENRE = "体・健康"   # 背景の色み(thumb_rui.GENRE_BG。企画台帳No.1のジャンル)


def radial(size, c_in, c_out, cx=0.5, cy=0.5, power=1.0):
    w, h = size
    g = Image.new("RGB", (w, h))
    px = g.load()
    for y in range(h):
        for x in range(w):
            d = min(1.0, math.hypot((x / w - cx) / 0.5, (y / h - cy) / 0.5)) ** power
            px[x, y] = tuple(int(a + (b - a) * d) for a, b in zip(c_in, c_out))
    return g


def eye(width, sclera=((252, 252, 250), (200, 192, 190)), iris=((176, 112, 52), (72, 40, 18)), seed=1, look=0.0):
    """アーモンド形の目を描いて透明な画像で返す(高さは幅の半分)。look は黒目の向き(-0.25=左 〜 0.25=右)"""
    S = 3
    w, h = width * S, width * S // 2
    cy = h * 0.55
    up = [(t * w, cy - h * 0.46 * math.sin(math.pi * t) ** 0.75) for t in [i / 80 for i in range(81)]]
    lo = [(t * w, cy + h * 0.36 * math.sin(math.pi * t) ** 0.85) for t in [i / 80 for i in range(80, -1, -1)]]
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(up + lo, fill=255)
    small = (w // 6, h // 6)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.paste(radial(small, *sclera, power=1.6).resize((w, h)), (0, 0), mask)
    # 黒目(虹彩)
    r = h * 0.40
    ix, iy = w * (0.5 + look), cy - h * 0.02
    irs = radial((int(r * 2) // 4,) * 2, *iris, power=0.9).resize((int(r * 2),) * 2)
    d = ImageDraw.Draw(irs)
    rnd = random.Random(seed)
    for _ in range(140):   # 虹彩のすじ
        a = rnd.random() * math.tau
        r0, r1 = r * rnd.uniform(0.35, 0.5), r * rnd.uniform(0.75, 0.98)
        k = rnd.uniform(0.55, 1.35)
        c = tuple(max(0, min(255, int(v * k))) for v in iris[0])
        d.line((r + r0 * math.cos(a), r + r0 * math.sin(a), r + r1 * math.cos(a), r + r1 * math.sin(a)),
               fill=c, width=S * 2)
    d.ellipse((r * 0.04, r * 0.04, r * 1.96, r * 1.96), outline=(25, 14, 8), width=int(r * 0.1))
    d.ellipse((r * 0.58, r * 0.58, r * 1.42, r * 1.42), fill=(8, 6, 6))
    im = Image.new("L", irs.size, 0)
    ImageDraw.Draw(im).ellipse((0, 0, irs.width - 1, irs.height - 1), fill=255)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    layer.paste(irs, (int(ix - r), int(iy - r)), im)
    layer.putalpha(Image.composite(layer.getchannel("A"), Image.new("L", (w, h), 0), mask))
    out.alpha_composite(layer)
    # まぶたの影(上の縁を暗く)
    sh = Image.new("L", (w, h), 0)
    ImageDraw.Draw(sh).line(up, fill=200, width=int(h * 0.16))
    sh = Image.composite(sh.filter(ImageFilter.GaussianBlur(h * 0.06)), Image.new("L", (w, h), 0), mask)
    out.paste((20, 10, 8, 255), (0, 0), sh.point(lambda v: int(v * 0.75)))
    # 光の点
    d = ImageDraw.Draw(out)
    hx, hy = ix - r * 0.38, iy - r * 0.42
    d.ellipse((hx - r * 0.17, hy - r * 0.13, hx + r * 0.17, hy + r * 0.13), fill=(255, 255, 255, 235))
    d.ellipse((ix + r * 0.3, iy + r * 0.25, ix + r * 0.4, iy + r * 0.33), fill=(255, 255, 255, 150))
    # まぶたの線
    d.line(up, fill=(14, 8, 6, 255), width=int(h * 0.05), joint="curve")
    d.line(lo, fill=(40, 24, 18, 255), width=int(h * 0.022), joint="curve")
    return out.resize((width, width // 2), Image.LANCZOS)


HUMAN = dict(sclera=((252, 252, 250), (205, 196, 194)), iris=((176, 112, 52), (72, 40, 18)))
APE = {   # 類人猿の白目は茶色〜黒っぽい
    "チンパンジー": dict(sclera=((70, 46, 34), (24, 15, 11)), iris=((130, 82, 42), (60, 34, 16))),
    "ゴリラ": dict(sclera=((52, 36, 28), (18, 12, 9)), iris=((112, 70, 38), (50, 28, 14))),
    "オランウータン": dict(sclera=((80, 52, 32), (28, 17, 10)), iris=((150, 92, 44), (66, 36, 16))),
}


def glow(im, color=(255, 255, 255), radius=40, strength=1.0):
    a = im.getchannel("A")
    pad = radius * 2
    g = Image.new("L", (im.width + pad * 2, im.height + pad * 2), 0)
    g.paste(a, (pad, pad))
    g = g.filter(ImageFilter.GaussianBlur(radius)).point(lambda v: min(255, int(v * strength)))
    out = Image.new("RGBA", g.size, color + (0,))
    out.putalpha(g)
    return out, pad


def bg(c_in, c_out):
    return radial((W // 4, H // 4), c_in, c_out, power=1.3).resize((W, H), Image.BICUBIC).convert("RGBA")


def label(text, size, color="白"):
    lay = tr.text_layer(text, size, W, font=SANS)
    if color != "白":
        lay = tr.text_layer(text, size, W, emph=text, emph_color=color, font=SANS)
    return lay


def chars(parts, where, h=120):
    re_ = tr.face("reimu", "驚き", h, flip=False)
    ma = tr.face("marisa", "驚き", h, flip=False)
    if where == "上":
        parts.append(("霊夢", re_, 14, 10, ""))
        parts.append(("魔理沙", ma, W - ma.width - 14, 10, ""))
    else:
        parts.append(("霊夢", re_, 10, H - re_.height - 8, ""))
        parts.append(("魔理沙", ma, W - ma.width - 10, H - ma.height - 8, ""))


def center(parts, name, im, cy, txt=""):
    bb = im.getchannel("A").getbbox()
    im = im.crop(bb)
    parts.append((name, im, (W - im.width) // 2, int(cy - im.height / 2), txt))


def big(size, max_w, font):
    # 「立つ」の「つ」が小さいと「っ」に見えるので、ひらがなは漢字の85%にする
    return tr.text_layer(MAIN, size, max_w, emph="白目", font=font, kana_px=int(size * 0.85))


def plan1(parts, font):   # B型 比べ
    parts.append(("背景", bg(*tr.genre_bg(GENRE)), 0, 0, ""))
    center(parts, "上の文字", tr.text_layer(TOP, 92, 900, font=font), 70, TOP)
    for cx, kw, name, col in ((322, APE["チンパンジー"], "チンパンジー", "白"), (958, HUMAN, "人間", "黄")):
        e = eye(500, **kw, seed=cx)
        if name == "人間":
            g, pad = glow(e, radius=36, strength=0.9)
            parts.append(("光", g, cx - e.width // 2 - pad, 270 - e.height // 2 - pad, ""))
        parts.append((f"目_{name}", e, cx - e.width // 2, 270 - e.height // 2, ""))
        lb = label(name, 56, col)
        lb = lb.crop(lb.getchannel("A").getbbox())
        parts.append((f"名前_{name}", lb, cx - lb.width // 2, 392, name))
    vs = tr.text_layer("⇔", 90, 200, font=SANS)
    vs = vs.crop(vs.getchannel("A").getbbox())
    parts.append(("比べの記号", vs, W // 2 - vs.width // 2, 270 - vs.height // 2, ""))
    center(parts, "文字", big(200, 1240, font), 605, MAIN)


def plan2(parts, font):   # A型 主役1つ
    parts.append(("背景", bg(*tr.genre_bg(GENRE)), 0, 0, ""))
    e = eye(820, **HUMAN, seed=7)
    g, pad = glow(e, radius=60, strength=1.0)
    cy = 345
    parts.append(("光", g, (W - e.width) // 2 - pad, cy - e.height // 2 - pad, ""))
    parts.append(("目_人間", e, (W - e.width) // 2, cy - e.height // 2, ""))
    center(parts, "上の文字", tr.text_layer(TOP, 96, 900, font=font), 78, TOP)
    center(parts, "文字", big(170, 1000, font), 628, MAIN)
    chars(parts, "下", 118)


def plan3(parts, font):   # C型 並べる
    parts.append(("背景", bg(*tr.genre_bg(GENRE)), 0, 0, ""))
    center(parts, "上の文字", tr.text_layer(TOP, 84, 900, font=font), 62, TOP)
    row = [("ゴリラ", APE["ゴリラ"]), ("チンパンジー", APE["チンパンジー"]),
           ("オランウータン", APE["オランウータン"]), ("人間", HUMAN)]
    cy = 240
    for i, (name, kw) in enumerate(row):
        cx = 170 + i * 313
        e = eye(262, **kw, seed=i + 3)
        if name == "人間":
            fr = Image.new("RGBA", (300, 266), (0, 0, 0, 0))
            d = ImageDraw.Draw(fr)
            d.rounded_rectangle((4, 4, 295, 261), radius=18, outline=(255, 225, 40, 255), width=8)
            g, pad = glow(e, radius=26, strength=0.9)
            parts.append(("光", g, cx - e.width // 2 - pad, cy - e.height // 2 - pad, ""))
            parts.append(("枠", fr, cx - 150, cy - 88, ""))
        parts.append((f"目_{name}", e, cx - e.width // 2, cy - e.height // 2, ""))
        lb = label(name, 38 if name != "人間" else 50, "黄" if name == "人間" else "白")
        lb = lb.crop(lb.getchannel("A").getbbox())
        parts.append((f"名前_{name}", lb, cx - lb.width // 2, cy + 82, name))
    center(parts, "文字", big(175, 960, font), 552, MAIN)
    chars(parts, "下", 125)


PLANS = [("案1_比べ_チンパンジーと人間の目", plan1, SANS),
         ("案2_主役_人間の目を1つ大きく", plan2, ""),
         ("案3_並べ_類人猿と人間の目", plan3, SANS)]


def main(out: str) -> int:
    out_dir = Path(out)
    out_dir.mkdir(parents=True, exist_ok=True)
    made = []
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
        zp = tr.export_ymm4({}, out_dir, out_dir / "YMM4用", f"shirome{i}")
        made.append((name, jpg, zp))
        print(jpg, zp)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
