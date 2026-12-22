"""サムネの「描いた質感の背景」。実写の写真は使わず、全部その場で描く。

ユーザーの希望(2026年12月21日「実写の写真は基本なしで背景はなんていうんだろう…イラスト…？
伸びてる動画のサムネで実写じゃないの見てみてヒント貰ってきて」)。伸びた雑学100本のサムネから、
実写でない背景を選んで作りをまねた。調べた中身は docs/thumb_kata.md の「背景」。

    haikei("もや", 色="青緑", seed=3) → 1280×720 の RGBA
"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1280, 720

# 色: (暗い色, まん中の色, 明るい色)
COLORS = {
    "青緑": ((10, 26, 32), (38, 74, 82), (120, 160, 158)),
    "夕雲": ((16, 20, 58), (62, 40, 92), (205, 74, 70)),
    "赤": ((26, 4, 8), (110, 18, 26), (214, 66, 44)),
    "茶": ((28, 16, 8), (98, 62, 32), (190, 136, 78)),
    "紫": ((20, 8, 38), (76, 36, 112), (176, 110, 200)),
    "緑": ((6, 26, 16), (28, 88, 54), (120, 180, 104)),
    "紺": ((4, 8, 28), (18, 40, 104), (72, 128, 214)),
    "黒": ((6, 6, 9), (24, 24, 30), (70, 70, 80)),
}


def noise(seed, cells=4, octaves=5, gain=0.55, stretch=1.0):
    """なめらかなもや(0〜1)"""
    rnd = np.random.default_rng(seed)
    out, amp = np.zeros((H, W), np.float32), 1.0
    for o in range(octaves):
        ny = cells * 2 ** o
        nx = max(2, int(ny * 16 / 9 * stretch))
        g = Image.fromarray(rnd.random((ny + 1, nx + 1)).astype(np.float32))
        out += amp * np.asarray(g.resize((W, H), Image.BICUBIC))
        amp *= gain
    lo, hi = np.percentile(out, (1, 99))
    return np.clip((out - lo) / (hi - lo), 0, 1)


def ramp(t, cols):
    """0〜1 を3色のグラデーションに"""
    c = [np.array(x, np.float32) for x in cols]
    t = t[..., None]
    return np.where(t < 0.5, c[0] + (c[1] - c[0]) * t * 2, c[1] + (c[2] - c[1]) * (t * 2 - 1))


def grid():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    return x, y


def vignette(a, k=0.55):
    x, y = grid()
    d = np.hypot((x - W / 2) / (W * 0.62), (y - H / 2) / (H * 0.68))
    return a * (1 - k * np.clip(d - 0.35, 0, 1))[..., None]


def finish(a, k=0.5):
    return Image.fromarray(np.clip(vignette(a, k), 0, 255).astype(np.uint8)).convert("RGBA")


def moya(cols, seed):
    """にじんだ絵の具のもや(るーい「麻薬」66万・「不健康」40万)"""
    t = noise(seed, 2, 6, 0.6)
    warp = noise(seed + 9, 5, 4)
    t = np.clip((t * 0.75 + warp * 0.35) ** 1.5, 0, 1)
    fleck = (noise(seed + 5, 40, 3) - 0.5) * 22       # 筆のざらつき
    return finish(ramp(t, cols) + fleck[..., None])


def namisen(cols, seed):
    """暗い色に細い波線(9割が知らない雑学「心臓がん」9万/日)"""
    x, y = grid()
    f = noise(seed, 2, 3) * 260 + y * 1.0 + np.sin(x / 95) * 9
    line = np.abs((f % 15) - 7.5) < 0.9
    base = ramp(noise(seed + 1, 2, 3) * 0.5, cols)
    a = base + (line * (18 + 30 * noise(seed + 2, 2, 2)))[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    return finish(np.asarray(img, np.float32), 0.6)


def hanten(color, seed):
    """明るい1色の古い紙に、細かい斑点とふちの暗さ(9割が知らない雑学「クジラ」51万)"""
    base = np.array(color, np.float32) * (0.86 + 0.2 * noise(seed, 3, 5))[..., None]
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    rnd = np.random.default_rng(seed)
    for _ in range(900):
        px, py, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.exponential(1.1) + 0.4
        d.ellipse((px - r, py - r, px + r, py + r), fill=(20, 40, 40, int(rnd.uniform(50, 150))))
    return finish(np.asarray(img, np.float32), 0.7)


def shibuki(color, seed, base=(8, 8, 12)):
    """真ん中から飛びちる絵の具(デルタ「痛みの科学」10万)"""
    S = 2
    m = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    rnd = np.random.default_rng(seed)
    cx, cy = W * S / 2, H * S * 0.45
    pts = []
    for i in range(120):
        a = i / 120 * 2 * np.pi
        r = 250 * S * (0.75 + 0.35 * rnd.random())
        pts.append((cx + np.cos(a) * r * 1.35, cy + np.sin(a) * r * 0.85))
    d.polygon(pts, fill=255)
    for _ in range(46):                                # 飛びちるすじと玉
        a = rnd.uniform(0, 2 * np.pi)
        r0, r1, w = 220 * S, rnd.uniform(330, 760) * S, rnd.uniform(6, 26) * S
        ux, uy = np.cos(a) * 1.3, np.sin(a) * 0.85
        n = (-uy, ux)
        d.polygon([(cx + ux * r0 + n[0] * w, cy + uy * r0 + n[1] * w), (cx + ux * r0 - n[0] * w, cy + uy * r0 - n[1] * w),
                   (cx + ux * r1, cy + uy * r1)], fill=255)
        q = rnd.uniform(4, 22) * S
        d.ellipse((cx + ux * r1 - q, cy + uy * r1 - q, cx + ux * r1 + q, cy + uy * r1 + q), fill=255)
    m = m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5)).point(lambda v: max(0, min(255, (v - 105) * 6)))
    a = np.asarray(m, np.float32)[..., None] / 255
    tex = (0.55 + 0.6 * noise(seed + 3, 6, 5))[..., None] * np.array(color, np.float32)
    return finish(np.array(base, np.float32) * (1 - a) + tex * a, 0.45)


def housha(cols, seed, cx=0.5, cy=0.45):
    """真ん中に吸いこまれる放射(9割が知らない雑学「超ひも理論」2.5万/日)"""
    x, y = grid()
    ang = np.arctan2(y - H * cy, x - W * cx)
    r = np.hypot(x - W * cx, y - H * cy) / (W * 0.6)
    rnd = np.random.default_rng(seed)
    k = 512
    s = np.zeros(k)
    for o, amp in ((24, 1), (64, 0.8), (170, 0.6), (420, 0.35)):
        s += amp * np.interp(np.arange(k), np.linspace(0, k, o + 1), np.append(v := rnd.random(o), v[0]))
    s = (s - s.min()) / (s.max() - s.min())
    t = np.interp((ang + np.pi) / (2 * np.pi) * k, np.arange(k + 1), np.append(s, s[0]))
    t = np.clip(t * 0.85 * (0.45 + 0.75 * r) + 0.28 * noise(seed + 1, 6, 4) * r, 0, 1)
    glow = np.exp(-(r * 2.4) ** 2)[..., None] * np.array(cols[2], np.float32) * 0.45
    return finish(ramp(t, cols) + glow, 0.35)


def fuukei(kind, seed):
    """水彩の風景イラスト(ゆっくり雑学ちゃんねるEX「猛獣」43万・「飛ばない鳥」32万)。kind: 夕焼け / 夜 / 昼"""
    sky, hills = {
        "夕焼け": (((74, 52, 120), (226, 110, 104), (255, 196, 120)), ((120, 70, 110), (150, 84, 76), (214, 168, 96))),
        "夜": (((22, 20, 62), (54, 46, 112), (110, 92, 150)), ((40, 40, 84), (62, 62, 84), (128, 116, 84))),
        "昼": (((70, 150, 226), (150, 206, 240), (232, 244, 240)), ((120, 172, 170), (96, 156, 96), (150, 188, 92))),
    }[kind]
    x, y = grid()
    a = ramp(np.clip(y / (H * 0.72), 0, 1), sky)
    if kind == "夜":
        rnd = np.random.default_rng(seed)
        for _ in range(130):
            px, py = int(rnd.uniform(0, W - 3)), int(rnd.uniform(0, H * 0.55))
            a[py:py + 2, px:px + 2] = (240, 236, 210)
    for i, (h, c) in enumerate(zip((0.60, 0.70, 0.80), hills)):
        prof = np.asarray(Image.fromarray(np.random.default_rng(seed + i).random((1, 6 + i * 3)).astype(np.float32)).resize((W, 1), Image.BICUBIC))[0]
        edge = H * h - prof * H * 0.11
        a = np.where((y > edge)[..., None], np.array(c, np.float32) * (1 - 0.18 * np.clip((y - edge) / 200, 0, 1))[..., None], a)
        a = np.where((np.abs(y - edge) < 2)[..., None], a * 0.7, a)     # 絵の線
    wash = 0.88 + 0.2 * noise(seed + 7, 5, 6)                            # 水彩のむら
    paper = (np.random.default_rng(seed).random((H, W)) - 0.5) * 9
    return finish(a * wash[..., None] + paper[..., None], 0.25)


def suichuu(seed, cols=((2, 8, 34), (4, 34, 104), (20, 104, 178))):
    """水の中に光がさしこむ(圧縮雑学「魚が存在しない」77万)"""
    x, y = grid()
    ang = np.arctan2(y + 260, x - W * 0.6)
    ray = np.asarray(Image.fromarray(np.random.default_rng(seed).random((1, 60)).astype(np.float32)).resize((W, 1), Image.BICUBIC))[0]
    r = np.interp(ang, np.linspace(0, np.pi, W), ray)
    t = np.clip(0.95 - y / H * 0.95 + (r - 0.5) * 0.5 * (1 - y / H), 0, 1)
    a = ramp(t, cols)
    rnd = np.random.default_rng(seed)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    for _ in range(140):
        px, py, q = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0.6, 2.6)
        d.ellipse((px - q, py - q, px + q, py + q), fill=(190, 225, 255, int(rnd.uniform(40, 150))))
    return finish(np.asarray(img, np.float32), 0.35)


def hoshizora(seed, cols=((3, 4, 20), (16, 24, 92), (96, 84, 190))):
    """星空と星雲(るーい「ブラックホール」107万)"""
    a = ramp(noise(seed, 2, 6) ** 1.8, cols)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    rnd = np.random.default_rng(seed)
    for _ in range(900):
        px, py, q = rnd.uniform(0, W), rnd.uniform(0, H), rnd.exponential(0.55) + 0.3
        d.ellipse((px - q, py - q, px + q, py + q), fill=(225, 232, 255, int(rnd.uniform(70, 255))))
    return finish(np.asarray(img, np.float32), 0.3)


def kingumo(seed, base=((26, 18, 12), (62, 42, 26), (110, 78, 44))):
    """暗い和紙に金の雲(ねむれる雑学「江戸の居酒屋」)。上と下のふちに雲が出る"""
    S = 2
    a = ramp(noise(seed, 4, 6) * 0.8, base)
    m = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    rnd = np.random.default_rng(seed)
    for cx, cy in ((90, 40), (330, 0), (1190, 60), (960, 0), (60, 690), (340, 730), (1220, 680), (930, 730)):
        for _ in range(7):
            px, py, r = cx + rnd.uniform(-130, 130), cy + rnd.uniform(-26, 26), rnd.uniform(26, 52)
            d.rounded_rectangle([v * S for v in (px - r * 1.9, py - r, px + r * 1.9, py + r)], radius=int(r * S), fill=255)
    m = m.resize((W, H), Image.LANCZOS)
    line = np.asarray(m.filter(ImageFilter.MaxFilter(7)), np.float32)[..., None] / 255
    f = np.asarray(m, np.float32)[..., None] / 255
    gold = ramp(0.35 + 0.6 * noise(seed + 2, 14, 5), ((120, 84, 22), (196, 150, 58), (246, 214, 124)))
    a = a * (1 - line) + np.array((60, 40, 12), np.float32) * line
    return finish(a * (1 - f) + gold * f, 0.35)


def egaku(body, seed=1, wash=0.28, grain=12, dark=0.45, blur=0.8):
    """その回の話に合わせて新しく描く背景。body は 1280×720 の SVG の中身(平らな塗りでよい)。
    絵の具のむら・紙のざらつき・ふちの暗さを足して、描いた質感にする(ユーザーの希望。2026年12月22日
    「その回の話に合わせて背景を毎回新しく描く形にして」)。実例: scripts/shukyo_shoku_tabu_3_thumb.py"""
    import json
    import subprocess
    import tempfile
    from pathlib import Path
    js = ("const {chromium}=require('playwright');(async()=>{const s=JSON.parse(require('fs').readFileSync(process.argv[2]));"
          "const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});"
          "await p.setContent('<body style=\"margin:0\">'+s);await p.screenshot({path:process.argv[3]});await b.close()})()")
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "s.json").write_text(json.dumps(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="display:block">{body}</svg>'), encoding="utf-8")
        (t / "r.js").write_text(js, encoding="utf-8")
        subprocess.run(["node", t / "r.js", t / "s.json", t / "o.png"], check=True)
        img = Image.open(t / "o.png").convert("RGB").filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(img, np.float32) * (1 - wash / 2 + wash * noise(seed, 4, 6, 0.65))[..., None]
    a = a + ((noise(seed + 5, 40, 3) - 0.5) * grain * 2 + (np.random.default_rng(seed).random((H, W)) - 0.5) * grain)[..., None]
    return finish(a, dark)


PAPER = {"青緑": (110, 214, 194), "黄": (250, 206, 70), "生成り": (236, 220, 184), "桃": (244, 160, 150), "水色": (140, 204, 240)}
PAINT = {"赤": (214, 24, 30), "緑": (30, 190, 50), "青": (30, 110, 230), "黄": (245, 190, 30)}


def haikei(kind: str, color: str = "", seed: int = 1) -> Image.Image:
    if kind == "もや":
        return moya(COLORS[color or "青緑"], seed)
    if kind == "波線":
        return namisen(COLORS[color or "黒"], seed)
    if kind == "斑点紙":
        return hanten(PAPER[color or "青緑"], seed)
    if kind == "しぶき":
        return shibuki(PAINT[color or "赤"], seed)
    if kind == "放射":
        return housha(COLORS[color or "茶"], seed)
    if kind == "風景":
        return fuukei(color or "夕焼け", seed)
    if kind == "水中":
        return suichuu(seed)
    if kind == "星空":
        return hoshizora(seed)
    if kind == "金雲":
        return kingumo(seed)
    raise ValueError(f"背景の種類がありません: {kind}")


KINDS = [("もや", "青緑"), ("もや", "夕雲"), ("波線", "黒"), ("斑点紙", "青緑"), ("しぶき", "赤"), ("放射", "茶"),
         ("風景", "夕焼け"), ("風景", "夜"), ("風景", "昼"), ("水中", ""), ("星空", ""), ("金雲", "")]
