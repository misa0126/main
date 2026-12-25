"""サムネの背景(sd-turbo を2回。1回目で構図、2回目は 1280x720 に広げて描き直し)。python scripts/naze_zou_gan_2_bg.py 出力フォルダ (約4分)"""
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

E = "vivid digital painting, highly detailed, rich saturated colors, dramatic, masterpiece"
# 名前, 大きさ, seed, 1回目の指示, 切り取り(左,上,幅), 2回目の指示, 描き直す強さ
J = [("r1", (640, 512), 26, "one single majestic elephant head facing viewer, symmetrical centered portrait, big ears spread wide, made of blue and orange paint splashes, dark background, " + E,
      (0, .27, 1.0), "majestic elephant head facing viewer, symmetrical, blue and orange paint splashes, dark background, vivid digital painting, sharp focus, highly detailed, dramatic, masterpiece", .45),
     ("r2", (768, 432), 39, "one elephant silhouette walking under a huge glowing red moon, crimson sky, dark savanna, water reflection, epic digital painting, highly detailed, dramatic, masterpiece",
      (.13, .13, .87), "black elephant and calf in water, red full moon, crimson sky, water reflection, epic digital painting, sharp focus, highly detailed, dramatic, masterpiece", .45),
     ("r3", (768, 432), 13, "one giant elephant standing in golden mist at sunrise, full body side view, tiny human silhouette in front looking up, epic concept art, dramatic volumetric light, oil painting, highly detailed, masterpiece",
      (0, .1, .9), "giant elephant in golden mist, forest, thick brush strokes, oil painting, golden light, rich colors, highly detailed, dramatic, masterpiece", .5)]
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
i2i = AutoPipelineForImage2Image.from_pipe(t)
G = lambda s: torch.Generator().manual_seed(s)
for name, (w, h), seed, p1, (x, y, q), p2, st in J:
    im = t(p1, num_inference_steps=4, guidance_scale=0.0, width=w, height=h, generator=G(seed)).images[0]
    im = im.crop((int(w * x), int(h * y), int(w * x + w * q), int(h * y + w * q * 9 / 16))).resize((1280, 720), Image.LANCZOS)
    i2i(p2, image=im, num_inference_steps=4, strength=st, guidance_scale=0.0, generator=G(1)).images[0].save(f"{sys.argv[1]}/{name}.png")
