"""白目の回(企画台帳 2026年12月版 No.1)のサムネ。文字は台帳の「サムネ案」のまま(なぜ人間だけ ／ 白目が目立つ？、赤: 白目)。

前に使った型1・2・3と、ユーザーが外した型9・10は使わない。絵は、丸を組み合わせて描いた顔が「きもすぎる」と言われたので
(2026年12月21日)、伸びたサムネ(心臓がん・クジラ・猛獣)と同じ、線まで描きこんだ版画・水彩風の絵にした。
もとの絵は scripts/thumb_e.py で作って scripts/shirome_2_e/ に置いた3枚。白目の色だけ、ここでぬり分ける。
  案1 型4 絵と矢印: 左半分がチンパンジー、右半分が人間
  案2 型6 ○×: 同じ目の、白目が茶色と白
  案3 型5 境目: 赤い線の上が人間の目、下がチンパンジーの目 ← いちばんのおすすめ

    PYTHONPATH=. python scripts/shirome_2_thumb.py <出力フォルダ>
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402

E = Path(__file__).parent / "shirome_2_e"
T = dict(top="なぜ人間だけ", main="白目が目立つ？", red="白目")
N = 700                      # 下の位置は全部、絵を700×700にしたときの画素
BROWN, WHITE = (92, 46, 22), (255, 255, 255)


def load(name):
    return Image.open(E / f"{name}.jpg").convert("RGB").resize((N * 2, N * 2), Image.LANCZOS)


def mask(draw, blur=3):
    m = Image.new("L", (N * 2, N * 2), 0)
    draw(ImageDraw.Draw(m))
    return m.filter(ImageFilter.GaussianBlur(blur))


def tint(im, m, color, paper=0.80):
    """マスクの中を、線(黒)は残したまま色をぬる"""
    a = np.asarray(im, np.float32)
    lum = np.clip(a.mean(2) / 255 / paper, 0, 1)[..., None]
    w = np.asarray(m, np.float32)[..., None] / 255
    return Image.fromarray(np.clip(a * (1 - w) + lum * np.array(color, np.float32) * w, 0, 255).astype(np.uint8))


def ell(d, cx, cy, rx, ry, v=255):
    d.ellipse([t * 2 for t in (cx - rx, cy - ry, cx + rx, cy + ry)], fill=v)


def poly(d, pts, v=255):
    d.polygon([(x * 2, y * 2) for x, y in pts], fill=v)


def chimp():
    im = load("chimp")
    def m(d):
        poly(d, [(188, 268), (208, 238), (236, 226), (262, 238), (284, 272), (250, 284), (215, 282)])
        poly(d, [(440, 272), (462, 238), (488, 226), (514, 238), (534, 268), (508, 282), (472, 284)])
        ell(d, 236, 256, 12, 13, 0), ell(d, 488, 256, 12, 13, 0)
    return tint(im, mask(m), (176, 96, 40), 0.62)


def human():
    im = load("human")
    def m(d):
        poly(d, [(186, 306), (212, 284), (250, 276), (285, 292), (304, 320), (255, 325), (212, 320)])
        poly(d, [(450, 320), (478, 290), (515, 276), (550, 284), (572, 300), (548, 320), (500, 326)])
    return tint(im, mask(m), WHITE, 0.74)


def half_face(w):
    """左半分チンパンジー、右半分人間。目の高さをそろえて鼻の線でつなぎ、だ円に切りぬく"""
    out = Image.new("RGB", (920, 640))
    out.paste(chimp().crop((278, 210, 738, 850)), (0, 0))
    out.paste(human().crop((750, 304, 1210, 944)), (460, 0))
    ImageDraw.Draw(out).line((460, 0, 460, 640), fill=(255, 255, 255), width=8)
    m = Image.new("L", out.size, 0)
    ImageDraw.Draw(m).ellipse((4, 4, 915, 635), fill=255)
    out = out.filter(ImageFilter.UnsharpMask(2, 60, 2)).convert("RGBA")
    out.putalpha(m.filter(ImageFilter.GaussianBlur(1)))
    return k.outlined(out.resize((w, w * 640 // 920), Image.LANCZOS), 6)


LENS = [(0, 430), (90, 330), (180, 262), (270, 228), (380, 218), (500, 246), (610, 300), (700, 372),
        (700, 392), (620, 444), (530, 488), (400, 508), (270, 498), (150, 470), (60, 452)]


def eye(kind, w):
    """版画風の目1つ。白目(と、まわりの肌)の色だけ変える。まつ毛まで入れてアーモンド形に切りぬく"""
    im = load("eye")
    def sclera(d):
        poly(d, LENS)
        ell(d, 372, 362, 146, 128, 0)
    def iris(d):
        ell(d, 396, 362, 108, 116)
        ell(d, 388, 345, 44, 48, 0)
    m = mask(sclera, 4)
    im2 = tint(im, Image.eval(m, lambda v: 255 - v), (232, 196, 164) if kind == "人間" else (150, 116, 96), 0.80)
    im2 = tint(im2, m, WHITE if kind == "人間" else BROWN, 0.74)
    im2 = tint(im2, mask(iris, 5), (226, 140, 58), 0.72)
    def shape(d):
        t = np.linspace(0, np.pi, 60)
        x = 350 - 348 * np.cos(t)
        poly(d, list(zip(x, 395 - 265 * np.sin(t) ** 1.05)) + list(zip(x[::-1], 395 + 215 * np.sin(t[::-1]) ** 1.05)))
    out = im2.convert("RGBA")
    out.putalpha(mask(shape, 2))
    out = out.crop(out.getchannel("A").getbbox())
    return k.outlined(out.resize((w, w * out.height // out.width), Image.LANCZOS), 4)


def strip(im, box, w):
    """目の所だけ横長に切りとる(白いふち)"""
    s = im.crop([v * 2 for v in box])
    s = s.resize((w, w * s.height // s.width), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2)).convert("RGBA")
    ImageDraw.Draw(s).rectangle((0, 0, s.width - 1, s.height - 1), outline=(255, 255, 255, 255), width=5)
    return s


def border(bg):
    ps = k.bg_layers(bg)
    ps.append(("目_チンパンジー", strip(chimp(), (128, 208, 596, 304), 1010), 14, 318, ""))
    ps.append(("目_人間", strip(human(), (148, 254, 616, 350), 1010), 14, 106, ""))
    ln = Image.new("RGBA", (k.W, 16), (255, 255, 255, 255))
    ImageDraw.Draw(ln).rectangle((0, 3, k.W, 12), fill=k.RED + (255,))
    ps.append(("境目の線", ln, 0, 308, ""))
    for t, y, a in (("人間", 210, True), ("サル", 420, False)):
        k.put(ps, f"名前_{t}", k.text(t, 84, red=t if a else "", color="黄"), 1150, y, t)
    k.headline(ps, T["top"], T["main"], T["red"], top_y=52, top_size=84, main_y=628, main_size=170)
    return ps


def plans():
    return [
        ("案1_型4_絵と矢印", k.photo_arrow(haikei("放射", "緑", 5), "サルは茶色", (262, 262), (400, 318), (190, 205),
                                   art=(half_face(660), 650, 330), **T)),
        ("案2_型6_○×", k.maru_batsu(haikei("斑点紙", "青緑", 3), (eye("サル", 400), "視線が読みにくい"), (eye("人間", 400), "視線が分かる"),
                                  front=True, **T)),
        ("案3_型5_境目", border(haikei("もや", "夕雲", 7))),
    ]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "shirome2_")
