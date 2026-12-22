"""白目の回(企画台帳 2026年12月版 No.1)のサムネ。文字は台帳の「サムネ案」のまま。

ユーザーが気に入った最初の案(型1・2・3。つるっとした目の絵)を、2人を左右に置いた形などで仕上げる。
版画風・水彩風の顔は「きもい」と言われてやめた(2026年12月21日)。絵と並べ方は scripts/thumb_kata_mihon.py の型1〜3と同じ。

    PYTHONPATH=. python scripts/shirome_2_thumb.py <出力フォルダ>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import daicho_haikei as bg  # noqa: E402
from material_collector import thumb_kata as k  # noqa: E402
from thumb_kata_mihon import plans  # noqa: E402

if __name__ == "__main__":
    made = []
    for i, ((n, ps), scene) in enumerate(zip(plans()[:3], (bg.jungle, bg.takibi, bg.savanna_yuu)), 1):
        ps[0] = ("背景", scene(), 0, 0, "")       # 見本の模様を、この回の話の背景に替える
        made.append((f"案{i}_{n}", ps))
    k.build(made, sys.argv[1], "no1_")
