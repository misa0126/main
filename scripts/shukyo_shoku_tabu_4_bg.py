"""宗教の食タブーのサムネ用の絵(案1 鎖をかけた肉・案3 花の冠の牛)。sd-turbo で 640x384 を作り、1280x720 に広げて描き直す。
python scripts/shukyo_shoku_tabu_4_bg.py 出力フォルダ meat cow
案2の版画は https://iiif.wellcomecollection.org/image/V0021681/full/full/0/default.jpg"""
import os
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

R = ", vivid digital painting, highly detailed, rich saturated colors, dramatic lighting, dark background, masterpiece, concept art"
P = {"meat": (13, "one big raw steak of meat on a plate wrapped in heavy iron chains, glowing red" + R),
     "cow": (26, "majestic white sacred cow head with big horns, front portrait, colorful paint splashes, golden glowing halo of flowers" + R)}
torch.set_num_threads(4)
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
i2i = AutoPipelineForImage2Image.from_pipe(t)
for k in sys.argv[2:]:
    s, p = P[k]
    small = f"{sys.argv[1]}/{k}_small.png"
    if not os.path.exists(small):
        t(p, num_inference_steps=4, guidance_scale=0.0, width=640, height=384, generator=torch.Generator().manual_seed(s)).images[0].save(small)
    im = Image.open(small).crop((0, 12, 640, 372)).resize((1280, 720), Image.LANCZOS)
    i2i(p, image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720, generator=torch.Generator().manual_seed(1)).images[0].save(f"{sys.argv[1]}/{k}.png")
    print(k, flush=True)
