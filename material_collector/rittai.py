"""自作の図解の絵(平らな色のPNG)に、イラストの塗りのような影を付けて立体感を出す(2026年12月31日)。

左上から光が当たった形で、面ごとに右下のふちへ影を入れ、上を少し明るくする。絵の形・大きさ・透明な所は変えない。文字と細い線はそのまま残る。
使い方: from material_collector.rittai import shiage; shiage([PNGのパス, …])
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd


def kage(im: Image.Image, tsuyosa: float = 1.0) -> Image.Image:
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    h, w = a.shape[:2]
    k = max(h, w) / 1000
    rgb, al = a[..., :3], a[..., 3] / 255
    q = (rgb // 24).astype(np.int32)
    key = (q[..., 0] * 169 + q[..., 1] * 13 + q[..., 2] + 1) * (al > .9)
    # 同じ色が続く面を1つずつ取り出す
    naka = np.zeros((h, w), bool)
    naka[1:-1, 1:-1] = ((key[1:-1, 1:-1] == key[:-2, 1:-1]) & (key[1:-1, 1:-1] == key[2:, 1:-1])
                        & (key[1:-1, 1:-1] == key[1:-1, :-2]) & (key[1:-1, 1:-1] == key[1:-1, 2:]) & (key[1:-1, 1:-1] > 0))
    lab, n = nd.label(naka)
    kage_ = np.zeros((h, w), np.float32)
    grad = np.zeros((h, w), np.float32)
    ari = np.zeros((h, w), np.float32)
    for i, sl in enumerate(nd.find_objects(lab), 1):
        m = lab[sl] == i
        H, W = m.shape
        if min(H, W) < 16 * k or m.sum() < 500 * k * k:
            continue
        # 顔の目・口などの穴は埋めて、面の外側の形だけで影を付ける
        f = nd.binary_fill_holes(np.pad(m, 1))[1:-1, 1:-1]
        # 細い線・ふち取りと、光のぼかし(グラデーション)には付けない
        if nd.distance_transform_edt(np.pad(m, 1)).max() < 6 * k or rgb[sl][m].std(0).max() > 2.5:
            continue
        futosa = nd.distance_transform_edt(np.pad(f, 1)).max()
        s = max(1, int(round(min(futosa * .22, 10 * k))))
        yowaku = .6 if rgb[sl][m].min() > 200 else 1
        ue = np.zeros_like(f)
        ue[:H - s, :W - s] = f[s:, s:]
        kage_[sl][m & ~ue] = yowaku
        grad[sl][m] = (np.linspace(-1, 1, H)[:, None] * np.full((1, W), yowaku))[m]
        ari[sl][m] = 1
    kage_ = nd.gaussian_filter(kage_, .9 * k) * np.minimum(1, nd.maximum_filter(ari, 3))
    iro = rgb * np.array([.70, .70, .82], np.float32)
    out = rgb + (iro - rgb) * (kage_ * .62 * tsuyosa)[..., None]
    out += (255 - out) * (np.clip(-grad, 0, 1) * .16 * tsuyosa)[..., None]
    out *= 1 - (np.clip(grad, 0, 1) * .10 * tsuyosa)[..., None]
    a[..., :3] = np.clip(out, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def shiage(paths, tsuyosa: float = 1.0) -> int:
    def one(p):
        with Image.open(p) as im:
            r = kage(im, tsuyosa)
        r.save(p)
    ps = [Path(p) for p in paths]
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(one, ps))
    return len(ps)
