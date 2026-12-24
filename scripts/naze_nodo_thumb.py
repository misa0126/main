"""のどの回(台帳ニッチ版 No.16)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「のどの設計ミス」
絵は scripts/naze_nodo_bg.py で作る(のどの形の下絵 → AIで質感)。平らなSVGのままの版は「ちゃちい」と言われた
PYTHONPATH=. python scripts/naze_nodo_thumb.py <出力フォルダ> <絵のフォルダ>"""
import sys
from pathlib import Path

from PIL import Image

from material_collector import thumb_kata as k, thumb_ichigyou as t

if __name__ == "__main__":
    e = Path(sys.argv[2])
    k.build([(f"案{i}_{n}", t.ichigyou(Image.open(e / f"{n}.png").convert("RGBA"), "のどの設計ミス")) for i, n in enumerate(("青いのど", "大理石のど", "赤いのど"), 1)], sys.argv[1], "nodoW")
