"""のどの回のサムネの絵3枚。のどの形をSVGで下絵に描き、AI(Lykon/dreamshaper-8-lcm。sd-turbo より質感がずっとよい。bfloat16 で1枚約20秒)に質感を付けさせ、1280x720 でもう一度描き直す
PYTHONPATH=. python scripts/naze_nodo_bg.py <出力フォルダ>   (青いのど.png・大理石のど.png・赤いのど.png)"""
from __future__ import annotations

import io
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

from material_collector import thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720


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
    s += kagayaku(nami(P((70, 566), (180, 545), (330, 530), (440, 570), (482, 680), (455, 800), (400, 900), (392, 1200), (396, 1720))), "#35c8ff", 20)
    s += kagayaku(nami(P((105, 660), (200, 632), (330, 624), (420, 660), (480, 760), (505, 900), (524, 1050), (536, 1720))), "#ff8a1c", 20, "#fff2c0")
    x, y = P((470, 728))[0]
    s += f'<circle cx="{x}" cy="{y}" r="95" fill="#ff2a2a" opacity=".75" filter="url(#b26)"/><circle cx="{x}" cy="{y}" r="34" fill="#fff" filter="url(#b8)"/>'
    s += f'<path d="{body}" fill="none" stroke="#7fd0ff" stroke-width="16" filter="url(#b8)"/><path d="{body}" fill="none" stroke="#d6f1ff" stroke-width="4"/>'
    return s


def shoumen():
    """正面から見た首の下絵"""
    B='M640,-200 C420,-200 400,-60 440,20 C470,90 490,150 486,280 C484,400 440,450 330,490 C200,530 60,560 -40,640 L-40,800 L1320,800 L1320,640 C1220,560 1080,530 950,490 C840,450 796,400 794,280 C790,150 810,90 840,20 C880,-60 860,-200 640,-200Z'
    s=f'<rect width="1280" height="720" fill="#0b0406"/><path d="{B}" fill="#ff3a20" opacity=".4" filter="url(#b50)"/><path d="{B}" fill="#4a1512"/><clipPath id="c"><path d="{B}"/></clipPath><g clip-path="url(#c)">'
    s+='<path d="M420,-60 C470,60 570,118 640,118 C710,118 810,60 860,-60Z" fill="#8a3a2a"/><path d="M470,20 C530,90 590,122 640,122 C690,122 750,90 810,20" stroke="#ffb090" stroke-width="6" fill="none" filter="url(#b4)"/>'
    for g in (1,-1): s+=f'<g transform="translate(640,0) scale({g},1)"><path d="M150,90 C130,260 90,460 40,600" stroke="#a5402c" stroke-width="46" fill="none" opacity=".7" filter="url(#b8)"/><path d="M50,612 C160,570 280,590 460,520" stroke="#d88a6a" stroke-width="34" fill="none" stroke-linecap="round" filter="url(#b4)"/></g>'
    s+='<rect x="560" y="120" width="160" height="640" fill="#ff2a10" opacity=".75" filter="url(#b50)"/><rect x="596" y="240" width="88" height="520" fill="#7a1408"/>'
    for y in range(250,740,34): s+=f'<rect x="588" y="{y}" width="104" height="21" rx="10" fill="#ffd9a8"/>'
    s+='<path d="M570,140 C590,134 610,150 640,172 C670,150 690,134 710,140 C716,180 706,222 684,246 C660,256 620,256 596,246 C574,222 564,180 570,140Z" fill="#ffe6c0"/><path d="M640,172 V246" stroke="#ff9a50" stroke-width="8"/></g>'
    return s


def dairiseki(im, mask):
    """青いのどの絵を、白い大理石と金の色に変えて左右を返す"""
    a = np.asarray(ImageOps.mirror(im), np.float32)
    hot = np.clip((a[..., 0] - a[..., 2]) / 70, 0, 1)[..., None]
    L = a.mean(2)[..., None]
    m = np.asarray(ImageOps.mirror(mask.convert("L")).resize(im.size), np.float32)[..., None] / 255
    img = np.array((10, 9, 12)) * (1 - m) + m * ((70 + L * 1.35) * np.array((1.0, .97, .92)) * (1 - hot) + (L * 1.25 + 25) * np.array((1.25, .92, .35)) * hot)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def iro(im, c, cx, sd):
    """1280x720 に広げ、黒い背景にだけ色を足す"""
    a = np.asarray(im.resize((1280, 731), Image.LANCZOS).crop((0, 0, W, H)), np.float32)
    if c is None:
        return Image.fromarray(a.astype(np.uint8))
    y, x = np.mgrid[0:H, 0:W]
    d = np.clip(1 - a.max(2) / 70, 0, 1)[..., None]
    g = np.exp(-((x - cx) / 560) ** 2 - ((y - 300) / 420) ** 2) * (.55 + .7 * noise(sd, 3, 6, .6)) + .12
    return Image.fromarray(np.clip(a + d * g[..., None] * np.array(c), 0, 255).astype(np.uint8))


def main(out):
    import torch
    from diffusers import AutoPipelineForImage2Image, LCMScheduler
    pipe = AutoPipelineForImage2Image.from_pretrained("Lykon/dreamshaper-8-lcm", torch_dtype=torch.bfloat16)
    pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)

    def ai(p, im, n, st, g, seed):
        with torch.no_grad():
            return pipe(p, negative_prompt="cartoon, flat, clipart, vector, text, watermark, lowres, nude, breasts, gore, creepy, deformed", image=im, num_inference_steps=n, strength=st, guidance_scale=g,
                        generator=torch.Generator().manual_seed(seed)).images[0]

    out.mkdir(parents=True, exist_ok=True)
    y = yoko()
    karada = re.search(r'<clipPath id="c"><path d="([^"]+)"', y)[1]
    a, c, m = (im.convert("RGB").resize((896, 512), Image.LANCZOS) for im in egaku([y, shoumen(), f'<path d="{karada}" fill="#fff"/>']))
    a = ai("photorealistic 3d medical render, side view of a translucent blue human head and neck, glowing cyan trachea and glowing orange esophagus inside the throat, volumetric light, cinematic, octane render, dark blue background, intricate detail", a, 10, .5, 2.0, 5)
    b = ai("white marble statue in side profile, long neck, cutaway throat showing golden trachea and golden esophagus tubes, cracked marble with gold, black background, dramatic side light, photorealistic, museum, intricate detail", dairiseki(a, m), 10, .48, 2.0, 7)
    c = ai("photorealistic medical render, front view close-up of a human neck, chin, collarbones, glowing red hot larynx and ringed trachea visible through transparent skin, rim light, black background, cinematic, intricate detail", c, 10, .48, 2.0, 7)
    ai("photorealistic 3d medical render, side view of a translucent blue human head and neck, glowing cyan trachea and glowing orange esophagus inside the throat, volumetric light, cinematic, dark blue background, sharp, intricate detail", iro(a, None, 0, 0), 12, .3, 1.5, 2).save(out / "青いのど.png")
    ai("white marble statue in side profile, long neck, golden trachea in the throat, deep emerald green background, dramatic side light, photorealistic, sharp, intricate detail", iro(b, (8, 92, 74), 620, 4), 12, .36, 1.5, 2).save(out / "大理石のど.png")
    ai("photorealistic medical render, front view close-up of a human neck, chin, collarbones, glowing red hot larynx and ringed trachea, rim light, deep crimson background, cinematic, sharp, intricate detail", iro(c, (120, 14, 18), 640, 8), 12, .36, 1.5, 2).save(out / "赤いのど.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
