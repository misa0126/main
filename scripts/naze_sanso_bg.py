"""酸素の回のサムネ案2の絵を作る(sd-turbo を2回。1回目 768x432、2回目 1280x720 に広げて描き直し)。
python scripts/naze_sanso_bg.py 見本 出力フォルダ            … 1回目の絵を種類ごとに3枚
python scripts/naze_sanso_bg.py 肺 煙1.png 煙2.png 出力.png   … 肺の形に、煙の絵(kemuri1・kemuri2)を流しこむ(文章だけでは肺の形にならなかった)
python scripts/naze_sanso_bg.py 仕上げ 1回目.png 出力.png 種類"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def hai(p1, p2, out):
    W, H = 1280, 720
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    pts = [(532, 48), (468, 70), (405, 140), (345, 250), (300, 380), (268, 520), (262, 640), (300, 694), (372, 682), (470, 632), (556, 596), (588, 540), (574, 440), (582, 340), (600, 240), (594, 130), (572, 66)]
    n, L = len(pts), []
    for i in range(n):                                       # なめらかな曲線でつなぐ(Catmull-Rom)
        a, b, c, e = (np.array(pts[(i + j) % n], float) for j in (-1, 0, 1, 2))
        for u in np.linspace(0, 1, 14, endpoint=False):
            L.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u ** 2 + (3 * b - a - 3 * c + e) * u ** 3)))
    d.polygon(L, fill=255)
    d.polygon([(W - x, y) for x, y in L], fill=255)
    d.line([(640, -10), (640, 200)], fill=255, width=50)
    for s in (-1, 1):
        d.line([(640, 190), (640 + s * 40, 250), (640 + s * 80, 285)], fill=255, width=36, joint="curve")
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(5)), np.float32) / 255
    rnd = np.random.default_rng(3)
    r = sum(np.asarray(Image.fromarray(rnd.random((H // q + 2, W // q + 2)).astype(np.float32)).resize((W, H), Image.BICUBIC)) * k for q, k in ((60, .5), (22, .3), (8, .2)))
    m = np.clip((a - .5 + (r - .5) * .55) * 9, 0, 1)          # ふちを煙のようにくずす
    M = Image.fromarray((m * 255).astype(np.uint8))
    tex = np.asarray(Image.open(p1).convert("RGB").resize((W, H), Image.LANCZOS), np.float32)
    bg = np.asarray(Image.open(p2).convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(7)), np.float32) * .16
    e = np.clip(m - np.asarray(M.filter(ImageFilter.MinFilter(7)), np.float32) / 255, 0, 1)
    e = np.asarray(Image.fromarray((e * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255
    o = bg + sum(np.asarray(M.filter(ImageFilter.GaussianBlur(b)), np.float32)[..., None] / 255 * np.array(c) for b, c in ((60, (26, 120, 60)), (18, (30, 90, 50))))
    o = o * (1 - m[..., None]) + (tex * 1.15 + 20) * m[..., None] + e[..., None] * np.array((150, 230, 110))
    Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(out)


if sys.argv[1] == "肺":
    hai(*sys.argv[2:5])
    sys.exit()

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image

S = ", dark background, vivid digital painting, rich saturated colors, dramatic, highly detailed, masterpiece"
P = {
    "hai": "human lungs made of glowing toxic green and violet smoke, colorful swirling mist, front view, symmetrical" + S,
    "umi": "primordial earth, dark ocean with toxic glowing green gas bubbles rising to a blood orange sky, volcanoes" + S,
    "kemuri": "swirling clouds of glowing toxic poison gas, turquoise orange and violet smoke, bright core in the center" + S,
}
torch.set_num_threads(4)
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
if sys.argv[1] == "見本":
    for i in range(1, 4):
        for k, p in P.items():
            t(p, num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=torch.Generator().manual_seed(i)).images[0].save(f"{sys.argv[2]}/{k}{i}.png")
else:
    im = Image.open(sys.argv[2]).convert("RGB").resize((1280, 720), Image.LANCZOS)
    AutoPipelineForImage2Image.from_pipe(t)(P[sys.argv[4]] + ", sharp focus", image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720,
        generator=torch.Generator().manual_seed(1)).images[0].save(sys.argv[3])
