"""男の乳首の回のサムネ案2の絵を作る: アポロン像の版画(Wellcome Collection L0049008、著作権切れ)に色を付け、sd-turbo で絵の具のはじける絵に描き直す。
はじめに作った胎児の絵は、不気味で「乳首」ともつながらないのでやめた。
python scripts/naze_chikubi_bg.py <L0049008.jpg> <出力フォルダ> [強さ]   https://iiif.wellcomecollection.org/image/L0049008/full/2400,/0/default.jpg"""
import sys

import cv2
import numpy as np
from PIL import Image

W, H = 1280, 720


def moto(path):
    im = Image.open(path).convert("L").crop((0, 140, 1900, 140 + 1069)).resize((W, H), Image.LANCZOS)
    a = np.asarray(im, np.float32)
    g = cv2.GaussianBlur(a, (0, 0), 1.6)
    paper = np.percentile(a, 90)
    # 紙(ふちから続く明るい所)と体を分ける
    s = ((cv2.GaussianBlur(a, (0, 0), 1.0) < paper - 14) * 255).astype(np.uint8)
    s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((9, 9)))
    s = cv2.copyMakeBorder(s, 4, 0, 4, 4, cv2.BORDER_CONSTANT, value=0)
    cv2.floodFill(s, None, (0, 0), 128)
    for q in ((W + 7, H + 3), (1040, 575), (494, 700), (1254, 660)):         # わきの下・布の間の紙も抜く
        if s[q[1], q[0]] == 0:
            cv2.floodFill(s, None, q, 128)
    m = (s[4:, 4:-4] != 128).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = cv2.GaussianBlur((lab == 1 + st[1:, 4].argmax()).astype(np.float32), (0, 0), 1.5)[..., None]
    v = np.clip((g - 60) / (paper - 60), 0, 1)[..., None] ** 1.5
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    f = np.clip((x * .8 + y * .6 - 250) / 900, 0, 1)[..., None]
    hi = np.array((90, 225, 255)) * (1 - f) + np.array((255, 120, 60)) * f
    lo = np.array((20, 30, 130)) * (1 - f) + np.array((120, 10, 90)) * f
    rnd = np.random.default_rng(5)
    r = sum(cv2.resize(rnd.random((H // q + 2, W // q + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * k for q, k in ((190, .5), (80, .3), (30, .2)))
    bg = np.array((10, 4, 26)) + np.clip(r - .5, 0, 1)[..., None] * 3 * (np.array((20, 60, 150)) * (1 - f) + np.array((150, 30, 90)) * f)
    return Image.fromarray(np.clip(bg * (1 - m) + (lo * (1 - v) + hi * v) * m, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    out = sys.argv[2]
    im = moto(sys.argv[1]); im.save(f"{out}/moto.png")
    for s in sys.argv[3:]:
        import torch
        from diffusers import AutoPipelineForImage2Image
        t = AutoPipelineForImage2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16", local_files_only=True)
        t("marble statue of apollo, male bust and chest, made of colorful blue and orange paint splashes, dark background, vivid digital painting, sharp focus, "
          "rich saturated colors, dramatic, highly detailed, masterpiece", image=im, num_inference_steps=5, strength=float(s), guidance_scale=0.0,
          width=W, height=H, generator=torch.Generator().manual_seed(1)).images[0].save(f"{out}/ai_{s}.png")
