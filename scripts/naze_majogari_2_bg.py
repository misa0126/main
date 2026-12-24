"""魔女狩りのサムネ(作り直し)の絵を作る(sd-turbo)。python scripts/naze_majogari_2_bg.py <出力フォルダ>
  onna.png  ふつうの女の人の油絵。このあと rembg(birefnet-portrait)で切り抜く: 1024x1024 に広げてから remove()
  kumo.png  村の風景画を作り、帽子の形の雲を描き足してから、描き直させる
版画(案3)は https://iiif.wellcomecollection.org/image/V0025881/full/max/0/default.jpg"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image, ImageDraw, ImageFilter

from material_collector.thumb_haikei import noise

W, H, OUT = 1280, 720, sys.argv[1]
P = ("half length portrait of a frightened young peasant woman wearing a plain white linen cap and brown dress, looking up, hands clasped, 17th century Dutch oil painting, "
     "warm candle light, plain dark background, masterpiece, highly detailed")
L = ("a small medieval European village with a church steeple and cottages in golden wheat fields, wide low horizon, huge dark teal stormy sky, dramatic light, "
     "17th century Dutch landscape oil painting, highly detailed, masterpiece")
Q = ("a gigantic black storm cloud shaped like a pointed witch hat with a bent tip floating in the sky above a small medieval village with a church in golden wheat fields, "
     "lightning, dark teal sky, epic dramatic oil painting, highly detailed, masterpiece")
gen = lambda s: torch.Generator().manual_seed(s)
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
t(P, num_inference_steps=4, guidance_scale=0.0, width=512, height=512, generator=gen(5)).images[0].save(f"{OUT}/onna.png")
b = t(L, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=gen(1)).images[0].resize((W, H), Image.LANCZOS)
m = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(m)
d.polygon([(455, 225), (500, 150), (540, 85), (590, 38), (650, 12), (715, 6), (790, 34), (745, 40), (722, 58), (735, 105), (775, 165), (830, 225)], fill=255)
d.ellipse((210, 185, 1070, 275), fill=255)
e = np.asarray(m.filter(ImageFilter.GaussianBlur(7)), np.float32) / 255
mm = np.clip((e - .5 + (noise(5, 26, 5, .65) - .5) * .75) * 5 + .5, 0, 1)[..., None]           # ふちを雲らしくもこもこに
gl = np.asarray(m.filter(ImageFilter.GaussianBlur(50)), np.float32)[..., None] / 255
a = np.asarray(b, np.float32) + gl * np.array((70, 120, 110), np.float32)
c = np.array((10, 14, 24), np.float32) + noise(15, 16, 6, .65)[..., None] ** 2 * np.array((90, 110, 130), np.float32)
im = Image.fromarray((a * (1 - mm) + c * mm).clip(0, 255).astype(np.uint8))
AutoPipelineForImage2Image.from_pipe(t)(Q, image=im, num_inference_steps=5, strength=.45, guidance_scale=0.0, width=W, height=H, generator=gen(0)).images[0].save(f"{OUT}/kumo.png")
