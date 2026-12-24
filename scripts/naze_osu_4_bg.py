"""案2の絵を作る(sd-turbo)。python scripts/naze_osu_4_bg.py 群衆.png 男.png
版画(案1)は https://iiif.wellcomecollection.org/image/V0042575/full/1800,/0/default.jpg"""
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
E = "dramatic light, vivid digital painting, "
mk = lambda p, seed: t(p, num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=torch.Generator().manual_seed(seed)).images[0]
g = mk("one man standing alone seen from behind, facing endless crowd of identical women in red dresses, symmetrical, " + E + "masterpiece", 12)
o = mk("one tall man in black suit standing alone in the center seen from behind, full body, surrounded by endless crowd of identical women with long black hair in red dresses, " + E + "masterpiece", 35)
r = AutoPipelineForImage2Image.from_pipe(t)


def kaku(im, p, strength, seed=0):
    return r(p + E + "highly detailed, masterpiece", image=im.resize((1280, 720), Image.LANCZOS), num_inference_steps=4, strength=strength, guidance_scale=0.0,
             width=1280, height=720, generator=torch.Generator().manual_seed(seed)).images[0]


kaku(g, "endless crowd of identical women with long black hair in red dresses seen from behind, ", .5).save(sys.argv[1])
u = 768 / 400
kaku(o.crop((int(130 * u), int(20 * u), int(400 * u), int(172 * u))), "one man in black suit standing alone seen from behind, endless crowd of identical women with long straight black hair in red dresses seen from behind, ", .5).save(sys.argv[2])
