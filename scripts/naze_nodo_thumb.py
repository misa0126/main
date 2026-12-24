"""のどの回(台帳ニッチ版 No.16)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「のどの設計ミス」
ユーザーの「喉が分かる感じのがないんよ」で、3案ともたとえをやめて、のどそのものの絵にした(全部SVGで描く)
  案1: 横から見た首の中。空気の管(水色)と食べ物の管(オレンジ)がのどで交わる
  案2: 口を開けて奥をのぞいた絵(のどちんこ・舌・歯)
  案3: 正面から見た、のどと肺
PYTHONPATH=. python scripts/naze_nodo_thumb.py <出力フォルダ>"""
from __future__ import annotations

import io
import sys

import numpy as np
from PIL import Image

from material_collector import thumb_kata as k, thumb_ichigyou as t

W, H = 1280, 720
MOJI = "のどの設計ミス"


def nami(p, close=False):
    """点をなめらかにつないだ SVG の線"""
    n = len(p); g = (lambda i: p[i % n]) if close else (lambda i: p[max(0, min(n - 1, i))])
    s = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    for i in range(n if close else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        s += f"C{b[0] + (c[0] - a[0]) / 6:.1f},{b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (d[0] - b[0]) / 6:.1f},{c[1] - (d[1] - b[1]) / 6:.1f} {c[0]:.1f},{c[1]:.1f}"
    return s + ("Z" if close else "")


def egaku(svgs):
    from playwright.sync_api import sync_playwright
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={"width": W, "height": H})
        for i, s in enumerate(svgs):
            fs = "".join(f'<filter id="b{r}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{r}"/></filter>' for r in (2, 4, 8, 14, 26, 50, 90))
            pg.set_content(f'<body style="margin:0;background:#000"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{fs}</defs>{s}</svg>')
            a = np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert("RGB"), np.float32)
            out.append(Image.fromarray(np.clip(t.zara(a, 5, i + 1), 0, 255).astype(np.uint8)).convert("RGBA"))
        b.close()
    return out


def kagayaku(d, col, w, core="#fff", o=1):
    """光る線"""
    return (f'<g fill="none" stroke-linecap="round" opacity="{o}"><path d="{d}" stroke="{col}" stroke-width="{w * 2.2}" filter="url(#b26)" opacity=".75"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" /><path d="{d}" stroke="{core}" stroke-width="{w * .45}" filter="url(#b8)" opacity=".75"/></g>')


def yoko():
    """案1"""
    q, ox, oy = .6, 330, -240
    P = lambda *p: [(x * q + ox, y * q + oy) for x, y in p]
    body = nami(P((520, 10), (330, 60), (190, 170), (128, 290), (112, 390), (100, 440), (66, 512), (62, 545), (92, 572), (118, 584), (104, 622), (116, 650), (100, 676), (112, 712), (128, 736), (120, 780), (150, 832), (220, 862), (300, 890), (330, 960),
                  (318, 1040), (326, 1150), (330, 1280), (250, 1420), (60, 1700), (1150, 1700), (980, 1400), (880, 1250), (850, 1100), (842, 950), (860, 800), (910, 650), (950, 450), (930, 280), (800, 90), (650, 20)), True)
    s = '<radialGradient id="bg" cx=".47" cy=".35" r=".8"><stop offset="0" stop-color="#0d3f7a"/><stop offset=".5" stop-color="#071d44"/><stop offset="1" stop-color="#020818"/></radialGradient><rect width="1280" height="720" fill="url(#bg)"/>'
    s += f'<clipPath id="c"><path d="{body}"/></clipPath><path d="{body}" fill="#2f9bff" opacity=".55" filter="url(#b50)"/><path d="{body}" fill="#0b3f86"/>'
    s += '<g clip-path="url(#c)">'
    # 首の骨
    for i in range(14):
        x, y = P((590 + 11 * i - .8 * i * i, 640 + 78 * i))[0]
        s += f'<g transform="translate({x:.0f},{y:.0f}) rotate(8)" opacity=".62"><rect x="-32" y="-20" width="64" height="40" rx="12" fill="#a9d8ff"/><rect x="-22" y="-13" width="44" height="26" rx="8" fill="#5fa8ea"/><path d="M34,-6 q46,4 74,30 q-40,2 -76,-12z" fill="#8cc6fb"/></g>'
    # 鼻のおく・口のなか・舌
    s += f'<path d="{nami(P((122, 552), (180, 470), (300, 450), (420, 500), (452, 580), (400, 590), (280, 578), (170, 585)), True)}" fill="#041a3e"/>'
    s += f'<path d="{nami(P((118, 650), (180, 622), (300, 612), (400, 640), (470, 700), (460, 800), (400, 850), (330, 800), (200, 790), (150, 720)), True)}" fill="#041a3e"/>'
    s += f'<path d="{nami(P((150, 690), (210, 652), (300, 646), (375, 690), (398, 770), (380, 850), (300, 868), (200, 820), (160, 750)), True)}" fill="#e0607a"/><path d="{nami(P((170, 690), (215, 668), (290, 662), (345, 690)))}" stroke="#ffc0cc" stroke-width="7" fill="none" stroke-linecap="round" filter="url(#b2)"/>'
    s += f'<path d="{nami(P((130, 596), (260, 592), (370, 600), (436, 640), (452, 690), (430, 690), (400, 650), (300, 614), (140, 620)), True)}" fill="#ff9fb0"/>'      # 上あごと、のどちんこ
    for y0, y1 in ((604, 650), (728, 684)):
        a, b = P((126, y0), (142, y1)); s += f'<rect x="{min(a[0], b[0]):.0f}" y="{min(a[1], b[1]):.0f}" width="13" height="{abs(b[1] - a[1]):.0f}" rx="4" fill="#fff"/>'
    s += '</g>'
    # 2本の管
    air = P((455, 610), (478, 690), (462, 790), (405, 890), (388, 1000), (392, 1200), (396, 1720)); food = P((470, 700), (490, 800), (505, 900), (520, 1050), (530, 1250), (536, 1720))
    s += f'<g clip-path="url(#c)"><path d="{nami(food)}" stroke="#ffd9a0" stroke-width="58" fill="none"/><path d="{nami(food)}" stroke="#d2541c" stroke-width="46" fill="none"/><path d="{nami(air[2:])}" stroke="#e8f8ff" stroke-width="78" fill="none"/><path d="{nami(air[2:])}" stroke="#0a5fb4" stroke-width="64" fill="none"/>'
    for i in range(30):                                                                    # 気管の輪
        x, y = P((390 + .3 * i, 960 + 31 * i))[0]; s += f'<path d="M{x - 36:.0f},{y - 5:.0f} q36,16 72,0" stroke="#dff5ff" stroke-width="10" fill="none" stroke-linecap="round"/>'
    s += '</g>'
    s += kagayaku(nami(P((-900, 720), (-420, 650), (-150, 600), (60, 575), (180, 545), (330, 530), (440, 570), (482, 680), (455, 800), (400, 900), (392, 1200), (396, 1720))), "#35c8ff", 20)
    s += kagayaku(nami(P((-900, 760), (-420, 705), (-150, 672), (60, 655), (200, 632), (330, 624), (420, 660), (480, 760), (505, 900), (524, 1050), (536, 1720))), "#ff8a1c", 20, "#fff2c0")
    x, y = P((470, 728))[0]
    s += f'<circle cx="{x}" cy="{y}" r="95" fill="#ff2a2a" opacity=".75" filter="url(#b26)"/><circle cx="{x}" cy="{y}" r="34" fill="#fff" filter="url(#b8)"/>'
    s += f'<path d="{body}" fill="none" stroke="#7fd0ff" stroke-width="16" filter="url(#b8)"/><path d="{body}" fill="none" stroke="#d6f1ff" stroke-width="4"/>'
    return s


def kuchi():
    """案2"""
    s = '<defs><radialGradient id="r" cx=".5" cy=".46" r=".72"><stop offset="0" stop-color="#5a0510"/><stop offset=".45" stop-color="#b01c28"/><stop offset=".8" stop-color="#d9404a"/><stop offset="1" stop-color="#6d0a16"/></radialGradient>'
    s += '<radialGradient id="ana" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000"/><stop offset=".7" stop-color="#0a0002"/><stop offset="1" stop-color="#3a020a"/></radialGradient>'
    s += '<linearGradient id="sita" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b52a40"/><stop offset=".45" stop-color="#f07285"/><stop offset="1" stop-color="#d84a62"/></linearGradient>'
    s += '<linearGradient id="ha" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfc6b4"/><stop offset=".5" stop-color="#fffdf6"/><stop offset="1" stop-color="#fff"/></linearGradient>'
    s += '<linearGradient id="hs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#d9cfbd"/></linearGradient>'
    s += '<radialGradient id="tin" cx=".4" cy=".55" r=".65"><stop offset="0" stop-color="#ffa3a8"/><stop offset=".55" stop-color="#ea4c58"/><stop offset="1" stop-color="#a01524"/></radialGradient></defs>'
    s += '<rect width="1280" height="720" fill="url(#r)"/>'
    for i in range(7):                                                                    # 上あごのひだ
        y = 40 + i * 13; s += f'<path d="M{150 + i * 40},{y + 70} Q640,{y - 60} {1130 - i * 40},{y + 70}" stroke="#ff8d92" stroke-width="5" fill="none" opacity=".28" filter="url(#b4)"/>'
    # のどの奥の穴。上は左右の弓の形
    hole = "M640,130 C560,120 500,96 430,130 C330,180 290,300 300,430 C310,560 470,600 640,600 C810,600 970,560 980,430 C990,300 950,180 850,130 C780,96 720,120 640,130Z"
    s += f'<path d="{hole}" fill="#ff7078" stroke="#ff7078" stroke-width="64" stroke-linejoin="round" filter="url(#b8)"/><path d="{hole}" fill="#8e1020" stroke="#8e1020" stroke-width="24" filter="url(#b8)"/><path d="{hole}" fill="url(#ana)"/>'
    for sg in (-1, 1):                                                                    # へんとう
        s += f'<ellipse cx="{640 + sg * 318}" cy="330" rx="52" ry="120" fill="url(#tin)" transform="rotate({sg * -8} {640 + sg * 318} 330)"/><ellipse cx="{640 + sg * 332}" cy="280" rx="12" ry="34" fill="#fff" opacity=".5" filter="url(#b4)"/>'
    s += '<path d="M592,108 C604,150 602,176 598,206 C594,248 616,272 640,272 C664,272 686,248 682,206 C678,176 676,150 688,108Z" fill="url(#tin)"/><path d="M618,140 q-6,46 -4,84" stroke="#fff" stroke-width="11" stroke-linecap="round" opacity=".75" filter="url(#b2)" fill="none"/>'
    # 舌
    s += '<path d="M170,760 C180,590 330,480 520,486 C590,488 610,502 640,502 C670,502 690,488 760,486 C950,480 1100,590 1110,760Z" fill="#3a0008" opacity=".8" filter="url(#b14)"/><path d="M190,760 C200,600 340,498 520,500 C590,501 612,514 640,514 C668,514 690,501 760,500 C940,498 1080,600 1090,760Z" fill="url(#sita)"/>'
    s += '<path d="M640,522 C634,590 640,650 640,720" stroke="#a02238" stroke-width="16" fill="none" filter="url(#b8)"/><path d="M330,610 Q420,530 540,530" stroke="#fff" stroke-width="20" stroke-linecap="round" fill="none" opacity=".5" filter="url(#b8)"/><path d="M760,532 Q870,540 950,610" stroke="#fff" stroke-width="16" stroke-linecap="round" fill="none" opacity=".4" filter="url(#b8)"/>'
    rnd = np.random.default_rng(3)
    for _ in range(230):
        x, y = rnd.uniform(260, 1020), rnd.uniform(545, 715); s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(1.5, 4):.1f}" fill="#ffc3cb" opacity=".4"/>'
    # 歯
    n = 10
    for i in range(n):
        u = (i + .5) / n * 2 - 1; w = 128 - 34 * abs(u); x = 640 + 640 * np.sin(u * 1.25) / np.sin(1.25) * .98; y = -58 + 92 * u * u; r = -u * 16
        s += f'<g transform="translate({x:.0f},{y:.0f}) rotate({r:.0f})"><rect x="{-w / 2:.0f}" y="0" width="{w:.0f}" height="{124 - 10 * abs(u):.0f}" rx="26" fill="#2a0006" opacity=".55" filter="url(#b8)" transform="translate(0,9)"/><rect x="{-w / 2 + 2:.0f}" y="0" width="{w - 4:.0f}" height="{120 - 10 * abs(u):.0f}" rx="24" fill="url(#ha)"/></g>'
    s += '<radialGradient id="v" cx=".5" cy=".5" r=".75"><stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient><rect width="1280" height="720" fill="url(#v)"/>'
    return s


def shoumen():
    """案3"""
    m = lambda p: p + [(1280 - x, y) for x, y in reversed(p)]
    body = nami(m([(640, -200), (420, -120), (440, -30), (500, 40), (524, 80), (520, 170), (500, 240), (420, 300), (240, 340), (120, 420), (60, 760)][::1]), True)
    s = '<radialGradient id="bg" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#4a1238"/><stop offset=".55" stop-color="#1c0720"/><stop offset="1" stop-color="#060108"/></radialGradient><rect width="1280" height="720" fill="url(#bg)"/>'
    s += f'<path d="{body}" fill="#ff5a4a" opacity=".45" filter="url(#b50)"/><path d="{body}" fill="#3a0d2c"/><clipPath id="c"><path d="{body}"/></clipPath>'
    s += '<defs><linearGradient id="hai" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb0a0"/><stop offset=".45" stop-color="#ee5a5e"/><stop offset="1" stop-color="#8e1a3c"/></linearGradient><linearGradient id="kan" x1="0" x2="1"><stop offset="0" stop-color="#1172b8"/><stop offset=".4" stop-color="#b8f0ff"/><stop offset="1" stop-color="#0c5a9c"/></linearGradient></defs>'
    s += '<g clip-path="url(#c)">'
    for sg in (1, -1):                                                                    # あごの下から胸への筋と、肺
        s += f'<g transform="translate(640,0) scale({sg},1)"><path d="M118,60 C100,150 70,230 34,290" stroke="#b8405c" stroke-width="34" fill="none" opacity=".55" filter="url(#b4)"/><path d="M40,300 C160,262 330,290 470,330" stroke="#e8a0a0" stroke-width="22" fill="none" opacity=".45" filter="url(#b2)"/>'
        hai = nami([(74, 380), (120, 320), (190, 330), (270, 420), (340, 560), (380, 760), (200, 790), (110, 730), (66, 640), (96, 560), (70, 480)], True)
        s += f'<path d="{hai}" fill="#ff5a5a" opacity=".5" filter="url(#b26)"/><path d="{hai}" fill="url(#hai)" stroke="#ffd0c4" stroke-width="5"/>'
        for a, w in (("M0,470 C50,510 80,520 130,560", 34), ("M120,552 C180,570 220,610 270,690", 18), ("M130,560 C140,620 150,660 160,730", 18), ("M100,540 C150,510 180,480 200,420", 14), ("M200,592 C240,580 270,570 290,560", 10), ("M146,640 C190,660 210,690 215,730", 10)):
            s += f'<path d="{a}" stroke="#06365e" stroke-width="{w + 8}" fill="none" stroke-linecap="round" opacity=".5"/><path d="{a}" stroke="#8fe2ff" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
        s += '</g>'
    # 食べ物の管(後ろ)と気管
    s += '<circle cx="637" cy="110" r="150" fill="#ff3020" opacity=".9" filter="url(#b50)"/>'
    s += '<path d="M668,130 C676,170 680,200 682,240 L690,760" stroke="#ffd9a0" stroke-width="62" fill="none"/><path d="M668,130 C676,170 680,200 682,240 L690,760" stroke="#e8701c" stroke-width="50" fill="none"/>'
    s += '<rect x="596" y="150" width="82" height="336" rx="20" fill="url(#kan)"/>'
    for y in range(204, 490, 26): s += f'<rect x="590" y="{y}" width="94" height="15" rx="7.5" fill="#e6faff" stroke="#0b5088" stroke-width="2.5"/>'
    # のどぼとけ
    s += '<path d="M572,72 C584,62 596,70 604,84 L637,104 L670,84 C678,70 690,62 702,72 C706,120 700,160 680,190 C660,204 614,204 594,190 C574,160 568,120 572,72Z" fill="#d8f6ff" stroke="#0b5088" stroke-width="5"/><path d="M637,104 L637,192" stroke="#4aa8dc" stroke-width="7"/><path d="M584,92 C586,130 592,158 604,176" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>'
    s += '<path d="M560,34 C600,56 674,56 714,34 C706,64 672,72 637,72 C602,72 568,64 560,34Z" fill="#f2fbff" stroke="#0b5088" stroke-width="4"/></g>'
    s += f'<path d="{body}" fill="none" stroke="#ff8a78" stroke-width="16" filter="url(#b8)"/><path d="{body}" fill="none" stroke="#ffe0d6" stroke-width="4"/>'
    return s


def plans():
    a, b, c = egaku([yoko(), kuchi(), shoumen()])
    return [("案1_横から見たのど", t.ichigyou(a, MOJI)), ("案2_口の奥ののど", t.ichigyou(b, MOJI)), ("案3_正面から見たのど", t.ichigyou(c, MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "nodoV")
