"""キリンの首の回(企画台帳 2026年12月版 No.2)のサムネ。文字は台帳の「サムネ案」のまま(首の骨は ／ 人間と同じ7個、赤: 7個)。

キリンの回で前に使った型1・2・3と、ユーザーが外した型9・10は使わない。絵は平らなキリンのアイコン
(Fluent Emoji Flat の giraffe。scripts/kirin_icon.png)の首だけ伸び縮みさせ、骨は kirin_thumb.py の簡単な骨。
  案1 型4 絵と矢印: 首の中に見える7個の骨 ← いちばんのおすすめ
  案2 型6 ○×: 骨の数を増やす× / 1個を長くする○(答えのヒント)
  案3 型7 昔→今: 首が伸びても、骨の数は7個のまま

    PYTHONPATH=. python scripts/kirin_2_thumb.py <出力フォルダ>
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import kirin_thumb as kt  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402

T = dict(top="首の骨は", main="人間と同じ7個", red="7個")
ICON = Path(__file__).parent / "kirin_icon.png"
YA, YB, SL = 262, 400, 0.24          # アイコン(1000×1000)の首の上・下と、かたむき


def giraffe(stretch, bones=0, num=True):
    """首を stretch 倍にしたキリン(アイコンの大きさのまま)。bones を書くと首の中に骨を見せる"""
    src = Image.open(ICON).convert("RGBA")
    n = int((YB - YA) * stretch)
    add = n - (YB - YA)
    pad = max(0, int(add * SL)) + 10
    out = Image.new("RGBA", (1000 + pad, 1000 + add), (0, 0, 0, 0))
    out.paste(src.crop((0, YB, 1000, 1000)), (pad, YA + n))
    # 首: たてに伸ばしても、かたむきは同じにする
    q = (YB - YA) / n
    neck = src.transform((1000 + pad, n), Image.AFFINE, (1, SL * q - SL, SL * (n - (YB - YA)) - pad, 0, q, YA), Image.BICUBIC)
    out.alpha_composite(neck, (0, YA))
    out.alpha_composite(src.crop((0, 0, 1000, YA)), (pad - round(add * SL), 0))
    if bones:
        top, bottom = 268, YA + n + 62
        L = (bottom - top - 6 * (bones - 1)) // bones
        for i in range(bones):
            y = top + i * (L + 6)
            b = kt.bone(L, 58, str(i + 1) if num else "").rotate(13.5, Image.BICUBIC, expand=True)
            cx = pad + 262 - SL * (YA + n - y - L / 2)
            out.alpha_composite(b, (int(cx - b.width / 2), int(y + L / 2 - b.height / 2)))
    return out.crop(out.getchannel("A").getbbox())


def sized(im, h):
    return k.outlined(im.resize((im.width * h // im.height, h), Image.LANCZOS), 5)


def feet(im, w, h):
    """足もとをそろえるために、同じ大きさの透明な台の下に置く"""
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.alpha_composite(im, ((w - im.width) // 2, h - im.height))
    return out


def spine(n, length, width, num=True):
    """横に並べた首の骨"""
    L = (length - 4 * (n - 1)) // n
    out = Image.new("RGBA", (length, int(width * 2.2)), (0, 0, 0, 0))
    for i in range(n):
        b = kt.bone(max(L, width), width, "")
        b = b.resize((b.width, L), Image.LANCZOS).rotate(90, expand=True)
        out.alpha_composite(b, (i * (L + 4), (out.height - b.height) // 2))
    return k.outlined(out.crop(out.getchannel("A").getbbox()), 4, (0, 0, 0))


def plans():
    big = sized(giraffe(2.3, 7), 1170)
    a1 = k.photo_arrow(haikei("風景", "昼", 2), "1個が28センチ超も", (700, 325), (400, 325), (990, 325), art=(big, 60 + big.width // 2, 12 + big.height // 2),
                       note_size=62, top=T["top"], main="", red="")
    k.put(a1, "文字", k.text(T["main"], 170, 850, red=T["red"]), 848, 528, T["main"])      # 骨7個が全部見えるように、右へ寄せる
    a2 = k.maru_batsu(haikei("もや", "紺", 6), (spine(14, 520, 92), "数を増やす"), (spine(7, 520, 92), "1個を長くする"),
                      xs=(325, 955), mark_size=290, **T)
    a3 = k.before_after(haikei("斑点紙", "生成り", 3), haikei("斑点紙", "青緑", 4), "昔も7個", "今も7個",
                        lart=feet(sized(giraffe(0.25), 235), 330, 345), rart=feet(sized(giraffe(2.6), 325), 330, 345), art_y=288, **T)
    return [("案1_型4_首の中の7個の骨", a1), ("案2_型6_○×_増やすか長くするか", k.corners(a2)), ("案3_型7_昔も今も7個", a3)]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "kirin2_")
