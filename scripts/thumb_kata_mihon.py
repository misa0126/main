"""サムネの型10個の見本(docs/thumb_kata.jpg)。全部を白目の回の「なぜ人間だけ ／ 白目が目立つ？」で作る
(ユーザーの希望。2026年12月21日「内容がちがうと分かりにくいから全部なぜ人間だけ白目が目立つ？で作ってみて」)。
言葉と数字は scripts/naze_shirome.txt から。

    PYTHONPATH=. python scripts/thumb_kata_mihon.py <出力フォルダ> [--zip]
実写の写真は使わない。顔・目・背景は全部描く(背景は material_collector/thumb_haikei.py)。
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import shirome_thumb as st  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei, noise  # noqa: E402

T = dict(top="なぜ人間だけ", main="白目が目立つ？", red="白目")


def eye(name, w, **kw):
    im = st.eye(w, **(st.HUMAN if name == "人間" else st.APE[name]), **kw)
    return k.outlined(im, 4) if name != "人間" else im     # 暗い目は、背景にまぎれないように白いふち


def paint(size, shapes, seed=1):
    """形を順にぬって、水彩のむら・ふちの影・こげ茶の線を付ける。shapes=[(関数(d, 色), 色)]"""
    S = 2
    w, h = size[0] * S, size[1] * S
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    n = np.asarray(Image.fromarray(noise(seed, 5, 5)).resize((w, h)), np.float32)
    for fn, col in shapes:
        m = Image.new("L", (w, h), 0)
        fn(ImageDraw.Draw(m), S)
        line = m.filter(ImageFilter.MaxFilter(9))
        out.paste((44, 24, 16, 255), (0, 0), line)
        soft = np.asarray(m.filter(ImageFilter.GaussianBlur(16 * S)), np.float32) / 255
        lit = (0.62 + 0.42 * np.clip(soft * 1.6 - 0.6, 0, 1)) * (0.9 + 0.2 * n)
        out.paste(Image.fromarray(np.clip(np.array(col, np.float32) * lit[..., None], 0, 255).astype(np.uint8)), (0, 0), m)
    return out.resize(size, Image.LANCZOS)


def oval(cx, cy, rx, ry):
    return lambda d, S: d.ellipse([v * S for v in (cx - rx, cy - ry, cx + rx, cy + ry)], fill=255)


def curve(x0, x1, y, deep, w=5):
    """口・鼻の線"""
    return lambda d, S: d.arc([v * S for v in (x0, y - deep, x1, y + deep)], 20, 160, fill=255, width=w * S)


def chimp(w, look=0.0):
    """チンパンジーの顔(500×470 で描いて w に縮める)"""
    fur, skin, pale = (74, 52, 42), (196, 142, 108), (222, 176, 142)
    im = paint((500, 470), [
        (oval(58, 225, 52, 66), skin), (oval(442, 225, 52, 66), skin), (oval(250, 215, 190, 200), fur),
        (lambda d, S: (oval(168, 200, 100, 88)(d, S), oval(332, 200, 100, 88)(d, S), oval(250, 260, 130, 100)(d, S)), skin),
        (oval(250, 345, 138, 102), pale), (oval(232, 290, 9, 6), (70, 40, 32)), (oval(268, 290, 9, 6), (70, 40, 32)),
        (curve(155, 345, 350, 44, 4), (90, 50, 40))], 3)
    e = st.eye(150, **st.APE["チンパンジー"], look=look)
    for x in (92, 258):
        im.alpha_composite(e, (x, 168))
    return im.resize((w, w * 470 // 500), Image.LANCZOS)


def human(w, look=0.0):
    """人間の顔(500×470)"""
    hair, skin = (58, 40, 34), (246, 204, 170)
    def bangs(d, S):         # 前髪: おでこに落ちるぎざぎざの毛束
        pts = [(74, 262), (68, 170), (100, 84), (170, 28), (250, 12), (330, 28), (400, 84), (432, 170), (426, 262), (404, 196),
               (378, 150), (352, 204), (318, 142), (276, 196), (240, 138), (196, 200), (160, 146), (124, 204), (100, 196)]
        d.polygon([(x * S, y * S) for x, y in pts], fill=255)
    im = paint((500, 470), [
        (oval(250, 205, 182, 196), hair), (oval(84, 250, 26, 40), skin), (oval(416, 250, 26, 40), skin), (oval(250, 252, 162, 200), skin),
        (bangs, hair),
        (curve(222, 278, 318, 14, 4), (170, 104, 84)), (curve(190, 310, 365, 40, 6), (170, 60, 56)),
        (lambda d, S: d.arc([v * S for v in (108, 176, 228, 240)], 200, 340, fill=255, width=9 * S), hair),
        (lambda d, S: d.arc([v * S for v in (272, 176, 392, 240)], 200, 340, fill=255, width=9 * S), hair)], 5)
    e = st.eye(150, **st.HUMAN, look=look)
    for x in (90, 260):
        im.alpha_composite(e, (x, 208))
    return im.resize((w, w * 470 // 500), Image.LANCZOS)


def plans():
    apes = ["ゴリラ", "チンパンジー", "オランウータン"]
    return [
        ("型1_比べ", k.versus(haikei("もや", "青緑"), (eye("チンパンジー", 460), "チンパンジー"), (eye("人間", 460), "人間"), **T)),
        ("型2_主役1つ", k.one_hero(haikei("波線", "赤", 4), eye("人間", 740), **T, font=k.MINCHO)),
        ("型3_並べる", k.lineup(haikei("風景", "昼", 2), [(eye(a, 262), a) for a in apes] + [(eye("人間", 262), "人間")], 3, **T)),
        ("型4_絵と矢印", k.photo_arrow(haikei("放射", "緑", 5), "白目が茶色", (925, 250), (775, 285), (1050, 205), art=(chimp(450), 640, 335), **T)),
        ("型5_目盛りと境目", k.scale_line(haikei("水中"), [(212, "白い"), (385, "茶色")], 296,
                                 [(eye("人間", 250), "人間", 640, 206, True)] +
                                 [(eye(a, 215), a, 400 + i * 290, 372, False) for i, a in enumerate(apes)], **T)),
        ("型6_○×", k.maru_batsu(haikei("斑点紙", "生成り", 3), (eye("チンパンジー", 300, look=0.2), "視線が読めない"),
                              (eye("人間", 300, look=0.2), "視線が分かる"), **T)),
        ("型7_昔→今", k.before_after(haikei("もや", "茶", 2), haikei("もや", "紺", 6), "茶色い白目", "真っ白", **T,
                                  lart=chimp(370), rart=human(370))),
        ("型8_地図でここだけ", k.only_here((108, 19, 60), {"Japan"}, (138, 36), "見つけたのは日本の研究者", (890, 478),
                                  art=(eye("人間", 380), 1010, 300), **T)),
        ("型9_数字が主役", k.big_number(haikei("しぶき", "青", 8), [("茶色い白目のサル", "白"), ("真っ白な白目のサル", "白")], "91種⇔0種",
                                red="0種", top=T["top"], main=T["main"], main_red=T["red"])),
        ("型10_四隅のヒント", k.four_hints(haikei("もや", "夕雲", 7), ["サルは視線を隠す", "ババ抜きでバレる", "赤ちゃんも気づく", "お金が約3倍に"],
                                  art=(human(390, look=0.18), 640, 208), **T)),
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
