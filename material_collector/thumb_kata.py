"""テーマ回のサムネの型8個と、背景の種類。

ユーザーの希望(2026年12月21日「サムネの型3つだけだと同じサムネならんでしまうから10個くらい型ほしい」
「毎回黒背景に文字、イラストだと…なにかいい案ありませんか」)。型の説明と選び方は docs/thumb_kata.md。

  型1 versus       比べ
  型2 one_hero     主役1つ
  型3 lineup       並べる
  型4 photo_arrow  写真1枚+矢印+数字1つ
  型5 scale_line   目盛り+境目の線
  型6 maru_batsu   ○×の比べ
  型7 before_after 昔→今(写真を左右に割る)
  型8 only_here    地図でここだけ光る(上に帯)
型9(数字が主役)と型10(四隅のヒント)は、ユーザーが外した(2026年12月21日「案9と10好きじゃないからこれからもなしで」)。

どれも、重ねる物のリスト [(名前, 画像, x, y, 文字)] を返す。build() に渡すと JPG・YMM4用のZIP・一覧ができる。
使い方の実例: scripts/thumb_kata_mihon.py
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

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
    # 影は画面の外へ出てよいので、はっきり見える所(字と黒いふち)だけで測る
    l, t, r, b = im.getchannel("A").point(lambda v: 255 if v > 235 else 0).getbbox() or (0, 0, im.width, im.height)
    x = min(max(6, int(cx - (r - l) / 2)), max(6, W - (r - l) - 6)) - l
    y = min(max(4, int(cy - (b - t) / 2)), max(4, H - (b - t) - 4)) - t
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


CHAR_MARGIN = 10
SKIP = ("背景", "文字の後ろを暗く", "光", "霊夢", "魔理沙")     # 空きを調べるときに数えない物


def chars_at(where, h, mood="驚き", stack="横"):
    """霊夢と魔理沙を固めて置く。右に置くなら2人とも左向き、左に置くなら2人とも右向き。
    where: 右上 / 右 / 右下 / 左上 / 左 / 左下。stack: 横(ならべる) / 縦(重ねる)。[(名前, 画像, x, y, "")]"""
    right = "右" in where
    re_ = tr.face("reimu", mood, h, flip=right)          # 元の顔は霊夢が右向き、魔理沙が左向き
    ma = tr.face("marisa", mood, h, flip=not right)
    if stack == "横":
        w, hh = re_.width + ma.width - h // 9, max(re_.height, ma.height)
    else:
        w, hh = max(re_.width, ma.width), re_.height + ma.height - h // 9
    x = W - w - CHAR_MARGIN if right else CHAR_MARGIN
    y = CHAR_MARGIN if "上" in where else H - hh - CHAR_MARGIN if "下" in where else (H - hh) // 2
    if stack == "横":
        a, b = (x, y + hh - re_.height), (x + re_.width - h // 9, y + hh - ma.height)
    else:
        a, b = (x + (w - re_.width) // 2, y), (x + (w - ma.width) // 2, y + re_.height - h // 9)
    return [("霊夢", re_, *a, ""), ("魔理沙", ma, *b, "")]


def chars(parts, where="", h=0, mood="驚き", avoid=()):
    """空いている所を自動で見つけて2人を置く(ユーザーの希望。2026年12月21日「あいてる所に入れていい。上の左右や
    右や左に固めておいて一緒の方向向かせる」)。where・h を書くとその場所・大きさにする。avoid: 使わない場所"""
    used = Image.new("L", (W, H), 0)
    for n, im, x, y, _t in parts:
        if n not in SKIP:
            used.paste(255, (x, y), im.getchannel("A").point(lambda v: 255 if v > 110 else 0))
    best = None
    for size in ([h] if h else [170, 158, 146, 134, 122, 110, 98]):
        for pos in ([where] if where else ["右上", "左上", "左下", "右", "左", "右下"]):
            if pos in avoid:
                continue
            for stack in ("横", "縦"):
                ps = chars_at(pos, size, mood, stack)
                hit = area = 0
                for _n, im, x, y, _t in ps:
                    a = im.getchannel("A").point(lambda v: 255 if v > 110 else 0)
                    box = used.crop((x, y, x + im.width, y + im.height))
                    hit += sum(ImageChops.multiply(a, box).histogram()[128:])
                    area += sum(a.histogram()[128:])
                r = hit / area
                if best is None or r < best[0] - 0.01:
                    best = (r, ps, pos, size, stack)
                if r <= 0.004:
                    parts += ps
                    return pos, size, stack, r
    parts += best[1]
    print(f"★2人の置き場所がせまい: {best[2]} に {best[0]:.0%} 重なる。絵か文字を動かす")
    return best[2], best[3], best[4], best[0]


def corners(ps, where="下", h=0, mood="驚き"):
    """霊夢を左、魔理沙を右に分けて置く(2人とも内向き)。ユーザーの希望(2026年12月21日、るーいの「麻薬」のサムネを
    見せて「片方だけじゃなくてこんな風に左右もいいよ」)。下に置くときは、大きい文字を2人の間に入る幅に縮める"""
    h = h or (185 if where == "下" else 160)
    re_, ma = tr.face("reimu", mood, h), tr.face("marisa", mood, h)
    y = (lambda im: H - im.height - 8) if where == "下" else (lambda im: 10)
    if where == "下":
        room = W - re_.width - ma.width - 30
        for i, (n, im, x, yy, t) in enumerate(ps):
            l, tp, r, b = im.getchannel("A").point(lambda v: 255 if v > 235 else 0).getbbox() or (0, 0, 1, 1)
            if n == "文字" and r - l > room:
                q = room / (r - l)
                small = im.resize((int(im.width * q), int(im.height * q)), Image.LANCZOS)
                cx = 10 + re_.width + 5 + room / 2
                ps[i] = (n, small, int(cx - (l + r) / 2 * q), int(yy + (tp + b) / 2 - (tp + b) / 2 * q), t)
    ps += [("霊夢", re_, 10, y(re_), ""), ("魔理沙", ma, W - ma.width - 10, y(ma), "")]
    return ps


# ---------- どの型にも共通(同じチャンネルに見せるため) ----------
# ユーザーの希望(2026年12月21日「全部に霊夢と魔理沙は入れること」「フォントも内容によってゴシック、明朝体つかって
# いいけど完全に別チャンネルのようなニュアンスにはしない」「霊夢と魔理沙はあいてる所に入れていい」):
# 2人は空いた所に固めて同じ向き(右下は再生時間の表示に隠れるので最後)、白い字+黒い太いふち+芯の1語だけ赤、名前は黄か白、背景は描いた質感(thumb_haikei)。
MAIN_Y, MAIN_W, MAIN_SIZE = 622, 1180, 180
TOP_Y, TOP_SIZE = 66, 92


def headline(ps, top, main, red="", font=SANS, color="赤", top_y=TOP_Y, main_y=MAIN_Y, top_size=TOP_SIZE, main_size=MAIN_SIZE):
    if top:
        put(ps, "上の文字", text(top, top_size, font=font), W // 2, top_y, top)
    if main:
        put(ps, "文字", text(main, main_size, MAIN_W, red=red, color=color, font=font), W // 2, main_y, main)


def named(ps, im, name, cx, cy, size=52, answer=False, gap=34, side=False):
    """絵と、その下(side なら右横)の名前。answer なら光らせて名前を黄色に"""
    if answer:
        glow(ps, im, int(cx - im.width / 2), int(cy - im.height / 2), radius=32, strength=0.9)
    ps.append((f"絵_{name}", im, int(cx - im.width / 2), int(cy - im.height / 2), ""))
    if name:
        lay = text(name, size, 600, red=name if answer else "", color="黄")
        at = (cx + im.width / 2 + lay.width / 2 + 12, cy) if side else (cx, cy + im.height / 2 + gap)
        put(ps, f"名前_{name}", lay, *at, name)


def bg_layers(bg, top=0, bottom=0, reach=0.35):
    return [("背景", bg, 0, 0, ""), ("文字の後ろを暗く", shade(top, bottom, reach), 0, 0, "")]


# ---------- 型 ----------
def versus(bg, left, right, sign="⇔", top="", main="", red="", font=SANS, art_y=265):
    """型1 比べ: left/right=(絵, 名前)。右(答えの側)だけ光らせる"""
    ps = bg_layers(bg)
    named(ps, *left, 322, art_y)
    named(ps, *right, 958, art_y, answer=True)
    put(ps, "比べの記号", text(sign, 92), W // 2, art_y)
    headline(ps, top, main, red, font)
    return ps


def one_hero(bg, hero, top="", main="", red="", font=SANS, art_y=318):
    """型2 主役1つ: 主役を真ん中に大きく。文字は上と下に分けて重ねない"""
    ps = bg_layers(bg)
    named(ps, hero, "", W // 2, art_y, answer=True)
    headline(ps, top, main, red, font)
    return ps


def lineup(bg, items, answer, top="", main="", red="", font=SANS, art_y=265, name_size=42):
    """型3 並べる: items=[(絵, 名前)]。answer 番目(0から)だけ黄色い枠"""
    ps = bg_layers(bg)
    step = (W - 40) / len(items)
    for i, (im, name) in enumerate(items):
        cx = 20 + step * (i + 0.5)
        if i == answer:
            fr = Image.new("RGBA", (int(step - 8), im.height + 150), (0, 0, 0, 0))
            ImageDraw.Draw(fr).rounded_rectangle((4, 4, fr.width - 5, fr.height - 5), radius=18, fill=(0, 0, 0, 70), outline=YELLOW + (255,), width=9)
            ps.append(("枠", fr, int(cx - fr.width / 2), int(art_y - im.height / 2 - 38), ""))
        named(ps, im, name, cx, art_y, name_size, answer=i == answer, gap=40)
    headline(ps, top, main, red, font)
    return ps


def photo_arrow(photo, note, p0, p1, note_at, both=False, art=None, top="", main="", red="", font=SANS, crop=(0.5, 0.5, 1.0), bright=1.0, note_size=72):
    """型4 絵と矢印(実写が要るときだけ写真): 絵1枚を主役にし、矢印と短い言葉(か数字)を1つだけ。
    photo は写真のファイルか、描いた背景+主役の画像(1280×720)"""
    im = photo if isinstance(photo, Image.Image) else tone(cover(photo, cx=crop[0], cy=crop[1], zoom=crop[2]), bright)
    ps = bg_layers(im, 0 if im is photo else 110, 0 if im is photo else 160, 0.4)
    if art:                     # art=(絵, x, y)
        named(ps, art[0], "", art[1], art[2], answer=True)
    ps.append(("矢印", *arrow(p0, p1, both=both), ""))
    put(ps, "ラベル", text(note, note_size, red=note, color="黄"), *note_at, note)
    headline(ps, top, main, red, font)
    return ps


def scale_line(bg, ticks, line_y, arts=(), top="", main="", red="", font=MINCHO, line_color=RED):
    """型5 目盛りと境目: 左に目盛り(ticks=[(y, 文字)])、横に赤い線。arts=[(絵, 名前, x, y, 答えか)] を線の上と下に"""
    ps = bg_layers(bg)
    for y, t in ticks:
        lay = text(t, 58, font=font)
        ps.append((f"目盛り_{t}", lay, 26, int(y - lay.height / 2), t))
    ln = Image.new("RGBA", (W, 16), (255, 255, 255, 255))
    ImageDraw.Draw(ln).rectangle((0, 3, W, 12), fill=line_color + (255,))
    ps.append(("境目の線", ln, 0, line_y - 8, ""))
    for im, name, x, y, ans in arts:
        named(ps, im, name, x, y, 56 if ans else 40, answer=ans, gap=28, side=ans)
    headline(ps, top, main, red, font)
    return ps


def maru_batsu(bg, left, right, answer="右", top="", main="", red="", font=SANS, art_y=262, mark_size=270, front=False, xs=(300, 870)):
    """型6 ○×: left/right=(絵, 名前)。同じ大きさの絵の後ろに大きな○と×。answer の側が○。
    front=True なら、絵の左上のかどの手前に小さめの○×(絵が大きくて後ろの○×が隠れるとき)"""
    ps = bg_layers(bg)
    for cx, (im, lb), side in ((xs[0], left, "左"), (xs[1], right, "右")):
        ok = side == answer
        if not front:
            put(ps, "○" if ok else "×", mark("○" if ok else "×", mark_size), cx, art_y)
        named(ps, im, "", cx, art_y)
        if front:
            put(ps, "○" if ok else "×", mark("○" if ok else "×", 150, 30), cx - im.width / 2 + 40, art_y - im.height / 2 + 72)
        put(ps, f"名前_{side}", text(lb, 60, 600, red=lb if ok else "", color="黄"), cx, art_y + mark_size / 2 + 34, lb)
    headline(ps, top, main, red, font)
    return ps


def before_after(left, right, left_tag, right_tag, top="", main="", red="", font=SANS,
                 lart=None, rart=None, art_y=278,
                 lcrop=(0.5, 0.5, 1.0), rcrop=(0.5, 0.5, 1.0)):
    """型7 昔→今: 画面を左右に割り(left/right は描いた背景。lart/rart はその上の絵)、間に黄色い太い矢印、上に黄色い札"""
    base = Image.new("RGBA", (W, H))
    for im, crop, x in ((left, lcrop, 0), (right, rcrop, W // 2)):
        base.paste(im.crop((W // 4, 0, W * 3 // 4, H)) if isinstance(im, Image.Image) else tone(cover(im, (W // 2, H), *crop)), (x, 0))
    ImageDraw.Draw(base).rectangle((W // 2 - 4, 0, W // 2 + 4, H), fill=(255, 255, 255, 255))
    ps = bg_layers(base, 0, 120, 0.4)
    for art, cx in ((lart, W // 4), (rart, W * 3 // 4)):
        if art:
            named(ps, art, "", cx, art_y, answer=art is rart)
    from PIL import ImageFont
    f = ImageFont.truetype(SANS, 60)
    for cx, t in ((W // 4, left_tag), (W * 3 // 4, right_tag)):
        w = int(f.getlength(t)) + 60
        tag = Image.new("RGBA", (w, 88), YELLOW + (255,))
        d = ImageDraw.Draw(tag)
        d.rectangle((0, 0, w - 1, 87), outline=(0, 0, 0, 255), width=5)
        d.text((w // 2, 42), t, font=f, fill=(0, 0, 0, 255), anchor="mm")
        put(ps, f"札_{t}", tag, cx, 62, t)
    ps.append(("矢印", *arrow((W // 2 - 110, 290), (W // 2 + 115, 290), YELLOW, 52), ""))
    headline(ps, top, main, red, font, top_y=496, top_size=76, main_size=160, main_y=634)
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


def only_here(extent, hot, at, note, note_at, top="", main="", red="", art=None, font=SANS, band_color=RED, base=None):
    """型8 地図でここだけ: 上に赤い帯で問い、帯の三角が地図の1か所(at=経度,緯度)を指す。hot の国だけ光る。art=(絵, x, y)。
    国ではなく湖などを光らせるときは base=(背景, 光る所の画像, 緯度経度→画素) を渡す"""
    bg, spot, pt = base or land_map(extent, hot)
    ps = [("背景", bg, 0, 0, "")]
    glow(ps, spot, 0, 0, (255, 200, 60), 26, 2.4)
    ps += [("光る国", spot, 0, 0, ""), ("文字の後ろを暗く", shade(0, 130, 0.35), 0, 0, "")]
    if art:
        named(ps, art[0], "", art[1], art[2], answer=True)
    bh = 132
    x, y = pt(*at)
    tri = Image.new("RGBA", (110, max(60, int(y - bh - 30))), (0, 0, 0, 0))
    ImageDraw.Draw(tri).polygon([(0, 0), (110, 0), (55, tri.height - 1)], fill=band_color + (255,))
    ps += [("帯の三角", tri, int(x - 55), bh - 4, ""), ("帯", band(top, bh, band_color, size=TOP_SIZE), 0, 0, top)]
    put(ps, "ラベル", text(note, 58, red=note, color="黄"), *note_at, note)
    headline(ps, "", main, red, font)
    return ps


# ---------- 新しいサムネでは使わない型(前に作った scripts/naze_shikai_thumb.py を動かすためだけに残す) ----------
def big_number(bg, hints, number, red="", art=None, top="", main="", main_red="", font=SANS, size=250, number_y=345):
    """型9 数字が主役: 上に小さなラベル(hints=[(文字, 色)])、真ん中に画面の3分の1の高さの数字。art=(絵, x, y)"""
    ps = bg_layers(bg)
    n = len(hints)
    for i, (t, c) in enumerate(hints):
        put(ps, f"ラベル_{t}", text(t, 62, W // n - 40, red=t if c != "白" else "", color=c), W * (i + 0.5) / n, 176, t)
    if art:
        named(ps, art[0], "", art[1], art[2], answer=True)
    put(ps, "数字", text(number, size, W - 80, red=red or number, font=font, stroke=0.06), W // 2, number_y, number)
    headline(ps, top, main, main_red, font, main_size=150, top_size=80, top_y=56)
    return ps


def four_hints(photo, hints, top="", main="", red="", art=None, crop=(0.5, 0.5, 1.0), bright=0.9, font=MINCHO, main_y=622, low_y=205):
    """型10 四隅のヒント: 主役の絵を大きく、そのまわりに気になる短い言葉4つ。art=(絵, x, y)。
    画面の右下は再生時間の表示に隠れるので、下の2つは low_y の高さ(絵の左右)に置く"""
    im = photo if isinstance(photo, Image.Image) else tone(cover(photo, cx=crop[0], cy=crop[1], zoom=crop[2]), bright)
    ps = bg_layers(im)
    if art:
        named(ps, art[0], "", art[1], art[2], answer=True)
    for i, t in enumerate(hints):
        lay = text(t, 56, W // 2 - 40, font=font)
        side = 24
        put(ps, f"ヒント_{t}", lay, side + lay.width / 2 if i % 2 == 0 else W - side - lay.width / 2, 46 if i < 2 else low_y, t)
    headline(ps, top, main, red, font, top_y=main_y - 138, main_y=main_y, top_size=80, main_size=172)
    return ps


# ---------- 書き出し ----------
def compose(parts) -> Image.Image:
    img = Image.new("RGBA", (W, H))
    for _n, im, x, y, _t in parts:
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        tmp.paste(im, (x, y))
        img.alpha_composite(tmp)
    return img.convert("RGB")


def touching(ps, gap=6):
    """文字(黒いふちまで)と絵が重なっている組を返す(ユーザーの希望。2026年12月22日「文字とイラスト重ならないように」)。
    背景・光・影・枠・帯・矢印と、わざと絵の前に置く水などは数えない"""
    from PIL import ImageFilter
    skip = ("背景", "光", "文字の後ろ", "枠", "帯", "矢印", "境目", "手前", "○", "×", "霊夢", "魔理沙")

    def solid(im, x, y, cut):
        m = Image.new("L", (W, H), 0)
        m.paste(im.getchannel("A").point(lambda v: 255 if v > cut else 0), (x, y))
        return m
    words = [(n, solid(im, x, y, 200).filter(ImageFilter.MaxFilter(gap * 2 + 1))) for n, im, x, y, t in ps if t]
    arts = [(n, solid(im, x, y, 200)) for n, im, x, y, t in ps if not t and not n.startswith(skip)]
    out = []
    for wn, wm in words:
        for an, am in arts:
            px = ImageChops.multiply(wm, am).histogram()[255]
            if px > 30:
                out.append(f"{wn} と {an}({px}画素)")
    return out


def build(plans, out, prefix, ymm4=True, kyara=True) -> list:
    """plans=[(案の名前, parts)]。JPG・YMM4用のZIP・一覧_見本とZIP.jpg を作る。kyara=False なら霊夢と魔理沙を足さない"""
    for _name, ps in plans:      # 全部に霊夢と魔理沙を入れる(空いた所を自動で探す)
        if kyara and not any(p[0] == "霊夢" for p in ps):
            print(_name, *chars(ps))
        for t in touching(ps):
            print("★文字と絵が重なっている:", _name, t)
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
