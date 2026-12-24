"""反物質の回のサムネの絵。下絵を自分で描き、sd-turbo で油絵に描き直す(文章だけだと、稲妻だらけの宇宙や、葉っぱだらけのリンゴになった)。
PYTHONPATH=. python scripts/naze_hanbusshitsu_bg.py 波|リンゴ <出力.png> [下絵だけ]"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, map_coordinates

from material_collector.thumb_haikei import noise

W, H = 1280, 720
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
END = ", vivid saturated oil painting, thick smooth brush strokes, dramatic lighting, highly detailed, masterpiece"
NAMI = "turquoise blue paint wave from the left crashing into crimson red paint wave from the right, brilliant white golden explosion of light between them, paint splashes, deep space" + END
RINGO = "one big shiny red apple, a single stem, rim light, plain black background" + END


def nami():
    """絵の具の波: むらを何度もゆがめて流れを作る。左は青、右は赤、間はぎざぎざの光"""
    cx, cy = 640, 175
    dx, dy = xx - cx, yy - cy
    r, a = np.hypot(dx, dy), np.arctan2(dy, np.abs(dx) + 1)
    n1, n2 = noise(3, 3, 5, .55) - .5, noise(5, 3, 5, .55) - .5
    f = np.sin(a * 11 + n1 * 16 + np.log(r + 40) * 3.2) * .5 + .5              # 光の所から外へのびる筆のあと
    f2 = np.sin(a * 27 + n2 * 22 - np.log(r + 60) * 5) * .5 + .5
    v = np.clip(.62 * f + .38 * f2, 0, 1)
    edge = dx + n1 * 150 + 34 * np.sin(yy / 31 + n2 * 9)
    s = (1 / (1 + np.exp(-edge / 9)))[..., None]
    pal = lambda c: np.dstack([np.interp(v, (0, .35, .7, .92, 1), [q[i] for q in c]) for i in range(3)])
    L = pal([(2, 6, 36), (6, 46, 130), (14, 130, 220), (90, 226, 245), (235, 255, 255)])
    R = pal([(34, 2, 20), (140, 8, 40), (232, 36, 48), (255, 140, 60), (255, 240, 190)])
    img = L * (1 - s) + R * s
    img *= np.clip(1.25 - r / 900, .35, 1)[..., None]
    crack = np.exp(-np.abs(edge) / 16) * np.clip(1.25 - np.abs(dy) / 480, 0, 1)
    img += crack[..., None] * np.array((300, 255, 170)) + (np.exp(-r / 85) * 420)[..., None] * np.array((1, .92, .7))
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    rnd = np.random.default_rng(4)
    for _ in range(420):                                          # 飛びちるしずく
        t, q = rnd.uniform(0, 6.28), 60 + rnd.random() ** .7 * 640
        x, y, z = cx + np.cos(t) * q * 1.2, cy + np.sin(t) * q, rnd.exponential(1.7) + .8
        c = [(150, 235, 255), (255, 170, 110)][int(x > cx)] if rnd.random() < .7 else (255, 250, 220)
        d.ellipse((x - z, y - z, x + z, y + z), fill=c)
    return im


def ringo():
    cx, cy, R = 600, 372, 318
    x, y = (xx - cx) / R, (yy - cy) / R
    kubo = .20 * np.exp(-(x / .30) ** 2)                            # 上と下のくぼみ
    top, bot = -.94 * np.sqrt(np.clip(1 - (np.abs(x) / 1.05) ** 2.5, 0, 1)) + kubo, .93 * np.sqrt(np.clip(1 - (np.abs(x) / 1.05) ** 1.9, 0, 1)) - .09 * np.exp(-(x / .2) ** 2)
    m = gaussian_filter(((y > top) & (y < bot)).astype(np.float32), 1.2)
    h = np.sqrt(np.clip(1 - np.clip(np.hypot(x / 1.05, (y + .02) / .96), 0, 1) ** 2.3, 0, 1))
    li = np.clip(h * .55 - x * .38 - y * .42 + .1, 0, 1.2)            # 左上から光
    st = np.sin(np.arctan2(x, y + 1.6) * 70 + noise(2, 6, 4, .6) * 3) * .5 + .5   # たてのすじ
    c = np.dstack([np.interp(li, (0, .4, .8, 1.2), v) for v in ((58, 178, 236, 255), (4, 12, 40, 110), (16, 22, 34, 70))])
    c += (st ** 3 * li * 60)[..., None] * np.array((.5, 1, .3))
    c += (np.exp(-(((x + .42) / .17) ** 2 + ((y + .42) / .24) ** 2)) * 210)[..., None] * np.array((1, .9, .85))
    c *= (1 - .75 * np.exp(-((x / .26) ** 2 + ((y + .80) / .13) ** 2)))[..., None]
    c += (np.clip((np.hypot(x, y) - .8) * 5, 0, 1) * np.clip(x + .1, 0, 1) * 130)[..., None] * np.array((1, .55, .35))
    im = Image.fromarray(np.clip(c * m[..., None], 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    p = [(600, 142), (604, 110), (616, 76), (636, 44)]
    d.line(p, fill=(96, 56, 24), width=19, joint="curve"); d.line([(a - 4, b) for a, b in p], fill=(190, 128, 62), width=6)
    return im


if __name__ == "__main__":
    kind, out = sys.argv[1:3]
    im = nami() if kind == "波" else ringo()
    if len(sys.argv) > 3:
        im.save(out)
    else:
        import torch
        from diffusers import AutoPipelineForImage2Image
        p = AutoPipelineForImage2Image.from_pretrained("stabilityai/sd-turbo")
        p(NAMI if kind == "波" else RINGO, image=im, num_inference_steps=(4 if kind == "波" else 5), strength=(.5 if kind == "波" else .4), guidance_scale=0.0,
          generator=torch.Generator().manual_seed(1)).images[0].save(out)
