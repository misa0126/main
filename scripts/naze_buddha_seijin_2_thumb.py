"""聖人になったブッダの回(台帳ニッチ版 No.114)のサムネ、2回目。文字は台帳の「聖人になったブッダ」のまま、背景を3枚とも替えた(ユーザー「サムネ気にいらないから背景かえて」)。
  案1: 教会の中にすわる、大きな金の仏像 / 案2: 半分が金のブッダ、半分が白い大理石の聖人の顔 / 案3: 絵の具の色がはじけるブッダの顔
背景は scripts/naze_buddha_seijin_2_bg.py。PYTHONPATH=. python scripts/naze_buddha_seijin_2_thumb.py <出力フォルダ> <背景のフォルダ>"""
import sys

import numpy as np
from PIL import Image, ImageEnhance

from material_collector import thumb_ichigyou as t, thumb_kata as k

MOJI = "聖人になったブッダ"


def murasaki(im):
    """血に見える赤っぽいピンクを、紫に寄せる(オレンジの絵の具はそのまま)"""
    h = np.asarray(im.convert("HSV")).astype(np.float32)
    w = np.clip((h[..., 0] - 222) / 8, 0, 1) + np.clip((8 - h[..., 0]) / 6, 0, 1)
    h[..., 0] = (h[..., 0] - 42 * w) % 256
    return Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")


if __name__ == "__main__":
    o = lambda n: Image.open(f"{sys.argv[2]}/{n}_fin.png").convert("RGB")
    bg = [ImageEnhance.Contrast(b).enhance(1.08).convert("RGBA") for b in (o("a").point(lambda v: int(255 * (v / 255) ** .78)), o("h"), murasaki(o("e")))]
    k.build([(f"案{i}_{MOJI}", t.ichigyou(b, MOJI)) for i, b in enumerate(bg, 1)], sys.argv[1], "buddhaB")
