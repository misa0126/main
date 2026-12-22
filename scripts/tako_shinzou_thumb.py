"""タコの心臓の回(企画台帳 2026年12月版 No.6)のサムネ。文字は台帳の「サムネ案」のまま(心臓が3つ ／ 血は青い、赤: 3つ)。
記録のいちばん新しい回(キリンの首の3回目)の型1・3・5を外し、残りから選んだ。
  案1 型2 主役1つ: 体の中に心臓が3つ見えるタコ ← いちばんのおすすめ
  案2 型4 絵と矢印: 青い血のしずく(中にタコの形)と「10円玉と同じ銅」
  案3 型6 ○×: 心臓1つだと足りない・タコは3つ

    PYTHONPATH=. python scripts/tako_shinzou_thumb.py <出力フォルダ>
タコは顔を描かず、つるっとした形だけにする。文字に「タコ」がないので、どの案にもタコの形か名前を入れる。
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

from material_collector import thumb_kata as k
from material_collector.thumb_haikei import haikei

TOP, MAIN, CORE = "心臓が3つ", "血は青い", "3つ"
EDGE = "#3B0F1E"


def grad(name, top, mid, low):
    return (f'<radialGradient id="{name}" cx="0.36" cy="0.26" r="0.85"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="0.5" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></radialGradient>')


DEFS = ("<defs>" + grad("sk", "#FFB08A", "#F2684E", "#B93432") + grad("hr", "#FF8A8A", "#EE2438", "#9E0A22")
        + grad("ho", "#FFD79A", "#FF9A2B", "#C95F08") + grad("bl", "#A9EBFF", "#1FA2F2", "#0A4FB0")
        + grad("in", "#FFF3EA", "#FFDCCB", "#F6B79F")
        + '<linearGradient id="skl" gradientUnits="userSpaceOnUse" x1="0" y1="8" x2="0" y2="450"><stop offset="0" stop-color="#FF9A78"/><stop offset="0.45" stop-color="#F2684E"/><stop offset="1" stop-color="#D2452F"/></linearGradient></defs>')

HEAD = "M250 8C400 8 452 110 436 204C424 262 372 288 356 336Q250 372 144 336C128 288 76 262 64 204C48 110 100 8 250 8Z"
ARMS = ["M160 312C118 350 70 356 34 330", "M172 322C140 374 92 388 58 382", "M196 330C178 392 146 412 116 420", "M230 334C230 392 208 416 194 432"]


def heart(x, y, s, c):
    return (f'<g transform="translate({x} {y}) scale({s / 88:.3f})"><path d="M0 40C-54 6 -52 -38 -23 -38C-9 -38 0 -27 0 -20C0 -27 9 -38 23 -38C52 -38 54 6 0 40Z" '
            f'fill="url(#{c})" stroke="{EDGE}" stroke-width="4" stroke-linejoin="round"/>'
            '<ellipse cx="-23" cy="-19" rx="7" ry="11" fill="#fff" fill-opacity="0.75" transform="rotate(28 -23 -19)"/></g>')


def octopus(fill, edge="", inner=""):
    """顔のないタコの形。腕は左右4本ずつ"""
    both = lambda f: "".join(f(d) for d in ARMS) + '<g transform="translate(500 0) scale(-1 1)">' + "".join(f(d) for d in ARMS) + "</g>"
    line = lambda w, c: both(lambda d: f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')
    s = ""
    if edge:
        s += line(52, edge) + f'<path d="{HEAD}" fill="{edge}" stroke="{edge}" stroke-width="12" stroke-linejoin="round"/>'
    s += line(40, "url(#skl)" if fill.startswith("url") else fill)
    return s + f'<path d="{HEAD}" fill="{fill}"/>' + inner


JS = """const {chromium}=require('playwright');(async()=>{const [s,w,h,o]=JSON.parse(require('fs').readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent('<body style="margin:0;background:transparent">'+s);await p.screenshot({path:o,omitBackground:true});await b.close()})()"""


def svg(box, body, w):
    """SVG を透明なPNGにする"""
    h = round(w * box[3] / box[2])
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, box))}" width="{w}" height="{h}">{body}</svg>'
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "j.json").write_text(json.dumps([s, w, h, str(t / "o.png")]), encoding="utf-8")
        (t / "r.js").write_text(JS, encoding="utf-8")
        subprocess.run(["node", t / "r.js", t / "j.json"], check=True)
        return Image.open(t / "o.png").convert("RGBA")


def fit(im, h):
    im = im.crop(im.getchannel("A").getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def tako(h):
    win = ('<path d="M250 40C366 40 412 116 400 192C390 250 332 270 250 270C168 270 110 250 100 192C88 116 134 40 250 40Z" fill="url(#in)" stroke="#B93E30" stroke-width="5"/>'
           + heart(159, 170, 112, "ho") + heart(341, 170, 112, "ho") + heart(250, 158, 146, "hr"))
    return k.outlined(fit(svg((-10, -10, 520, 500), DEFS + octopus("url(#skl)", EDGE, win), 1100), h), 5)


def drop(h):
    s = f'<path d="M100 8C132 66 172 98 172 148A72 72 0 0 1 28 148C28 98 68 66 100 8Z" fill="url(#bl)" stroke="#06284F" stroke-width="4"/>'
    s += '<g transform="translate(54 98) scale(0.184)">' + octopus("#FFFFFF") + "</g>"
    s += '<path d="M50 128C52 104 66 90 78 72" stroke="#fff" stroke-opacity="0.75" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return k.outlined(fit(svg((16, 0, 168, 228), DEFS + s, 800), h), 5)


def coin(h):
    s = ('<circle cx="60" cy="60" r="54" fill="url(#cu)" stroke="#4A2410" stroke-width="4"/><circle cx="60" cy="60" r="44" fill="none" stroke="#FFD2A6" stroke-width="3"/>'
         '<text x="60" y="80" font-size="56" font-weight="900" font-family="Noto Sans JP,Noto Sans CJK JP,sans-serif" text-anchor="middle" fill="#FFE9D2">10</text>')
    return k.outlined(fit(svg((0, 0, 120, 120), DEFS.replace("</defs>", grad("cu", "#F0A56A", "#C4703A", "#7E3D18") + "</defs>") + s, 700), h), 5)


def hearts(n, h):
    s = heart(150, 100, 170, "hr") if n == 1 else heart(62, 112, 118, "ho") + heart(258, 112, 118, "ho") + heart(160, 98, 160, "hr")
    return k.outlined(fit(svg((-10, 0, 340, 200), DEFS + s, 1100), h), 5)


def words(ps, font=k.SANS):
    k.put(ps, "上の文字", k.text(TOP, 118, red=CORE, font=font), k.W // 2, 78, TOP)
    k.put(ps, "文字", k.text(MAIN, k.MAIN_SIZE, k.MAIN_W, font=font), k.W // 2, k.MAIN_Y, MAIN)
    return ps


def plans():
    a1 = words(k.one_hero(haikei("水中", "", 4), tako(340), art_y=330))
    a2 = k.photo_arrow(haikei("斑点紙", "桃", 6), "10円玉と同じ銅", (770, 290), (560, 290), (900, 455), art=(drop(345), 400, 332), note_size=64)
    c = coin(200)
    a2.append(("絵_10円玉", c, 900 - c.width // 2, 280 - c.height // 2, ""))
    words(a2)
    a3 = words(k.maru_batsu(haikei("もや", "紫", 5), (hearts(1, 172), "1つだと足りない"), (hearts(3, 172), "タコは3つ"), art_y=290, mark_size=262, xs=(335, 945)), k.MINCHO)
    return [("案1_型2_心臓3つのタコ", k.corners(a1)), ("案2_型4_青い血のしずく", k.corners(a2)), ("案3_型6_1つと3つ", k.corners(a3))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "tako")
