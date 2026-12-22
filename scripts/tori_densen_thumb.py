"""鳥と電線の回(企画台帳 2026年12月版 No.5)のサムネ。文字は台帳の「サムネ案」のまま(なぜ鳥は ／ 感電しない？、赤: 感電)。

前回(死海)の型4・6・8は使わない。スズメは動画の図解と同じ、つるっとした絵。人は顔を描かない白い人の形。
言葉と数字は scripts/naze_tori_densen.txt から(同じ1本の線だけなら平気、2本の線に触れると感電、足は地面の0V・手は6600V)。
  案1 型1 比べ: 2本に触れる=感電 ⇔ 1本だけ=平気 ← いちばんのおすすめ
  案2 型2 主役1つ: 光る電線にとまるスズメ
  案3 型5 目盛りと境目: 境目の線を電線にして、上にスズメ(平気)・下に地面から触る人(感電)

    PYTHONPATH=. python scripts/tori_densen_thumb.py <出力フォルダ>
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
from material_collector import flat_icon, thumb_kata as k  # noqa: E402
from material_collector.thumb_haikei import haikei  # noqa: E402
from mouchou_2_thumb import smooth, tube  # noqa: E402
from naze_tori_densen_figs import sparrow  # noqa: E402

T = dict(top="なぜ鳥は", main="感電しない？", red="感電")
W, H = k.W, k.H
WHITE = ((150, 162, 178), (236, 241, 247), (255, 255, 255))
COPPER = ((150, 78, 10), (250, 176, 40), (255, 240, 170))

_WING = '''<path d="M430 150 C330 70 180 60 14 128 C40 150 60 152 84 154 C80 176 104 182 128 180 C130 204 156 210 182 204 C190 230 222 236 250 226 C268 256 330 268 400 262 Z" fill="#5a4132"/>
<path d="M420 150 C350 104 270 92 196 104 C240 140 320 172 408 184 Z" fill="#f7f5f0"/>'''
# 翼を広げたワシ。顔は横向き(目は1つ)
EAGLE = f'''{_WING}<g transform="translate(900,0) scale(-1,1)">{_WING}</g>
<path d="M396 300 L372 400 L528 400 L504 300 Z" fill="#f7f5f0"/>
<ellipse cx="450" cy="232" rx="80" ry="122" fill="#6b4e3b"/><circle cx="450" cy="106" r="62" fill="#6b4e3b"/>
<path d="M500 78 C548 72 572 100 562 142 C548 126 524 128 502 130 Z" fill="#ffc83d"/><circle cx="478" cy="94" r="10" fill="#1a1210"/>'''


def svg(items) -> list[Image.Image]:
    """[(SVGの中身, 幅, 高さ, 倍率)] を透明な背景の画像にする"""
    with tempfile.TemporaryDirectory() as t:
        jobs = [{"s": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{int(w * z)}" height="{int(h * z)}">{s}</svg>',
                 "w": int(w * z), "h": int(h * z), "p": f"{t}/{i}.png"} for i, (s, w, h, z) in enumerate(items)]
        Path(t, "j.json").write_text(json.dumps(jobs), encoding="utf-8")
        Path(t, "r.js").write_text("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const j of JSON.parse(require('fs').readFileSync(process.argv[2]))){await p.setViewportSize({width:j.w,height:j.h});
await p.setContent('<body style="margin:0;background:transparent">'+j.s);await p.screenshot({path:j.p,omitBackground:true})}await b.close()})()""", encoding="utf-8")
        subprocess.run(["node", f"{t}/r.js", f"{t}/j.json"], check=True)
        return [Image.open(j["p"]).convert("RGBA").copy() for j in jobs]


def icon(name, size) -> Image.Image:
    with tempfile.TemporaryDirectory() as t:
        flat_icon.draw([(name, Path(t, "a.png"))])
        return Image.open(Path(t, "a.png")).convert("RGBA").resize((size, size), Image.LANCZOS)


def wire(w, thick=26, vertical=False) -> Image.Image:
    im = Image.new("RGBA", (w + 80, thick + 24), (0, 0, 0, 0))
    tube(im, [(-40, thick // 2 + 12), (w + 120, thick // 2 + 12)], thick, COPPER)
    im = im.crop((40, 0, w + 40, im.height))
    return im.rotate(90, expand=True) if vertical else im


def spot(im, x, y, r, color=(255, 60, 40)):
    g = Image.new("RGBA", im.size, color + (0,))
    a = Image.new("L", im.size, 0)
    ImageDraw.Draw(a).ellipse((x - r, y - r, x + r, y + r), fill=230)
    g.putalpha(a.filter(ImageFilter.GaussianBlur(r // 2)))
    im.alpha_composite(g)


def paste(im, art, cx, cy):
    im.alpha_composite(art, (int(cx - art.width / 2), int(cy - art.height / 2)))


def reacher(h=330) -> Image.Image:
    """地面に立って、片手を上へのばす人(顔なし)"""
    im = Image.new("RGBA", (420, 900), (0, 0, 0, 0))
    tube(im, smooth([(175, 600), (150, 740), (150, 855)]), 78, WHITE)
    tube(im, smooth([(225, 600), (250, 740), (250, 855)]), 78, WHITE)
    tube(im, smooth([(160, 420), (95, 500), (90, 590)]), 58, WHITE)
    tube(im, [(200, 415), (200, 590)], 135, WHITE)
    tube(im, smooth([(245, 410), (330, 280), (345, 45)]), 58, WHITE)
    tube(im, [(200, 235), (201, 235)], 172, WHITE)
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def main(out):
    bird_l, bird_m, bird_s, ea = svg([(sparrow(), 240, 222, 1.62), (sparrow(), 240, 222, .98), (sparrow(), 240, 222, .70), (EAGLE, 900, 410, .50)])
    hit = icon("collision", 92)
    bolt = icon("high-voltage", 150)

    # 案1 比べ
    left = Image.new("RGBA", (530, 250), (0, 0, 0, 0))
    for x in (52, 478):
        paste(left, wire(250, 20, True), x, 125)
    paste(left, k.outlined(ea, 5), 265, 118)
    for x in (52, 478):
        paste(left, hit, x, 86)
    right = Image.new("RGBA", (460, 250), (0, 0, 0, 0))
    paste(right, wire(460, 24), 230, 228)
    paste(right, k.outlined(bird_m, 5), 230, 114)
    p1 = k.versus(haikei("斑点紙", "水色", 5), (left, "2本に触れる＝感電"), (right, "1本だけ＝平気"), "⇔", art_y=255, **T)
    k.corners(p1)

    # 案2 主役1つ
    hero = Image.new("RGBA", (W, 390), (0, 0, 0, 0))
    paste(hero, wire(W, 34), W / 2, 362)
    paste(hero, k.outlined(bird_l, 7), W / 2, 186)
    for x, r in ((215, 12), (W - 215, -12)):
        paste(hero, k.outlined(bolt.rotate(r, resample=Image.BICUBIC, expand=True), 5), x, 225)
    p2 = k.one_hero(haikei("風景", "夕焼け", 3), hero, art_y=320, **T)
    k.corners(p2)

    # 案3 目盛りと境目(境目の線=電線)
    line_y = 298
    man = k.outlined(reacher(236), 4, (20, 40, 70))
    p3 = k.scale_line(haikei("もや", "紺", 4), [], line_y,
                      [(k.outlined(bird_s, 5), "平気", 400, line_y - 84, True)], font=k.SANS, line_color=(255, 190, 30), **T)
    at = next(i for i, p in enumerate(p3) if p[0] == "境目の線")
    ground = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ground).rectangle((0, 522, W, H), fill=(74, 50, 34, 255))
    p3.insert(at, ("背景の地面", ground, 0, 0, ""))
    p3.insert(at + 2, ("絵_人", man, 790, 524 - man.height + 6, ""))
    p3.insert(at + 3, ("絵_火花", hit, 790 + man.width - 72, line_y - 40, ""))
    lay = k.text("感電", 56, 600, red="感電")
    k.put(p3, "名前_感電", lay, 1010, 425, "感電")
    for y, v in ((232, "6600V"), (478, "0V")):
        lay = k.text(v, 58, kana=1)
        k.put(p3, f"目盛り_{v}", lay, 26 + lay.width / 2, y, v)

    k.build([("案1_型1_比べ", p1), ("案2_型2_主役1つ", p2), ("案3_型5_目盛りと境目", p3)], out, "tori")


if __name__ == "__main__":
    main(sys.argv[1])
