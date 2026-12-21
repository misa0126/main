"""サムネの型8個の見本(docs/thumb_kata.jpg)。全部を白目の回の「なぜ人間だけ ／ 白目が目立つ？」で作る
(ユーザーの希望。2026年12月21日「内容がちがうと分かりにくいから全部なぜ人間だけ白目が目立つ？で作ってみて」)。
言葉と数字は scripts/naze_shirome.txt から。

    PYTHONPATH=. python scripts/thumb_kata_mihon.py <出力フォルダ> [--zip]
実写の写真は使わない。顔・目は線まで描きこんだ版画風の絵(scripts/thumb_e.py)、背景は( material_collector/thumb_haikei.py)。
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import shirome_2_thumb as s2  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402

T = dict(top="なぜ人間だけ", main="白目が目立つ？", red="白目")


def eye(name, w):
    return s2.eye("人間" if name == "人間" else "サル", w)


def plans():
    apes = ["ゴリラ", "チンパンジー", "オランウータン"]
    return [
        ("型1_比べ", k.versus(haikei("もや", "青緑"), (eye("チンパンジー", 390), "チンパンジー"), (eye("人間", 390), "人間"), **T)),
        ("型2_主役1つ", k.one_hero(haikei("波線", "赤", 4), eye("人間", 590), **T, font=k.MINCHO)),
        ("型3_並べる", k.lineup(haikei("風景", "昼", 2), [(eye(a, 250), a) for a in apes] + [(eye("人間", 250), "人間")], 3, **T)),
        ("型4_絵と矢印", s2.plans()[0][1]),
        ("型5_目盛りと境目", s2.plans()[2][1]),
        ("型6_○×", s2.plans()[1][1]),
        ("型7_昔→今", k.before_after(haikei("もや", "茶", 2), haikei("もや", "紺", 6), "茶色い白目", "真っ白", **T,
                                  lart=eye("サル", 400), rart=eye("人間", 400))),
        ("型8_地図でここだけ", k.only_here((108, 19, 60), {"Japan"}, (138, 36), "見つけたのは日本の研究者", (890, 478),
                                  art=(eye("人間", 330), 1030, 290), **T)),
    ]


def grid(items, dst, cols=2, cw=940):
    ch, lab, g = cw * 9 // 16, 54, 14
    rows = -(-len(items) // cols)
    sheet = Image.new("RGB", (cw * cols + g * (cols + 1), (ch + lab + g) * rows + g), (30, 32, 40))
    d, f = ImageDraw.Draw(sheet), ImageFont.truetype(k.SANS, 34)
    for i, (name, im, _z) in enumerate(items):
        x, y = g + (i % cols) * (cw + g), g + (i // cols) * (ch + lab + g)
        sheet.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
        d.text((x + 4, y + ch + 2), name.replace("_", " "), font=f, fill="white")
    sheet.save(dst, quality=90)


def main(out):
    made = k.build(plans(), out, "kata", ymm4="--zip" in sys.argv)
    grid(made, Path(out) / "型の一覧.jpg")


if __name__ == "__main__":
    main(sys.argv[1])
