"""案2の絵を作る(sd-turbo を2回。1回目 768x432、2回目 1280x720 に広げて描き直し)。血に見える赤い線は、間で金色に変える。
python scripts/naze_giyaku_bg.py 出力.png [1回目の絵.png(あれば1回目をとばす)]"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

S = "glowing brain made of colorful paint splashes, dark background, vivid digital painting, rich saturated colors, dramatic, masterpiece"
torch.set_num_threads(4)
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
if len(sys.argv) > 2:
    im = Image.open(sys.argv[2])
else:
    im = t("human head silhouette in profile, " + S, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=torch.Generator().manual_seed(1)).images[0]
h = np.asarray(im.convert("HSV")).copy()
red = ((h[..., 0] < 14) | (h[..., 0] > 232)) & (h[..., 1] > 90)
h[..., 0][red] = 30                                          # 赤 → 金色
h[..., 2][red] = np.minimum(255, h[..., 2][red] * 1.15)
im = Image.fromarray(h, "HSV").convert("RGB")
big = Image.new("RGB", (768, 432)); big.paste(im.resize((768, 432)))
im = big.resize((1280, 720), Image.LANCZOS)
AutoPipelineForImage2Image.from_pipe(t)("black human head silhouette in profile, golden sparks, sharp focus, " + S, image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0,
    width=1280, height=720, generator=torch.Generator().manual_seed(1)).images[0].save(sys.argv[1])
