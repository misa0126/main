"""卵が先の回の案2の絵(sd-turbo を2回)。python scripts/naze_tamago_saki_bg.py 出力.png
版画(案1)は https://iiif.wellcomecollection.org/image/V0022136/full/2400,/0/default.jpg"""
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

S = "one single giant egg made of blue and orange paint splashes, dark background, centered, vivid digital painting, highly detailed, rich saturated colors, dramatic, masterpiece"
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
im = t(S, num_inference_steps=3, guidance_scale=0.0, width=640, height=384, generator=torch.Generator().manual_seed(2)).images[0]
im = im.crop((0, 12, 640, 372)).resize((1280, 720), Image.LANCZOS)
AutoPipelineForImage2Image.from_pipe(t)(S + ", sharp focus", image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720,
                                        generator=torch.Generator().manual_seed(1)).images[0].save(sys.argv[1])
