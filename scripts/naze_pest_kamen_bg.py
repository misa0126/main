"""ペストの仮面の回のサムネの絵を作る(sd-turbo)。
python scripts/naze_pest_kamen_bg.py 薬草 出力フォルダ      … 案3の、葉と花がびっしりの絵(3枚。3枚目を使った)
python scripts/naze_pest_kamen_bg.py 煙 出力.png            … 案2。仮面の医者を1枚作り、文字の上に顔が出るよう上へずらして描き直す"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

S = ", dark background, vivid digital painting, rich saturated colors, dramatic, highly detailed, masterpiece"
KEMURI = "plague doctor with long curved beak mask and black hat, side view, swirling turquoise and orange smoke, colorful paint splashes" + S
YAKUSOU = "dense pile of fresh green mint leaves, lavender, rosemary, pink roses and small white flowers, full frame, top view, botanical painting, rich saturated colors, highly detailed"
torch.set_num_threads(4)
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
g = lambda i: torch.Generator().manual_seed(i)
if sys.argv[1] == "薬草":
    for i in (1, 2, 3):
        t(YAKUSOU, num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=g(i)).images[0].save(f"{sys.argv[2]}/yakusou{i}.png")
else:
    im = t(KEMURI, num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=g(2)).images[0].resize((1180, 664), Image.LANCZOS)
    a = np.asarray(im)[140:]                                 # 上を切り、足りない左右と下は鏡うつしでのばす
    im = Image.fromarray(np.pad(a, ((0, 720 - a.shape[0]), (50, 50), (0, 0)), mode="reflect"))
    AutoPipelineForImage2Image.from_pipe(t)(KEMURI + ", sharp focus", image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720, generator=g(1)).images[0].save(sys.argv[2])
