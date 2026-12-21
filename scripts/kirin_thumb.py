"""キリンの首の回のサムネ(伸びている雑学サムネの型。docs/zatsugaku_thumb_mane.md)。

文字は企画台帳No.2のサムネ案「首の骨は ／ 人間と同じ7個」(赤: 7個)のまま。型ごと変えた3案:
  案1 B型 比べ: キリン ＝ 人間 の白いシルエットを同じ大きさで並べ、首の横に黄色の「7個」
  案2 A型 主役1つ: キリンの首の骨7個(1個が長い)を大きく描き、横に人間の首の骨7個を小さく
  案3 C型 並べる: ネズミ・ゾウ・クジラ・キリン・人間を並べ、どれも「7個」。キリンだけ黄色い枠

    PYTHONPATH=. python scripts/kirin_thumb.py <出力フォルダ> <アイコンのフォルダ>
アイコンのフォルダには giraffe.png elephant.png mouse.png whale.png human.png(白い透明PNG)を置く。
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import shirome_thumb as st  # noqa: E402
from material_collector import thumb_rui as tr  # noqa: E402

W, H = tr.W, tr.H
SANS = st.SANS
TOP = "首の骨は"
MAIN = "人間と同じ7個"
GENRE = "生き物・進化"   # 背景の色み(thumb_rui.GENRE_BG)
ICONS: Path = Path(".")


def icon(name, h=None, w=None, color=(255, 255, 255)):
    im = Image.open(ICONS / f"{name}.png").convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    # 白いシルエットにする(穴の黒は透明のまま)
    a = im.getchannel("A")
    lum = im.convert("L")
    keep = Image.composite(a, Image.new("L", im.size, 0), lum.point(lambda v: 255 if v > 90 else 0))
    if name in ("whale", "elephant", "mouse", "human"):
        keep = a   # 灰色・白のシルエットは形まるごと白に
    out = Image.new("RGBA", im.size, color + (0,))
    out.putalpha(keep)
    k = min((h or 10**6) / out.height, (w or 10**6) / out.width)
    return out.resize((max(1, int(out.width * k)), max(1, int(out.height * k))), Image.LANCZOS)


def outline(im, r=5, color=(0, 0, 0)):
    a = im.getchannel("A")
    pad = r * 2
    big = Image.new("L", (im.width + pad * 2, im.height + pad * 2), 0)
    big.paste(a, (pad, pad))
    ring = big.filter(ImageFilter.MaxFilter(r * 2 + 1))
    out = Image.new("RGBA", big.size, color + (0,))
    out.putalpha(ring)
    out.alpha_composite(im, (pad, pad))
    return out, pad


def label(text, size, color="白", font=SANS):
    lay = tr.text_layer(text, size, W, emph=text if color != "白" else "", emph_color=color, font=font)
    return lay.crop(lay.getchannel("A").getbbox())


def big(size, max_w, font, text=MAIN):
    return tr.text_layer(text, size, max_w, emph="7個", font=font, kana_px=int(size * 0.85))


def bone(length, width, num="", ivory=((255, 250, 236), (214, 200, 170))):
    """縦向きの首の骨(両はしが少しふくらんだ長い骨)。透明な画像で返す"""
    S = 3
    L, Wd = length * S, width * S
    pad = int(Wd * 0.35)
    im = Image.new("RGBA", (Wd + pad * 2, L), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    cx = im.width / 2
    knob = Wd * 0.62
    d.rounded_rectangle((cx - Wd * 0.36, knob * 0.5, cx + Wd * 0.36, L - knob * 0.5), radius=int(Wd * 0.2), fill=255)
    for yy in (knob * 0.32, L - knob * 0.32):
        d.rounded_rectangle((cx - knob, yy - knob * 0.32, cx + knob, yy + knob * 0.32), radius=int(knob * 0.25), fill=255)
    g = st.radial((max(2, im.width // 6), max(2, L // 6)), ivory[0], ivory[1], cx=0.38, cy=0.5, power=1.2)
    im.paste(g.resize(im.size), (0, 0), m)
    dd = ImageDraw.Draw(im)
    if num:
        f = ImageFont.truetype(SANS, int(Wd * 0.72))
        dd.text((cx, L / 2), num, font=f, fill=(70, 52, 30, 255), anchor="mm")
    return im.resize((im.width // S, L // S), Image.LANCZOS)


def column(n, length, width, gap, nums=True, tilt=0):
    bones = [bone(length, width, str(i + 1) if nums else "") for i in range(n)]
    hgt = n * length + (n - 1) * gap
    col = Image.new("RGBA", (bones[0].width, hgt), (0, 0, 0, 0))
    for i, b in enumerate(bones):   # 1番が上(頭の側)
        col.alpha_composite(b, (0, i * (length + gap)))
    if tilt:
        col = col.rotate(tilt, resample=Image.BICUBIC, expand=True)
    return col


def plan1(parts, font):   # B型 比べ
    parts.append(("背景", st.bg(*tr.genre_bg(GENRE)), 0, 0, ""))
    st.center(parts, "上の文字", tr.text_layer(TOP, 96, 900, font=font), 66, TOP)
    hh = 270
    for cx, name in ((330, "giraffe"), (950, "human")):
        im = icon(name, h=hh)
        im, pad = outline(im, 5)
        x, y = cx - im.width // 2, 245 - im.height // 2
        g, gp = st.glow(im, radius=34, strength=0.7)
        parts.append(("光", g, x - gp, y - gp, ""))
        parts.append((f"絵_{name}", im, x, y, ""))
    # 首の横に黄色の「7個」
    for (x, y) in ((96, 140), (1010, 120)):
        lb = label("7個", 74, "黄")
        parts.append(("ラベル_7個", lb, x, y, "7個"))
    for cx, nm in ((330, "キリン"), (950, "人間")):
        lb = label(nm, 52)
        parts.append((f"名前_{nm}", lb, cx - lb.width // 2, 388, nm))
    vs = label("＝", 130)
    parts.append(("比べの記号", vs, W // 2 - vs.width // 2, 245 - vs.height // 2, ""))
    st.center(parts, "文字", big(160, 1120, font), 590, MAIN)


def plan2(parts, font):   # A型 主役1つ(キリンの首の骨)
    parts.append(("背景", st.bg(*tr.genre_bg(GENRE)), 0, 0, ""))
    col = column(7, 80, 46, 6, tilt=-18)
    x, y = 150, (H - col.height) // 2
    g, gp = st.glow(col, color=(255, 236, 190), radius=30, strength=0.8)
    parts.append(("光", g, x - gp, y - gp, ""))
    parts.append(("首の骨_キリン", col, x, y, ""))
    lb = label("キリン", 54, "黄")
    parts.append(("名前_キリン", lb, 40, 70, "キリン"))
    hc = column(7, 20, 30, 3, nums=False)
    hx, hy = 540, 420
    parts.append(("首の骨_人間", hc, hx, hy, ""))
    lb = label("人間", 44)
    parts.append(("名前_人間", lb, hx + hc.width // 2 - lb.width // 2, hy + hc.height + 6, "人間"))
    # 右に文字(主役に重ねない)
    tx = 900
    t1 = tr.text_layer(TOP, 92, 560, font=font)
    t2 = tr.text_layer("人間と同じ", 104, 600, font=font, kana_px=88)
    t3 = tr.text_layer("7個", 250, 600, emph="7個", font=font)
    for nm, t, cy, txt in (("上の文字", t1, 105, TOP), ("文字", t2, 235, "人間と同じ"), ("文字_7個", t3, 480, "7個")):
        t = t.crop(t.getchannel("A").getbbox())
        parts.append((nm, t, tx - t.width // 2, cy - t.height // 2, txt))
    st.chars(parts, "下", 112)
    # 霊夢は骨と重なるので外す
    parts[:] = [p for p in parts if p[0] != "霊夢"]


def plan3(parts, font):   # C型 並べる
    parts.append(("背景", st.bg(*tr.genre_bg(GENRE)), 0, 0, ""))
    st.center(parts, "上の文字", tr.text_layer(TOP, 78, 900, font=font), 46, TOP)
    row = [("mouse", "ネズミ"), ("elephant", "ゾウ"), ("whale", "クジラ"), ("giraffe", "キリン"), ("human", "人間")]
    base_y = 365   # 絵の下の線
    for i, (fn, nm) in enumerate(row):
        cx = 150 + i * 245
        hmax = 250 if fn in ("giraffe", "human") else 150
        im = icon(fn, h=hmax, w=210)
        im, pad = outline(im, 4)
        x, y = cx - im.width // 2, base_y - im.height
        if fn == "giraffe":
            fr = Image.new("RGBA", (236, 400), (0, 0, 0, 0))
            ImageDraw.Draw(fr).rounded_rectangle((4, 4, 231, 395), radius=18, outline=(255, 225, 40, 255), width=8)
            parts.append(("枠", fr, cx - 118, base_y - 270, ""))
        parts.append((f"絵_{nm}", im, x, y, ""))
        n = label(nm, 44 if fn != "giraffe" else 50, "黄" if fn == "giraffe" else "白")
        parts.append((f"名前_{nm}", n, cx - n.width // 2, base_y + 2, nm))
        k = label("7個", 46, "黄")
        parts.append((f"ラベル_{nm}", k, cx - k.width // 2, base_y + 46, "7個"))
    st.center(parts, "文字", big(170, 960, font), 610, MAIN)
    st.chars(parts, "下", 118)


PLANS = [("案1_比べ_キリンと人間", plan1, SANS),
         ("案2_主役_キリンの首の骨", plan2, ""),
         ("案3_並べ_首の骨はみんな7個", plan3, SANS)]


def main(out: str, icons: str) -> int:
    global ICONS
    ICONS = Path(icons)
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
        zp = tr.export_ymm4({}, out_dir, out_dir / "YMM4用", f"kirin{i}")
        made.append((name, Image.open(jpg), zp))
        print(jpg, zp)
    tr.contact_sheet(made, out_dir / "一覧_見本とZIP.jpg")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
