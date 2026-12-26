"""るーい・デルタのゆっくり科学の作り: 絵1枚を画面いっぱい+銀色の明朝を1行+霊夢と魔理沙を下の両すみ。札・矢印・小さい絵は足さない。
ユーザーの希望(2026年12月23日「短いから一行でもいいし、るーいとかデルタのゆっくり科学みたいなセンスのいい背景で」)。
  hanga()  昔の版画を2色にして、ざらつきを足す(デルタ)
  gin()    銀色で、ふちが浮き上がった明朝
1行の実例: scripts/naze_osu_3_thumb.py、2行(ue=)と背景の実例: scripts/thumb_delta_mihon.py"""
from __future__ import annotations


import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import thumb_kata as k, thumb_rui as tr

W, H = k.W, k.H


def zara(a, amount=20, seed=1):
    """紙のような粗いざらつき(2画素の粒)"""
    r = np.random.default_rng(seed).normal(0, amount, (H // 2, W // 2, 1))
    return a + np.repeat(np.repeat(r, 2, 0), 2, 1)


def hanga(im, dark, light, mid=None, cx=.5, cy=.5, zoom=1.0, contrast=1.25, seed=1, vig=.5):
    """版画を切り取り、暗い色と明るい色の2色にする。mid を書くと、間の色も決められる"""
    mid = mid or tuple((p + q) / 2 for p, q in zip(dark, light))
    g = np.asarray(k.cover(im, cx=cx, cy=cy, zoom=zoom).convert("L").filter(ImageFilter.GaussianBlur(.8)).filter(ImageFilter.UnsharpMask(14, 90, 0)), np.float32)
    lo, hi = np.percentile(g, (2, 97))
    t = np.clip(((g - lo) / (hi - lo) - .5) * contrast + .5, 0, 1)[..., None]
    y, x = np.mgrid[0:H, 0:W]
    v = 1 - vig * np.clip(np.hypot((x - W / 2) / (W * .62), (y - H / 2) / (H * .7)) - .35, 0, 1)
    a = np.where(t < .5, np.array(dark, np.float32) * (1 - 2 * t) + np.array(mid, np.float32) * 2 * t,
                 np.array(mid, np.float32) * (2 - 2 * t) + np.array(light, np.float32) * (2 * t - 1)) * v[..., None]
    return Image.fromarray(np.clip(zara(a, 15, seed), 0, 255).astype(np.uint8)).convert("RGBA")


def gin(t, width=1180, size=None, joshi=.62, okuri=.78, tall=1.32, fat=0, aki=24, meishi=(), aka="", aka_iro=(255, 52, 40)):
    """銀色の明朝1行。漢字とカタカナは同じ大きさ。助詞は joshi 倍、送りがななどは okuri 倍に小さくして、漢字の高さの真ん中に置く。
    meishi=("のど",) のように、ひらがなの名詞を書くと、その中の「の」などを助詞とまちがえず、同じ大きさにそろえる。
    aka="老人" のように書くと、その言葉だけ赤くする(上下2段の thumb_naze で使う)。
    字と字のすき間は、文字の枠ではなく見た目の形で測って同じにする。width か size(漢字の高さ)で大きさを決める"""
    f0, m, x = 400, 160, 160
    runs, boxes = [], []
    naka = {i + n for w in meishi for i in range(len(t)) if t.startswith(w, i) for n in range(len(w))}
    for i, c in enumerate(t):
        hira = "ぁ" <= c <= "ゖ"
        f = ImageFont.truetype(str(tr.font_path()), int(f0 * (joshi if c in "のがはをにとでもへ" and i not in naka else okuri if hira else 1)))
        l, a, r, b = f.getbbox(c, anchor="ls")
        kata = "ァ" <= c <= "ヺ"
        pad = 8 if kata else 0                                 # カタカナは形が斜めですき間が広く見える
        runs.append((x - l - pad, c, f, hira))
        x += r - l + aki - pad * 2
    full = (int(x - aki + m), int(f0 * 1.3 + m * 2))
    q = size / f0 if size else width / (full[0] - m * 2)
    size = (int(full[0] * q), int(full[1] * q * tall))
    big, base = Image.new("L", full, 0), m + int(f0 * .95)
    d = ImageDraw.Draw(big)
    for x0, c, f, hira in runs:
        up = (f0 * .38 - f.size * .38) * .8 if hira else 0
        d.text((x0, base - up), c, font=f, fill=255, anchor="ls", stroke_width=fat, stroke_fill=255)
    a = np.asarray(big.resize(size, Image.LANCZOS), np.float32) / 255
    red = None
    if aka:
        at, rb = t.index(aka), Image.new("L", full, 0)
        for x0, c, f, hira in runs[at:at + len(aka)]:
            ImageDraw.Draw(rb).text((x0, base - ((f0 * .38 - f.size * .38) * .8 if hira else 0)), c, font=f, fill=255, anchor="ls", stroke_width=fat + 3, stroke_fill=255)
        red = np.clip(np.asarray(rb.resize(size, Image.LANCZOS), np.float32) / 255, 0, 1)[..., None]
    # 字の内がわの高さから光の当たり方を出して、ふちを浮き上がらせる
    h = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.8)), np.float32) / 255
    gy, gx = np.gradient(h)
    light = np.clip((gx + gy) * 4, -1, 1)                    # 左上から光
    ys = np.where(a.max(1) > .5)[0]
    t = np.clip((np.arange(size[1]) - ys[0]) / (ys[-1] - ys[0]), 0, 1)[:, None]
    v = np.clip(255 - 16 * t + light * np.where(light > 0, 8, 62), 60, 255) * 1.0
    mask = Image.fromarray((a * 255).astype(np.uint8))
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    edge = mask.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.6))
    for blur, k_ in ((30, 1.5), (12, 1.7)):
        s = edge.filter(ImageFilter.GaussianBlur(blur)).point(lambda p, k_=k_: min(255, int(p * k_)))
        lay = Image.new("RGBA", size, (0, 0, 0, 255)); lay.putalpha(s); out.alpha_composite(lay)
    out.paste((0, 0, 0, 255), (0, 0), edge)
    rgb = np.dstack([v, v, np.minimum(255, v * 1.015)])
    if red is not None:
        rgb = rgb * (1 - red) + (v / 255)[..., None] * np.array(aka_iro, np.float32) * red
    out.paste(Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)), (0, 0), mask)
    return out.crop(out.getchannel("A").getbbox())


def ink(im):
    """影ではなく、白い字の形の左・右・上・下"""
    a = np.asarray(im)
    m = (a[..., 3] > 200) & (a[..., 0] > 120)
    ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
    return xs[0], xs[-1] + 1, ys[0], ys[-1] + 1


def hako(t, wmax, hmax, **kw):
    """白い字が wmax×hmax に入る、いちばん大きい gin()"""
    x0, x1, y0, y1 = ink(gin(t, size=200, **kw))
    return gin(t, size=200 * min(wmax / (x1 - x0), hmax / (y1 - y0)), **kw)


def ichigyou(bg, moji, y=None, width=1220, faces=214, ue="", **kw):
    """moji = 題材の名前。ue = その上の小さい行(書くと2行になる。大きさと位置は、2026年12月26日にユーザーが決めた形。
    同じ日、デルタの一覧に混ぜて見て「違いを全部直して」で、大きい字を横いっぱい近くまで・霊夢と魔理沙を一回り大きくした)"""
    ps = [("背景", bg, 0, 0, "")]
    if ue:
        nigyou = dict(tall=1.12, aki=30)
        im = hako(ue, 1200, 148, joshi=.72, okuri=.84, **nigyou)
        x0, x1, y0, _ = ink(im)
        ps.append(("小さい文字", im, round(W / 2 - (x0 + x1) / 2), 34 - y0, ue))
        im, y = hako(moji, 1200, 286, **{**nigyou, 'okuri': .86, 'joshi': .58, **kw}), 360 if y is None else y
    else:
        im = gin(moji, width, **kw)
    x0, x1, y0, y1 = ink(im)
    y = H / 2 if y is None else y                              # 書かなければ、画面のちょうど真ん中
    ps.append(("文字", im, round(W / 2 - (x0 + x1) / 2), round(y - (y0 + y1) / 2), moji))
    re_, ma = tr.face("reimu", "ふつう", faces), tr.face("marisa", "ふつう", faces)
    return ps + [("霊夢", re_, 12, H - re_.height - 10, ""), ("魔理沙", ma, W - ma.width - 12, H - ma.height - 10, "")]
