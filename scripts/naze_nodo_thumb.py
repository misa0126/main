"""のどの回(台帳ニッチ版 No.16)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。文字は3案とも台帳の「のどの設計ミス」
絵はユーザーが雰囲気の見本9枚から選んだ3つ(レントゲン・昔の油絵・赤いトンネル)を、くっきりさせたもの(作り方は docs/thumb_kata.md)
PYTHONPATH=. python scripts/naze_nodo_thumb.py <出力フォルダ> <絵のフォルダ>"""
import sys
from pathlib import Path

from PIL import Image

from material_collector import thumb_kata as k, thumb_ichigyou as t

if __name__ == "__main__":
    e = Path(sys.argv[2])
    k.build([(f"案{i}_{n}", t.ichigyou(Image.open(e / f"{n}.png").convert("RGBA"), "のどの設計ミス", meishi=("のど",)))
             for i, n in enumerate(("レントゲン", "昔の油絵", "赤いトンネル"), 1)], sys.argv[1], "nodoX")
