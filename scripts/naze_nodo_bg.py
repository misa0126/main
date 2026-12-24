"""のどの回の案2の絵(sd-turbo。1回目の鯉を大きくし、上へずらして下を描き足してから、2回描き直す)。python scripts/naze_nodo_bg.py 出力.png"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image, ImageFilter

S = "orange and turquoise paint splashes, "
E = "vivid digital painting, highly detailed, rich saturated colors, dramatic, masterpiece"
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
im = t("side profile of one big koi fish with wide open mouth, face close-up, " + S + "dark background, " + E, num_inference_steps=3, guidance_scale=0.0, width=640, height=384,
       generator=torch.Generator().manual_seed(1)).images[0].resize((1280, 768), Image.LANCZOS)
UP = 215
cv = Image.new("RGB", (1280, 720), (35, 52, 58))                # 下のあきは、背景の色でうめる
m = Image.new("L", (1280, 768), 255)
a = np.asarray(m, np.float32).copy(); a[-60:] *= np.linspace(1, 0, 60)[:, None]
cv.paste(im, (0, -UP), Image.fromarray(a.astype(np.uint8)))
# 平らな暗い背景に、青緑の水の光を足す
r = np.asarray(cv, np.float32); y, x = np.mgrid[0:720, 0:1280]
dark = np.clip(1 - np.abs(r - np.array((35, 52, 58))).sum(2) / 70, 0, 1)
dark = np.asarray(Image.fromarray((dark * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), np.float32)[..., None] / 255
rnd = np.random.default_rng(3)
for _ in range(150):                                        # 下にも水のしぶき
    px, py, pr = rnd.uniform(0, 1280), rnd.uniform(470, 720), rnd.uniform(1, 9)
    q = np.clip(pr + .5 - np.hypot(x - px, y - py), 0, 1)[..., None] * dark
    r, dark = r * (1 - q) + np.array(((225, 240, 245), (40, 180, 220), (250, 110, 30))[rnd.integers(3)]) * q, dark * (1 - q)
g = np.exp(-(np.hypot(x - 180, (y - 150) * 1.2) / 420) ** 2)[..., None]
cv = Image.fromarray(np.clip(r * (1 - dark) + dark * (np.array((3, 26, 44)) + g * np.array((0, 120, 130))), 0, 255).astype(np.uint8))
g2 = AutoPipelineForImage2Image.from_pipe(t)
g2("side profile of one big koi fish with wide open mouth, shiny detailed scales, " + S + "glowing teal water, volumetric light, sharp focus, " + E, image=cv, num_inference_steps=5, strength=.62,
   guidance_scale=0.0, width=1280, height=720, generator=torch.Generator().manual_seed(4)).images[0].save(sys.argv[1])
