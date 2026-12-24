"""卵が先の回のサムネ(作り直し)の案2の絵(sd-turbo を2回)。python scripts/naze_tamago_saki_2_bg.py 出力.png"""
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

S = ("majestic rooster head, front view portrait, symmetrical, big red comb, feathers made of blue and orange paint splashes radiating, black background, "
     "vivid digital painting, rich saturated colors, dramatic light, highly detailed, masterpiece, concept art")
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
im = t(S, num_inference_steps=3, guidance_scale=0.0, width=640, height=360, generator=torch.Generator().manual_seed(42)).images[0].resize((1280, 720), Image.LANCZOS)
AutoPipelineForImage2Image.from_pipe(t)(S, image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720,
                                        generator=torch.Generator().manual_seed(1)).images[0].save(sys.argv[1])
