"""なぜどんな地図も4色でぬり分けられるのか(台帳ニッチ版 No.142)のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。
文字は3案とも、企画台帳の「4色で足りる地図」。背景だけ変える
  案1 デルタ風: 地球儀をコンパスで測る人たちの版画(1565年。Wellcome Collection V0007499、著作権切れ)。地球儀だけ4色に光る
  案2 るーい風: 本物の国の形を4色でぬり分けた地球から、絵の具がはじける(国の形は Natural Earth)
  案3: 地平線まで続く、4色だけの国
どの絵も、となり合う所が同じ色になっていないことを計算で確かめてから描く(nuru)
PYTHONPATH=. python scripts/naze_yonshoku_thumb.py <出力フォルダ> <版画.jpg> <絵の具.png>
版画は https://iiif.wellcomecollection.org/image/V0007499/full/2400,/0/default.jpg 、絵の具は scripts/naze_yonshoku_bg.py(sd-turbo)"""
from __future__ import annotations

import heapq
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
from scipy.spatial import Voronoi, cKDTree

from material_collector import thumb_kata as k, thumb_ichigyou as t
from material_collector.thumb_haikei import noise

W, H = 1280, 720
MOJI = "4色で足りる地図"
IRO = np.array([(238, 52, 62), (34, 128, 240), (38, 190, 92), (255, 204, 36)], np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def blur(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def tonari(lab, n, least=2):
    """番号の絵から、線でとなり合う組を出す"""
    p = np.concatenate([np.stack([lab[:, :-1], lab[:, 1:]], -1).reshape(-1, 2), np.stack([lab[:-1], lab[1:]], -1).reshape(-1, 2)])
    p = np.sort(p[(p[:, 0] != p[:, 1]) & (p.min(1) >= 0)], 1)
    u, c = np.unique(p, axis=0, return_counts=True)
    adj = [set() for _ in range(n)]
    for a, b in u[c >= least]:
        adj[a].add(int(b)); adj[b].add(int(a))
    return adj


def nuru(adj, seed=0):
    """4色でぬる。動画と同じやり方: となりの少ない国から消していき、逆の順に戻しながらぬる。つまったら2色の道を入れかえる"""
    rnd = np.random.default_rng(seed)
    n = len(adj)
    deg, order, done = [len(a) + rnd.random() for a in adj], [], [False] * n
    heap = [(d, i) for i, d in enumerate(deg)]
    heapq.heapify(heap)
    while heap:
        _, i = heapq.heappop(heap)
        if done[i]:
            continue
        done[i] = True; order.append(i)
        for j in adj[i]:
            if not done[j]:
                deg[j] -= 1; heapq.heappush(heap, (deg[j], j))
    col, todo, pairs = [-1] * n, order, [(a, b) for a in range(4) for b in range(4) if a != b]
    for _ in range(n * 60):
        if not todo:
            break
        i = todo.pop()
        free = [c for c in range(4) if all(col[j] != c for j in adj[i])]
        for a, b in rnd.permutation(pairs) if not free else ():
            q, chain = [j for j in adj[i] if col[j] == a], set()
            while q:
                j = q.pop()
                if j not in chain:
                    chain.add(j); q += [x for x in adj[j] if col[x] in (a, b)]
            if not any(col[j] == b for j in adj[i] if j in chain):
                for j in chain:
                    col[j] = a + b - col[j]
                free = [a]
                break
        if not free:                                             # それでもだめなら、じゃまな国を1色ぶん外してぬり直す
            free = [int(rnd.integers(4))]
            for j in adj[i]:
                if col[j] == free[0]:
                    col[j] = -1; todo.append(j)
        col[i] = int(rnd.choice(free))
    assert not todo and all(col[i] != col[j] >= 0 for i in range(n) for j in adj[i]), "4色でぬれなかった"
    return np.array(col)


def tama(cx, cy, r, lat, lon):
    """球の上の点(向き)と、丸の内がわか"""
    x, y = (xx - cx) / r, -(yy - cy) / r
    d = np.hypot(x, y)
    z = np.sqrt(np.clip(1 - d * d, 0, 1))
    la, lo = np.deg2rad(lat), np.deg2rad(lon)
    y2, z2 = y * np.cos(la) + z * np.sin(la), z * np.cos(la) - y * np.sin(la)
    return np.dstack([x * np.cos(lo) + z2 * np.sin(lo), y2, z2 * np.cos(lo) - x * np.sin(lo)]), np.clip((1 - d) * r, 0, 1), x, y, z


def fuchi(lab, w):
    """国ざかいの線(太さ w)"""
    e = np.zeros((H, W), np.float32)
    e[:, 1:] = np.maximum(e[:, 1:], lab[:, 1:] != lab[:, :-1]); e[1:] = np.maximum(e[1:], lab[1:] != lab[:-1])
    im = Image.fromarray((e * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(w)).filter(ImageFilter.GaussianBlur(.9))
    return np.asarray(im, np.float32) / 255


def hanga(path):
    im = Image.open(path).convert("RGB").resize((1400, 1124), Image.LANCZOS)
    x0, y0, w = 30, 62, 1345
    q = W / w
    im = im.crop((x0, y0, x0 + w, int(y0 + w * 9 / 16))).resize((W, H), Image.LANCZOS)
    a = np.asarray(t.hanga(im, (3, 7, 16), (240, 196, 128), (96, 58, 40), contrast=1.35, vig=.45).convert("RGB"), np.float32)
    P = lambda *v: [((x - x0) * q, (y - y0) * q) for x, y in v]
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    (cx, cy), r = P((717, 670))[0], 253 * q
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    for p in (P((690, 440), (700, 425), (735, 419), (760, 430), (800, 455), (860, 466), (905, 460), (960, 500), (930, 516), (880, 512), (820, 495), (770, 474), (725, 472), (692, 462)),   # 手とうで
              P((672, 925), (700, 905), (706, 868), (735, 862), (772, 878), (775, 893), (760, 900), (790, 940), (790, 960), (672, 960))):   # かえる
        d.polygon(p, fill=0)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(1.3)), np.float32) / 255
    v, _, x, y, z = tama(cx, cy, r, 14, 20)
    rnd = np.random.default_rng(5)
    i = np.arange(120)
    ph, h = i * np.pi * (3 - 5 ** .5), 1 - 2 * (i + .5) / 120
    pts = np.stack([np.sqrt(1 - h * h) * np.cos(ph), h, np.sqrt(1 - h * h) * np.sin(ph)], 1) + rnd.normal(0, .06, (120, 3))
    n1, n2 = noise(8, 5, 4, .6) - .5, noise(9, 5, 4, .6) - .5       # 国ざかいを少しくねらせる
    vv = v + np.dstack([n1, n2, n1 * -.5]) * .22
    lab = cKDTree(pts / np.linalg.norm(pts, axis=1, keepdims=True)).query(vv.reshape(-1, 3))[1].reshape(H, W)
    col = nuru(tonari(np.where(np.hypot(x, y) < 1, lab, -1), 120, 1), 3)
    g = np.asarray(im.convert("L"), np.float32) / 255
    ink = np.clip((g - blur(g, 5)) * 1.7 + 1, .45, 1.35)            # 版画の線だけ残す
    sh = np.clip(-x * .35 + y * .45 + z * .8, .12, 1.15)
    c = IRO[col[lab]] * (sh * ink * 1.3)[..., None] + (np.clip(sh - .85, 0, 1) * 150)[..., None]
    e = fuchi(np.where(np.hypot(x, y) < 1, lab, -1), 5)[..., None]
    c = c * (1 - e * .92) + np.array((8, 8, 16)) * e * .92
    glow = np.array((255, 190, 90), np.float32)
    out = a * (1 - m[..., None]) + c * m[..., None]
    halo = blur(m, 34) * .55 + blur(m, 90) * .5                      # 地球儀の明かりが、のぞきこむ人を照らす
    out += (halo * (1 - m) * (g * .8 + .1))[..., None] * glow * 1.0
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")


def kuni():
    """本物の国を番号の絵にして、4色を決める(飛び地も同じ国は同じ色)"""
    import cartopy.io.shapereader as s
    rec = list(s.Reader(s.natural_earth("50m", "cultural", "admin_0_countries")).records())
    rs, na = [r.geometry for r in rec], [r.attributes["ADMIN"] for r in rec]
    w, h = 7200, 3600
    im = Image.new("I", (w, h), 0)
    d = ImageDraw.Draw(im)
    f = lambda c: [((x + 180) / 360 * w, (90 - y) / 180 * h) for x, y in c]
    for i, g in enumerate(rs, 1):
        for p in getattr(g, "geoms", [g]):
            d.polygon(f(p.exterior.coords), fill=i)
    for i, g in enumerate(rs, 1):                                    # 国の中の国(レソトなど)を上に
        if g.area < 6:
            for p in getattr(g, "geoms", [g]):
                d.polygon(f(p.exterior.coords), fill=i)
    lab = np.asarray(im).astype(int) - 1
    q = lab[int((90 - 46.15) * 20):int((90 - 44.3) * 20), int((180 + 32.4) * 20):int((180 + 36.65) * 20)]   # 元のデータはクリミアがロシア側なので、日本の地図のとおりに直す
    q[q == na.index("Russia")] = na.index("Ukraine")
    return lab, nuru(tonari(lab, len(rs)), 1)


def hajikeru(path):
    lab0, col = kuni()
    cx, cy, r = 640, 380, 330
    v, m, x, y, z = tama(cx, cy, r, 16, 36)
    la, lo = np.arcsin(np.clip(v[..., 1], -1, 1)), np.arctan2(v[..., 0], v[..., 2])
    lab = lab0[np.clip(((np.pi / 2 - la) / np.pi * 3600).astype(int), 0, 3599), ((lo + np.pi) / (2 * np.pi) * 7200).astype(int) % 7200]
    land = lab >= 0
    img = np.asarray(Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS), np.float32)
    img = img * (1 - (blur(np.clip((r + 9 - np.hypot(xx - cx, yy - cy)), 0, 1), 9) * .75)[..., None])   # 地球の影
    sh = np.clip(-x * .3 + y * .3 + z * .92, .25, 1.2)
    tex = .86 + .34 * noise(6, 26, 4, .65)
    sea = np.array((10, 20, 58), np.float32) * (.5 + .9 * sh)[..., None]
    c = IRO[col[np.maximum(lab, 0)]] * (sh * tex * 1.2 + .14)[..., None]
    lb = np.where(np.hypot(x, y) < .995, lab, -2)
    e = fuchi(lb, 3)[..., None]
    c = np.where(land[..., None], c, sea) * (1 - e * .85) + np.array((6, 8, 24)) * e * .85
    edge = blur(land.astype(np.float32), 3)                          # 陸を少し浮き上がらせる
    gy, gx = np.gradient(edge)
    c += (np.clip((gx + gy) * 4, -.6, 1) * 90 * land)[..., None]
    c += (np.clip(1 - z, 0, 1) ** 3 * 150)[..., None] * np.array((.35, .6, 1.0))
    img = img * (1 - m[..., None]) + c * m[..., None]
    return Image.fromarray(np.clip(t.zara(img, 6), 0, 255).astype(np.uint8)).convert("RGBA")


def chiheisen(seed=6):
    """朝やけの地平線まで続く、4色だけの国。手前ほど大きい、つやのあるタイル"""
    Q = 2
    w, h = W * Q, H * Q
    hy = 196 * Q
    py, px = np.mgrid[0:h, 0:w].astype(np.float32)
    below = py > hy + 1
    dep = np.where(below, 1 / np.maximum(py - hy, 1), 0) * (h - hy)   # 手前=1、地平線=遠い
    gx_, gz = (px - w / 2) / w * dep * 7.2, dep * 4.2
    rnd = np.random.default_rng(seed)
    zs = []
    zz = 3.6
    while zz < 1700:
        half, st = 7.2 * (zz / 4.2) / 2 + 1.6, max(1, zz / 45)       # 遠くは少し大きくして、つぶれないようにする
        for xq in np.arange(-half, half, .98 * st):
            zs.append((xq + rnd.uniform(-.42, .42) * st, zz + rnd.uniform(-.38, .38) * st))
        zz += .86 * max(1, zz / 45, (zz / 24) ** 2 / 2.2)
    pts = np.array(zs)
    bx = (noise(3, 6, 4, .6) - .5)
    wob = np.asarray(Image.fromarray(bx).resize((w, h), Image.BICUBIC)) * np.clip(1.2 / np.maximum(dep, 1), 0, 1)
    dist, idx = cKDTree(pts).query(np.stack([(gx_ + wob * .45)[below], (gz + wob * .4)[below]], 1), k=2)
    lab = np.full((h, w), -1); lab[below] = idx[:, 0]
    gap = np.zeros((h, w), np.float32); gap[below] = dist[:, 1] - dist[:, 0]
    print("案3の国の数:", len(np.unique(lab[below])))
    adj = [set() for _ in pts]
    for i, j in Voronoi(pts).ridge_points:
        adj[i].add(int(j)); adj[j].add(int(i))
    col = nuru(adj, 2)
    fw = np.maximum(.055, dep * .0045)
    body = np.clip((gap - fw) / (fw * .5 + .01), 0, 1)
    bev = np.clip((gap - fw) / .2, 0, 1)
    ggy, ggx = np.gradient(gaussian_filter(bev.astype(np.float32), 2))
    li = np.clip(ggy * -9 + ggx * 3, -1, 1) / np.maximum(1, dep / 5)
    var = np.random.default_rng(1).uniform(.86, 1.1, len(pts))[np.maximum(lab, 0)]
    far = np.clip((dep - 2.2) / 26, 0, 1) ** .7
    c = IRO[col[np.maximum(lab, 0)]] * (var * (.8 + .2 * bev))[..., None] + (li * np.where(li > 0, 120, 110))[..., None]
    c = c * body[..., None] + np.array((22, 12, 34)) * (1 - body)[..., None]
    shine = np.exp(-((px - w / 2) / (w * (.1 + .16 * (py - hy) / (h - hy)))) ** 2) * np.clip(1.1 - (py - hy) / (h - hy), 0, 1)
    c += (shine * (.35 + .65 * bev) * 95)[..., None] * np.array((1, .82, .6))
    haze = np.array((255, 214, 150), np.float32)
    c = c * (1 - far[..., None] * .85) + haze * far[..., None] * .85
    f = np.clip(py / hy, 0, 1)[..., None]
    sky = np.array((38, 74, 150), np.float32) * (1 - f) + np.array((255, 176, 110), np.float32) * f
    cl = np.asarray(Image.fromarray(noise(19, 4, 6, .6)).resize((w * 2, h // 2), Image.BICUBIC).resize((w, h), Image.BICUBIC, (300, 0, 300 + w, h // 2)))
    sky += (np.clip(cl - .45, 0, 1) * 330)[..., None] * np.array((1, .62, .5)) * (.35 + .65 * f)
    sun = np.exp(-(((px - w / 2) / 520) ** 2 + ((py - hy) / 170) ** 2)) * 1.0
    img = np.where(below[..., None], c, sky) + sun[..., None] * np.array((150, 130, 90))
    img = np.asarray(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32)
    v = 1 - .5 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - 250) / (H * .8)) - .45, 0, 1)
    return Image.fromarray(np.clip(t.zara(img * v[..., None], 6), 0, 255).astype(np.uint8)).convert("RGBA")


def plans():
    return [("案1_昔の版画の地球儀", t.ichigyou(hanga(sys.argv[2]), MOJI)), ("案2_4色がはじける地球", t.ichigyou(hajikeru(sys.argv[3]), MOJI)),
            ("案3_地平線まで続く国", t.ichigyou(chiheisen(), MOJI))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "yonT")
