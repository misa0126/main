"""「知れば世界が面白くなる。」のチャンネルアイコンの案。サムネと同じ字・色・絵の具の背景にそろえる(2026年12月23日)。
PYTHONPATH=. python scripts/channel_icon.py <出力フォルダ> <今のアイコン.png> <並べて見るサムネ.jpg>"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from material_collector import thumb_kata as k, thumb_rui as tr
from material_collector.thumb_haikei import egaku
from scripts.tako_shinzou_thumb import svg

N = 720
OX = (1280 - N) // 2          # 1280×720 の真ん中の正方形を使う


def bg(c0, c1, c2, seed):
    return egaku(f'<defs><radialGradient id="g" cx=".5" cy=".42" r=".45"><stop offset="0" stop-color="{c0}"/><stop offset=".55" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient></defs><rect width="1280" height="720" fill="url(#g)"/>', seed, wash=.4, dark=.25).crop((OX, 0, OX + N, N))


def ring(front):
    d = "M52 118A150 46 -20 0 0 334 15" if front else "M52 118A150 46 -20 0 1 334 15"
    s = f'<path d="{d}" fill="none" stroke="#1a0d05" stroke-width="17" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#FF9A2B" stroke-width="10" stroke-linecap="round"/>'
    if front:
        s += '<circle cx="334" cy="17" r="21" fill="#FFB347" stroke="#1a0d05" stroke-width="5"/>'
    return svg((0, -70, 386, 270), s, N)


def globe(d):
    land = ('<path d="M40 62Q58 34 92 30Q104 48 84 60Q90 78 70 84Q64 104 50 94Q34 84 40 62ZM70 112Q94 104 104 124Q100 150 84 172Q70 160 72 140Q62 126 70 112ZM116 40Q146 26 170 52Q184 70 176 92Q160 84 150 96Q160 118 146 142Q130 148 126 122Q108 108 116 88Q126 74 112 62ZM160 140Q176 134 180 146Q170 160 160 154Z" fill="#5CC04A"/>')
    im = svg((0, 0, 200, 200), '<defs><radialGradient id="o" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#7FD6FF"/><stop offset=".55" stop-color="#1E86DC"/><stop offset="1" stop-color="#0B3E8C"/></radialGradient><clipPath id="c"><circle cx="100" cy="100" r="92"/></clipPath></defs>'
             f'<circle cx="100" cy="100" r="92" fill="url(#o)"/><g clip-path="url(#c)">{land}</g><ellipse cx="66" cy="44" rx="26" ry="14" fill="#fff" opacity=".35" transform="rotate(-30 66 44)"/>', d)
    return k.outlined(im, 7)


def mid(img, lay, cx, cy):
    l, t, r, b = lay.getchannel("A").point(lambda v: 255 if v > 235 else 0).getbbox()
    tmp = Image.new("RGBA", img.size, (0, 0, 0, 0)); tmp.paste(lay, (int(cx - (l + r) / 2), int(cy - (t + b) / 2))); img.alpha_composite(tmp)


def word(t, size, color, edge):
    """影なしの太い字(黒ふち+外に細い白ふち)。小さくしても黒くつぶれないように、サムネより影を軽くする"""
    f = ImageFont.truetype(k.SANS, size); im = Image.new("RGBA", (size * 2, size * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for w, c in ((edge * 1.5, "white"), (edge, "#140c08"), (0, color)):
        d.text((size, size), t, font=f, fill=c, stroke_width=int(w), stroke_fill=c, anchor="mm")
    return im.crop(im.getchannel("A").getbbox())


def icons():
    a = bg("#6FE0E6", "#1F93A3", "#0B4A5A", 3)          # 今の形のまま、字と質感だけサムネに
    mid(a, ring(False), 360, 360)
    mid(a, word("世", 285, "#E8202A", 17), 360, 212); mid(a, word("界", 285, "white", 17), 360, 508)
    a.alpha_composite(ring(True), (0, (N - ring(True).height) // 2))
    b = bg("#7FD0F0", "#2476B8", "#0B2A58", 5)          # 地球と2人
    mid(b, globe(430), 360, 250)
    mid(b, tr.face("reimu", "驚き", 300), 218, 480); mid(b, tr.face("marisa", "驚き", 300), 492, 470)
    c = bg("#FFD25A", "#E8871E", "#7A2C0A", 8)          # 地球に「？」
    mid(c, globe(560), 360, 360); mid(c, word("？", 560, "#E8202A", 22), 372, 360)
    return [("A_世界", a), ("B_地球と2人", b), ("C_地球とはてな", c)]


def circle(im, d):
    m = Image.new("L", (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    im = im.convert("RGBA").resize((d, d), Image.LANCZOS); m = m.resize((d, d), Image.LANCZOS); im.putalpha(m); return im


if __name__ == "__main__":
    out = Path(sys.argv[1]); made = icons()
    for n, im in made:
        im.convert("RGB").resize((800, 800), Image.LANCZOS).save(out / f"icon_{n}.png")
    old = Image.open(sys.argv[2]).convert("RGBA")
    old = old.crop((10, 9, 151, 150))      # 丸の所だけ
    th = Image.open(sys.argv[3]).resize((336, 189), Image.LANCZOS)
    sh = Image.new("RGB", (1520, 700), "white"); d = ImageDraw.Draw(sh); f = lambda s: ImageFont.truetype(k.SANS, s)
    for i, (n, im) in enumerate([("今", old)] + made):
        x = 20 + i * 375
        d.text((x + 168, 24), n.replace("_", " "), font=f(26), fill="black", anchor="mm")
        c = circle(im, 300); sh.paste(c, (x + 18, 55), c)
        sh.paste(th, (x, 410)); c = circle(im, 40); sh.paste(c, (x, 612), c)     # YouTubeの一覧での見え方
        d.text((x + 52, 608), "なぜ子を産まないオスが", font=f(20), fill="#0f0f0f"); d.text((x + 52, 634), "存在するのか？", font=f(20), fill="#0f0f0f")
        d.text((x + 52, 666), "知れば世界が面白くなる。", font=f(15), fill="#606060")
    sh.save(out / "アイコン_見くらべ.jpg", quality=93)
