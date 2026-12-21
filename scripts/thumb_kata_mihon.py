"""サムネの型10個の見本(docs/thumb_kata.jpg)。全部を白目の回の「なぜ人間だけ ／ 白目が目立つ？」で作る
(ユーザーの希望。2026年12月21日「内容がちがうと分かりにくいから全部なぜ人間だけ白目が目立つ？で作ってみて」)。
言葉と数字は scripts/naze_shirome.txt から。

    PYTHONPATH=. python scripts/thumb_kata_mihon.py <出力フォルダ> <素材フォルダ> [--zip]
素材フォルダ: chimp.jpg(チンパンジーの顔) human_eye.jpg(人間の目のアップ)
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import shirome_thumb as st  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402

T = dict(top="なぜ人間だけ", main="白目が目立つ？", red="白目")


def eye(name, w, **kw):
    im = st.eye(w, **(st.HUMAN if name == "人間" else st.APE[name]), **kw)
    return k.outlined(im, 4) if name != "人間" else im     # 暗い目は、背景にまぎれないように白いふち


def plans(m: Path):
    apes = ["ゴリラ", "チンパンジー", "オランウータン"]
    dark = st.bg(*k.tr.genre_bg("体・健康"))
    return [
        ("型1_比べ", k.versus(k.plain_bg("海"), (eye("チンパンジー", 480), "チンパンジー"), (eye("人間", 480), "人間"), **T)),
        ("型2_主役1つ", k.one_hero(dark, eye("人間", 800), **T, font=k.MINCHO)),
        ("型3_並べる", k.lineup(k.plain_bg("草原"), [(eye(a, 262), a) for a in apes] + [(eye("人間", 262), "人間")], 3, **T)),
        ("型4_写真と矢印", k.photo_arrow(m / "chimp.jpg", "白目が茶色", (1040, 235), (905, 335), (1060, 185), crop=(0.58, 0.3, 1.25), **T)),
        ("型5_目盛りと境目", k.scale_line(k.plain_bg("夕焼け"), [(212, "白い"), (385, "茶色")], 296,
                                 [(eye("人間", 250), "人間", 690, 206, True)] +
                                 [(eye(a, 215), a, 400 + i * 290, 375, False) for i, a in enumerate(apes)], **T)),
        ("型6_○×", k.maru_batsu(k.plain_bg("空"), (eye("チンパンジー", 310, look=0.2), "視線が読めない"),
                              (eye("人間", 310, look=0.2), "視線が分かる"), **T)),
        ("型7_昔→今", k.before_after(m / "chimp.jpg", m / "human_eye.jpg", "茶色い白目", "真っ白", **T,
                                  lcrop=(0.70, 0.36, 3.2), rcrop=(0.42, 0.9, 1.32))),
        ("型8_地図でここだけ", k.only_here((108, 19, 60), {"Japan"}, (138, 36), "見つけたのは日本の研究者", (890, 470),
                                  art=(eye("人間", 400), 1010, 300), **T)),
        ("型9_数字が主役", k.big_number(k.plain_bg("黄"), [("茶色い白目のサル", "白"), ("真っ白な白目のサル", "白")], "91種⇔0種",
                                red="0種", top=T["top"], main=T["main"], main_red=T["red"])),
        ("型10_四隅のヒント", k.four_hints(m / "human_eye.jpg", ["サルは視線を隠す", "ババ抜きでバレる", "生後2日で反応", "寄付が3倍に"],
                                  crop=(0.47, 0.95, 1.2), **T)),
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


def main(out, mat):
    made = k.build(plans(Path(mat)), out, "kata", ymm4="--zip" in sys.argv)
    grid(made, Path(out) / "型の一覧.jpg")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
