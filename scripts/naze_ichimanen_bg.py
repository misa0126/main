"""1万円札の回の下地を、章ごとに色を変えて明るくする(2026年12月30日「No.15で試して」。いつもの下地は平均の明るさ42)。
python scripts/naze_ichimanen_bg.py <加工前の写真のフォルダ> <作業フォルダ> scripts/naze_ichimanen_scenes.txt
加工前の写真がないときは、作業フォルダに入っている下地(ぼかして暗くした物)をそのまま明るくする"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from material_collector.auto_images import numbered_keywords, safe_name  # noqa: E402

# 章の下地: (暗い所の色, 明るい所の色, 写真の色を残す割合)
TINT = {
    "1万円札の束": ((38, 24, 14), (196, 150, 84), .35), "日本銀行本店の建物": ((14, 32, 52), (120, 168, 190), .35),
    "終戦直後の日本の闇市": ((44, 18, 20), (186, 116, 100), 0), "ヤップ島の海と村": ((8, 48, 58), (112, 190, 176), .55),
    "捕虜収容所のバラック": ((34, 36, 18), (164, 160, 108), 0), "焼きたてのパンが並ぶパン屋": ((52, 24, 10), (214, 146, 80), .6),
    "昭和40年代の愛知県豊川市の町": ((32, 20, 54), (158, 130, 190), 0), "銀行のコンピューター室": ((8, 24, 62), (92, 150, 222), .4),
    "夕方の商店街で買い物をする人": ((58, 22, 30), (226, 140, 100), .5),
}
LEVEL = 74  # 平均の明るさ(白い文字に黒いふちが付くので、このくらいまで読める)


def tint(img, dark, light, keep):
    a = np.asarray(ImageOps.fit(img.convert("RGB"), (1920, 1080), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)), "float32")
    lum = a @ np.array([.299, .587, .114], "float32")
    lo, hi = np.percentile(lum, [2, 98])
    t = np.clip((lum - lo) / max(hi - lo, 1), 0, 1)[..., None]
    out = np.array(dark, "float32") * (1 - t) + np.array(light, "float32") * t
    out = out * (1 - keep) + a * (out.mean() / max(a.mean(), 1)) * keep
    out = np.where(out > 120, 120 + (out - 120) * .35, out)
    out *= LEVEL / float((out @ np.array([.299, .587, .114], "float32")).mean())
    yy, xx = np.mgrid[0:1080, 0:1920]
    out *= (1 - .16 * (((xx - 960) / 960) ** 2 + ((yy - 540) / 540) ** 2))[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"))


def main():
    src, work, table = map(Path, sys.argv[1:4])
    for r in numbered_keywords(table.read_text(encoding="utf-8")):
        if not r["ja"].startswith("下地 "):
            continue
        name = r["ja"][3:]
        out = work / "選んだ画像" / f"{r['no']:03d}_{safe_name(r['ja'])}.jpg"
        raw = src / f"{name}.jpg"
        tint(Image.open(raw if raw.exists() else out), *TINT[name]).save(out, quality=92)


if __name__ == "__main__":
    main()
