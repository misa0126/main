"""案2の絵を作る(sd-turbo)。640x512 で魔女と煙の絵を2枚作り、1枚目(帽子の先まで入った後ろ姿)を小さめに置いて、
両わきは2枚目の煙で広げ、1280x720 で描き直す。鏡にして広げると、左右対称の模様が出て不自然だった。
python scripts/naze_majogari_bg.py 出力.png
版画(案1)は https://iiif.wellcomecollection.org/image/V0025811ETC/full/max/0/default.jpg"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image

E = ", exploding colorful paint smoke green orange magenta, vivid digital painting, highly detailed, rich saturated colors, dramatic, masterpiece"
S = "full view of a tall black pointed witch hat worn by a witch with long hair seen from behind, small figure in the center, dark night"
t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
make = lambda n: t(S + E, num_inference_steps=4, guidance_scale=0.0, width=640, height=512, generator=torch.Generator().manual_seed(n)).images[0]
Q = 1.3
a = np.asarray(make(35).resize((int(640 * Q), int(512 * Q)), Image.LANCZOS), np.float32)
a = np.pad(a, ((4, 720 - 4 - a.shape[0]), (0, 0), (0, 0)), mode="edge")
b = np.asarray(make(21).crop((0, 60, 640, 420)).resize((1280, 720), Image.LANCZOS), np.float32).copy()
x0 = (1280 - a.shape[1]) // 2 - 14
w = np.clip(np.minimum(np.arange(a.shape[1]), np.arange(a.shape[1])[::-1]) / 150, 0, 1)[None, :, None]
b[:, x0:x0 + a.shape[1]] = b[:, x0:x0 + a.shape[1]] * (1 - w) + a * w
im = Image.fromarray(b.astype(np.uint8))
im.save(sys.argv[1] + ".moto.png")
AutoPipelineForImage2Image.from_pipe(t)(S + ", sharp focus" + E, image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, width=1280, height=720,
                                       generator=torch.Generator().manual_seed(1)).images[0].save(sys.argv[1])
