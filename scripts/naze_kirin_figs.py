"""キリンの首の回の自作の絵(区切り表の英語が「fig 〜」の番号)。
PYTHONPATH=.:scripts python scripts/naze_kirin_figs.py <区切り表> <作業フォルダ> [丸く切り抜く写真のフォルダ]
キリンはサムネと同じアイコン(scripts/kirin_icon.png)の首だけを伸び縮みさせ、骨・体・電車・家は平らな色の絵で描く。"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

from kirin_2_thumb import SL, YA, YB, giraffe as neck_giraffe
from material_collector.auto_images import numbered_keywords, safe_name
from material_collector.flat_icon import icons
from naze_shirome_figs import circle, render

IVORY, INK, NECK, CHEST, LUMB, YEL, RED = "#FFF4DA", "#3A2A1C", "#6FD0F5", "#F6A9B8", "#CFC7BA", "#FFD84A", "#FF5A5F"


def svg(w, h, body, k=5):
    return render(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{int(w * k)}" height="{int(h * k)}">{body}</svg>', int(w * k), int(h * k))


def flu(name, x, y, s, flip=False):
    t = f'translate({x + (s if flip else 0)} {y}) scale({-s / 32 if flip else s / 32} {s / 32})'
    return f'<g transform="{t}">{icons()[name]["body"]}</g>'


def lead(x0, x1, y, k=1.0):
    """骨から絵の右はしまで引く線(すぐ右に文字を置く)"""
    return (f'<path d="M{x0} {y}H{x1}" stroke="{INK}" stroke-width="{5.5 * k}"/><path d="M{x0} {y}H{x1}" stroke="#FFFFFF" stroke-width="{2.6 * k}"/>'
            f'<circle cx="{x0}" cy="{y}" r="{4.6 * k}" fill="#FFFFFF" stroke="{INK}" stroke-width="{1.6 * k}"/>')


def bone_svg(cx, y, L, w, col=IVORY):
    """縦向きの骨1個"""
    k = min(L * 0.3, w * 0.42)
    return (f'<g fill="{col}" stroke="{INK}" stroke-width="{w * 0.07:.2f}"><rect x="{cx - w * .32}" y="{y + k * .5}" width="{w * .64}" height="{L - k}"/>'
            f'<rect x="{cx - w * .5}" y="{y}" width="{w}" height="{k}" rx="{k * .4}"/><rect x="{cx - w * .5}" y="{y + L - k}" width="{w}" height="{k}" rx="{k * .4}"/></g>'
            f'<rect x="{cx - w * .285}" y="{y + k * .8}" width="{w * .57}" height="{L - k * 1.6}" fill="{col}"/>')


def gir(stretch, bones=0, chest=None, mark=False):
    """首を伸ばしたキリン。骨は首の中に7個。chest=fixed/eight で胸の骨も見せる"""
    g = neck_giraffe(stretch, 0)
    if not bones:
        return g
    # neck_giraffe は最後に余白を切るので、同じ計算で余白つきの大きさを出して位置を合わせる
    n = int((YB - YA) * stretch)
    pad = max(0, int((n - (YB - YA)) * SL)) + 10
    full = Image.new("RGBA", (1000 + pad, 1000 + n - (YB - YA)))
    raw = Image.open(Path(__file__).parent / "kirin_icon.png").convert("RGBA").getchannel("A").getbbox()
    add = n - (YB - YA)
    head = Image.open(Path(__file__).parent / "kirin_icon.png").convert("RGBA").crop((0, 0, 1000, YA)).getchannel("A").getbbox()
    top = head[1]
    right = max(raw[2] + pad, 0)
    full.alpha_composite(g, (right - g.width, top))
    y0, y1 = 262, YA + n + 70
    gap = 5
    L = (y1 - y0 - gap * (bones - 1)) / bones
    ax = lambda y: pad + 262 - SL * (YA + n - y)
    tilt = -math.degrees(math.atan(SL))
    s = ""
    for i in range(bones):
        y = y0 + i * (L + gap)
        cy = y + L / 2
        s += f'<g transform="rotate({tilt} {ax(cy)} {cy})">{bone_svg(ax(cy), y, L, 62)}</g>'
    if chest:
        x, y = ax(y1) + 14, y1 + 6
        for i in range(6):
            col = YEL if chest == "eight" and i == 0 else CHEST
            a = -62 if i else -40
            s += f'<g transform="translate({x} {y}) rotate({a})">{bone_svg(0, 0, 58, 62, col)}</g>'
            x += 64 * math.sin(math.radians(-a)); y += 64 * math.cos(math.radians(a)) * (0.9 if i < 2 else 0.35)
    if chest == "fixed":
        s += lead(ax(y0 + 3.5 * (L + gap)), right - 2, y0 + 3.5 * (L + gap), 4) + lead(ax(y1) + 120, right - 2, y1 + 72, 4)
    if chest == "eight" and mark:
        s += lead(ax(y1) + 78, right - 2, y1 + 22, 4)
    lay = render(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {full.width} {full.height}" width="{full.width}" height="{full.height}"><rect width="1" height="1" fill="#000"/><rect x="{full.width - 1}" y="{full.height - 1}" width="1" height="1" fill="#000"/>{s}</svg>', full.width, full.height)
    lay.putpixel((0, 0), (0, 0, 0, 0)); lay.putpixel((lay.width - 1, lay.height - 1), (0, 0, 0, 0))
    full.alpha_composite(lay)
    full = full.crop(full.getbbox())
    if chest and (mark or chest == "fixed"):   # 首と胸を大きく見せる: 足もとを切って、下のふちをうすく消す
        full = full.crop((0, 0, full.width, int(full.height * 0.76)))
        a, n = full.getchannel("A"), 90
        fade = Image.linear_gradient("L").resize((full.width, n)).transpose(Image.FLIP_TOP_BOTTOM)
        m = Image.new("L", full.size, 255)
        m.paste(fade, (0, full.height - n))
        full.putalpha(ImageChops.multiply(a, m))
    return full


def row(items, gap=120, arrow=True):
    """(絵, 倍率) を足もとをそろえて横に並べる"""
    ims = [im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS) for im, k in items]
    H = max(i.height for i in ims)
    out = Image.new("RGBA", (sum(i.width for i in ims) + gap * (len(ims) - 1), H))
    x = 0
    for i in ims:
        out.alpha_composite(i.transpose(Image.FLIP_LEFT_RIGHT), (x, H - i.height)); x += i.width + gap  # 進む向き(右)を向かせる
    d, x = ImageDraw.Draw(out), 0
    for i in ims[:-1]:   # 間に矢印
        x += i.width + gap
        if arrow:
            a, b, y = x - gap + 40, x - 40, H * 0.62
            for w, c in ((34, INK), (16, "#FFFFFF")):
                q = (34 - w) / 2
                d.line((a + q, y, b - 50, y), fill=c, width=w)
                d.polygon([(b - q * 1.5, y), (b - 66 + q * .7, y - 52 + q * 1.7), (b - 66 + q * .7, y + 52 - q * 1.7)], fill=c)
    return out


def human(mark=False, line=False):
    """横から見た人の頭と首。首の中に7個の骨。mark で7番目だけ黄色く出っ張る"""
    skin = "#F7C9A4"
    s = (f'<g stroke="{INK}" stroke-width="5" stroke-linejoin="round" fill="{skin}">'
         '<path d="M96 150C96 190 92 214 70 226C40 240 26 270 24 326H252C252 270 238 236 196 224C182 220 180 200 182 168"/>'
         '<path d="M150 14C92 14 66 52 68 92C70 126 84 150 100 160L176 176C206 178 220 168 220 150L222 134C234 130 238 124 230 112L222 96C224 50 200 14 150 14Z"/></g>'
         f'<path d="M150 12C88 12 62 54 66 96C68 122 78 142 92 152C108 148 110 120 124 108C140 96 150 74 156 58C176 66 200 66 218 74C214 34 190 12 150 12Z" fill="#4A3326"/>'
         f'<circle cx="198" cy="100" r="6" fill="{INK}"/><path d="M200 144q10 3 18-1" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
         f'<path d="M24 326C26 270 40 240 70 228C100 252 170 252 196 226C238 238 252 270 252 326Z" fill="#5B8DB8" stroke="{INK}" stroke-width="5"/>')
    for i in range(7):
        x, y = 130 - i * 1.2, 142 + i * 14.6
        if i == 6 and mark:
            s += f'<rect x="{x - 48}" y="{y - 2}" width="66" height="17" rx="6" fill="{YEL}" stroke="{INK}" stroke-width="3"/>'
        else:
            s += f'<rect x="{x - 17}" y="{y}" width="35" height="12.500" rx="4" fill="{IVORY}" stroke="{INK}" stroke-width="2.500"/>'
    s += lead(136, 275, 142 + 2 * 14.6 + 6) if not mark and line else lead(130, 275, 142 + 6 * 14.6 + 6) if mark else ""
    return svg(276, 330, s, 3)


def spine(kind, line=False):
    """前から見た背骨。首=水色 胸=ピンク(肋骨つき) 腰=灰。全身は zones/shift、上半分は rib7/eight/normal/sloth"""
    full = kind in ("zones", "shift")
    n_neck, n_ch = 7, 12 if full else 6
    st, w = 12, 26
    tot = n_neck + n_ch + (5 if full else 0)
    y = lambda i: 62 + i * st
    H = y(tot) + 6
    s = f'<g fill="#FFFFFF" fill-opacity="0.160"><circle cx="110" cy="30" r="32"/><path d="M96 58H124V{y(6)}C190 {y(6)} 204 {y(9)} 206 {y(12)}V{H}H14V{y(12)}C16 {y(9)} 30 {y(6)} 96 {y(6)}Z"/></g>'
    s += f'<path d="M110 4C86 4 80 24 84 38C86 46 94 46 96 58H124C126 46 134 46 136 38C140 24 134 4 110 4Z" fill="{IVORY}" stroke="{INK}" stroke-width="2"/><circle cx="100" cy="32" r="6" fill="{INK}"/><circle cx="120" cy="32" r="6" fill="{INK}"/>'
    def rib(i, col, k=1.0, sw=5):
        yy = y(i) + st / 2
        W = (34 + min(i - 6, 7) * 5.5) * k + 14
        out = ""
        for q in (1, -1):
            d = f'M{110 + q * 12} {yy}C{110 + q * W} {yy - 6} {110 + q * (W + 8)} {yy + 16 * k} {110 + q * W * .72} {yy + 26 * k}'
            out += f'<path d="{d}" stroke="{INK}" stroke-width="{sw + 3}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
        return out
    first = {"rib7": 6, "shift": 6, "eight": 8, "sloth": 9}.get(kind, 7)
    last = 18 if full else 12
    for i in range(first, last + 1):
        if i == 6:
            s += rib(i, RED, 0.62)
        elif kind == "shift" and i == 18:
            s += rib(i, RED, 0.4)
        else:
            s += rib(i, "#FFE3E8")
    for i in range(tot):
        col = NECK if i < 7 else CHEST if i < 19 else LUMB
        if kind in ("eight", "sloth") and 7 <= i < first:
            col = YEL
        if (kind in ("rib7", "shift") and i == 6) or (kind == "shift" and i == 18):
            col = RED
        s += f'<rect x="{110 - w / 2}" y="{y(i)}" width="{w}" height="{st - 2.2}" rx="3" fill="{col}" stroke="{INK}" stroke-width="1.600"/>'
    if line:
        s += lead(150, 219, y(18) + 12, 1.4) if full else lead(112, 219, y(7) + 5)
    return svg(220, H, s, 4 if full else 5)


def arm():
    """首の肋骨(赤)が、腕へ向かう神経(黄)を押している"""
    s = f'<g fill="#F7C9A4" stroke="{INK}" stroke-width="3.500" stroke-linejoin="round"><path d="M86 70V96C50 100 34 116 32 146V240H168V150L214 214C222 224 240 214 234 202L186 122C172 102 150 98 114 96V70Z"/><circle cx="100" cy="42" r="36"/></g>'
    s += f'<path d="M64 40C62 8 138 8 136 40C120 30 84 30 64 40Z" fill="#4A3326"/><circle cx="88" cy="46" r="3.500" fill="{INK}"/><circle cx="112" cy="46" r="3.500" fill="{INK}"/><path d="M92 62q8-7 16 0" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    for i in range(12):
        s += f'<rect x="91" y="{80 + i * 11}" width="18" height="9" rx="2.500" fill="{NECK if i < 4 else CHEST}" stroke="{INK}" stroke-width="1.500"/>'
    nerve = "M106 92C130 98 150 112 166 134L222 208"
    s += f'<path d="{nerve}" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="{nerve}" stroke="{YEL}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    rib = "M108 118C128 122 142 116 146 102"
    s += f'<path d="{rib}" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="{rib}" stroke="{RED}" stroke-width="8.500" fill="none" stroke-linecap="round"/>'
    for x, y in ((236, 182), (246, 214), (206, 226)):
        s += f'<path d="M{x} {y}l9-11-2 9 8-1-10 12 2-9z" fill="{YEL}" stroke="{INK}" stroke-width="1.500"/>'
    return svg(266, 242, s + lead(140, 265, 108), 4)


def train(kind):
    n, w = {"base": (4, 60), "many": (8, 60), "long": (4, 124)}[kind]
    s, x = "", 2
    for i in range(n):
        s += f'<rect x="{x}" y="4" width="{w}" height="38" rx="5" fill="#4C8FD0" stroke="{INK}" stroke-width="2.500"/><rect x="{x + 1.5}" y="29" width="{w - 3}" height="5" fill="#FFD84A"/>'
        k = max(2, round(w / 28)); ww = (w - 10) / k
        for j in range(k):
            s += f'<rect x="{x + 6 + j * ww}" y="11" width="{ww - 3}" height="13" rx="2" fill="#E8F6FF"/>'
        for q in (14, w - 14):
            s += f'<circle cx="{x + q}" cy="45" r="6" fill="#555" stroke="{INK}" stroke-width="2.500"/>'
        x += w
        if i < n - 1:
            s += f'<rect x="{x}" y="34" width="6" height="4" fill="{INK}"/>'
        x += 6
    return svg(x - 2, 54, s, 3.2)


def house(on):
    s = f'<path d="M20 74L180 8L340 74Z" fill="#B5543C" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    for i, ic in enumerate(("cooking", "bathtub", "door")):
        x = 34 + i * 98
        s += f'<rect x="{x}" y="74" width="98" height="112" fill="{"#FFE9A8" if on else "#2A2F3C"}" stroke="{INK}" stroke-width="4"/>'
        s += f'<g opacity="{1 if on else .32}">{flu(ic, x + 25, 130, 50)}</g>'
        s += f'<path d="M{x + 49} 76v12" stroke="{INK if on else "#8A8F9C"}" stroke-width="3"/><circle cx="{x + 49}" cy="98" r="11" fill="{"#FFD23A" if on else "#5A6070"}" stroke="{INK}" stroke-width="2.500"/>'
        if on:
            for a in range(20, 170, 32):
                c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
                s += f'<path d="M{x + 49 + 15 * c} {98 + 15 * d}L{x + 49 + 21 * c} {98 + 21 * d}" stroke="#F0A500" stroke-width="3" stroke-linecap="round"/>'
    sw = f'<path d="M36 110V60H{118 + 34 + 245}V76M{118 + 83} 60V76M{118 + 181} 60V76" stroke="{"#FFD23A" if on else "#8A8F9C"}" stroke-width="5" fill="none"/>'
    b = f'<rect x="3" y="100" width="66" height="86" rx="9" fill="#F5F3EC" stroke="{INK}" stroke-width="4"/><rect x="21" y="114" width="30" height="58" rx="5" fill="#D9D5C8" stroke="{INK}" stroke-width="3"/><rect x="23.500" y="{117 if on else 143}" width="25" height="26" rx="4" fill="{"#5BD07A" if on else "#8B8F98"}"/>'
    return svg(480, 190, f'<g transform="translate(118 0)">{s}</g>{sw}{b}', 4)


def dots(a, b=0):
    s = ""
    for i in range(100):
        c = RED if i < a else "#FFA9AB" if i < b else "#DCE6EE"
        x, y = i % 10 * 20 + 10, i // 10 * 20 + 10
        s += f'<circle cx="{x}" cy="{y}" r="8.200" fill="{c}" stroke="{INK}" stroke-width="1.200"/>'
    return svg(200, 200, s, 4)


def bones(n, per=5, rows=5):
    """骨の数を1個ずつ数えられる絵。いつも5×5の大きさ(少ない数は上から)"""
    s = '<rect width="190" height="150" rx="10" fill="#2F6FA8"/>'
    for i in range(n):
        s += bone_svg(23 + i % per * 36, 8 + i // per * 28, 22, 24)
    return svg(190, 150, s, 5)


def line_bones(n):
    return svg(n * 30 + 4, 40, "".join(bone_svg(17 + i * 30, 4, 32, 25, RED if i >= 7 else IVORY) for i in range(n)), 5)


def ruler():
    """28センチの骨と30センチの定規を同じ縮尺で"""
    b = bone_svg(0, 0, 280, 62)
    s = f'<g transform="translate(12 40) rotate(-90)">{b}</g>'
    s += f'<rect x="4" y="96" width="300" height="42" rx="3" fill="#FFD84A" stroke="{INK}" stroke-width="3"/>'
    for i in range(31):
        s += f'<path d="M{4 + i * 10} 96v{20 if i % 10 == 0 else 14 if i % 5 == 0 else 8}" stroke="{INK}" stroke-width="{2 if i % 5 == 0 else 1.2}"/>'
    for v in (10, 20, 30):
        s += f'<text x="{4 + v * 10 - (4 if v == 30 else 0)}" y="133" font-size="15" font-weight="900" text-anchor="{"end" if v == 30 else "middle"}" font-family="Noto Sans CJK JP,Noto Sans JP,sans-serif" fill="{INK}">{v}</text>'
    return svg(310, 142, s, 4)


def reach():
    """葉のある高さと、口の届く高さ(キリン4.5m・クーズー2m)を同じ縮尺で。1m=100"""
    g = gir(3)
    k = 455 / g.height
    base = svg(900, 590, f'<path d="M430 585L446 330L392 250M446 330L520 240M446 400L470 300" stroke="#7A5230" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
               '<g fill="#5FA845"><ellipse cx="450" cy="196" rx="205" ry="56"/><ellipse cx="345" cy="222" rx="110" ry="36"/><ellipse cx="560" cy="222" rx="115" ry="36"/><ellipse cx="450" cy="160" rx="120" ry="42"/></g>'
               '<g fill="#7CC45C"><ellipse cx="430" cy="172" rx="120" ry="26"/><ellipse cx="540" cy="200" rx="70" ry="18"/></g>'
               f'<g stroke="#FFFFFF" stroke-width="5" stroke-dasharray="14 11"><path d="M4 137H330"/><path d="M590 388H896"/></g><path d="M4 585H896" stroke="#C7A56B" stroke-width="10"/>' + flu("deer", 640, 366, 222), 2)
    gi = g.resize((int(g.width * k * 2), int(g.height * k * 2)), Image.LANCZOS).transpose(Image.FLIP_LEFT_RIGHT)
    base.alpha_composite(gi, (30, base.height - 10 - gi.height))
    out = Image.new("RGBA", (base.width + 200, base.height))   # 地面を左右へのばす
    out.alpha_composite(base, (100, 0))
    ImageDraw.Draw(out).line((0, base.height - 10, out.width, base.height - 10), fill="#C7A56B", width=20)
    return out


def neuron():
    s = '<g stroke="#8E6BD8" stroke-width="7" fill="none" stroke-linecap="round"><path d="M50 50L22 20M50 50L14 54M50 50L30 84M50 50L62 14M50 50L84 34"/><path d="M50 50C90 70 110 80 150 82" stroke-width="9"/><path d="M150 82l24-16M150 82l28 4M150 82l18 20"/></g><circle cx="50" cy="50" r="20" fill="#A98BEE" stroke="#5B3FA0" stroke-width="3"/><circle cx="50" cy="50" r="7" fill="#5B3FA0"/>'
    return svg(184, 108, s, 5)


def cells():
    s = "".join(f'<circle cx="{x}" cy="{y}" r="26" fill="#9BE3B4" stroke="#2F7D4F" stroke-width="3"/><circle cx="{x}" cy="{y}" r="9" fill="#2F7D4F"/>' for x, y in ((40, 34), (84, 34), (62, 72), (106, 72), (20, 74)))
    return svg(136, 104, s, 6)


def embryo():
    s = (f'<circle cx="100" cy="100" r="96" fill="#FFD9D2" fill-opacity="0.350" stroke="#FFC2B8" stroke-width="4"/><path d="M92 40C50 38 36 78 62 96C74 104 72 116 70 128C66 160 110 178 140 156C158 142 154 116 136 120C124 122 126 138 114 138C104 138 104 124 112 112C132 82 128 42 92 40Z" fill="#F7A99A" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
         f'<circle cx="78" cy="72" r="6" fill="{INK}"/>')
    for i in range(7):
        a = math.radians(-32 + i * 12)
        s += f'<circle cx="{74 + 51 * math.cos(a)}" cy="{86 + 56 * math.sin(a)}" r="4.600" fill="{NECK}" stroke="{INK}" stroke-width="1.500"/>'
    return svg(200, 200, s, 4)


def maru(x, foot, neck, mood="smile"):
    """まるい人(首の長さを変えられる)。足もとの中心と、首の長さ"""
    hy = foot - 118 - neck
    s = f'<g stroke="{INK}" stroke-linecap="round" fill="none">'
    for w, c in ((27, INK), (21, "#fff")):
        s += f'<path d="M{x - 9} {foot - 40}V{foot - 12}M{x + 9} {foot - 40}V{foot - 12}M{x - 14} {foot - 72}L{x - 30} {foot - 46}M{x + 14} {foot - 72}L{x + 30} {foot - 46}" stroke="{c}" stroke-width="{w * .62}"/>'
        s += f'<path d="M{x} {foot - 70}V{hy + 20}" stroke="{c}" stroke-width="{w * .8}"/><path d="M{x} {foot - 66}V{foot - 42}" stroke="{c}" stroke-width="{w + 14}"/>'
    s += "</g>"
    s += f'<circle cx="{x}" cy="{hy}" r="36" fill="#fff" stroke="{INK}" stroke-width="3.500"/><circle cx="{x - 5}" cy="{hy - 1}" r="4" fill="{INK}"/><circle cx="{x + 17}" cy="{hy - 1}" r="4" fill="{INK}"/><ellipse cx="{x - 14}" cy="{hy + 10}" rx="6" ry="3.500" fill="#FFB9B9"/><ellipse cx="{x + 26}" cy="{hy + 10}" rx="5" ry="3.500" fill="#FFB9B9"/>'
    s += f'<path d="M{x} {hy + 13}q6 {6 if mood == "smile" else -6} 12 0" stroke="{INK}" stroke-width="3.500" fill="none" stroke-linecap="round"/>'
    return s


def talk():
    """首の長い人がキリンと目を合わせる"""
    out = svg(620, 470, maru(120, 466, 225) + '<rect x="619" y="469" width="1" height="1" fill="#000"/><rect width="1" height="1" fill="#000"/>', 2)
    g = gir(3)
    g = g.resize((int(g.width * 780 / g.height), 780), Image.LANCZOS)
    out.alpha_composite(g, (out.width - g.width - 20, out.height - 780))
    return out.crop(out.getbbox())


def doorneck():
    s = '<rect x="150" y="4" width="330" height="462" fill="#D8C6A4"/><path d="M150 4H480V466" stroke="#3A2A1C" stroke-width="4" fill="none"/>'
    s += f'<rect x="250" y="250" width="130" height="216" fill="#3B2E26" stroke="#8A5A34" stroke-width="12"/>'
    s = s.replace('x="150" y="4" width="330"', 'x="190" y="4" width="290"').replace("M150 4", "M190 4")
    s += maru(150, 466, 200, "sad")
    s += f'<path d="M190 100l12-26 6 20 22-10-12 20 22 8-22 8 10 20-20-10-8 22z" fill="{YEL}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    return svg(484, 470, s, 2.2)


def long_bones(n):
    """1個1個を長くした首の骨(line_bones の2倍の長さの骨を、横向きに並べる)"""
    s = "".join(f'<g transform="translate({4 + i * 62} 20) rotate(-90)">{bone_svg(0, 0, 58, 25)}</g>' for i in range(n))
    return svg(n * 62 + 4, 40, s, 4)


def heads(n, on=None):
    """キリンを n 頭並べる。on 頭より後ろは薄くする"""
    g = gir(3)
    g = g.resize((int(g.width * 300 / g.height), 300), Image.LANCZOS)
    off = g.copy()
    off.putalpha(g.getchannel("A").point(lambda v: int(v * 0.3)))
    per = 12 if n > 12 else n
    out = Image.new("RGBA", (per * 250, -(-n // per) * 330))
    for i in range(n):
        out.alpha_composite(g if on is None or i < on else off, (i % per * 250 + 8, i // per * 330 + 15))
    return out.crop(out.getbbox())


def mammals():
    n = ("mouse", "elephant", "whale", "dog", "horse", "monkey", "lion", "rabbit", "bat", "giraffe")
    k = [m for m in n if m in icons()]
    return svg(5 * 40, 80, "".join(flu(m, i % 5 * 40 + 3, i // 5 * 40 + 3, 34) for i, m in enumerate(k)), 7)


def make(spec, photos):
    k, *a = spec.split()
    if k == "giraffe":   # 首の倍率 骨の数 fixed/eight left
        fl = {"right", "lead"} & set(a)
        b = [q for q in a if q not in fl]
        g = gir(float(b[0]), int(b[1]) if len(b) > 1 else 0, b[2] if len(b) > 2 else None, "lead" in fl)
        return g.transpose(Image.FLIP_LEFT_RIGHT) if "right" in fl else g
    if k == "necklen":   # 首の長さを示す両矢印つき
        g = gir(3)
        d = ImageDraw.Draw(g)
        for w, c in ((22, INK), (12, YEL)):
            q = (22 - w) / 2
            d.line((430, 205 + q, 430, 610 - q), fill=c, width=w)
            for y, t in ((180 + q * 1.6, 1), (635 - q * 1.6, -1)):
                r = 34 - q
                d.polygon([(430, y), (430 - r, y + t * r * 1.3), (430 + r, y + t * r * 1.3)], fill=c)
        return g
    if k == "photo":
        p = photos / f"{a[0]}.jpg" if photos else None
        return circle(p) if p and p.exists() else None
    if k == "herd":
        return row([(gir(1.2), 1), (gir(1.5), 1), (gir(2.3), 1)], 200, False)
    if k == "evo":
        return row([(gir(1.1), 1), (gir(1.9), 1), (gir(3), 1)], 300)
    if k == "lamarck":
        return row([(gir(1.1), 1), (gir(2.4), 1), (gir(2.4), 0.55)], 420)
    if k == "grow":
        return row([(gir(1.5, 7), 0.5), (gir(3, 7), 1)], 960)
    f = {"human": lambda: human("mark" in a, "lead" in a), "spine": lambda: spine(a[0], "lead" in a), "arm": arm, "train": lambda: train(a[0]), "house": lambda: house(a[0] == "on"),
         "dots": lambda: dots(*map(int, a)), "bones": lambda: bones(int(a[0])), "row": lambda: line_bones(int(a[0])),
         "rowlong": lambda: long_bones(int(a[0])), "heads": lambda: heads(*map(int, a)),
         "bone1": lambda: svg(310, 70, f'<g transform="translate(12 35) rotate(-90)">{bone_svg(0, 0, 280, 62)}</g>', 4), "ruler": ruler, "reach": reach, "neuron": neuron, "cells": cells, "embryo": embryo, "talk": talk, "doorneck": doorneck, "mammals": mammals}
    return f[k]()


if __name__ == "__main__":
    table, out = Path(sys.argv[1]), Path(sys.argv[2]) / "選んだ画像"
    photos = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    out.mkdir(parents=True, exist_ok=True)
    done = {}
    for r in numbered_keywords(table.read_text(encoding="utf-8")):
        if not r["en"].startswith("fig "):
            continue
        spec = r["en"][4:].strip()
        if spec not in done:
            done[spec] = make(spec, photos)
        if done[spec] is None:
            print("★写真がない:", r["no"], spec)
            continue
        for old in out.glob(f"{r['no']:03d}_*"):
            old.unlink()
        done[spec].save(out / f"{r['no']:03d}_{safe_name(r['ja'])}.png")
    print("自作の絵:", len(done), "種類")
