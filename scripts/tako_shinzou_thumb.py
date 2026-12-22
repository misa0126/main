"""タコの心臓の回(企画台帳 2026年12月版 No.6)のサムネ。文字は台帳の「サムネ案」のまま(心臓が3つ ／ 血は青い、赤: 3つ)。
記録のいちばん新しい回(キリンの首の3回目)の型1・3・5を外し、残りから選んだ。
  案1 型2 主役1つ: 体の中に心臓が3つ見えるタコ ← いちばんのおすすめ
  案2 型4 絵と矢印: タコと青い血のしずくと「10円玉と同じ銅」
  案3 型6 ○×: 心臓1つだと足りない・タコは3つ

    PYTHONPATH=. python scripts/tako_shinzou_thumb.py <出力フォルダ>
タコは、目・口・吸盤のあるアイコン(Noto Emoji の旧版。scripts/tako_icon.png)。はじめの顔のない自作のタコは、タコと分かりにくかった。
文字に「タコ」がないので、どの案にもタコの形か名前を入れる。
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

sys.path.insert(0, str(Path(__file__).parent))
import daicho_haikei as bg  # noqa: E402

TOP, MAIN, CORE = "心臓が3つ", "血は青い", "3つ"
EDGE = "#3B0F1E"


def grad(name, top, mid, low):
    return (f'<radialGradient id="{name}" cx="0.36" cy="0.26" r="0.85"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="0.5" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></radialGradient>')


DEFS = ("<defs>" + grad("hr", "#FF8A8A", "#EE2438", "#9E0A22")
        + grad("ho", "#FFD79A", "#FF9A2B", "#C95F08") + grad("bl", "#A9EBFF", "#1FA2F2", "#0A4FB0")
        + "</defs>")
HERE = Path(__file__).parent


def heart(x, y, s, c):
    return (f'<g transform="translate({x} {y}) scale({s / 88:.3f})"><path d="M0 40C-54 6 -52 -38 -23 -38C-9 -38 0 -27 0 -20C0 -27 9 -38 23 -38C52 -38 54 6 0 40Z" '
            f'fill="url(#{c})" stroke="{EDGE}" stroke-width="4" stroke-linejoin="round"/>'
            '<ellipse cx="-23" cy="-19" rx="7" ry="11" fill="#fff" fill-opacity="0.75" transform="rotate(28 -23 -19)"/></g>')


HEARTS = heart(62, 112, 118, "ho") + heart(258, 112, 118, "ho") + heart(160, 98, 160, "hr")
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


def icon(name, h):
    return fit(Image.open(HERE / f"{name}.png").convert("RGBA"), h)


def tako(h, s=0.245):
    """目・口・吸盤のあるタコ(Noto Emoji の旧版)。おでこに心臓3つ。s は心臓の高さ(タコの高さとの割合)"""
    im = icon("tako_icon", h * 2)
    hs = fit(svg((-10, 0, 340, 200), DEFS + HEARTS, 1100), int(h * 2 * s))
    im.alpha_composite(hs, (int(im.width * 0.5 - hs.width / 2), int(im.height * 0.075)))
    return k.outlined(fit(im, h), 5)


def drop(h):
    s = '<path d="M100 8C132 66 172 98 172 148A72 72 0 0 1 28 148C28 98 68 66 100 8Z" fill="url(#bl)" stroke="#06284F" stroke-width="4"/>'
    s += '<path d="M50 138C52 112 66 96 78 78" stroke="#fff" stroke-opacity="0.75" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return k.outlined(fit(svg((16, 0, 168, 228), DEFS + s, 800), h), 5)


def coin(h):
    s = ('<circle cx="60" cy="60" r="54" fill="url(#cu)" stroke="#4A2410" stroke-width="4"/><circle cx="60" cy="60" r="44" fill="none" stroke="#FFD2A6" stroke-width="3"/>'
         '<text x="60" y="80" font-size="56" font-weight="900" font-family="Noto Sans JP,Noto Sans CJK JP,sans-serif" text-anchor="middle" fill="#FFE9D2">10</text>')
    return k.outlined(fit(svg((0, 0, 120, 120), DEFS.replace("</defs>", grad("cu", "#F0A56A", "#C4703A", "#7E3D18") + "</defs>") + s, 700), h), 5)


def hearts(n, h):
    s = heart(150, 100, 170, "hr") if n == 1 else HEARTS
    return k.outlined(fit(svg((-10, 0, 340, 200), DEFS + s, 1100), h), 5)


def words(ps, font=k.SANS):
    k.put(ps, "上の文字", k.text(TOP, 118, red=CORE, font=font), k.W // 2, 78, TOP)
    k.put(ps, "文字", k.text(MAIN, k.MAIN_SIZE, k.MAIN_W, font=font), k.W // 2, k.MAIN_Y, MAIN)
    return ps


def plans():
    a1 = words(k.one_hero(haikei("水中", "", 4), tako(338), art_y=328))
    a2 = k.photo_arrow(bg.kaitei(), "10円玉と同じ銅", (850, 290), (735, 290), (980, 450), art=(drop(265), 620, 325), note_size=58)
    a2.append(("絵_タコ", t := k.outlined(icon("tako_icon", 330), 5), 290 - t.width // 2, 325 - t.height // 2, ""))
    a2.append(("絵_10円玉", c := coin(190), 980 - c.width // 2, 285 - c.height // 2, ""))
    words(a2)
    a3 = words(k.maru_batsu(bg.takotsubo(), (hearts(1, 172), "1つだと足りない"), (tako(216), "タコは3つ"), art_y=286, mark_size=284, xs=(335, 945)), k.MINCHO)
    return [("案1_型2_心臓3つのタコ", k.corners(a1)), ("案2_型4_タコと青い血", k.corners(a2)), ("案3_型6_1つとタコの3つ", k.corners(a3))]


if __name__ == "__main__":
    k.build(plans(), sys.argv[1], "no6_")
