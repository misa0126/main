"""男の乳首の回のサムネ2回目の、案2(男女の横顔)と案3(オスの馬)の絵を作る(sd-turbo を2回。1回目 768x432、目が文字の上に出るように切り取って、2回目 1280x720 で描き直し)。
python scripts/naze_chikubi_2_bg.py <出力フォルダ> [kao か uma だけ]  … kao.png と uma.png。1回目の絵 kao1.png・uma1.png があれば、それを使う"""
import os
import sys

import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image, ImageDraw, ImageFilter

S = ", vivid digital painting, rich saturated colors, dramatic, highly detailed, masterpiece"
P = {"kao": ("man and woman face profile silhouettes facing each other, man made of blue paint splashes on the left, woman made of pink paint splashes on the right, "
             "exploding colorful paint between them, dark background" + S, (192, 227), 2.19),
     "uma": ("majestic black stallion horse head and flowing mane, portrait, emerald green and gold paint splashes, glowing mist" + S, (150, 144), 2.0)}
KAO = [[(118, 60), (170, 20), (240, 2), (320, 20), (368, 60), (378, 120), (372, 160), (360, 200), (378, 252), (358, 270), (352, 300), (342, 335), (300, 350), (240, 345), (244, 432), (0, 432), (0, 385), (90, 340), (180, 290), (150, 230), (115, 160)],
       [(425, 120), (450, 90), (520, 70), (590, 110), (620, 180), (600, 260), (590, 320), (640, 370), (700, 432), (520, 432), (515, 360), (440, 362), (404, 340), (392, 295), (398, 275), (380, 252), (400, 215), (412, 170)]]
torch.set_num_threads(4)
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
i2i = AutoPipelineForImage2Image.from_pipe(t)
for k, (p, (x, y), z) in P.items():
    if len(sys.argv) > 2 and k not in sys.argv:
        continue
    a = f"{sys.argv[1]}/{k}1.png"
    if not os.path.exists(a):
        t(p, num_inference_steps=3, guidance_scale=0.0, width=768, height=432, generator=torch.Generator().manual_seed(1)).images[0].save(a)
    im = Image.open(a).convert("RGB")
    im = im.resize((int(768 * z), int(432 * z)), Image.LANCZOS).crop((x, y, x + 1280, y + 720))
    if k == "kao":                                           # 顔のまわりの白い斑点を、なめらかなこい紺に沈める(顔は触らない)
        m = Image.new("L", im.size, 255)
        d = ImageDraw.Draw(m)
        for q in KAO:
            d.polygon([(u * z - x, v * z - y) for u, v in q], fill=0)
        w = im.filter(ImageFilter.MedianFilter(9))
        r = w.convert("HSV").split()
        w = Image.composite(Image.new("RGB", im.size, (12, 12, 50)), w, r[1].point(lambda v: 255 if v < 110 else 0).filter(ImageFilter.GaussianBlur(3)))
        im = Image.composite(w.filter(ImageFilter.GaussianBlur(2)).point(lambda v: v * .8), im, m.filter(ImageFilter.GaussianBlur(4)))
        im.save(f"{sys.argv[1]}/kao_moto.png")
    i2i(p + ", sharp focus", image=im, num_inference_steps=4, strength=.4 if k == "kao" else .5, guidance_scale=0.0, width=1280, height=720, generator=torch.Generator().manual_seed(1)).images[0].save(f"{sys.argv[1]}/{k}.png")
