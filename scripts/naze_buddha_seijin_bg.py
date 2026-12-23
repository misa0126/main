"""案2の絵を作る(sd-turbo を2回。1回目 768x448、2回目 1280x720 に広げて描き直し)。
python scripts/naze_buddha_seijin_bg.py 下絵 出力フォルダ seed… / python scripts/naze_buddha_seijin_bg.py 清書 下絵.png 出力.png"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image, ImageDraw, ImageFilter

P = ("back view of one buddhist monk in bright orange robe walking alone toward a tall gothic cathedral doorway full of golden light, explosion of magenta, purple and orange "
     "paint splashes around, dark background, centered, vivid digital painting, rich saturated colors, dramatic, highly detailed, masterpiece")
M, K = "stabilityai/sd-turbo", dict(torch_dtype=torch.float32, variant="fp16")

if sys.argv[1] == "下絵":
    t = AutoPipelineForText2Image.from_pretrained(M, **K)
    for s in map(int, sys.argv[3:]):
        t(P, num_inference_steps=4, guidance_scale=0.0, width=768, height=448, generator=torch.Generator().manual_seed(s)).images[0].save(f"{sys.argv[2]}/m{s}.png")
else:
    im = Image.open(sys.argv[2]).convert("RGB").resize((1280, 747), Image.LANCZOS).crop((156, 176, 1104, 709)).resize((1280, 720), Image.LANCZOS)   # 頭が文字の上に出るように寄せる
    a = np.asarray(im, np.float32)                                                  # 赤黒い衣を、明るいオレンジにする
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).polygon([(585, 170), (690, 170), (745, 215), (780, 400), (750, 640), (560, 650), (535, 440), (530, 330), (560, 200)], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(10)), np.float32)[..., None] / 255 * np.clip((a[..., :1] - a[..., 2:] * 1.05 - 8) / 30, 0, 1)
    g = np.clip(a.max(2, keepdims=True) / 150, 0, 1) ** .8
    a = a * (1 - m) + g * np.array((255, 128, 24), np.float32) * m
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im.save(sys.argv[3] + ".mae.png")
    AutoPipelineForImage2Image.from_pretrained(M, **K)(P + ", sharp focus", image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0,
                                                       generator=torch.Generator().manual_seed(1)).images[0].save(sys.argv[3])
