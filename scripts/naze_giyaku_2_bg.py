"""案2・3の絵(sd-turbo)。python scripts/naze_giyaku_2_bg.py 瓶 出力.png [1回目の絵.png] / 海 出力.png
瓶は、1回目を 1280x720 に広げて描き直す(くっきりする)"""
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

Q = ", vivid digital painting, rich saturated colors, dramatic light, highly detailed, masterpiece, concept art"
P = {"瓶": ("close-up of one large glass bottle full of white tablets, magical glowing light, emerald green background, old pharmacy", 2),
     "海": ("calm sea at dusk with pink and purple clouds reflected in the water, horizon, starry sky", 1)}
torch.set_num_threads(4)
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
p, seed = P[sys.argv[1]]
im = Image.open(sys.argv[3]).convert("RGB") if len(sys.argv) > 3 else t(p + Q, num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=torch.Generator().manual_seed(seed)).images[0]
if sys.argv[1] == "瓶":
    im = AutoPipelineForImage2Image.from_pipe(t)("emerald green glass medicine bottle, pile of white round tablets, warm golden magical light, sparkles, dark emerald background" + Q, image=im.resize((1280, 720), Image.LANCZOS),
        num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720, generator=torch.Generator().manual_seed(1)).images[0]
im.save(sys.argv[2])
