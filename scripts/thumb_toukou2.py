"""投稿済みの2本のサムネ(題材の名前を大きく+上に小さい字)。PYTHONPATH=. python scripts/thumb_toukou2.py <出力フォルダ> <thumb_toukou2_bg.py の出力フォルダ>"""
import sys

import numpy as np
from PIL import Image

from material_collector import thumb_ichigyou as t, thumb_kata as kata

op = lambda n: Image.fromarray(np.clip(t.zara(np.asarray(Image.open(f"{sys.argv[2]}/{n}.png").convert("RGB"), np.float32), 11), 0, 255).astype(np.uint8)).convert("RGBA")
kata.build([("聖人ブッダ", t.ichigyou(op("buddha2"), "聖人ブッダ", ue="キリスト教にいた仏")),
            ("食のタブー", t.ichigyou(op("buta2"), "食のタブー", ue="神が禁じた肉"))], sys.argv[1], "toukou")
