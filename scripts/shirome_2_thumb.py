"""白目の回(企画台帳 2026年12月版 No.1)のサムネ。文字は台帳の「サムネ案」のまま。

ユーザーが気に入った最初の案(型1・2・3。つるっとした目の絵)を、2人を左右に置いた形などで仕上げる。
版画風・水彩風の顔は「きもい」と言われてやめた(2026年12月21日)。絵と並べ方は scripts/thumb_kata_mihon.py の型1〜3と同じ。

    PYTHONPATH=. python scripts/shirome_2_thumb.py <出力フォルダ>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from material_collector import thumb_kata as k  # noqa: E402
from thumb_kata_mihon import plans  # noqa: E402

if __name__ == "__main__":
    k.build([(f"案{i}_{n}", ps) for i, (n, ps) in enumerate(plans()[:3], 1)], sys.argv[1], "shirome2_")
