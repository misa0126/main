"""反物質の回のサムネ(2回目)の絵。sd-turbo で場面を作り、人を文字の下へ動かしてから、もう一度描き直す。
python scripts/naze_hanbusshitsu_2_bg.py <出力フォルダ>  → kagami.png・ginga.png(1280x720)。下絵だけなら後ろに x"""
import os
import sys

import cv2
import numpy as np
from PIL import Image

W, H = 1280, 720
E = ", moody atmospheric digital painting, rich saturated colors, cinematic lighting, highly detailed, masterpiece, concept art"
P = {"ginga": ("tiny lone human silhouette standing on a hill, looking up at an enormous glowing spiral galaxy filling the whole night sky, purple and orange" + E, 2),
     "kagami": ("man seen from behind standing in front of a huge ornate golden mirror, inside the mirror only a galaxy and stars, no reflection, dark room" + E, 3)}


def hito(a, box):
    """box の中の黒い人の形"""
    x0, y0, x1, y1 = box
    m = np.zeros((H, W), np.uint8)
    m[y0:y1, x0:x1] = (cv2.GaussianBlur(a, (0, 0), 2).max(-1)[y0:y1, x0:x1] < 62) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = (lab == 1 + st[1:, 4].argmax()).astype(np.float32)
    return (np.clip((cv2.GaussianBlur(m, (0, 0), 6) - .5) * 5 + .5, 0, 1) * 255).astype(np.uint8)   # かどを丸く


def kesu(a, m):
    """人を消して、まわりの色と星でうめる"""
    big = cv2.dilate(m, np.ones((25, 25), np.uint8))
    s = cv2.resize(cv2.inpaint(cv2.resize(a, (W // 4, H // 4)), (cv2.resize(big, (W // 4, H // 4)) > 0).astype(np.uint8), 5, cv2.INPAINT_TELEA), (W, H), interpolation=cv2.INTER_CUBIC)
    rnd = np.random.default_rng(2)
    ys, xs = np.where(big > 0)
    for i in rnd.choice(len(ys), 130):
        cv2.circle(s, (int(xs[i]), int(ys[i])), int(rnd.integers(1, 4)), (235, 240, 255), -1, cv2.LINE_AA)
    q = cv2.GaussianBlur(big, (0, 0), 3)[..., None] / 255.
    return a * (1 - q) + s * q


def oku(a, m, q, x, y, iro=(6, 6, 14)):
    """人を q 倍にして、頭のてっぺんの真ん中が (x, y) に来るように置く"""
    ys, xs = np.where(m > 0)
    c = m[ys.min():, xs.min():xs.max() + 1]
    hx = np.where(m[ys.min() + 12] > 0)[0].mean() - xs.min()
    c = cv2.resize(c, None, fx=q, fy=q, interpolation=cv2.INTER_CUBIC)
    z = np.zeros((H, W), np.float32)
    x0 = int(x - hx * q)
    h = min(H - y, c.shape[0])
    z[y:y + h, x0:x0 + c.shape[1]] = c[:h] / 255.
    z = cv2.GaussianBlur(z, (0, 0), 1)[..., None]
    return a * (1 - z) + np.array(iro) * z


def kumu(k, a):
    a = np.asarray(Image.fromarray(a).resize((W, H), Image.LANCZOS))
    if k == "kagami":
        m = hito(a, (500, 262, 910, 720))
        b = kesu(a, m)
        b[510:, 440:960] = b[1:211, 440:960][::-1]                 # 人の後ろにあった下の額ぶちは、上の額ぶちをさかさにしてうめる
        b = np.concatenate([b[:, 64:], b[:, -64:][:, ::-1]], 1)      # 鏡を画面の真ん中へ
        return oku(b, m, 1.0, 640, 492)
    m = hito(a, (570, 355, 720, 632)); return oku(kesu(a, m), m, .58, 640, 500)


if __name__ == "__main__":
    out, only = sys.argv[1], len(sys.argv) > 2
    g = lambda s: None
    if not only:
        import torch
        from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
        t = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo")
        g = lambda s: torch.Generator().manual_seed(s)
    for k, (p, seed) in P.items():
        f = f"{out}/{k}{seed}.png"
        if not os.path.exists(f):
            t(p, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=g(seed)).images[0].save(f)
        im = Image.fromarray(np.clip(kumu(k, np.asarray(Image.open(f).convert("RGB"))), 0, 255).astype(np.uint8))
        im.save(f"{out}/{k}_shitae.png")
        if not only:
            AutoPipelineForImage2Image.from_pipe(t)(p, image=im, num_inference_steps=4, strength=.5, guidance_scale=0.0, generator=g(1)).images[0].save(f"{out}/{k}.png")
