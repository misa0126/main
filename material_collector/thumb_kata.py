"""テーマ回のサムネの型4〜10と、背景の種類(型1〜3は scripts/shirome_thumb.py などの1本ごとのスクリプトで描く)。

ユーザーの希望(2026年12月21日「サムネの型3つだけだと同じサムネならんでしまうから10個くらい型ほしい」
「毎回黒背景に文字、イラストだと…なにかいい案ありませんか」)。型の説明と選び方は docs/thumb_kata.md。

  型4 photo_arrow  写真1枚+矢印+数字1つ
  型5 scale_line   目盛り+境目の線
  型6 maru_batsu   ○×の比べ
  型7 before_after 昔→今(写真を左右に割る)
  型8 only_here    地図でここだけ光る(上に帯)
  型9 big_number   数字が主役
  型10 four_hints  主役の四隅にヒントの言葉

どれも、重ねる物のリスト [(名前, 画像, x, y, 文字)] を返す。build() に渡すと JPG・YMM4用のZIP・一覧ができる。
使い方の実例: scripts/thumb_kata_mihon.py
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from . import thumb_rui as tr

W, H = tr.W, tr.H
SANS = str(Path(__file__).parent / "zukai_assets" / "NotoSansJP-Black.ttf")
MINCHO = ""          # thumb_rui の源ノ明朝の極太
YELLOW = (255, 225, 40)
RED = (225, 25, 30)


# ---------- 部品 ----------
def gradient(top, bottom) -> Image.Image:
    g = Image.new("RGB", (1, H))
    for y in range(H):
        t = y / (H - 1)
        g.putpixel((0, y), tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)))
    return g.resize((W, H)).convert("RGBA")


# 絵に描いた主役を置くときの、黒ではない背景(上の色, 下の色)
PLAIN_BG = {
    "空": ((40, 130, 225), (170, 220, 250)),
    "夕焼け": ((70, 40, 110), (245, 130, 60)),
    "海": ((0, 130, 170), (0, 40, 85)),
    "草原": ((95, 170, 75), (25, 85, 45)),
    "黄": ((255, 214, 60), (245, 160, 20)),
    "赤": ((200, 40, 40), (105, 10, 20)),
    "紙": ((244, 232, 205), (214, 190, 146)),
}


def plain_bg(kind: str) -> Image.Image:
    return gradient(*PLAIN_BG[kind])


def cover(photo, size=(W, H), cx=0.5, cy=0.5, zoom=1.0) -> Image.Image:
    """写真を size いっぱいに切り取る。cx,cy は写真のどこを真ん中にするか(0〜1)"""
    im = Image.open(photo).convert("RGB") if not isinstance(photo, Image.Image) else photo.convert("RGB")
    s = max(size[0] / im.width, size[1] / im.height) * zoom
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(0, int(im.width * cx - size[0] / 2)), im.width - size[0])
    y = min(max(0, int(im.height * cy - size[1] / 2)), im.height - size[1])
    return im.crop((x, y, x + size[0], y + size[1])).convert("RGBA")


def tone(im, bright=1.0, color=1.15, contrast=1.08) -> Image.Image:
    out = im.convert("RGB")
    for e, v in ((ImageEnhance.Color, color), (ImageEnhance.Contrast, contrast), (ImageEnhance.Brightness, bright)):
        out = e(out).enhance(v)
    return out.convert("RGBA")


def shade(top=0, bottom=0, reach=0.42) -> Image.Image:
    """文字を置く上・下だけ暗くする幕(0〜255)"""
    a = Image.new("L", (1, H), 0)
    for y in range(H):
        t = y / H
        a.putpixel((0, y), int(max(top * max(0, 1 - t / reach), bottom * max(0, 1 - (1 - t) / reach))))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.putalpha(a.resize((W, H)))
    return out


def text(t, size, max_w=W - 50, red="", color="赤", font=SANS, kana=0.85, stroke=0.09) -> Image.Image:
    lay = tr.text_layer(t, size, max_w, emph=red, emph_color=color, font=font, digit=1.0, kana_px=int(size * kana),
                        stroke_ratio=stroke)
    return lay.crop(lay.getchannel("A").getbbox())


def put(parts, name, im, cx, cy, txt="") -> tuple:
    """真ん中を cx,cy にして置く。画面からはみ出す分は内側へ寄せる"""
    x = min(max(6, int(cx - im.width / 2)), max(6, W - im.width - 6))
    y = min(max(4, int(cy - im.height / 2)), max(4, H - im.height - 4))
    parts.append((name, im, x, y, txt))
    return x, y, x + im.width, y + im.height


def glow(parts, im, x, y, color=(255, 255, 255), radius=30, strength=1.0):
    pad = radius * 2
    a = Image.new("L", (im.width + pad * 2, im.height + pad * 2), 0)
    a.paste(im.getchannel("A"), (pad, pad))
    a = a.filter(ImageFilter.GaussianBlur(radius)).point(lambda v: min(255, int(v * strength)))
    g = Image.new("RGBA", a.size, color + (0,))
    g.putalpha(a)
    parts.append(("光", g, x - pad, y - pad, ""))


def outlined(im, r=6, color=(255, 255, 255)) -> Image.Image:
    a = Image.new("L", (im.width + r * 4, im.height + r * 4), 0)
    a.paste(im.getchannel("A"), (r * 2, r * 2))
    a = a.filter(ImageFilter.MaxFilter(r * 2 + 1)).filter(ImageFilter.GaussianBlur(1))
    out = Image.new("RGBA", a.size, color + (0,))
    out.putalpha(a)
    out.alpha_composite(im, (r * 2, r * 2))
    return out


def arrow(p0, p1, color=RED, width=26, both=False) -> tuple[Image.Image, int, int]:
    """p0→p1 の太い矢印(白いふち)。(画像, x, y) を返す"""
    S, m = 2, int(width * 2.2)
    x0, y0 = min(p0[0], p1[0]) - m, min(p0[1], p1[1]) - m
    w, h = abs(p0[0] - p1[0]) + m * 2, abs(p0[1] - p1[1]) + m * 2
    im = Image.new("RGBA", (int(w * S), int(h * S)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    a, b = [((p[0] - x0) * S, (p[1] - y0) * S) for p in (p0, p1)]
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    n = (-u[1], u[0])
    hw, hl, sw = width * 1.25 * S, width * 1.7 * S, width * 0.5 * S
    at = lambda s, t: (a[0] + u[0] * s + n[0] * t, a[1] + u[1] * s + n[1] * t)
    start = hl if both else 0
    poly = ([at(0, 0), at(hl, hw), at(hl, sw)] if both else [at(0, sw)]) + \
        [at(L - hl, sw), at(L - hl, hw), at(L, 0), at(L - hl, -hw), at(L - hl, -sw)] + \
        ([at(hl, -sw), at(hl, -hw)] if both else [at(start, -sw)])
    d.line(poly + poly[:2], fill=(255, 255, 255, 255), width=int(width * 0.5 * S), joint="curve")
    d.polygon(poly, fill=color + (255,))
    return im.resize((int(w), int(h)), Image.LANCZOS), int(x0), int(y0)


def mark(kind, size, width=0) -> Image.Image:
    """○(赤) か ×(青)。白いふち付き"""
    S = 2
    s, wd = size * S, (width or size // 7) * S
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for extra, col in ((wd // 3, (255, 255, 255, 255)), (0, (RED if kind == "○" else (40, 90, 235)) + (255,))):
        if kind == "○":
            m = wd // 3 - extra + 2
            d.ellipse((m, m, s - m, s - m), outline=col, width=wd + extra * 2)
        else:
            m, w2 = wd, wd + extra * 2
            for p in (((m, m), (s - m, s - m)), ((s - m, m), (m, s - m))):
                d.line(p, fill=col, width=w2)
    return im.resize((size, size), Image.LANCZOS)


def band(t, height, color=RED, red="", size=0) -> Image.Image:
    """画面の横いっぱいの帯に文字"""
    im = Image.new("RGBA", (W, height), color + (255,))
    ImageDraw.Draw(im).rectangle((0, height - 5, W, height), fill=(255, 255, 255, 255))
    lay = text(t, size or int(height * 0.68), W - 60, red, "黄")
    im.alpha_composite(lay, ((W - lay.width) // 2, max(0, (height - 5 - lay.height) // 2)))
    return im


def chars(parts, where="下", h=120, mood="驚き"):
    """霊夢と魔理沙を小さく。where: 下(両すみ) / 右上 / 左下 / 右下"""
    re_, ma = tr.face("reimu", mood, h), tr.face("marisa", mood, h)
    if where == "下":
        pos = ((8, H - re_.height - 6), (W - ma.width - 8, H - ma.height - 6))
    else:
        x = 8 if "左" in where else W - re_.width - ma.width
        y = 6 if "上" in where else H - max(re_.height, ma.height) - 6
        pos = ((x, y), (x + re_.width - 8, y))
    parts += [("霊夢", re_, *pos[0], ""), ("魔理沙", ma, *pos[1], "")]


# ---------- 型 ----------
def photo_arrow(photo, main, red="", note="", p0=(0, 0), p1=(0, 0), note_at=(0, 0), both=False, top="",
                font=SANS, color="黄", crop=(0.5, 0.5, 1.0), bright=1.0, size=165, note_size=70):
    """型4: 写真1枚を主役にし、矢印と数字を1つだけ入れる。写真は明るいまま使う"""
    ps = [("背景", tone(cover(photo, cx=crop[0], cy=crop[1], zoom=crop[2]), bright), 0, 0, ""),
          ("文字の後ろを暗く", shade(110 if top else 0, 150), 0, 0, "")]
    ps.append(("矢印", *arrow(p0, p1, both=both), ""))
    put(ps, "ラベル", text(note, note_size), *note_at, note)
    if top:
        put(ps, "上の文字", text(top, 92, font=font), W // 2, 66, top)
    put(ps, "文字", text(main, size, red=red, color=color, font=font), W // 2, H - 100, main)
    return ps


def scale_line(bg, ticks, line_y, upper, lower, red="", font=MINCHO,
               line_color=RED, upper_y=None, lower_y=None, size=170, text_x=790):
    """型5: 左に目盛り(ticks=[(y, 文字)])、横に境目の線を1本。線の上と下に言葉を1つずつ"""
    ps = [("背景", bg, 0, 0, "")]
    for y, t in ticks:
        lay = text(t, 54, font=font)
        ps.append((f"目盛り_{t}", lay, 26, int(y - lay.height / 2), t))
    ln = Image.new("RGBA", (W, 16), (255, 255, 255, 255))
    ImageDraw.Draw(ln).rectangle((0, 3, W, 12), fill=line_color + (255,))
    ps.append(("境目の線", ln, 0, line_y - 8, ""))
    for nm, t, y in (("上の文字", upper, upper_y or line_y // 2), ("文字", lower, lower_y or (line_y + H) // 2)):
        put(ps, nm, text(t, size, 930, red=red, font=font), text_x, y, t)
    return ps


def maru_batsu(bg, left, right, left_label, right_label, main, red="", top="", answer="左", font=SANS,
               size=165, art_y=285):
    """型6: 同じ大きさの絵を2つ並べ、後ろに大きな○と×。answer の側が○"""
    ps = [("背景", bg, 0, 0, ""), ("文字の後ろを暗く", shade(90, 120, 0.35), 0, 0, "")]
    for cx, im, lb, side in ((320, left, left_label, "左"), (960, right, right_label, "右")):
        ok = side == answer
        put(ps, "○" if ok else "×", mark("○" if ok else "×", 350), cx, art_y)
        put(ps, f"絵_{side}", im, cx, art_y)
        lay = text(lb, 58, 600, red=lb, color="黄" if ok else "青")
        put(ps, f"名前_{side}", lay, cx, art_y + 188, lb)
    if top:
        put(ps, "上の文字", text(top, 84, font=font), W // 2, 56, top)
    put(ps, "文字", text(main, size, red=red, font=font), W // 2, H - 98, main)
    return ps


def before_after(left, right, left_tag, right_tag, main, red="", font=SANS, size=170,
                 lcrop=(0.5, 0.5, 1.0), rcrop=(0.5, 0.5, 1.0)):
    """型7: 画面を左右に割り、左に昔(元)・右に今。間に黄色い太い矢印、上に黄色い札"""
    ps = []
    base = Image.new("RGBA", (W, H))
    base.paste(tone(cover(left, (W // 2, H), *lcrop), 0.92, 0.8), (0, 0))      # 昔は色をうすく
    base.paste(tone(cover(right, (W // 2, H), *rcrop), 1.05, 1.2), (W // 2, 0))
    ImageDraw.Draw(base).rectangle((W // 2 - 4, 0, W // 2 + 4, H), fill=(255, 255, 255, 255))
    ps += [("背景", base, 0, 0, ""), ("文字の後ろを暗く", shade(0, 190), 0, 0, "")]
    from PIL import ImageFont
    f = ImageFont.truetype(SANS, 56)
    for cx, t in ((W // 4, left_tag), (W * 3 // 4, right_tag)):
        w = int(f.getlength(t)) + 56
        tag = Image.new("RGBA", (w, 84), YELLOW + (255,))
        d = ImageDraw.Draw(tag)
        d.rectangle((0, 0, w - 1, 83), outline=(0, 0, 0, 255), width=5)
        d.text((w // 2, 40), t, font=f, fill=(0, 0, 0, 255), anchor="mm")
        put(ps, f"札_{t}", tag, cx, 58, t)
    ps.append(("矢印", *arrow((W // 2 - 105, 300), (W // 2 + 115, 300), YELLOW, 52), ""))
    put(ps, "文字", text(main, size, red=red, font=font), W // 2, H - 98, main)
    return ps


def land_map(extent, hot, sea=((20, 80, 135), (8, 38, 80)), land=(116, 134, 140), hot_color=(255, 70, 40)):
    """世界地図(Natural Earth)。hot の国(英語名)だけ色を付ける。(背景, 光る国の画像, 緯度経度→画素) を返す。
    extent=(西, 南, 幅の度数)。経度は180度をまたいでよい(例: 60〜240)。pip install cartopy"""
    from cartopy.io import shapereader
    west, south, span = extent
    k = W / span
    S = 2
    pt = lambda lon, lat: ((lon - west) * k, H - (lat - south) * k)
    bg = gradient(*sea).resize((W * S, H * S))
    top = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    recs = shapereader.Reader(shapereader.natural_earth("50m", "cultural", "admin_0_countries")).records()
    for r in recs:
        is_hot = r.attributes["NAME_EN"] in hot or r.attributes["NAME"] in hot
        d = ImageDraw.Draw(top if is_hot else bg)
        for g in getattr(r.geometry, "geoms", [r.geometry]):
            for shift in (-360, 0, 360):
                pts = [tuple(v * S for v in pt(x + shift, y)) for x, y in g.exterior.coords]
                if max(p[0] for p in pts) < 0 or min(p[0] for p in pts) > W * S or len(pts) < 3:
                    continue
                d.polygon(pts, fill=(hot_color if is_hot else land) + (255,), outline=(235, 240, 240, 255) if is_hot else (70, 88, 98, 255))
    return bg.resize((W, H), Image.LANCZOS), top.resize((W, H), Image.LANCZOS), pt


def only_here(extent, hot, band_text, band_red, main, red="", at=None, note="", note_at=(0, 0), font=SANS, size=160,
              band_color=RED):
    """型8: 地図の1か所だけ光らせ、上に色の帯で問い、帯から指す三角、下に大きい答えの数字"""
    bg, spot, pt = land_map(extent, hot)
    ps = [("背景", bg, 0, 0, "")]
    glow(ps, spot, 0, 0, (255, 200, 60), 26, 2.4)
    ps.append(("光る国", spot, 0, 0, ""))
    ps.append(("文字の後ろを暗く", shade(0, 130, 0.35), 0, 0, ""))
    bh = 150
    x, y = pt(*at)
    tri = Image.new("RGBA", (110, max(60, int(y - bh - 40))), (0, 0, 0, 0))
    ImageDraw.Draw(tri).polygon([(0, 0), (110, 0), (55, tri.height - 1)], fill=band_color + (255,))
    ps.append(("帯の三角", tri, int(x - 55), bh - 4, ""))
    ps.append(("帯", band(band_text, bh, band_color, band_red), 0, 0, band_text))
    if note:
        put(ps, "ラベル", text(note, 72, red=note, color="黄"), *note_at, note)
    put(ps, "文字", text(main, size, red=red, font=font), W // 2, H - 96, main)
    return ps


def big_number(bg, hints, number, subject=None, main="", red="", font=MINCHO, size=420, num_color="赤",
               subject_at=(960, 340), number_at=(400, 350)):
    """型9: 数字を画面の半分の高さで出す。上に色ラベル(hints=[(文字, 色)])、横に主役の絵"""
    ps = [("背景", bg, 0, 0, "")]
    if subject is not None:
        im = outlined(subject, 7)
        x, y = int(subject_at[0] - im.width / 2), int(subject_at[1] - im.height / 2)
        glow(ps, im, x, y, (255, 255, 255), 36, 0.9)
        ps.append(("主役", im, x, y, ""))
    n = len(hints)
    for i, (t, c) in enumerate(hints):
        put(ps, f"ラベル_{t}", text(t, 66, W // n - 30, red=t if c != "白" else "", color=c),
            W * (i + 0.5) / n, 58, t)
    put(ps, "数字", text(number, size, 720, red=number, color=num_color, font=font, kana=0.55, stroke=0.045), *number_at, number)
    if main:
        put(ps, "文字", text(main, 130, red=red, font=font), W // 2, H - 80, main)
    return ps


def four_hints(photo, hints, main, red="", top="", crop=(0.5, 0.5, 1.0), bright=0.82, font=MINCHO, size=175, main_y=440):
    """型10: 主役の写真(か絵の背景)を画面いっぱいにし、四隅に気になる短い言葉、真ん中の下に大きい文字"""
    im = photo if isinstance(photo, Image.Image) else tone(cover(photo, cx=crop[0], cy=crop[1], zoom=crop[2]), bright)
    ps = [("背景", im, 0, 0, ""), ("文字の後ろを暗く", shade(130, 150, 0.3), 0, 0, "")]
    for i, t in enumerate(hints):
        lay = text(t, 58, W // 2 - 40, font=font)
        put(ps, f"ヒント_{t}", lay, 24 + lay.width / 2 if i % 2 == 0 else W - 24 - lay.width / 2,
            48 if i < 2 else H - 48, t)
    if top:
        put(ps, "上の文字", text(top, 100, font=font), W // 2, main_y - 145, top)
    put(ps, "文字", text(main, size, red=red, font=font), W // 2, main_y, main)
    return ps


# ---------- 書き出し ----------
def compose(parts) -> Image.Image:
    img = Image.new("RGBA", (W, H))
    for _n, im, x, y, _t in parts:
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp.paste(im, (x, y))
        img.alpha_composite(tmp)
    return img.convert("RGB")


def build(plans, out, prefix, ymm4=True) -> list:
    """plans=[(案の名前, parts)]。JPG・YMM4用のZIP・一覧_見本とZIP.jpg を作る"""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    made, old = [], tr.render
    try:
        for i, (name, ps) in enumerate(plans, 1):
            def render(_plan, _base, parts=None, ps=ps):
                if parts is not None:
                    parts.extend(ps)
                return compose(ps)
            tr.render = render
            im = compose(ps)
            im.save(out / f"{name}.jpg", quality=93)
            zp = tr.export_ymm4({}, out, out / "YMM4用", f"{prefix}{i}") if ymm4 else None
            made.append((name, im, zp))
    finally:
        tr.render = old
    tr.contact_sheet(made, out / "一覧_見本とZIP.jpg")
    return made
