"""スカスカの体の回のサムネの背景(AIの絵。sd-turbo を2回。1回目 768x432、2回目 1280x720 に広げて描き直し)。
python scripts/naze_kabe_surinuke_bg.py 候補 出力フォルダ seed…   / 仕上げ 1回目の絵 出力.png 指示の番号(何組でも続けて書ける)
使ったのは b0_1(星空の体)と b4_2(夕焼けの人。横15〜82%・縦25〜92% に寄せてから仕上げ)"""
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

E = ", vivid digital painting, highly detailed, rich saturated colors, epic, dramatic lighting, masterpiece, concept art"
P = ["silhouette of a standing person filled with a glowing galaxy and stars, seen from behind, colorful nebula sky at sunset",
     "tiny silhouette of a person standing in front of a gigantic glowing atom, luminous electron orbits, emerald green and magenta nebula",
     "transparent glass human figure full of stars floating in colorful clouds, turquoise and pink",
     "tiny person floating inside a vast empty glowing sphere of blue light with one small bright golden core at the center",
     "giant human silhouette made of night sky standing over an orange sunset landscape, stars inside the body"]
if __name__ == "__main__":
    t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
    if sys.argv[1] == "候補":
        for s in map(int, sys.argv[3:]):
            for n, p in enumerate(P):
                t(p + E, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=torch.Generator().manual_seed(s)).images[0].save(f"{sys.argv[2]}/b{n}_{s}.png")
    else:
        t = AutoPipelineForImage2Image.from_pipe(t)
        for f, out, n in zip(*[iter(sys.argv[2:])] * 3):
            im = Image.open(f).convert("RGB").resize((1280, 720), Image.LANCZOS)
            t(P[int(n)] + ", sharp focus" + E, image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0,
              width=1280, height=720, generator=torch.Generator().manual_seed(1)).images[0].save(out)
