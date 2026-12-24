"""案2のうしろの、はじける絵の具を作る(sd-turbo)。地球は scripts/naze_yonshoku_thumb.py が正しい国の形で上に描く。
python scripts/naze_yonshoku_bg.py 出力.png 2   (2 = 使った種)"""
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

P = "huge explosion of liquid paint splashes bursting outward from the center, red blue green and yellow paint, dark indigo space background, vivid digital painting, highly detailed, dramatic light, masterpiece"
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
i2 = AutoPipelineForImage2Image.from_pipe(t)
for s in map(int, sys.argv[2:]):
    im = t(P, num_inference_steps=2, guidance_scale=0.0, width=768, height=432, generator=torch.Generator().manual_seed(s)).images[0]
    im.save(sys.argv[1].replace(".png", f"_{s}s.png"))
    im = im.resize((1280, 720), Image.LANCZOS)
    i2(P, image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720, generator=torch.Generator().manual_seed(1)).images[0].save(sys.argv[1].replace(".png", f"_{s}.png"))
