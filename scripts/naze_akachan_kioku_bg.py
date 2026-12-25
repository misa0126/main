"""赤ちゃんの記憶の回のサムネの絵を作る(sd-turbo)。案2の、色のしぶきの中にすわる赤ちゃんの後ろ姿(b1)と、案3のくまのぬいぐるみ(k1)。
python scripts/naze_akachan_kioku_bg.py 候補 出力フォルダ         … 768x432 を何枚か作る
python scripts/naze_akachan_kioku_bg.py くま 出力フォルダ         … 案3の、くまのぬいぐるみ
python scripts/naze_akachan_kioku_bg.py 仕上げ 元.png 出力.png 赤ちゃん(か くま) … 1280x720 に広げて、くっきり描き直す"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

KUMA = "one old brown teddy bear sitting on a wooden floor in a sunny nursery room, warm window light, facing the viewer, centered, full body, vintage oil painting, highly detailed, masterpiece"
S = ", vivid digital painting, rich saturated colors, dramatic light, highly detailed, masterpiece"
A = "back view of one small baby sitting alone, looking up at a huge swirling cloud of glowing pink, turquoise and golden paint dissolving into sparkling particles, dark background" + S
B = "one tiny baby seen from behind sitting on the floor in front of a giant glowing doorway of colorful paint splashes and flying photographs, dark blue background" + S
torch.set_num_threads(4)
g = lambda i: torch.Generator().manual_seed(i)
if sys.argv[1] in ("候補", "くま"):
    t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
    for n, p in ((("a", A), ("b", B)) if sys.argv[1] == "候補" else (("k", KUMA),)):
        for i in (1, 2, 3):
            t(p, num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=g(i)).images[0].save(f"{sys.argv[2]}/{n}{i}.png")
else:
    t = AutoPipelineForImage2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
    im = Image.open(sys.argv[2]).convert("RGB").resize((1280, 720), Image.LANCZOS)
    if sys.argv[4] == "くま":
        p = KUMA + ", two shiny black button eyes"
    else:                                                      # 赤いしぶきは血に見えるので金色に。顔が文字の上に出るよう100上げて、下は床を鏡うつしでのばす
        p = B + ", sharp focus"
        h, s_, v = (np.asarray(c).astype(int) for c in im.convert("HSV").split())
        h = np.where((h < 16) | (h > 236), 30, h)
        im = Image.merge("HSV", [Image.fromarray(c.astype(np.uint8)) for c in (h, s_, v)]).convert("RGB")
        a = np.asarray(im)[100:]
        im = Image.fromarray(np.concatenate([a, a[::-1][:100]]))
    t(p, image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720, generator=g(1)).images[0].save(sys.argv[3])
