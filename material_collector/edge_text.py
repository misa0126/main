"""保存した写真の隅・ふちに入った文字(出典・撮影者・所蔵・キャプションなど)を消す。

ユーザーの希望(2026年12月3日、倉本聰その2で「写真の隅とかに出典？文字が入ってたりするの次回から消してほしい」)。
倉本聰その2では「1985年撮影：朝日新聞社」「NFAJ」「『首都東京大観 1959年 東京都観光協会』」のような
小さな文字が、写真の下の端や右の端に入ったまま画像リストに入っていた。

やること:
  1. 作業フォルダ/選んだ画像 の写真の文字を OCR(RapidOCR)で探す
  2. 写真のふち(上下左右の端から 8% 以内)にある小さな文字だけを相手にする
     (写真の中の看板・のぼりなど、真ん中の文字はその場面の物なので消さない)
  3. いちばん少なく切れば文字が外れる辺を、少し切り落とす(切り落とすのは各辺 18% まで)。
     切り落とすと多すぎるときは、文字の所を周りの色で塗りつぶす(inpaint)。
     それも無理な大きな文字は、絵はがき・番組表のようにその物の一部のことが多いので、触らずに★で知らせる
  4. 本の表紙・ポスター・DVD・ジャケット・色紙・チラシ・いらすとや(picks.txt で trim を付けた番号や、
     検索ワードにそれらの言葉がある番号)は、文字がその物の一部なので触らない

使い方:
    python -m material_collector.edge_text 作業フォルダ

    直す前の画像は 作業フォルダ/文字消し前/ に残す。結果は画面と 作業フォルダ/文字消し.txt に出る。
    直したあと、一覧画像で直した番号を目で見て確かめる(人の顔や大事な所が切れていないか)。

`pip install -r requirements.txt` のあとに `pip install --no-deps rapidocr_onnxruntime` が要る
(--no-deps なしで入れると opencv-python 5 が入り、顔の検出(thumbnail・face_check)が動かなくなる)。
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

EDGE = 0.08  # 端からこの割合以内にある文字を「ふちの文字」とみなす
MAX_CUT = 0.18  # 1辺で切り落としてよい割合
MAX_INPAINT_AREA = 0.03  # 塗りつぶしてよい文字の大きさ(画像の面積に対する割合)
MIN_SCORE = 0.5
SKIP_WORDS = ("ポスター", "表紙", "書影", "DVD", "ジャケット", "CD", "色紙", "チラシ", "いらすとや", "本", "看板", "ロゴ", "雑誌", "図解", "アイコン", "シルエット", "下地",
              "浮世絵", "錦絵", "絵巻", "写本", "摺物", "黄表紙", "奈良絵本", "昔の絵本", "ちりめん本", "自作", "図")  # 昔の絵の中の文字・自作の図の文字は絵の一部(2026年12月25日、浦島太郎)


def skip_numbers(work: Path) -> set[int]:
    """trim 付き(本・ポスター)の番号。"""
    picks = work / "picks.txt"
    out: set[int] = set()
    if picks.exists():
        for line in picks.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*(\d+)\s*:", line)
            if m and re.search(r"\btrim\b", line):
                out.add(int(m.group(1)))
    # 図解の「絵」(イラスト・アイコン)は、文字もその絵の一部なので触らない
    cands = work / "candidates.json"
    if cands.exists():
        import json
        out |= {int(k) for k, v in json.loads(cands.read_text(encoding="utf-8")).items() if v.get("overlay") and not v["ja"].startswith("写真 ")}
    return out


def should_skip(name: str, trims: set[int]) -> bool:
    m = re.match(r"(\d+)_(.*)\.\w+$", name)
    if not m:
        return True
    words = m.group(2).split("_")
    return int(m.group(1)) in trims or any(w in SKIP_WORDS or any(s in w for s in SKIP_WORDS if s != "本") for w in words)


def plan(boxes: list[tuple[float, float, float, float]], w: int, h: int) -> dict:
    """ふちの文字の箱(x0, y0, x1, y1)から、切り落とす量と塗りつぶす箱を決める。

    返り値: {"crop": (左, 上, 右, 下) のピクセル, "inpaint": [箱], "big": [箱]}
    """
    cut = {"left": 0.0, "top": 0.0, "right": 0.0, "bottom": 0.0}
    inpaint: list = []
    big: list = []
    for x0, y0, x1, y1 in boxes:
        bw, bh = x1 - x0, y1 - y0
        dist = {"left": x0 / w, "top": y0 / h, "right": (w - x1) / w, "bottom": (h - y1) / h}
        need = {"top": y1 / h, "bottom": (h - y0) / h, "left": x1 / w, "right": (w - x0) / w}
        sides = [s for s in dist if dist[s] <= EDGE]
        if not sides:
            continue  # 真ん中の文字(看板など)は消さない
        side = min(sides, key=lambda s: need[s])  # いちばん少なく切れば外れる辺から切る
        if need[side] + 0.01 <= MAX_CUT:
            cut[side] = max(cut[side], need[side] + 0.01)
        elif bw * bh <= MAX_INPAINT_AREA * w * h:
            inpaint.append((x0, y0, x1, y1))
        else:
            big.append((x0, y0, x1, y1))
    crop = (round(cut["left"] * w), round(cut["top"] * h), round(w - cut["right"] * w), round(h - cut["bottom"] * h))
    return {"crop": crop, "inpaint": inpaint, "big": big}


def find_text(ocr, path: Path) -> list[tuple[float, float, float, float]]:
    result, _ = ocr(str(path))
    boxes = []
    for pts, text, score in result or []:
        if float(score) < MIN_SCORE or len(text.strip()) < 2:
            continue
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        boxes.append((min(xs), min(ys), max(xs), max(ys)))
    return boxes


def fix_image(ocr, path: Path) -> str | None:
    import cv2
    import numpy as np
    from PIL import Image

    note = []
    for _ in range(2):  # 切ったあとに別の文字が出てくることがあるので、もう1回見る
        img = Image.open(path)
        w, h = img.size
        p = plan(find_text(ocr, path), w, h)
        if p["big"]:
            # 大きな文字は、絵はがき・番組表など、その物の一部のことが多い。触らずに知らせる
            note.append(f"★大きな文字が{len(p['big'])}か所(触っていない。画像を見て、出典などの文字なら選び直す)")
            break
        changed = False
        if p["inpaint"]:
            arr = cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2BGR)
            mask = np.zeros(arr.shape[:2], np.uint8)
            for x0, y0, x1, y1 in p["inpaint"]:
                pad = 3
                mask[max(0, int(y0) - pad):int(y1) + pad, max(0, int(x0) - pad):int(x1) + pad] = 255
            arr = cv2.inpaint(arr, mask, 5, cv2.INPAINT_TELEA)
            img = Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGR2RGB))
            note.append(f"塗りつぶし{len(p['inpaint'])}か所")
            changed = True
        if p["crop"] != (0, 0, w, h):
            img = img.crop(p["crop"])
            l, t, r, b = p["crop"]
            note.append(f"切り落とし 左{l}・上{t}・右{w - r}・下{h - b}px")
            changed = True
        if changed:
            img.save(path, quality=92) if path.suffix.lower() in (".jpg", ".jpeg") else img.save(path)
        if not changed:
            break
    return "、".join(note) or None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("work", type=Path, help="auto_images の作業フォルダ")
    args = parser.parse_args(argv)
    try:
        from rapidocr_onnxruntime import RapidOCR
    except ImportError:
        print("rapidocr_onnxruntime が入っていません: pip install --no-deps rapidocr_onnxruntime", file=sys.stderr)
        return 2
    ocr = RapidOCR()
    images = args.work / "選んだ画像"
    backup = args.work / "文字消し前"
    backup.mkdir(exist_ok=True)
    trims = skip_numbers(args.work)
    lines = []
    big = False
    for path in sorted(images.iterdir()):
        if should_skip(path.name, trims):
            continue
        saved = backup / path.name
        if not saved.exists():
            shutil.copy2(path, saved)
        note = fix_image(ocr, path)
        if note:
            lines.append(f"{path.name[:3]} {note}")
            big = big or "★" in note
            print(lines[-1], flush=True)
    lines.append(f"直した番号: {len(lines)}枚" if lines else "ふちに文字のある写真はありませんでした")
    (args.work / "文字消し.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(lines[-1])
    return 1 if big else 0


if __name__ == "__main__":
    sys.exit(main())
