"""赤ちゃんの記憶の回のサムネ(2回目)の絵を作る(sd-turbo)。
python scripts/naze_akachan_kioku_2_bg.py yurikago 出力フォルダ   … 案3 からっぽのゆりかごから飛び去る光るチョウ(4枚)
python scripts/naze_akachan_kioku_2_bg.py nou 出力フォルダ        … 案2 緑に光る脳(3枚)
python scripts/naze_akachan_kioku_2_bg.py finish yurikago(か nou) 元.png 出力.png  … 広げて、くっきり描き直す"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

S = ", vivid digital painting, rich saturated colors, dramatic light, highly detailed, masterpiece"
P = {"yurikago": "small empty antique wooden baby cradle on the floor at the bottom, hundreds of glowing golden butterflies flying up and away into the dark, deep blue night room, moonlight, wide shot" + S,
     "nou": "giant glowing human brain in the dark, green glowing neurons growing like branches, golden sparks fading away, black background" + S}
torch.set_num_threads(4)
g = lambda i: torch.Generator().manual_seed(i)
if sys.argv[1] == "finish":
    t = AutoPipelineForImage2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
    im = Image.open(sys.argv[3]).convert("RGB")
    if sys.argv[2] == "yurikago":                               # ゆりかごが文字の下に出るよう小さくして下に置き、上と左右はチョウの空を折り返してのばす
        a = np.asarray(im.resize((800, 450), Image.LANCZOS))
        sky = a[:135]
        a = np.concatenate([sky[:, ::-1], sky[::-1], a])
        im = Image.fromarray(np.pad(a, ((0, 0), (240, 240), (0, 0)), mode="reflect")[:720])
    im = im.resize((1280, 720), Image.LANCZOS)
    t(P[sys.argv[2]] + ", sharp focus", image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720, generator=g(1)).images[0].save(sys.argv[4])
else:
    t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
    for i in range(1, 5 if sys.argv[1] == "yurikago" else 4):
        t(P[sys.argv[1]], num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=g(i)).images[0].save(f"{sys.argv[2]}/{sys.argv[1]}{i}.png")
