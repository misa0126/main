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
    配置: 上下                   ← 上下(1行目を上、2行目を下) / 中央(2行を真ん中に重ねる) / 斜め(1行目は左上、2行目は右寄せ)
    強調: 戦争                   ← この言葉だけ色のグラデーションにする(「/」で複数。なくてもよい)
    強調色: 赤                   ← 赤 / 青 / 黄 / 緑
    帯: 小さい文字               ← その行を色の帯にのせる(帯の色: 赤 / 黒 / 青 / 黄)
    キャラ: 下の両すみ           ← 下の両すみ / 右下 / 左下 / 右上 / 左上(2人並べる。「右下 魔理沙が先」で並びを入れかえ)
    (向きは自動: 両すみなら2人とも内向き、並べたら2人とも画面の真ん中のほうを向く)
    反転: 霊夢                   ← わざと向きを変えたいときだけ: 霊夢 / 魔理沙 / 両方
    顔の大きさ: 0.3              ← 画面の高さに対する割合
    フォント: ZenOldMincho       ← 書かなければ源ノ明朝の極太(Noto Serif JP 900)
    色の濃さ: 1.3 / 明るさ: 1.08 ← 背景の絵を色濃く・明るくする
    強調の大きさ: 1.35           ← 強調の言葉だけ大きくする(ほかの字に対する割合。英字も漢字と同じ大きさにそろえる。書かなければ1.0)
    ひらがなの大きさ: 上の文字    ← 2行目のひらがなを、1行目のひらがなと同じ大きさにする(ユーザー「ひらがなはなぜと同じ大きさにして」2026年12月19日)
    大きく: 作                   ← 色は変えずに、強調と同じ大きさにする言葉(「/」で複数。ユーザー「作もおおきくだよ」2026年12月19日)
    大きい字の大きさ: 上の文字   ← 強調・「大きく:」の字を、上の文字の漢字と同じ大きさにする(ユーザー「ビタミンCと作は人間と同じサイズだよ」2026年12月19日)
    数字の大きさ: 1.15           ← 半角の数字の大きさ(漢字に対する割合。書かなければ0.8。ユーザー「1と24も大きくして」2026年12月18日)
    霊夢: 驚き
    魔理沙: ふつう

    左右の比べ(ユーザーの希望。2026年12月21日、伸びた雑学のサムネで比べの型がいちばん伸びが速かった):
    右の背景: <絵のファイル>     ← 書くと、画面の左半分に「背景:」、右半分にこの絵を並べ、間に白い線
    左のラベル: 4足             ← 左の絵の真ん中に、色の付いた大きな字(答えのヒントの数字・言葉)
    右のラベル: 6足
    ラベルの色: 黄               ← 赤 / 青 / 黄 / 緑(書かなければ黄)
    比べの記号: →               ← 真ん中に出す記号(→ / ⇔ / ＞ / VS。書かなければ出さない)
    (ラベルは上下の文字のすき間に入る大きさになる。比べの案は「上の文字:」を書かず、「小さい文字:」+「文字:」の1行にする)

    python -m material_collector.thumb_rui 表.txt 出力フォルダ
    (出力フォルダに案ごとのJPGと、出力フォルダ/YMM4用/ に YMM4で編集できるZIP(案ごと)ができる。JPGだけなら --jpgだけ)
      ZIPを C:\\rui_thumb に「すべて展開」→ 中の thumb.ymmp をYMM4で開く。
      背景・暗くする幕・文字の行・霊夢・魔理沙が別々のレイヤーの画像になっている。
      文字を打ちかえたいときは、非表示のテキスト(フォントはZIPの NotoSerifJP-Black.ttf を入れる)を表示する。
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


# テーマ回のサムネの背景の色み(真ん中の色, はしの色)。ほぼ黒のまま、企画台帳のジャンルで色みだけ変える
# (ユーザーの希望。2026年12月21日「ジャンルで色を変える」。毎回同じ黒だと一覧で同じ動画に見えるため)
# 最初の暗さでは「こい茶になってる？黒にしかみえない」と言われたので、真ん中は色が分かる明るさ、はしも真っ黒にしない
GENRE_BG = {
    "体・健康": ((110, 26, 32), (30, 6, 8)),       # こい赤
    "生き物・進化": ((100, 66, 34), (28, 17, 8)),  # こい茶
    "宇宙・物理": ((28, 44, 108), (6, 10, 32)),     # こい紺
    "地理・地球": ((24, 84, 56), (5, 22, 14)),      # こい緑
    "心理": ((76, 38, 104), (18, 8, 30)),            # こい紫
    "数・確率": ((18, 88, 96), (4, 22, 25)),        # こい青緑
}


def genre_bg(genre: str) -> tuple:
    """企画台帳のジャンル(I列)から背景の色を返す。ないときは灰色がかった黒"""
    return GENRE_BG.get(genre, ((36, 40, 52), (5, 6, 9)))


EMPH_COLORS = {   # 強調の色(上→下のグラデーション)
    "赤": ((255, 90, 70), (215, 20, 20)),
    "青": ((120, 200, 255), (30, 110, 235)),
    "黄": ((255, 245, 120), (255, 175, 20)),
    "緑": ((170, 255, 120), (40, 185, 60)),
}


def load_font(name: str = "") -> str:
    """フォント: の名前かファイル。書かなければ源ノ明朝の極太(Noto Serif JP 900)"""
    if name:
        p = Path(name)
        if p.exists():
            return str(p)
        for q in (ASSETS.parent / "zukai_assets", Path.home() / ".cache" / "material_collector"):
            for f in q.glob(f"*{name}*.ttf"):
                return str(f)
    return str(font_path())


def text_layer(text: str, size: int, max_w: int, emph: str = "", emph_color: str = "赤",
               font: str = "", digit: float = 0.8, emph_scale: float = 1.0,
               big_words: str = "", kana_px: int = 0, big_px: int = 0, stroke_ratio: float = 0.09) -> Image.Image:
    """明るい銀(ほぼ白)に太い黒ふち・黒い影の文字を、透明な画像で返す"""
    fp = load_font(font)
    # 半角の?!は形がくずれて見える(ユーザー「フォントの？がきもい」)ので全角にする
    text = text.replace("?", "？").replace("!", "！")
    emph_idx = set()
    for w_ in [e for e in emph.split("/") if e]:
        for m in re.finditer(re.escape(w_), text):
            emph_idx.update(range(m.start(), m.end()))
    big_idx = set(emph_idx)   # 大きくする字: 強調の言葉と「大きく:」の言葉(こちらは色を変えない)
    for w_ in [e for e in big_words.split("/") if e]:
        for m in re.finditer(re.escape(w_), text):
            big_idx.update(range(m.start(), m.end()))
    fix = 1.0   # 決まった大きさ(kana_px・big_px)の字も、入りきらないときはそろって縮める
    while True:
        chars = []
        x = 0
        for i, ch in enumerate(text):
            half = unicodedata.east_asian_width(ch) in ("Na", "H")
            s = int(size * (0.72 if small_char(ch) else digit if ch.isdigit() else 0.8 if half else 1.0))
            if kana_px and (small_char(ch) or ch in "？！"):
                s = int(kana_px * fix)   # ひらがなを決まった大きさに(「ひらがなの大きさ: 上の文字」で1行目にそろえる)
            if i in big_idx and emph_scale != 1.0:
                # 強調の言葉だけ大きく(ユーザー「３でビタミンC文字大きく」2026年12月19日。英字も漢字と同じ大きさから)
                s = int(size * emph_scale * (1.0 if half and not ch.isdigit() else s / size))
            if i in big_idx and i not in emph_idx and emph_scale == 1.0 and not big_px:
                # 「大きく:」のひらがなを漢字と同じ大きさに(「目立つ」の「つ」が小さいと「目立っ」に見えた。2026年12月21日)
                s = max(s, size)
            if i in big_idx and big_px:
                # 強調・「大きく:」の字を1行目の漢字と同じ大きさに(ユーザー「ビタミンCと作は人間と同じサイズだよ」2026年12月19日)
                s = int(big_px * fix)
            f = ImageFont.truetype(fp, s)
            w = f.getlength(ch)
            if ch in "？！":
                w *= 0.82   # 全角の？！は右に余白が多いので詰める
            chars.append((ch, f, s, x, w, i in emph_idx))
            x += w - size * 0.02
        if x <= max_w or size < 20:
            break
        r = max_w / x * 0.98
        size = int(size * r)
        fix *= r
    tw = int(x)
    stroke = max(5, int(size * stroke_ratio))   # 特大の数字(thumb_kata の型9)は細めにする
    pad = stroke * 4
    big = max([size] + [c[2] for c in chars])   # 強調で大きくした字が上で切れないように
    cw, ch_ = tw + pad * 2, int(big * 1.35) + pad * 2
    base = pad + int(big * 1.02)          # 文字の下の線
    mask = Image.new("L", (cw, ch_), 0)
    mask_e = Image.new("L", (cw, ch_), 0)
    out_mask = Image.new("L", (cw, ch_), 0)
    for ch, f, s, x0, w, em in chars:
        for m, sw, on in ((out_mask, stroke, True), (mask, 0, not em), (mask_e, 0, em)):
            if not on:
                continue
            ImageDraw.Draw(m).text((pad + x0, base), ch, font=f, fill=255, anchor="ls", stroke_width=sw, stroke_fill=255)
    # ほぼ白: 上は真っ白、下だけほんの少し明るい灰色(ユーザー「文字もっと明るくよみやすく」)
    top, bot = base - int(size * 0.97), base
    c1, c2 = EMPH_COLORS.get(emph_color, EMPH_COLORS["赤"])
    grad = Image.new("RGB", (1, ch_))
    gred = Image.new("RGB", (1, ch_))
    for y in range(ch_):
        t = min(1, max(0, (y - top) / max(1, bot - top)))
        v = 255 - 30 * max(0, t - 0.35) ** 1.3
        grad.putpixel((0, y), (int(v), int(v), int(min(255, v + 4))))
        gred.putpixel((0, y), tuple(int(a + (b - a) * t) for a, b in zip(c1, c2)))
    grad = grad.resize((cw, ch_))
    gred = gred.resize((cw, ch_))
    layer = Image.new("RGBA", (cw, ch_), (0, 0, 0, 0))
    shadow = out_mask.filter(ImageFilter.GaussianBlur(stroke * 1.4))
    shadow = shadow.point(lambda v: min(255, int(v * 1.8)))
    layer.paste((0, 0, 0, 255), (0, 0), shadow)
    layer.paste((0, 0, 0, 255), (0, 0), out_mask)
    layer.paste(grad, (0, 0), mask)
    layer.paste(gred, (0, 0), mask_e)
    layer.info["kana_px"] = int(size * 0.72) if not kana_px else kana_px
    layer.info["size"] = size   # 漢字の大きさ(「大きい字の大きさ: 上の文字」で2行目にそろえる)
    return layer


def band(layer: Image.Image, color: str) -> Image.Image:
    """文字を色の帯にのせる(参考のサムネの赤い帯・黒い帯)"""
    cols = {"赤": (205, 25, 35), "黒": (15, 15, 20), "青": (25, 80, 190), "黄": (250, 200, 20)}
    c = cols.get(color, cols["赤"])
    bb = layer.getchannel("A").point(lambda v: 255 if v > 200 else 0).getbbox() or (0, 0, layer.width, layer.height)
    px = int((bb[3] - bb[1]) * 0.25)
    out = Image.new("RGBA", (bb[2] - bb[0] + px * 2 + 12, bb[3] - bb[1] + px + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    d.rectangle((6, 6, out.width - 6, out.height - 6), fill=(0, 0, 0, 255))
    d.rectangle((10, 10, out.width - 10, out.height - 10), fill=c + (255,))
    out.alpha_composite(layer, (px + 6 - bb[0], px // 2 + 6 - bb[1]))
    return out


MARISA_H = 385   # 魔理沙の顔の元の高さ。霊夢も同じ倍率にして、顔の大きさをそろえる


def face(name: str, mood: str, height: int, flip: bool = False) -> Image.Image:
    """height は魔理沙の顔の高さ。霊夢は同じ倍率で小さめになる(ユーザー「霊夢の顔大きいから魔理沙に合わせて」)"""
    im = Image.open(ASSETS / f"{name}_{mood}.png").convert("RGBA")
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    k = height / MARISA_H
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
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


def background(path: Path, vivid: float = 1.3, bright: float = 1.08) -> Image.Image:
    from PIL import ImageEnhance
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s + 0.5), int(im.height * s + 0.5)), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H))
    # 色を濃く・明るく(ユーザー「画像は彩よくor明るく目を引く感じで」)
    im = ImageEnhance.Color(im).enhance(vivid)
    im = ImageEnhance.Brightness(im).enhance(bright)
    return ImageEnhance.Contrast(im).enhance(1.08)


def place_faces(where: str, re_: Image.Image, ma: Image.Image) -> list[tuple[Image.Image, int, int]]:
    """キャラ: 下の両すみ / 右下 / 左下 / 右上 / 左上(2人並べる)"""
    m = int(W * 0.012)
    if where.split(" ")[0] in ("", "下の両すみ", "両すみ"):
        left, right = (ma, re_) if "魔理沙が先" in where else (re_, ma)
        return [(left, m, H - left.height - m), (right, W - right.width - m, H - right.height - m)]
    gap = -int(re_.width * 0.1)           # 2人を少し重ねて並べる
    total = re_.width + ma.width + gap
    x0 = m if "左" in where else W - total - m
    top = "上" in where
    out = []
    for im, x in ((re_, x0), (ma, x0 + re_.width + gap)):
        out.append((im, x, m if top else H - im.height - m))
    if "魔理沙が先" in where:            # 並びを入れかえる
        out = [(ma, x0, out[1][2]), (re_, x0 + ma.width + gap, out[0][2])]
    return out


def free_span(y0: int, y1: int, boxes: list[tuple[int, int, int, int]]) -> tuple[int, int]:
    """y0〜y1 の高さで、顔の箱にかからないいちばん広い横の範囲"""
    m = int(W * 0.02)
    edges = [(m, m)]
    for bx0, by0, bx1, by1 in boxes:
        if by1 > y0 and by0 < y1:
            edges.append((bx0, bx1))
    edges.append((W - m, W - m))
    edges.sort()
    best, cur = (m, W - m), None
    spans = []
    right = m
    for a, b in edges:
        if a > right:
            spans.append((right, a))
        right = max(right, b)
    if not spans:
        return best
    return max(spans, key=lambda s: s[1] - s[0])


def render(plan: dict, base_dir: Path, parts: list | None = None) -> Image.Image:
    """parts に list を渡すと、重ねた物を1つずつ (名前, 画像, x, y, 文字) で入れる(YMM4用)"""
    parts = [] if parts is None else parts
    def _bg(key: str) -> Image.Image:
        p_ = Path(plan[key])
        return background(p_ if p_.is_absolute() else base_dir / p_,
                          float(plan.get("色の濃さ", 1.3)), float(plan.get("明るさ", 1.08)))
    bg = _bg("背景")
    if plan.get("右の背景"):
        # 左右の比べ: 2つの絵のまん中を半分ずつ切って並べ、間に白い線
        lim, rim = bg, _bg("右の背景")
        bg = Image.new("RGB", (W, H))
        bg.paste(lim.crop((W // 4, 0, W // 4 + W // 2, H)), (0, 0))
        bg.paste(rim.crop((W // 4, 0, W // 4 + W // 2, H)), (W // 2, 0))
        ImageDraw.Draw(bg).rectangle((W // 2 - 3, 0, W // 2 + 3, H), fill=(255, 255, 255))
    canvas = bg.convert("RGBA")
    parts.append(("背景", canvas.copy(), 0, 0, ""))
    layout = plan.get("配置", "上下")
    top_t, main_t, tiny = plan.get("上の文字", ""), plan.get("文字", ""), plan.get("小さい文字", "")
    emph, ecol = plan.get("強調", ""), plan.get("強調色", "赤")
    font = plan.get("フォント", "")
    bands = plan.get("帯", "")            # 「上の文字」「文字」「小さい文字」のどれを帯にのせるか
    band_col = plan.get("帯の色", "赤")
    fh = int(H * float(plan.get("顔の大きさ", 0.32)))
    # 向き(ユーザー「左右にいるなら二人とも内向き」「並んだら同じ方向」。参考のサムネと同じ):
    # 両すみなら2人とも内向き、並べたら2人とも画面の真ん中のほうを向く。
    # 元の顔は霊夢が右向き、魔理沙が左向き
    where = plan.get("キャラ", "")
    swap = "魔理沙が先" in where
    if where.split(" ")[0] in ("", "下の両すみ", "両すみ"):
        re_dir = "左" if swap else "右"
        ma_dir = "右" if swap else "左"
    else:
        re_dir = ma_dir = "右" if "左" in where else "左"
    flip = plan.get("反転", "")       # わざと向きを変えたいときだけ: 霊夢 / 魔理沙 / 両方
    re_ = face("reimu", plan.get("霊夢", "ふつう"), fh, (re_dir == "左") != (flip in ("霊夢", "両方")))
    ma = face("marisa", plan.get("魔理沙", "ふつう"), fh, (ma_dir == "右") != (flip in ("魔理沙", "両方")))
    faces = place_faces(plan.get("キャラ", ""), re_, ma)
    boxes = [(x, y, x + im.width, y + im.height) for im, x, y in faces]
    # 文字の後ろを薄く暗くする(明るい絵を残すため弱め)
    dark = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(dark)
    for y in range(H):
        if layout == "中央":
            t = max(0, 1 - abs(y - H * 0.47) / (H * 0.4))
            d.line([(0, y), (W, y)], fill=int(85 * t))
        else:
            t = min(1, abs(y - H / 2) / (H / 2))
            d.line([(0, y), (W, y)], fill=int(95 * t ** 2.4))
    canvas.paste((0, 0, 0, 255), (0, 0), dark)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shade.putalpha(dark)
    parts.append(("文字の後ろを暗く", shade, 0, 0, ""))

    # (キー, 文字, 大きさ, 縦の中心, 寄せ)
    specs = []
    if layout == "中央":
        lines = [("上の文字", top_t), ("文字", main_t)]
        lines = [x for x in lines if x[1]]
        ys = [0.27, 0.5] if len(lines) == 2 else [0.45]
        if tiny:
            specs.append(("小さい文字", tiny, 64, 0.08 if len(lines) == 2 else 0.26, "中"))
        for (k, t), y in zip(lines, ys):
            specs.append((k, t, 170 if len(lines) == 2 else 230, y, "中"))
    elif layout == "斜め":                # 1行目は左上、2行目は右下(参考のサムネの段違い)
        if tiny:
            specs.append(("小さい文字", tiny, 60, 0.08, "左"))
        if top_t:
            specs.append(("上の文字", top_t, 150, 0.24 if tiny else 0.2, "左"))
        if main_t:
            specs.append(("文字", main_t, 185, 0.62, "右"))
    else:                                 # 上下
        if tiny:
            specs.append(("小さい文字", tiny, 62, 0.085, "中"))
        if top_t:
            specs.append(("上の文字", top_t, 150, 0.25 if tiny else 0.2, "中"))
        if main_t:
            specs.append(("文字", main_t, 175, 0.8, "中"))
    kana_ref = 0
    size_ref = 0
    for k, t, size, y, align in specs:
        hh = int(size * 1.15)
        cy = int(H * y)
        a, b = free_span(cy - hh // 2, cy + hh // 2, boxes)
        if b - a < W * 0.78 and y > 0.5:
            # 顔の間に入れると字が小さくなるので、顔の上へ上げて横いっぱいに使う
            ftop = min((by0 for _, by0, _, by1 in boxes if by1 > cy - hh // 2), default=cy + hh // 2)
            cy = ftop - hh // 2 + int(size * 0.08)
            a, b = free_span(cy - hh // 2, ftop - 1, boxes)
        if align == "右" and layout == "斜め":
            a = max(a, int(W * 0.12))
        layer = text_layer(t, size, b - a, emph, ecol, font, float(plan.get("数字の大きさ", "0.8")),
                           float(plan.get("強調の大きさ", "1.0")), plan.get("大きく", ""),
                           kana_ref if (k == "文字" and plan.get("ひらがなの大きさ", "") == "上の文字") else 0,
                           size_ref if (k == "文字" and plan.get("大きい字の大きさ", "") == "上の文字") else 0)
        if k == "上の文字":
            kana_ref = layer.info.get("kana_px", 0)
            size_ref = layer.info.get("size", 0)
        if k in bands.split("/"):
            layer = band(layer, band_col)
            if layer.width > b - a:
                layer = layer.resize((b - a, int(layer.height * (b - a) / layer.width)), Image.LANCZOS)
        if align == "左":
            x = a - int(W * 0.01)
        elif align == "右":
            x = b - layer.width + int(W * 0.01)
        else:
            x = (a + b - layer.width) // 2
        canvas.alpha_composite(layer, (max(0, x), int(cy - layer.height / 2)))
        parts.append((k, layer, max(0, x), int(cy - layer.height / 2), t))
    # 左右の比べのラベルと記号: 上下の文字のすき間のまん中に、すき間に入る大きさで置く
    tops = [(y0, y0 + im.height) for n_, im, _, y0, _ in parts if n_ in ("小さい文字", "上の文字", "文字")]
    above = max((b for a, b in tops if (a + b) / 2 < H * 0.5), default=0)
    below = min((a for a, b in tops if (a + b) / 2 >= H * 0.5), default=H)
    gap = max(below - above, 0)
    lab_size = int(max(70, min(130, gap * 0.85)))
    mid = (above + below) / 2 if gap >= 70 else H * 0.5
    for k, cx in (("左のラベル", W // 4), ("右のラベル", W * 3 // 4)):
        t = plan.get(k, "")
        if not t:
            continue
        layer = text_layer(t, lab_size, int(W * 0.42), t, plan.get("ラベルの色", "黄"), font, 1.0)
        x, y = cx - layer.width // 2, int(mid - layer.height / 2)
        canvas.alpha_composite(layer, (max(0, x), y))
        parts.append((k, layer, max(0, x), y, t))
    mark = plan.get("比べの記号", "")
    if mark:
        layer = text_layer(mark, lab_size, int(W * 0.16), font=font, digit=1.0)
        x, y = (W - layer.width) // 2, int(mid - layer.height / 2)
        canvas.alpha_composite(layer, (x, y))
        parts.append(("比べの記号", layer, x, y, mark))
    for im, x, y in faces:              # 顔は文字より前
        canvas.alpha_composite(im, (x, y))
        parts.append(("霊夢" if im is re_ else "魔理沙", im, x, y, ""))
    return canvas.convert("RGB")


# ---------- YMM4 で編集できる形で渡す ----------
# ユーザーの希望(2026年12月13日「これymm4で編集できるように渡せない？」)。
# 重ねた物(背景・暗くする幕・文字の行・霊夢・魔理沙)を1つずつ透明なPNGにして、
# 1920×1080 の YMM4 プロジェクトに、サムネと同じ位置で別々のレイヤーに置く。
# 文字を打ちかえたいとき用に、同じ文字の YMM4 のテキスト(Noto Serif JP Black・白・黒ふち)も非表示で入れる。
IMAGE_TYPE = "YukkuriMovieMaker.Project.Items.ImageItem, YukkuriMovieMaker"
TEXT_TYPE = "YukkuriMovieMaker.Project.Items.TextItem, YukkuriMovieMaker"
YMM_W, YMM_H, FPS, LENGTH = 1920, 1080, 60, 600
ROOT = "C:\\rui_thumb"     # ZIP をここに展開してもらう(画像の場所を決めておくため)


def _val(v: float) -> dict:
    return {"Values": [{"Value": float(v)}], "Span": 0.0, "AnimationType": "なし"}


def _common(layer: int, x: float, y: float, zoom: float, hidden: bool = False) -> dict:
    return {
        "X": _val(x), "Y": _val(y), "Z": _val(0), "Opacity": _val(100), "Zoom": _val(zoom), "Rotation": _val(0),
        "FadeIn": 0.0, "FadeOut": 0.0, "Blend": "Normal", "IsInverted": False, "IsAlwaysOnTop": False,
        "IsClippingWithObjectAbove": False, "IsZOrderEnabled": False, "VideoEffects": [], "Group": 0,
        "Frame": 0, "Layer": layer, "KeyFrames": {"Frames": [], "Count": 0}, "Length": LENGTH,
        "PlaybackRate": 100.0, "ContentOffset": "00:00:00", "Remark": "", "IsLocked": False, "IsHidden": hidden,
    }


def export_ymm4(plan: dict, base_dir: Path, out_dir: Path, folder: str) -> Path:
    """out_dir/folder/ に PNG と thumb.ymmp を作り、out_dir/folder.zip にまとめて返す"""
    import json
    import uuid
    import zipfile
    parts: list = []
    full = render(plan, base_dir, parts)
    d = out_dir / folder
    d.mkdir(parents=True, exist_ok=True)
    full.save(d / "kansei.jpg", quality=93)      # 見本(できあがり)
    k = YMM_W / W
    names = {"背景": "haikei", "文字の後ろを暗く": "kage", "小さい文字": "moji_chiisai",
             "上の文字": "moji_ue", "文字": "moji", "霊夢": "reimu", "魔理沙": "marisa",
             "左のラベル": "label_hidari", "右のラベル": "label_migi", "比べの記号": "kigou"}
    items, texts = [], []
    for i, (name, im, x, y, txt) in enumerate(parts):
        bb = im.getchannel("A").getbbox() if im.mode == "RGBA" else None
        if name != "背景" and bb:
            im, x, y = im.crop(bb), x + bb[0], y + bb[1]
        fn = f"{i:02d}_{names.get(name, 'layer')}.png"
        im.save(d / fn)
        cx = (x + im.width / 2 - W / 2) * k
        cy = (y + im.height / 2 - H / 2) * k
        item = {"$type": IMAGE_TYPE, "FilePath": f"{ROOT}\\{folder}\\{fn}"}
        item.update(_common(i, round(cx, 1), round(cy, 1), round(k * 100, 2)))
        item["Remark"] = name
        items.append(item)
        if txt:   # 打ちかえ用のテキスト(ふだんは非表示)
            t = {"$type": TEXT_TYPE, "Text": txt.replace("?", "？"), "Decorations": [], "Font": "Noto Serif JP Black",
                 "FontSize": _val(round(im.height * k * 0.62)), "LineHeight2": _val(100), "LetterSpacing2": _val(0),
                 "WordWrap": "NoWrap", "MaxWidth": _val(YMM_W), "BasePoint": "CenterCenter",
                 "FontColor": "#FFFFFFFF", "Style": "Border", "StyleColor": "#FF000000", "Bold": True, "Italic": False,
                 "IsTrimEndSpace": True, "IsDevidedPerCharacter": False, "DisplayInterval": 0.0,
                 "DisplayDirection": "FromFirst", "HideInterval": 0.0, "HideDirection": "FromFirst"}
            texts.append((t, round(cx, 1), round(cy, 1), name))
    base = len(items)
    for j, (t, cx, cy, name) in enumerate(texts):
        t.update(_common(base + j, cx, cy, 100, hidden=True))
        t["Remark"] = f"{name}(打ちかえ用。表示するときは上の画像を消す)"
        items.append(t)
    proj = {
        "FilePath": f"{ROOT}\\{folder}\\thumb.ymmp",
        "IsTimelineWrapEnabled": False,
        "Timelines": [{
            "ID": str(uuid.uuid4()), "Name": "サムネ",
            "VideoInfo": {"FPS": FPS, "Hz": 48000, "Width": YMM_W, "Height": YMM_H},
            "Items": items, "LayerSettings": {"Items": []},
            "CurrentFrame": 0, "Length": LENGTH, "MaxLayer": len(items),
        }],
        "SelectedTimelineIndex": 0,
        "Characters": [],
    }
    (d / "thumb.ymmp").write_text(json.dumps(proj, ensure_ascii=False, indent=2), encoding="utf-8-sig")
    fp = font_path()
    zp = out_dir / f"{folder}.zip"
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(d.iterdir()):
            z.write(f, f"{folder}/{f.name}")
        z.write(fp, f"{folder}/NotoSerifJP-Black.ttf")
    return zp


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
    # 毎回、JPGと一緒にYMM4で編集できるZIPも作る(ユーザーの希望。2026年12月13日「毎回こんな感じでymm4で編集できるようにでるようにしといて」)
    ymm4 = "--jpgだけ" not in argv
    argv = [a for a in argv if a not in ("--ymm4", "--jpgだけ")]
    table, out = Path(argv[0]), Path(argv[1])
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for n, p in enumerate(parse(table.read_text(encoding="utf-8")), 1):
        zp = None
        if ymm4:
            folder = "an" + (re.match(r"[A-Za-z0-9]+", p["名前"]) or [str(n)])[0]
            zp = export_ymm4(p, table.parent, out / "YMM4用", folder)
            print("YMM4用を作りました:", zp)
        im = render(p, table.parent)
        dst = out / f"{p['名前']}.jpg"
        im.save(dst, quality=93)
        made.append((p["名前"], im, zp))
        print("作成しました:", dst)
    if made:
        print("一覧を作りました:", contact_sheet(made, out / "一覧_見本とZIP.jpg"))
    return 0


def contact_sheet(made: list, dst: Path) -> Path:
    """案ごとの見本と、対応するZIPの名前を並べた1枚(ユーザーの希望。2026年12月13日
    「ymm4用のファイルと一緒に参考画像も並べるようにしてて ダウンロードファイルだけだと不便」)"""
    cw, chh, lab = 640, 360, 56
    cols = 2 if len(made) > 1 else 1
    rows = (len(made) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw + (cols + 1) * 16, rows * (chh + lab) + (rows + 1) * 16), (30, 32, 40))
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(load_font(), 26)
    for i, (name, im, zp) in enumerate(made):
        x = 16 + (i % cols) * (cw + 16)
        y = 16 + (i // cols) * (chh + lab + 16)
        sheet.paste(im.resize((cw, chh), Image.LANCZOS), (x, y))
        label = name + (f"  →  {zp.name}" if zp else "")
        d.text((x + 4, y + chh + 12), label, font=f, fill=(255, 255, 255))
    sheet.save(dst, quality=92)
    return dst


if __name__ == "__main__":
    raise SystemExit(main())
