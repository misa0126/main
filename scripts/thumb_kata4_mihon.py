"""デルタの「1つをドン」以外の型4つの見本(投稿済みの2本で作った比べ用。2026年12月26日「いろんな型になる？１個をどんっておく型になってない？」)。
PYTHONPATH=. python scripts/thumb_kata4_mihon.py <出力> <buddha2.png と kage.png(豚の形)のあるフォルダ>
分割 = 2つを左右に向かい合わせ / 風景 = 小さい影の列と広い景色 / 一面 = 物で画面をうめる / 放射 = 1色の影と放射の線"""
import os
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

from material_collector import thumb_ichigyou as t, thumb_kata as kata

O, B = sys.argv[1] + "/bg", sys.argv[2]
os.makedirs(O, exist_ok=True)
W, H = 1280, 720
Y, X = np.mgrid[0:H, 0:W].astype(float)
E = ", grainy screen print poster, bold two color, high contrast, dramatic light, highly detailed, masterpiece"
P = {"mori": (1, .4, "overhead view of table completely filled with octopus, shrimps, crab, squid, shellfish, raw pork meat, crowded pile, vintage colorful illustration"),
     "seijin": (0, .35, "one medieval christian saint stone statue, bearded man in robe, halo behind head, hands folded, front view, centered, full body sitting, dark red background"),
     "michi": (1, .35, "caravan of camels silhouettes walking through desert dunes toward giant distant gothic cathedral, huge orange sun, dark purple sky")}
if not all(os.path.exists(f"{O}/{k}.png") for k in P):
    ai = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
    i2 = AutoPipelineForImage2Image.from_pipe(ai)
    for k, (sd, st, p) in P.items():
        g = lambda: torch.Generator().manual_seed(sd)
        im = ai(p + E, num_inference_steps=3, guidance_scale=0., width=768, height=432, generator=g()).images[0].resize((W, H), Image.LANCZOS)
        i2(p + E, image=im, num_inference_steps=5, strength=st, guidance_scale=0., width=W, height=H, generator=g()).images[0].save(f"{O}/{k}.png")
op = lambda p: Image.open(p).convert("RGB")
arr = lambda im: np.asarray(im, float)
fin = lambda a, z=11: Image.fromarray(np.clip(t.zara(np.clip(a, 0, 255).astype(np.float32), z), 0, 255).astype(np.uint8)).convert("RGBA")


def yose(im, cx, cy, z, x, y):                          # 元の(cx,cy)が(x,y)に来るよう、z倍で置く
    return arr(im.transform((W, H), Image.AFFINE, (1 / z, 0, cx - x / z, 0, 1 / z, cy - y / z), Image.BICUBIC))


# 分割: 左に聖人(赤)、右に仏(青)。ななめの白い線で分ける
s = yose(op(f"{O}/seijin.png"), 760, 230, 1.12, 330, 185)
b = yose(op(f"{B}/buddha2.png"), 640, 205, 1.6, 950, 190)
d = X - (690 - (Y / H) * 100)
bun = np.where((d > 0)[..., None], b, s)
bun = np.where((abs(d) < 5)[..., None], 245., bun)
# 風景・一面
kei = arr(op(f"{O}/michi.png")) * .92
mo = arr(op(f"{O}/mori.png")) * .8
# 放射: 黄と紫の放射の線に、豚の黒い影
r = (np.floor(np.degrees(np.arctan2(Y - 400, X - 640)) / 12) % 2)[..., None]
ho = r * np.array((226, 160, 40.)) + (1 - r) * np.array((70, 34, 96.))   # 赤と白の放射は旭日旗に見えるので使わない
ho *= (1.05 - .5 * np.clip(np.hypot((X - 640) / 800, (Y - 360) / 480) - .3, 0, 1))[..., None]
m = arr(Image.open(f"{B}/kage.png").convert("L"))[..., None] / 255
ho = ho * (1 - m) + np.array((14, 8, 10.)) * m

kata.build([("分割_聖人ブッダ", t.ichigyou(fin(bun), "聖人ブッダ", y=412, width=1130)),
            ("風景_聖人ブッダ", t.ichigyou(fin(kei), "聖人ブッダ", ue="キリスト教にいた仏")),
            ("一面_食のタブー", t.ichigyou(fin(mo), "食のタブー", ue="神が禁じた食材")),
            ("放射_食のタブー", t.ichigyou(fin(ho, 16), "食のタブー"))], sys.argv[1], "kata4")
