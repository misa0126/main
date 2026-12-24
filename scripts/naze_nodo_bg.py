"""のどの回の案2(横顔)と案3(太古の魚)の絵(sd-turbo を2回)。python scripts/naze_nodo_bg.py 横顔.png 魚.png"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
E = "sharp focus, highly detailed, masterpiece"
J = [("side profile portrait of a statue head, head tilted back, long neck glowing orange cracks in the throat, blue and orange paint splashes, dark background, vivid digital painting, highly detailed, masterpiece", 21, 100,
      "side profile of a beautiful human head and long neck looking up, blue and orange paint splashes, fiery orange light glowing in the throat, dark background, vivid digital painting, " + E, 5),
     ("giant ancient armored fish dunkleosteus in the deep dark ocean, tiny human diver silhouette in front of it, god rays, cinematic epic digital painting, teal and orange, highly detailed, masterpiece", 21, 95,
      "giant ancient armored fish with wide open mouth in the deep ocean, god rays, bubbles, teal and orange, cinematic epic digital painting, " + E, 2)]
one = [t(p, num_inference_steps=3, guidance_scale=0.0, width=640, height=384, generator=torch.Generator().manual_seed(s)).images[0] for p, s, *_ in J]
g = AutoPipelineForImage2Image.from_pipe(t)
for im, (_, _, up, p, s), out in zip(one, J, sys.argv[1:]):
    a = np.asarray(im.resize((1280, 768), Image.LANCZOS))
    a = np.concatenate([a[up:], a[::-1][:up - 48]])                 # 上へずらし、下のあきは折り返してうめる
    g(p, image=Image.fromarray(a), num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720, generator=torch.Generator().manual_seed(s)).images[0].save(out)
