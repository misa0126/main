"""ゾウとがんの回(2回目)の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_zou_gan_2_figs.py scripts/naze_zou_gan_2_scenes.txt <作業フォルダ>
色: 薄赤=傷・がん、水色(青)=見張り番、オレンジ=人間とみかん。前の版 naze_zou_gan_figs.py の部品に、みかん箱・細胞100個・ゾウの図を足した"""
import importlib.util, random, re
from pathlib import Path

spec = importlib.util.spec_from_file_location("z1", Path(__file__).with_name("naze_zou_gan_figs.py"))
z = importlib.util.module_from_spec(spec)
spec.loader.exec_module(z)
os_, g, W, INK = z.os_, z.g, z.W, z.INK
F = os_.FIG
C, BAD, DIE = z.cell(), z.bad(), z.dying()
W3 = 'stroke="#fff" stroke-width="3" stroke-linejoin="round"'


def ele(red=False, flip=True):
    """「fluent elephant」と同じゾウ(幅164・高さ136。flip で右向き)"""
    from material_collector.flat_icon import icons
    b = icons()["elephant"]["body"]
    if red:
        b = re.sub(r"#[0-9a-fA-F]{6}", lambda m: {"#d3d3d3": "#F7A6A2", "#636363": "#9E2F2F"}.get(m[0].lower(), "#E05550" if m[0].lower() != "#1c1c1c" else m[0]), b)
    return f'<g transform="translate({164 if flip else 0} 0) scale({-5.45 if flip else 5.45} 5.45) translate(-1 -3.5)">{b}</g>'


def ele_cells():
    q, dots = random.Random(5), ""
    for j in range(12):
        for i in range(17):
            dots += f'<circle cx="{i*12+(j%2)*6+2}" cy="{j*12+6}" r="5.6" fill="{q.choice(("#F8DDB0","#FFD08A","#F3C08C"))}"/><circle cx="{i*12+(j%2)*6+2}" cy="{j*12+6}" r="2.2" fill="#D99A5B"/>'
    body = 'M20 80Q18 24 80 22Q106 18 122 28Q138 12 160 22Q184 32 184 64V96Q185 104 192 102L198 100Q202 112 190 116Q170 118 168 98V78Q160 84 146 82V134H118V106H70V134H42V108Q22 100 20 80Z'
    s = f'<defs><clipPath id="e"><path d="{body}"/></clipPath></defs><path d="M22 66Q8 74 10 96" stroke="#F3C08C" stroke-width="6" fill="none" stroke-linecap="round"/><g clip-path="url(#e)"><rect width="210" height="140" fill="#B9763A"/>{dots}</g><path d="{body}" fill="none" {W3}/>'
    return ("0 6 208 136", s + f'<path d="M122 34Q100 30 98 56Q98 82 118 86Q136 80 138 58" fill="none" stroke="#7A4B22" stroke-width="3.5"/><circle cx="158" cy="46" r="5" fill="{INK}"/><path d="M166 72Q178 84 186 78" stroke="#FFF8E6" stroke-width="7" fill="none" stroke-linecap="round"/>')


def ele20():
    return ("-2 0 268 196", "".join(g(i % 5 * 53, i // 5 * 49, ele(i == 7, False), .28) for i in range(20)))


def dish(n):
    """細胞100個のうち n 個が消えた"""
    q = random.Random(n + 2)
    gone = set(q.sample(range(100), n))
    s = '<rect x="-10" y="-10" width="220" height="220" rx="16" fill="#1B2340" opacity=".88" stroke="#fff" stroke-width="4"/>'
    for i in range(100):
        x, y = i % 10 * 20 + 10, i // 10 * 20 + 10
        s += f'<circle cx="{x}" cy="{y}" r="7.6" fill="none" stroke="#7FE0FF" stroke-width="2.4" stroke-dasharray="4 3"/>' if i in gone else f'<circle cx="{x}" cy="{y}" r="8.6" fill="#F8DDB0"/><circle cx="{x}" cy="{y}" r="3.6" fill="#D99A5B"/>'
    return ("-13 -13 226 226", s)


def mikan(x, y, c="#FF9B2E", mold=0, band=False):
    s = f'<circle cx="0" cy="0" r="17" fill="{c}" stroke="#C9661A" stroke-width="1.6"/><path d="M-4 -13Q0 -17 4 -13Q0 -10 -4 -13Z" fill="#4E9A4A"/><path d="M-9 -4Q-7 -10 -2 -10" stroke="#FFD49A" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if mold:
        s += '<path d="M-6 4Q-10 -4 0 -5Q11 -6 11 3Q12 12 2 12Q-6 13 -6 4Z" fill="#6E8F7A" stroke="#fff" stroke-width="1.4"/><circle cx="1" cy="2" r="2" fill="#D9E8DD"/><circle cx="6" cy="6" r="1.6" fill="#D9E8DD"/>' if mold > 1 else '<path d="M-3 3Q-4 -4 4 -3Q11 -1 9 5Q5 10 0 8Z" fill="#9C5A26"/>'
    if band:
        s += '<g transform="rotate(-28)"><rect x="-13" y="-1" width="26" height="9" rx="4" fill="#FFE3C4" stroke="#B98A5E" stroke-width="1"/><rect x="-4" y="-1" width="8" height="9" fill="#fff"/></g>'
    return f'<g transform="translate({x} {y})">{s}</g>'


def box(kind):
    """上の開いた段ボール箱。0=空 1=1個だけ傷んだ 2=カビだらけ 3=傷んだ1個を捨てた 4=手当て"""
    s = f'<path d="M8 46L-10 22L34 14L46 46ZM182 46L200 22L156 14L144 46Z" fill="#C98F55" {W}/><rect x="8" y="22" width="174" height="60" fill="#6B4424"/>'
    pos = [(30 + i * 32.5, 34) for i in range(5)] + [(30 + i * 32.5, 60) for i in range(5)]
    if kind:
        for i, (x, y) in enumerate(pos):
            if kind == 3 and i == 7:
                s += f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="#7FE0FF" stroke-width="3" stroke-dasharray="6 5"/>'
                continue
            m = {1: 1 if i == 7 else 0, 2: 2 if i in (1, 2, 3, 6, 7, 8) else 0}.get(kind, 0)
            s += mikan(x, y, mold=m, band=kind == 4 and i == 7)
    s += f'<path d="M4 78H186L180 142H10Z" fill="#D9A05B" {W3}/><text x="95" y="122" font-family="Noto Sans JP, Noto Sans CJK JP" font-weight="900" font-size="32" text-anchor="middle" fill="#A8541A">みかん</text>'
    return ("-14 8 218 138", s)


def tube():
    return ("0 0 60 130", f'<path d="M14 12H46V104Q46 122 30 122Q14 122 14 104Z" fill="#F4F8FC" {W3}/><path d="M17 52H43V103Q43 118 30 118Q17 118 17 103Z" fill="#C8323C"/><rect x="9" y="4" width="42" height="15" rx="5" fill="#7A4FB0" {W}/><path d="M22 58V98" stroke="#F08A8A" stroke-width="4" stroke-linecap="round"/>')


def vs100():
    s = g(0, 74, C, .9) + '<path d="M64 98H86M86 98l-8 -7M86 98l-8 7" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s += "".join(g(104 + i % 10 * 20, i // 10 * 20, C, .36) for i in range(100))
    return ("-4 -4 312 208", s)


def lif8(on):
    s = ""
    for i in range(8):
        live = on and i == 5
        c1, c2 = ("#7BC67B", "#4E9A6A") if live else ("#8A8F99", "#A9AEB8")
        vb, h = os_.helix(c1, c2)
        s += g(i * 74, 0, h + ("" if live else z.crack(50, 56, 1.8)), .92)
    return ("10 -2 584 108", s)


def fixed():
    return ("-3 -3 58 56", C + '<g transform="translate(26 26) rotate(-32)"><rect x="-19" y="-7" width="38" height="14" rx="6" fill="#FFB98A" stroke="#fff" stroke-width="1.6"/><rect x="-6" y="-7" width="12" height="14" fill="#FFE9D6"/></g>')


def grow():
    """体が大きくなるほど見張り番も増える(4段)"""
    s = ""
    for i, (k, n) in enumerate(((.24, 1), (.42, 3), (.66, 6), (.95, 10))):
        x = (0, 66, 176, 340)[i]
        s += g(x, 206 - 136 * k, ele(), k)
        w = min(n, 5)
        for j in range(n):
            s += g(x + 82 * k - w * 13 + j % 5 * 26, 206 - 136 * k - 34 - j // 5 * 30, z.guard(), .4)
    return ("-6 -2 560 214", s + '<path d="M-2 208H548" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')


def ele_gone():
    return ("-4 -4 172 144", f'<g opacity=".45">{ele(flip=False)}</g><path d="M30 14L134 126M134 14L30 126" stroke="#FF8082" stroke-width="9" stroke-linecap="round"/>')


def sizes():
    s = ""
    for x, k, n in ((0, .22, 1), (56, .42, 2), (152, .72, 4)):
        s += g(x, 110 - 136 * k, ele(), k) + "".join(f'<circle cx="{x+k*(60+i*22)}" cy="{110-136*k+k*(62+(i%2)*22)}" r="{max(3.4, 8*k)}" fill="#FF5A5A" stroke="#fff" stroke-width="1.4"/>' for i in range(n))
    return ("-4 6 304 108", s)


F.update({
    "cells12": z.grid([C] * 12, 4), "cells12d": z.grid([DIE if i in (1, 4, 6, 11) else C for i in range(12)], 4),
    "vs100": vs100(), "ele20": ele20(), "ele_cells": ele_cells(), "ele_gone": ele_gone(), "tube": tube(), "fixed": fixed(), "grow": grow(), "sizes": sizes(),
    "dish3": dish(3), "dish7": dish(7), "dish15": dish(15), "lif8a": lif8(False), "lif8b": lif8(True),
    **{f"mikan{k}": box(k) for k in range(5)},
})
if __name__ == "__main__":
    os_.main()


def helix_bg(path):
    """「生き返った遺伝子」の章の下地(DNAのらせん。写真はどれも透かし入りだったので描く)"""
    import math
    from PIL import Image, ImageDraw, ImageFilter
    from material_collector.zukai import mute_photo
    im = Image.new("RGB", (1920, 1080), "#0C2A44")
    for cy, amp, wid, blur, col in ((250, 130, 520, 16, "#1F5C86"), (640, 230, 760, 0, "#4FB3DE")):
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        f = lambda x, p: cy + amp * math.sin(2 * math.pi * x / wid + p) - (x - 960) * .18
        for x in range(-40, 1980, 42):
            d.line((x, f(x, 0), x, f(x, math.pi)), fill=col + "B0", width=9)
        for p in (0, math.pi):
            for x in range(-40, 1980, 2):
                y = f(x, p); r = 19 + 8 * math.cos(2 * math.pi * x / wid + p)
                d.ellipse((x - r, y - r, x + r, y + r), fill=col)
        if blur:
            lay = lay.filter(ImageFilter.GaussianBlur(blur))
        im.paste(lay, (0, 0), lay)
    im = mute_photo(im).convert("RGB").filter(ImageFilter.GaussianBlur(7))
    im.point(lambda v: v * .7).save(path, quality=90)


if __name__ == "__main__":
    import sys as _s
    from pathlib import Path as _P
    from material_collector.auto_images import numbered_keywords as _n
    _no = next(r["no"] for r in _n(_P(_s.argv[1]).read_text(encoding="utf-8")) if "青いDNA" in r["ja"])
    helix_bg(_P(_s.argv[2]) / "選んだ画像" / f"{_no:03d}_下地_青いDNAのらせん_自作.jpg")
