"""自作の図(「図 〜 自作」)を、図解の重ね物と同じ見た目で描くための道具。

ユーザーの希望(2026-12-09、自然渋滞)「図を作るときの色やらフォントやらもっとどうにかならん？
作り込まれてるかんないし色も背景も見ずらい」で作った。前の図は、平らな紺の背景に IPAゴシック、
細い線と丸だけで、図解の画面(太い丸ゴシック・影・光)と見た目がそろっていなかった。

見た目の決まり:
- 大きさは 2040×1000(図解の回の画像の枠 1520×745 と同じ形)。2倍の大きさで描いて縮め、ふちを滑らかにする
- 背景は、その話の写真を暗くぼかしたもの(なければ濃い青灰のグラデーション)に、細かいざらつきと周りの影
- 上に見出しの帯(図解の「見出し」と同じ、暗い帯に白い文字)
- 字は M PLUS Rounded 1c Black(図解と同じ)。白い字に黒いぼかしの影。【】は大きく黄色、()は小さく灰色
- 色は 黄 #FFD43B・赤 #FF5A52・水色 #4FD8F0・緑 #6FE38A・白 #F7F7F2・灰 #AEB6C4
- 文字の箱は、半透明の暗いガラスのような板(ふちに細い光、下に影)
- 線・矢印・点は少し光らせる。車は丸ではなく上から見た車の形(`car`)

使い方の例(実例: scripts/shizen_jutai_figs.py):
    f = Fig("2008年 円いコースの実験", photo="下に敷く写真.jpg")
    f.panel((1150, 200, 1900, 880))
    f.text((1200, 300), "1周 【230メートル】", 46)
    f.car((500, 300), angle=30, color="黄")
    f.save("出力.png")
座標は 2040×1000 の画素で書く(中で2倍にする)。
"""
from __future__ import annotations

import math
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

W, H = 2040, 1000
SS = 2  # 2倍で描いて縮める
FONT = Path(__file__).with_name("zukai_assets") / "MPLUSRounded1c-Black.ttf"
COLORS = {
    "黄": (255, 212, 59), "赤": (255, 90, 82), "水色": (79, 216, 240), "緑": (111, 227, 138),
    "白": (247, 247, 242), "灰": (174, 182, 196), "紺": (24, 36, 64), "黒": (12, 14, 20),
    "オレンジ": (255, 150, 60), "青": (90, 150, 255),
}


def col(c):
    if isinstance(c, str):
        return COLORS[c]
    return tuple(c)


_fonts: dict[int, ImageFont.FreeTypeFont] = {}


def font(px: int) -> ImageFont.FreeTypeFont:
    px = max(8, int(px))
    if px not in _fonts:
        _fonts[px] = ImageFont.truetype(str(FONT), px)
    return _fonts[px]


def _runs(line: str, size: float, color, emph, small_color):
    """【】は大きく強調色、()は小さく灰色にして、[(文字, 大きさ, 色)] に分ける"""
    out = []
    for part in re.split(r"(【[^】]*】|[(（][^)）]*[)）])", line):
        if not part:
            continue
        if part.startswith("【"):
            out.append((part[1:-1], size * 1.3, col(emph)))
        elif part[0] in "(（":
            out.append((part, size * 0.68, col(small_color)))
        else:
            out.append((part, size, col(color)))
    return out


class Fig:
    def __init__(self, title: str | None = None, photo: str | Path | None = None, size=(W, H)):
        self.w, self.h = size
        self.im = self._background(photo)
        self.top = 0
        if title:
            self.header(title)

    # ---- 背景 ----
    def _background(self, photo):
        w, h = self.w * SS, self.h * SS
        if photo and Path(photo).exists():
            p = ImageOps.fit(Image.open(photo).convert("L"), (w // 4, h // 4))
            p = p.filter(ImageFilter.GaussianBlur(3))
            p = ImageEnhance.Contrast(p).enhance(0.8)
            p = Image.eval(p, lambda v: int(v * 0.32 + 10))
            base = Image.merge("RGB", [p.point(lambda v: v * 0.92), p.point(lambda v: v * 0.98), p.point(lambda v: min(255, v * 1.12 + 6))])
            base = base.resize((w, h), Image.BICUBIC)
        else:
            g = Image.linear_gradient("L").resize((w, h)).point(lambda v: v)
            top, bot = (34, 44, 66), (10, 14, 24)
            base = Image.composite(Image.new("RGB", (w, h), bot), Image.new("RGB", (w, h), top), g)
        # 周りを暗くする
        v = Image.radial_gradient("L").resize((w, h)).point(lambda x: min(255, int(max(0, x - 70) * 1.5)))
        base = Image.composite(Image.new("RGB", (w, h), (4, 6, 12)), base, v.point(lambda x: int(x * 0.75)))
        # 細かいざらつき
        n = Image.effect_noise((w // 2, h // 2), 18).resize((w, h)).convert("RGB")
        base = Image.blend(base, n, 0.05)
        return base.convert("RGBA")

    # ---- 重ねる道具 ----
    def _layer(self):
        return Image.new("RGBA", self.im.size, (0, 0, 0, 0))

    def _put(self, layer, shadow=0.75, blur=10, offset=(0, 6), glow=None, glow_blur=14):
        """layer を影(と光)付きで重ねる"""
        a = layer.getchannel("A")
        box = a.getbbox()
        if not box:
            return
        m = int((max(blur, glow_blur) + max(map(abs, offset))) * SS * 3)
        x0, y0 = max(0, box[0] - m), max(0, box[1] - m)
        x1, y1 = min(self.im.width, box[2] + m), min(self.im.height, box[3] + m)
        crop = layer.crop((x0, y0, x1, y1))
        ca = crop.getchannel("A")
        if glow is not None:
            g = Image.new("RGBA", crop.size, col(glow) + (0,))
            g.putalpha(ca.filter(ImageFilter.GaussianBlur(glow_blur * SS)).point(lambda v: int(v * 0.85)))
            self.im.alpha_composite(g, (x0, y0))
        if shadow:
            s = Image.new("RGBA", crop.size, (0, 0, 0, 0))
            sa = Image.new("L", crop.size, 0)
            sa.paste(ca, (int(offset[0] * SS), int(offset[1] * SS)))
            s.putalpha(sa.filter(ImageFilter.GaussianBlur(blur * SS)).point(lambda v: int(v * shadow)))
            self.im.alpha_composite(s, (x0, y0))
        self.im.alpha_composite(crop, (x0, y0))

    @staticmethod
    def _s(v):
        return [c * SS for c in v] if isinstance(v, (list, tuple)) else v * SS

    def _gloss(self, lay, b, radius, strength):
        """上から下へ薄れていく、つやの光(境目の線が出ないように少しずつ消す)"""
        w, h = int(b[2] - b[0]), int(b[3] - b[1])
        g = Image.linear_gradient("L").resize((w, h)).point(lambda v: int(max(0, 255 - v * 1.8) * strength / 255))
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius * SS, fill=255)
        from PIL import ImageChops
        g = ImageChops.multiply(g, m)
        white = Image.new("RGBA", (w, h), (255, 255, 255, 0))
        white.putalpha(g)
        lay.alpha_composite(white, (int(b[0]), int(b[1])))

    def header(self, title: str):
        """図解の「見出し」と同じ、上の暗い帯"""
        bh = 96
        lay = self._layer()
        band = Image.linear_gradient("L").rotate(0).resize((self.w * SS, bh * SS))
        b = Image.new("RGBA", band.size, (8, 10, 16, 0))
        b.putalpha(band.point(lambda v: int(235 - v * 0.25)))
        lay.paste(b, (0, 0))
        d = ImageDraw.Draw(lay)
        d.line([(0, bh * SS - 2), (self.w * SS, bh * SS - 2)], fill=(255, 212, 59, 230), width=3 * SS)
        self._put(lay, shadow=0.6, blur=12, offset=(0, 4))
        self.text((self.w / 2, bh / 2 + 2), title, 50, anchor="mm")
        self.top = bh

    def text(self, xy, s: str, size: float = 44, color="白", anchor="lm", emph="黄", small="灰",
             line_gap=1.22, shadow=0.9):
        """文字。anchor は横(l/m/r)+縦(t/m/b)。\\n で改行、【】で強調、()で小さく"""
        lines = [_runs(l, size, color, emph, small) for l in s.split("\n")]
        widths = [sum(font(sz * SS).getlength(t) for t, sz, _ in ln) for ln in lines]
        heights = [max(sz for _, sz, _ in ln) * SS * line_gap for ln in lines]
        total = sum(heights)
        x, y = xy[0] * SS, xy[1] * SS
        y0 = y - (total / 2 if anchor[1] == "m" else total if anchor[1] == "b" else 0)
        lay = self._layer()
        d = ImageDraw.Draw(lay)
        cy = y0
        for ln, wd, ht in zip(lines, widths, heights):
            cx = x - (wd / 2 if anchor[0] == "m" else wd if anchor[0] == "r" else 0)
            base = cy + ht * 0.5 + max(sz for _, sz, _ in ln) * SS * 0.36
            for t, sz, c in ln:
                f = font(sz * SS)
                d.text((cx, base), t, font=f, fill=c + (255,), anchor="ls")
                cx += f.getlength(t)
            cy += ht
        self._put(lay, shadow=shadow, blur=max(4, size * 0.16), offset=(0, size * 0.06))

    def panel(self, box, fill=(14, 20, 34), alpha=200, edge="白", radius=26, accent=None):
        """半透明の暗い板。accent に色を入れると左の端に色の帯"""
        lay = self._layer()
        d = ImageDraw.Draw(lay)
        b = self._s(box)
        d.rounded_rectangle(b, radius=radius * SS, fill=tuple(fill) + (alpha,))
        self._gloss(lay, b, radius, 26)
        d.rounded_rectangle(b, radius=radius * SS, outline=col(edge) + (70,), width=2 * SS)
        if accent:
            d.rounded_rectangle([b[0], b[1], b[0] + 10 * SS, b[3]], radius=5 * SS, fill=col(accent) + (255,))
        self._put(lay, shadow=0.7, blur=18, offset=(0, 10))

    def line(self, pts, color="灰", width=4, glow=False, alpha=255):
        lay = self._layer()
        ImageDraw.Draw(lay).line([tuple(self._s(p)) for p in pts], fill=col(color) + (alpha,), width=int(width * SS), joint="curve")
        self._put(lay, shadow=0.5, blur=4, offset=(0, 2), glow=color if glow else None, glow_blur=10)

    def arrow(self, p1, p2, color="黄", width=8, head=None, glow=True):
        head = head or width * 3.4
        x1, y1 = p1
        x2, y2 = p2
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * 0.8 * math.cos(a), y2 - head * 0.8 * math.sin(a)
        lay = self._layer()
        d = ImageDraw.Draw(lay)
        c = col(color) + (255,)
        d.line([tuple(self._s((x1, y1))), tuple(self._s((bx, by)))], fill=c, width=int(width * SS))
        hw = head * 0.62
        tri = [(x2, y2), (x2 - head * math.cos(a) + hw * math.sin(a), y2 - head * math.sin(a) - hw * math.cos(a)),
               (x2 - head * math.cos(a) - hw * math.sin(a), y2 - head * math.sin(a) + hw * math.cos(a))]
        d.polygon([tuple(self._s(p)) for p in tri], fill=c)
        self._put(lay, shadow=0.6, blur=5, offset=(0, 3), glow=color if glow else None, glow_blur=8)

    def dot(self, center, r, color="黄", glow=True, ring=True):
        lay = self._layer()
        d = ImageDraw.Draw(lay)
        x, y = self._s(center)
        R = r * SS
        d.ellipse([x - R, y - R, x + R, y + R], fill=col(color) + (255,))
        d.ellipse([x - R * 0.55, y - R * 0.75, x + R * 0.25, y - R * 0.1], fill=(255, 255, 255, 90))
        if ring:
            d.ellipse([x - R, y - R, x + R, y + R], outline=(0, 0, 0, 120), width=max(2, int(R * 0.12)))
        self._put(lay, shadow=0.6, blur=r * 0.3, offset=(0, r * 0.12), glow=color if glow else None, glow_blur=r * 0.5)

    def tile(self, box, color=(40, 52, 78), edge="灰", radius=18):
        lay = self._layer()
        d = ImageDraw.Draw(lay)
        b = self._s(box)
        d.rounded_rectangle(b, radius=radius * SS, fill=tuple(color) + (235,))
        self._gloss(lay, b, radius, 34)
        d.rounded_rectangle(b, radius=radius * SS, outline=col(edge) + (150,), width=2 * SS)
        self._put(lay, shadow=0.65, blur=8, offset=(0, 5))

    def bar(self, box, color="黄", radius=14):
        """つやのある棒(図解の「棒」と同じ見た目)"""
        lay = self._layer()
        d = ImageDraw.Draw(lay)
        b = self._s(box)
        c = col(color)
        g = Image.linear_gradient("L").resize((max(1, int(b[2] - b[0])), max(1, int(b[3] - b[1]))))
        top = Image.new("RGBA", g.size, tuple(min(255, int(v * 1.12) + 10) for v in c) + (255,))
        bot = Image.new("RGBA", g.size, tuple(int(v * 0.72) for v in c) + (255,))
        grad = Image.composite(bot, top, g)
        m = Image.new("L", g.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, g.size[0] - 1, g.size[1] - 1], radius=radius * SS, fill=255)
        lay.paste(grad, (int(b[0]), int(b[1])), m)
        self._gloss(lay, b, radius, 90)
        self._put(lay, shadow=0.65, blur=10, offset=(0, 6), glow=color, glow_blur=10)

    def car(self, center, angle=0.0, color="黄", length=78):
        """上から見た車。angle は進む向き(度。0=右、90=下)"""
        L = int(length * SS)
        Wd = int(L * 0.5)
        pad = int(L * 0.2)
        sp = Image.new("RGBA", (L + pad * 2, Wd + pad * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(sp)
        c = col(color)
        dark = tuple(int(v * 0.6) for v in c)
        x0, y0 = pad, pad
        # タイヤ
        for tx in (0.18, 0.72):
            for ty in (-0.06, 0.9):
                d.rounded_rectangle([x0 + L * tx, y0 + Wd * ty - Wd * 0.06, x0 + L * (tx + 0.14), y0 + Wd * ty + Wd * 0.16], radius=Wd * 0.05, fill=(20, 20, 24, 255))
        d.rounded_rectangle([x0, y0, x0 + L, y0 + Wd], radius=Wd * 0.38, fill=c + (255,))
        d.rounded_rectangle([x0 + L * 0.06, y0 + Wd * 0.1, x0 + L * 0.94, y0 + Wd * 0.9], radius=Wd * 0.3, outline=dark + (255,), width=max(2, int(Wd * 0.05)))
        # 屋根と窓(前が右)
        d.rounded_rectangle([x0 + L * 0.3, y0 + Wd * 0.17, x0 + L * 0.72, y0 + Wd * 0.83], radius=Wd * 0.18, fill=dark + (255,))
        d.rounded_rectangle([x0 + L * 0.62, y0 + Wd * 0.2, x0 + L * 0.74, y0 + Wd * 0.8], radius=Wd * 0.08, fill=(30, 40, 60, 255))
        d.rounded_rectangle([x0 + L * 0.27, y0 + Wd * 0.24, x0 + L * 0.33, y0 + Wd * 0.76], radius=Wd * 0.05, fill=(30, 40, 60, 255))
        d.rounded_rectangle([x0 + L * 0.36, y0 + Wd * 0.25, x0 + L * 0.6, y0 + Wd * 0.48], radius=Wd * 0.1, fill=(255, 255, 255, 60))
        # 前の灯り・後ろの灯り
        d.ellipse([x0 + L * 0.9, y0 + Wd * 0.14, x0 + L * 0.98, y0 + Wd * 0.3], fill=(255, 250, 220, 255))
        d.ellipse([x0 + L * 0.9, y0 + Wd * 0.7, x0 + L * 0.98, y0 + Wd * 0.86], fill=(255, 250, 220, 255))
        brake = (255, 60, 50, 255) if color == "赤" else (150, 30, 30, 255)
        d.rounded_rectangle([x0 + L * 0.0, y0 + Wd * 0.14, x0 + L * 0.05, y0 + Wd * 0.32], radius=2, fill=brake)
        d.rounded_rectangle([x0 + L * 0.0, y0 + Wd * 0.68, x0 + L * 0.05, y0 + Wd * 0.86], radius=2, fill=brake)
        sp = sp.rotate(-angle, resample=Image.BICUBIC, expand=True)
        lay = self._layer()
        cx, cy = self._s(center)
        lay.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))
        self._put(lay, shadow=0.7, blur=6, offset=(0, 4), glow=("赤" if color == "赤" else None), glow_blur=12)

    def save(self, path):
        out = self.im.convert("RGB").resize((self.w, self.h), Image.LANCZOS)
        out.save(path)
        return path
