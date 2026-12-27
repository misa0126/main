"""決まった見た目(2色・暗い・ざらざら・文字2行)のまま、絵の置き方だけ変えた2枚。
PYTHONPATH=. python scripts/thumb_kata5_bg.py <出力> <buddha2.png のあるフォルダ> <mori.png のあるフォルダ>
聖人ブッダ = 巨大な大聖堂の丸窓の前に、小さく座る仏(「暗い夜空の謎」と同じ置き方) / 食のタブー = 赤い海の幸が暗い青緑の画面をうめる"""
import os
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image, ImageFilter
from scipy import ndimage as nd

from material_collector import thumb_ichigyou as t, thumb_kata as kata

O, B, M = sys.argv[1:4]
os.makedirs(O, exist_ok=True)
W, H = 1280, 720
Y, X = np.mgrid[0:H, 0:W].astype(float)
if not os.path.exists(f"{O}/mado.png"):
    ai = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
    p = "huge gothic cathedral rose window glowing blue in the dark, symmetrical, centered, wide view, empty, no people, grainy screen print poster, bold two color, high contrast, highly detailed, masterpiece"
    g = lambda: torch.Generator().manual_seed(1)
    im = ai(p, num_inference_steps=3, guidance_scale=0., width=768, height=432, generator=g()).images[0].resize((W, H), Image.LANCZOS)
    AutoPipelineForImage2Image.from_pipe(ai)(p, image=im, num_inference_steps=5, strength=.4, guidance_scale=0., width=W, height=H, generator=g()).images[0].save(f"{O}/mado.png")
op = lambda p: np.asarray(Image.open(p).convert("RGB"), float)
gm = lambda f, xs, c: np.stack([np.interp(f, xs, [q[i] for q in c]) for i in range(3)], -1)
vg = (1.1 - .7 * np.clip(np.hypot((X - 640) / 800, (Y - 360) / 480) - .3, 0, 1))[..., None]
fin = lambda a: Image.fromarray(np.clip(t.zara(np.clip(a, 0, 255).astype(np.float32), 11), 0, 255).astype(np.uint8)).convert("RGBA")

f = op(f"{O}/mado.png").mean(-1) / 255
a = gm(np.clip(f * 1.1, 0, 1), [0, .35, .7, 1], [(2, 2, 14), (18, 16, 100), (40, 74, 225), (165, 215, 255)]) * vg
a = a + np.exp(-(np.hypot(X - 640, (Y - 590) * 1.2) / 190) ** 2)[..., None] * np.array((50, 60, 120.))
yuka = np.clip((Y - 672) / 14, 0, 1)[..., None]
a = a * (1 - yuka) + np.array((3, 3, 12.)) * yuka
b = op(f"{B}/buddha2.png")                               # 金色の所だけを切り抜いて、小さく置く
m = nd.binary_opening((b[..., 0] > b[..., 2] + 14), iterations=2)
l, k = nd.label(m)
m = nd.binary_fill_holes(nd.binary_closing(l == 1 + np.argmax(nd.sum(m, l, range(1, k + 1))), iterations=9))
z = .3
A = (1 / z, 0, 640 - 640 / z, 0, 1 / z, 720 - 694 / z)
q = np.asarray(Image.fromarray(b.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)).transform((W, H), Image.AFFINE, A, Image.BICUBIC), float)
mm = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)).transform((W, H), Image.AFFINE, A, Image.BICUBIC), float)[..., None] / 255
a = a * (1 - mm) + q * 1.12 * mm

c = op(f"{M}/mori.png")
L = c.mean(-1) / 255
red = nd.gaussian_filter(np.clip((c[..., 0] - c[..., 1] - 18) / 45, 0, 1), 1.2)[..., None]
s = gm(L, [0, .3, .6, 1], [(20, 0, 4), (130, 12, 16), (222, 56, 36), (255, 176, 130)]) * red + gm(L, [0, .35, .7, 1], [(0, 8, 10), (4, 48, 50), (18, 92, 90), (70, 150, 140)]) * (1 - red)
s *= vg * .9
kata.build([("聖人ブッダ", t.ichigyou(fin(a), "聖人ブッダ", ue="キリスト教にいた仏")),
            ("食のタブー", t.ichigyou(fin(s), "食のタブー", ue="神が禁じた食材"))], O, "toukou")
