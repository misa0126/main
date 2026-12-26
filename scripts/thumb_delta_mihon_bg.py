"""scripts/thumb_delta_mihon.py の元の絵を作る(sd-turbo。4枚で約3分)。python scripts/thumb_delta_mihon_bg.py <出力フォルダ>
1回目を768×432で作って(実際は1つの話に4枚ずつ作って選んだ)、2回目に1280×720で描きこむ"""
import os
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

E = ", grainy screen print poster, bold two color, high contrast, dramatic light, highly detailed, masterpiece"
NAKAMI = {  # 名前: (1回目の指示文, 種, 切り取り, 2回目の指示文)
    "majo": ("huge black witch silhouette with pointed hat and long crooked fingers, glowing green smoke, villagers with torches below, dark red night", 2, None,
             "black silhouette of a witch with tall pointed hat, green glowing smoke, red flames"),
    "zou": ("giant elephant full body side view made of glowing blue light, dark red cell texture background", 2, (70, 20, 768, 412),
            "one giant blue elephant side view, plain dark red background"),
    "osu": ("one lone peacock male with huge spread tail, vivid blue, dark red background", 1, None,
            "one male peacock with huge spread tail, vivid blue and green feathers, dark red background"),
    "yoru": ("tiny man silhouette standing on hill looking up at gigantic starry night sky, deep blue and gold", 2, None,
             "lone man silhouette on a hill under enormous dark starry night sky"),
}
os.makedirs(sys.argv[1], exist_ok=True)
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
r = AutoPipelineForImage2Image.from_pipe(t)
g = lambda s: torch.Generator().manual_seed(s)
for na, (p, sd, kiri, p2) in NAKAMI.items():
    im = t(p + E, num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=g(sd)).images[0]
    im = (im.crop(kiri) if kiri else im).resize((1280, 720), Image.LANCZOS)
    r(p2 + ", grainy screen print, high contrast, highly detailed, masterpiece", image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0,
      width=1280, height=720, generator=g(0)).images[0].save(f"{sys.argv[1]}/{na}.png")
