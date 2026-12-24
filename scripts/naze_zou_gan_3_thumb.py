"""ゾウとがんの回のサムネ4回目。3回目(naze_zou_gan_2_thumb.py)は「気にいらない」。文字は企画台帳のまま。
  案1 体が光る細胞でできたガラスのゾウ(紫と金) / 案2 赤い稲妻の中を進んでくるゾウ(青緑と赤) / 案3 霧の中の巨大なゾウと、見上げる小さな人(青と灯りの金)
PYTHONPATH=. python scripts/naze_zou_gan_3_thumb.py <出力フォルダ> <naze_zou_gan_3_bg.py の出力フォルダ>
絵は naze_zou_gan_3_bg.py の sukeru:2 arashi:2 hito:2"""
import sys

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

from material_collector import thumb_ichigyou as t, thumb_kata as k

MOJI = "ゾウとがんの謎"


def bg(name, box=(0, 0, 1), color=1.12, light=1.12):
    im = Image.open(f"{sys.argv[2]}/{name}.png").convert("RGB")
    w, h = im.size
    x, y, q = box
    im = im.crop((int(w * x), int(h * y), int(w * (x + q)), int(h * (y + q)))).resize((1280, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
    a = np.asarray(ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(color)).enhance(light), np.float32)
    return Image.fromarray(np.clip(t.zara(a, 3), 0, 255).astype(np.uint8)).convert("RGBA")


if __name__ == "__main__":
    k.build([("案1_細胞が光るガラスのゾウ", t.ichigyou(bg("sukeru2", (.02, .04, .94), 1.2, 1.25), MOJI, width=1200)),
             ("案2_赤い稲妻とゾウ", t.ichigyou(bg("arashi2"), MOJI, width=1200)),
             ("案3_霧の中の巨大なゾウ", t.ichigyou(bg("hito2", (0, 0, 1), 1.2, 1.22), MOJI, width=1200))], sys.argv[1], "zouI")
