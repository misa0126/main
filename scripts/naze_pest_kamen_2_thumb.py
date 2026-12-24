"""ペストの仮面の回(台帳ニッチ版 No.138)のサムネ、2回目。ユーザーの「背景変えて」で、背景3枚を全部描き直した。文字は同じ「鳥の仮面の医者」。
  案1 月夜の石の町を歩く仮面の医者 / 案2 炎のうつる目の仮面を正面から(赤) / 案3 夕焼けの空に黒いつばさを広げる医者
絵は scripts/naze_pest_kamen_2_bg.py。切り取る所は、目とくちばしが文字の上に出るように決めた
PYTHONPATH=. python scripts/naze_pest_kamen_2_thumb.py <出力フォルダ> <月夜.png> <正面.png> <夕焼け.png>"""
import sys

from PIL import Image, ImageEnhance

from material_collector import thumb_kata as k, thumb_ichigyou as t

MOJI = "鳥の仮面の医者"


def kiru(path, x, y, w, bright=1.0, color=1.1):
    """元の絵の (x, y) から幅 w の 16:9 を切り取る"""
    im = Image.open(path).convert("RGB")
    im = im.crop((x, y, x + w, y + round(w * 9 / 16))).resize((k.W, k.H), Image.LANCZOS)
    return ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(bright)).enhance(color).convert("RGBA")


def plans():
    return [(n, t.ichigyou(b, MOJI, width=1200)) for n, b in (
        ("案1_月夜の町の医者", kiru(sys.argv[2], 130, 20, 860, 1.25)), ("案2_炎のうつる仮面", kiru(sys.argv[3], 0, 206, 1024, 1.3)),
        ("案3_つばさを広げる医者", kiru(sys.argv[4], 0, 0, 1024, 1.1)))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "pestL")
