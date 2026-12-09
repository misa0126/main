"""人の写真の画質を上げる(小さい写真を AI の超解像 EDSR で4倍にして、きれいに大きくする)。

ユーザーの希望(2026年12月9日、香山滋で「人の写真は画質よくしてて」)。
まず大きい写真を探し直す(同じ写真でも大きい版があればそれ)。それでも短い辺が 800px に足りない人の写真に、これをかける。

やること:
  1. 区切り表から人の写真の番号を取り出す(face_check と同じ。「|名前」付きと、主人公の名前が入った写真)。
     本・ポスター・雑誌など(trim 付きの番号や、edge_text と同じ言葉の番号)は除く。
  2. 短い辺が 800px 未満なら、EDSR x4 で拡大し、短い辺 1500px・長い辺 1920px までに縮める。
  3. 直す前の画像は 作業フォルダ/画質上げ前/ に残す。

使い方:
    python -m material_collector.upscale 作業フォルダ scripts/<名前>_scenes.txt --name 主人公の名前

1枚 30秒〜1分くらい(CPU)。最初の1回だけ、次を ~/.cache/material_collector に用意する:
  ・EDSR_x4.pb(raw.githubusercontent.com から 38MB)
  ・opencv-contrib-python-headless<5 を別のフォルダに入れる(ふだんの opencv-python-headless とぶつからないように)
"""

from __future__ import annotations

import argparse
import importlib
import subprocess
import sys
from pathlib import Path

import requests
from PIL import Image

from material_collector.edge_text import skip_numbers, should_skip
from material_collector.face_check import person_rows

CACHE = Path.home() / ".cache" / "material_collector"
MODEL = CACHE / "EDSR_x4.pb"
MODEL_URL = "https://raw.githubusercontent.com/Saafke/EDSR_Tensorflow/master/models/EDSR_x4.pb"
PKGS = CACHE / "sr_pkgs"
MIN_SHORT = 800  # これより小さい写真だけ直す
TARGET_SHORT = 1500
MAX_SIDE = 1920
TILE = 160


def load_sr():
    CACHE.mkdir(parents=True, exist_ok=True)
    if not MODEL.exists() or MODEL.stat().st_size < 1_000_000:
        resp = requests.get(MODEL_URL, timeout=300)
        resp.raise_for_status()
        MODEL.write_bytes(resp.content)
    if not (PKGS / "cv2").exists():
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--target", str(PKGS),
                        "opencv-contrib-python-headless<5"], check=True)
    # contrib 版の cv2 を、ふだんの cv2 より先に読む(このプロセスの中だけ)
    sys.path.insert(0, str(PKGS))
    for mod in [m for m in sys.modules if m == "cv2" or m.startswith("cv2.")]:
        del sys.modules[mod]
    cv2 = importlib.import_module("cv2")
    sr = cv2.dnn_superres.DnnSuperResImpl_create()
    sr.readModel(str(MODEL))
    sr.setModel("edsr", 4)
    return cv2, sr


def upscale4(sr, arr):
    import numpy as np

    h, w = arr.shape[:2]
    out = np.zeros((h * 4, w * 4, 3), np.uint8)
    pad = 8
    for y in range(0, h, TILE):
        for x in range(0, w, TILE):
            y0, x0 = max(0, y - pad), max(0, x - pad)
            y1, x1 = min(h, y + TILE + pad), min(w, x + TILE + pad)
            up = sr.upsample(arr[y0:y1, x0:x1])
            ty, tx = (y - y0) * 4, (x - x0) * 4
            hh, ww = min(TILE, h - y) * 4, min(TILE, w - x) * 4
            out[y * 4:y * 4 + hh, x * 4:x * 4 + ww] = up[ty:ty + hh, tx:tx + ww]
    return out


def targets(work: Path, table: Path, main_name: str) -> list[Path]:
    paths = []
    trims = skip_numbers(work)
    for row in person_rows(table.read_text(encoding="utf-8"), main_name):
        for p in sorted((work / "選んだ画像").glob(f"{row['no']:03d}_*")):
            if should_skip(p.name, trims):
                continue
            with Image.open(p) as im:
                if min(im.size) < MIN_SHORT:
                    paths.append(p)
    return paths


def improve(cv2, sr, path: Path, backup: Path) -> str:
    import numpy as np

    img = Image.open(path)
    img.load()
    alpha = img.getchannel("A") if img.mode == "RGBA" else None
    rgb = img.convert("RGB")
    w, h = rgb.size
    big = Image.fromarray(upscale4(sr, np.array(rgb)[:, :, ::-1].copy())[:, :, ::-1].copy())
    scale = min(TARGET_SHORT / (min(w, h) * 4), MAX_SIDE / max(big.size), 1)
    if scale < 1:
        big = big.resize((round(big.width * scale), round(big.height * scale)), Image.LANCZOS)
    backup.mkdir(exist_ok=True)
    img.save(backup / path.name)
    if alpha is not None:
        big.putalpha(alpha.resize(big.size, Image.LANCZOS))
        big.save(path)
    elif path.suffix.lower() == ".png":
        big.save(path)
    else:
        big.save(path, quality=92)
    return f"{path.name}: {w}x{h} → {big.width}x{big.height}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="小さい人の写真を超解像で大きくする")
    ap.add_argument("work", type=Path)
    ap.add_argument("table", type=Path)
    ap.add_argument("--name", default="", help="主人公の名前")
    args = ap.parse_args(argv)
    paths = targets(args.work, args.table, args.name)
    if not paths:
        print("画質を上げる写真はありません(人の写真はどれも短い辺が800px以上)")
        return 0
    cv2, sr = load_sr()
    lines = []
    for p in paths:
        line = improve(cv2, sr, p, args.work / "画質上げ前")
        print(line, flush=True)
        lines.append(line)
    (args.work / "画質上げ.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"画質を上げた写真: {len(lines)}枚(元は 画質上げ前/ に残した)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
