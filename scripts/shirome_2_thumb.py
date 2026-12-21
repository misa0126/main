"""白目の回(企画台帳 2026年12月版 No.1)のサムネ。文字は台帳の「サムネ案」のまま(なぜ人間だけ ／ 白目が目立つ？、赤: 白目)。

前に使った型1・2・3は外し、話に合う3つを選んだ(docs/thumb_kata.md)。ヒントの言葉は scripts/naze_shirome.txt から。
  案1 型4 絵と矢印: 左半分がチンパンジー・右半分が人間の顔。台帳の「チンパンジーの目 ⇔ 人間の目」を1つの顔で見せる ← いちばんのおすすめ
  案2 型6 ○×: 同じ向きを見ている目で、視線が分かるかどうか(答えのヒント)
  案3 型10 四隅のヒント: 横目の人間の顔と、台本に出てくる気になる話4つ

    PYTHONPATH=. python scripts/shirome_2_thumb.py <出力フォルダ>
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from thumb_kata_mihon import T, chimp, eye, human  # noqa: E402
import shirome_thumb as st  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402


def half_face(w):
    """左半分チンパンジー、右半分人間。目の高さをそろえて真ん中でつなぐ"""
    dy = 40                              # 人間の目はチンパンジーより40下に描いてある
    out = Image.new("RGBA", (500, 510), (0, 0, 0, 0))
    out.paste(chimp(500).crop((0, 0, 250, 470)), (0, dy))
    out.paste(human(500).crop((250, 0, 500, 470)), (250, 0))
    for cx, look in ((158, st.APE["チンパンジー"]), (342, st.HUMAN)):      # 目を大きくして、白目の色の差を見せる
        out.alpha_composite(st.eye(178, **look), (cx - 89, 205))
    ImageDraw.Draw(out).line((250, 12, 250, 500), fill=(255, 255, 255, 255), width=5)
    return out.resize((w, w * 510 // 500), Image.LANCZOS)


def plans():
    return [
        ("案1_型4_絵と矢印_半分チンパンジー半分人間",
         k.photo_arrow(haikei("放射", "緑", 5), "サルは茶色", (330, 292), (438, 335), (205, 250), art=(half_face(600), 640, 362), **T)),
        ("案2_型6_○×_視線が分かる目",
         k.maru_batsu(haikei("斑点紙", "生成り", 3), (eye("チンパンジー", 330, look=0.2), "視線が読みにくい"),
                      (eye("人間", 330, look=0.2), "視線が分かる"), **T)),
        ("案3_型10_四隅のヒント_横目の人間",
         k.four_hints(haikei("もや", "夕雲", 7), ["サルは視線を隠す", "ババ抜きでバレる", "赤ちゃんも気づく", "お金が約3倍に"],
                      art=(human(520, look=0.18), 640, 225), **T)),
    ]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "shirome2_")
