"""案2の絵を作る(sd-turbo を2回。1回目 640x512、2回目 1280x720 に広げて描き直し)。python scripts/naze_osu_3_bg.py 出力.png
版画(案1)は https://iiif.wellcomecollection.org/image/V0021507/full/2400,/0/default.jpg"""
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

S = "flowing mane made of blue and orange paint splashes, dark background, vivid digital painting, highly detailed, "
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
im = t("one single majestic male lion head, centered portrait, closed eyes, " + S + "rich saturated colors, dramatic, masterpiece", num_inference_steps=4,
       guidance_scale=0.0, width=640, height=512, generator=torch.Generator().manual_seed(39)).images[0]
im = im.crop((0, 58, 640, 418)).resize((1280, 720), Image.LANCZOS)
AutoPipelineForImage2Image.from_pipe(t)("majestic male lion head, " + S + "sharp focus, rich saturated colors, dramatic, masterpiece", image=im, num_inference_steps=4,
    strength=.5, guidance_scale=0.0, width=1280, height=720, generator=torch.Generator().manual_seed(1)).images[0].save(sys.argv[1])
