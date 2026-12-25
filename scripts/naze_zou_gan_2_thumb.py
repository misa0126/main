"""ゾウとがんの回のサムネ・背景を描き直した版(前の版 naze_zou_gan_thumb.py は「気にいらないから背景変えて」)。文字は企画台帳のまま。
  案1 絵の具のゾウ(青×オレンジ) / 案2 赤い月とゾウの親子(赤) / 案3 金色の霧の巨大なゾウ(金)
PYTHONPATH=. python scripts/naze_zou_gan_2_thumb.py <出力フォルダ> <naze_zou_gan_2_bg.py の出力フォルダ>"""
import sys

import numpy as np
from PIL import Image, ImageEnhance

from material_collector import thumb_ichigyou as t, thumb_kata as k

MOJI = "ゾウとがんの謎"


def bg(name, box=(0, 0, 1), color=1.1, light=1.0, vig=.45):
    im = Image.open(f"{sys.argv[2]}/{name}.png").convert("RGB")
    x, y, q = box
    im = im.crop((int(1280 * x), int(720 * y), int(1280 * (x + q)), int(720 * (y + q)))).resize((1280, 720), Image.LANCZOS)
    a = np.asarray(ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(color)).enhance(light), np.float32)
    yy, xx = np.mgrid[0:720, 0:1280]
    v = 1 - vig * np.clip(np.hypot((xx - 640) / 800, (yy - 360) / 500) - .45, 0, 1)
    return Image.fromarray(np.clip(t.zara(a * v[..., None], 6), 0, 255).astype(np.uint8)).convert("RGBA")


if __name__ == "__main__":
    k.build([("案1_絵の具のゾウ", t.ichigyou(bg("r1"), MOJI, width=1200)),
             ("案2_赤い月とゾウの親子", t.ichigyou(bg("r2", (.08, .11, .89)), MOJI, width=1200)),
             ("案3_金色の霧の巨大なゾウ", t.ichigyou(bg("r3", color=1.25), MOJI, width=1200))], sys.argv[1], "zouH")
