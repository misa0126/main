"""聖人になったブッダの回のサムネ(2回目)の背景。sd-turbo で下絵(768x448)→ 組み立て → 1280x720 で清書。
python scripts/naze_buddha_seijin_2_bg.py 下絵 フォルダ / … 組む フォルダ / … 清書 フォルダ [a e h]"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

E = ", vivid digital painting, rich saturated colors, dramatic lighting, highly detailed, masterpiece"
P = {"a1": "giant golden buddha statue sitting inside a huge gothic cathedral, beams of light from above, glowing halo, epic scale, deep blue shadows" + E,
     "e3": "buddha statue head and shoulders in side profile, facing left, closed eyes, back of the head bursting into flying pink, orange and turquoise paint splashes, plain black background" + E,
     "c2": "white marble statue head of a young christian saint, closed eyes, front view, symmetrical, centered close-up portrait, golden halo, dark crimson background" + E,
     "d2": "buddha statue head front view, symmetrical, closed eyes, centered close-up portrait, gold, golden halo, dark crimson background" + E}
Q = {"a": P["a1"], "e": "serene buddha statue face, closed eyes, turquoise and pink, flying orange paint splashes" + E,
     "h": "half golden buddha statue face on the left, half white marble saint statue face on the right, symmetrical, golden halo" + E}
M = "stabilityai/sd-turbo"


def kumu(D):
    o = lambda n: Image.open(f"{D}/{n}.png").convert("RGB")
    o("a1").resize((1280, 747), Image.LANCZOS).crop((0, 27, 1280, 747)).save(D + "/a.png")
    im = o("e3").resize((1280, 747), Image.LANCZOS)                                 # 目が文字の上に出るように上へずらし、下は首をのばす
    c = Image.new("RGB", (1280, 720)); c.paste(im.crop((0, 100, 1280, 580)), (0, 0)); c.paste(im.crop((0, 580, 1280, 747)).resize((1280, 240), Image.LANCZOS), (0, 480)); c.save(D + "/e.png")

    def half(n, ax, eye, sx, sy):                                                   # 像の右半分を、真ん中の線と目の高さでそろえる(足りない右はしは折り返し)
        a = np.asarray(o(n).crop((ax, 0, 768, 448)))
        a = np.concatenate([a, a[:, ::-1]], 1)
        a = Image.fromarray(a).resize((int(a.shape[1] * sx), int(448 * sy)), Image.LANCZOS)
        y = int(eye * sy - 212)
        return np.asarray(a.crop((0, y, 640, y + 720)), np.float32)
    L, R = half("d2", 513, 222, 2.24, 2.44)[:, ::-1], half("c2", 507, 188, 2.0, 2.0)
    g = R.mean(2, keepdims=True) / 255                                               # 聖人の側は、冷たい青の世界にする
    R = (g ** 1.15) * np.array((205, 232, 255), np.float32) * 1.06 + (1 - g) ** 3 * np.array((4, 26, 92), np.float32)
    a = np.concatenate([L, R], 1)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    l = Image.new("L", im.size, 0); ImageDraw.Draw(l).line([(640, 0), (640, 720)], fill=255, width=5)
    a = np.asarray(im, np.float32)
    for r, w in ((1, 1.0), (9, 2.2), (30, 2.4)):
        a = a + np.asarray(l.filter(ImageFilter.GaussianBlur(r)), np.float32)[..., None] / 255 * w * np.array((255, 236, 190), np.float32)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(D + "/h.png")


if __name__ == "__main__":
    mode, D = sys.argv[1:3]
    if mode == "組む":
        kumu(D); sys.exit()
    import torch
    from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
    K, G = dict(torch_dtype=torch.float32, variant="fp16"), lambda s: torch.Generator().manual_seed(s)
    if mode == "下絵":
        t = AutoPipelineForText2Image.from_pretrained(M, **K)
        for n, p in P.items():
            t(p, num_inference_steps=4, guidance_scale=0.0, width=768, height=448, generator=G(int(n[1]))).images[0].save(f"{D}/{n}.png")
    else:
        t = AutoPipelineForImage2Image.from_pretrained(M, **K)
        for n in sys.argv[3:] or "aeh":
            t(Q[n], image=Image.open(f"{D}/{n}.png"), num_inference_steps=5, strength=.4, guidance_scale=0.0, generator=G(1)).images[0].save(f"{D}/{n}_fin.png")
