"""図解の回(人物の生涯解説ではない回)のサムネを、るーいのゆっくり科学風に作る。

ユーザーの希望(2026年12月13日「真似してほしいサムネ」「フォント、背景、イラストの感じを真似して」)。
参考の作り:
- 背景は色の強い絵画風の絵(AIで作った絵)を画面いっぱいに。文字の後ろだけ少し暗くする
- 文字は極太の明朝体。白→銀のグラデーションに太い黒ふち、まわりに黒いぼかしの影。
  漢字・カタカナ・数字は大きく、ひらがなは小さめ。1〜2行で画面いっぱいに大きく
- 下の左右のすみに、ユーザーの霊夢と魔理沙の顔(白い太いふち付き)

書き方(1案ずつ「## 案名」で始める):
    ## 案1
    背景: <絵のファイル>
    上の文字: 人類はなぜ         ← 1行目(なくてもよい)
    文字: 戦争をやめない?        ← 2行目(いちばん大きい)
    小さい文字: 本能か、仕組みか   ← いちばん上に小さく(なくてもよい)
    配置: 上下                   ← 上下(1行目を上、2行目を下に置き、真ん中に絵を見せる) / 中央(2行を真ん中に重ねる)
    強調: 戦争                   ← この言葉だけ赤いグラデーションにする(なくてもよい)
    霊夢: 驚き
    魔理沙: ふつう

    python -m material_collector.thumb_rui 表.txt 出力フォルダ
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
ASSETS = Path(__file__).parent / "thumb_assets"
FONT_CANDIDATES = [
    Path(__file__).parent / "zukai_assets" / "NotoSerifJP-Black.ttf",
    Path.home() / ".cache" / "material_collector" / "NotoSerifJP-Black.ttf",
]
FONT_URL = "https://fonts.gstatic.com/s/notoserifjp/v34/xn71YHs72GKoTvER4Gn3b5eMRtWGkp6o7MjQ2byYPebA.ttf"


def font_path() -> Path:
    for p in FONT_CANDIDATES:
        if p.exists():
            return p
    import urllib.request
    p = FONT_CANDIDATES[1]
    p.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(FONT_URL, p)
    return p


def small_char(ch: str) -> bool:
    """ひらがな・小さい記号は小さめにする(参考のサムネは漢字が大きく、ひらがなが小さい)"""
    if "ぁ" <= ch <= "ゟ":
        return True
    return ch in "、。・"


def text_layer(text: str, size: int, max_w: int, emph: str = "") -> Image.Image:
    """銀のグラデーションに黒ふち・黒い影の文字を、透明な画像で返す"""
    fp = str(font_path())
    emph_idx = set()
    if emph:
        for m in re.finditer(re.escape(emph), text):
            emph_idx.update(range(m.start(), m.end()))
    while True:
        chars = []
        x = 0
        for i, ch in enumerate(text):
            half = ch in "?!" or unicodedata.east_asian_width(ch) in ("Na", "H")
            s = int(size * (0.72 if small_char(ch) else 0.8 if half else 1.0))
            f = ImageFont.truetype(fp, s)
            w = f.getlength(ch)
            chars.append((ch, f, s, x, w, i in emph_idx))
            x += w - size * 0.02
        if x <= max_w or size < 20:
            break
        size = int(size * max_w / x * 0.98)
    tw = int(x)
    stroke = max(4, int(size * 0.075))
    pad = stroke * 4
    cw, ch_ = tw + pad * 2, int(size * 1.35) + pad * 2
    base = pad + int(size * 1.02)          # 文字の下の線
    mask = Image.new("L", (cw, ch_), 0)
    mask_e = Image.new("L", (cw, ch_), 0)
    out_mask = Image.new("L", (cw, ch_), 0)
    for ch, f, s, x0, w, em in chars:
        for m, sw, on in ((out_mask, stroke, True), (mask, 0, not em), (mask_e, 0, em)):
            if not on:
                continue
            ImageDraw.Draw(m).text((pad + x0, base), ch, font=f, fill=255, anchor="ls", stroke_width=sw, stroke_fill=255)
    # 銀: 上は白、下に行くほど少し灰色に(明るめ。ユーザー「文字の色はもっと明るく」)
    top, bot = pad + int(size * 0.05), base
    grad = Image.new("RGB", (1, ch_))
    gred = Image.new("RGB", (1, ch_))
    for y in range(ch_):
        t = min(1, max(0, (y - top) / max(1, bot - top)))
        v = 255 - 48 * t ** 1.5 - (8 if 0.5 < t < 0.56 else 0)
        grad.putpixel((0, y), (int(v), int(v), int(v + 6 * t)))
        gred.putpixel((0, y), (255, int(70 - 40 * t), int(60 - 40 * t)))
    grad = grad.resize((cw, ch_))
    gred = gred.resize((cw, ch_))
    layer = Image.new("RGBA", (cw, ch_), (0, 0, 0, 0))
    shadow = out_mask.filter(ImageFilter.GaussianBlur(stroke * 1.6))
    shadow = shadow.point(lambda v: min(255, int(v * 1.6)))
    layer.paste((0, 0, 0, 255), (0, 0), shadow)
    layer.paste((8, 8, 12, 255), (0, 0), out_mask)
    layer.paste(grad, (0, 0), mask)
    layer.paste(gred, (0, 0), mask_e)
    # 文字の上のふちに細い明るい線(浮き出て見える)
    hi = ImageChops.subtract(mask, mask.transform(mask.size, Image.AFFINE, (1, 0, 0, 0, 1, -2)))
    layer.paste((255, 255, 255, 255), (0, 0), hi.point(lambda v: v // 2))
    return layer


def face(name: str, mood: str, height: int) -> Image.Image:
    im = Image.open(ASSETS / f"{name}_{mood}.png").convert("RGBA")
    im = im.resize((int(im.width * height / im.height), height), Image.LANCZOS)
    r = max(3, height // 48)
    pad = r * 2
    c = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    a = Image.new("L", c.size, 0)
    a.paste(im.getchannel("A"), (pad, pad))
    white = a.filter(ImageFilter.MaxFilter(r * 2 + 1))
    dark = white.filter(ImageFilter.MaxFilter(3))
    c.paste((40, 40, 50, 255), (0, 0), dark.filter(ImageFilter.GaussianBlur(1)))
    c.paste((255, 255, 255, 255), (0, 0), white)
    c.alpha_composite(im, (pad, pad))
    return c


def background(path: Path) -> Image.Image:
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s + 0.5), int(im.height * s + 0.5)), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((l, t, l + W, t + H))


def render(plan: dict, base_dir: Path) -> Image.Image:
    bg = background((base_dir / plan["背景"]) if not Path(plan["背景"]).is_absolute() else Path(plan["背景"]))
    canvas = bg.convert("RGBA")
    layout = plan.get("配置", "上下")
    top_t, main_t, tiny = plan.get("上の文字", ""), plan.get("文字", ""), plan.get("小さい文字", "")
    emph = plan.get("強調", "")
    # 文字の後ろを少し暗くする(上下の帯 / 真ん中の帯)
    dark = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(dark)
    if layout == "上下":
        for y in range(H):
            t = min(1, abs(y - H / 2) / (H / 2))
            d.line([(0, y), (W, y)], fill=int(150 * t ** 2.2))
    else:
        for y in range(H):
            t = max(0, 1 - abs(y - H * 0.5) / (H * 0.42))
            d.line([(0, y), (W, y)], fill=int(130 * t))
    canvas.paste((0, 0, 0, 255), (0, 0), dark)
    items = []
    # 霊夢と魔理沙(下の左右のすみ)。下の行の文字は2人の間に収める(参考のサムネと同じ)
    fh = int(H * 0.27)
    re_ = face("reimu", plan.get("霊夢", "ふつう"), fh)
    ma = face("marisa", plan.get("魔理沙", "ふつう"), fh)
    between = W - 2 * (max(re_.width, ma.width) + int(W * 0.01))
    if layout == "上下":
        if tiny:
            items.append((text_layer(tiny, 62, int(W * 0.8), emph), 0.085))
        if top_t:
            items.append((text_layer(top_t, 150, int(W * 0.92), emph), 0.2 if not tiny else 0.25))
        if main_t:
            items.append((text_layer(main_t, 175, between, emph), 0.8))
    else:
        lines = [x for x in (top_t, main_t) if x]
        if tiny:
            items.append((text_layer(tiny, 64, int(W * 0.8), emph), 0.2 if len(lines) == 2 else 0.3))
        ys = [0.31, 0.56] if len(lines) == 2 else [0.48]
        for t, y in zip(lines, ys):
            items.append((text_layer(t, 170 if len(lines) == 2 else 230, int(W * 0.95), emph), y))
    for layer, y in items:
        canvas.alpha_composite(layer, ((W - layer.width) // 2, int(H * y - layer.height / 2)))
    canvas.alpha_composite(re_, (int(W * 0.01), H - re_.height - int(H * 0.015)))
    canvas.alpha_composite(ma, (W - ma.width - int(W * 0.01), H - ma.height - int(H * 0.015)))
    return canvas.convert("RGB")


def parse(text: str) -> list[dict]:
    plans, cur = [], None
    for line in text.splitlines():
        line = line.rstrip()
        if line.startswith("## "):
            cur = {"名前": line[3:].strip()}
            plans.append(cur)
        elif cur is not None and ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            cur[k.strip()] = v.strip()
    return plans


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) < 2:
        print(__doc__)
        return 1
    table, out = Path(argv[0]), Path(argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for p in parse(table.read_text(encoding="utf-8")):
        im = render(p, table.parent)
        dst = out / f"{p['名前']}.jpg"
        im.save(dst, quality=93)
        print("作成しました:", dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
