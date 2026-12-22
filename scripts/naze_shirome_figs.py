"""白目の回の自作の絵(区切り表の英語が「fig 〜」の番号)。
PYTHONPATH=.:scripts python scripts/naze_shirome_figs.py <区切り表> <作業フォルダ> [丸く切り抜く写真のフォルダ]
目はサムネと同じ、つるっとした絵(scripts/shirome_thumb.py の eye)。顔は Fluent Emoji Flat に合わせた黄色い顔。
丸写真は <写真のフォルダ>/{gorilla,bonobo,chimp,baby}.jpg を丸く切り抜いて白いふちを付ける。"""
import math
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from material_collector.auto_images import numbered_keywords, safe_name
from shirome_thumb import eye

BROWN = ((176, 112, 52), (72, 40, 18))
WHITE = ((252, 252, 250), (205, 196, 194))
EYES = {
    "human": dict(sclera=WHITE, iris=BROWN),
    "ape": dict(sclera=((122, 76, 46), (66, 38, 24)), iris=((150, 92, 44), (62, 34, 16))),
    "apewhite": dict(sclera=WHITE, iris=((150, 92, 44), (62, 34, 16))),
    "mid": dict(sclera=((206, 168, 132), (150, 108, 80)), iris=((160, 100, 48), (66, 36, 16))),
    "yellow": dict(sclera=((255, 222, 90), (214, 160, 40)), iris=BROWN),
    "old": dict(sclera=((255, 244, 196), (222, 200, 140)), iris=BROWN),
    "blue": dict(sclera=((214, 234, 255), (150, 190, 232)), iris=BROWN),
    "dark": dict(sclera=WHITE, iris=((52, 34, 26), (22, 14, 10))),
    "shade": dict(sclera=WHITE, iris=BROWN),
}


def make_eye(kind, look=0.0, w=1200):
    im = eye(w, look=look, **EYES[kind])
    if kind.startswith("ape"):  # サルの目は丸く、見える白目がせまい: 左右を切りつめた形
        im = im.resize((int(w * 0.72), im.height), Image.LANCZOS)
        # 黒目がつぶれて見えないよう、黒目は縦横の比を戻して描き直す
        base = eye(w, look=9, **EYES[kind]).resize(im.size, Image.LANCZOS)
        iris = eye(w, look=0, **dict(EYES[kind]))
        r = int(iris.height * 0.40)
        cx, cy = iris.width // 2, int(iris.height * 0.55 - iris.height * 0.02)
        cut = iris.crop((cx - r, cy - r, cx + r, cy + r))
        m = Image.new("L", cut.size, 0)
        ImageDraw.Draw(m).ellipse((1, 1, 2 * r - 2, 2 * r - 2), fill=255)
        a = Image.composite(cut.getchannel("A"), Image.new("L", cut.size, 0), m)
        cut.putalpha(a)
        lay = Image.new("RGBA", base.size)
        lay.paste(cut, (int(base.width * (0.5 + look * 0.75)) - r, cy - r))
        lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", base.size, 0), base.getchannel("A")))
        base.alpha_composite(lay)
        # まぶたの線をもう一度
        S = base.size
        d = ImageDraw.Draw(base)
        ey = S[1] * 0.55
        up = [(t / 80 * S[0], ey - S[1] * 0.46 * math.sin(math.pi * t / 80) ** 0.75) for t in range(81)]
        d.line(up, fill=(14, 8, 6, 255), width=int(S[1] * 0.05), joint="curve")
        im = base
    if kind == "shade":  # 黒目の右側の白目だけを暗くする(黒目は動かさない)
        w2, h2 = im.size
        r, cx, cy = h2 * 0.40, w2 / 2, h2 * 0.53
        m = Image.new("L", im.size, 0)
        d = ImageDraw.Draw(m)
        d.rectangle((cx, 0, w2, h2), fill=150)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=0)
        m = Image.composite(m, Image.new("L", im.size, 0), im.getchannel("A")).filter(ImageFilter.GaussianBlur(2))
        a = im.getchannel("A")
        im = Image.composite(Image.new("RGBA", im.size, (52, 46, 52, 255)), im, m)
        im.putalpha(a)
    return im.crop(im.getchannel("A").getbbox())


def face_svg(kind):
    """Fluent の黄色い顔に、好きな向きの目を付ける"""
    up = kind in ("headup", "bothup")          # 頭を上に向ける: 目鼻口が上に寄る
    dy = -6.2 if up else 0
    px, py = {"right": (2.3, 0), "left": (-2.3, 0), "eyesup": (0, -2.4), "bothup": (0, -2.2)}.get(kind, (0, 0))
    sq = 0.86 if up else 1
    out = '<circle cx="16" cy="16" r="14" fill="#FFB02E"/>'
    if up:  # あごの下が見える
        out += '<path d="M4.5 21.5a12.5 12.5 0 0 0 23 0c-3 3.6-7 5.2-11.5 5.2s-8.500-1.600-11.500-5.200z" fill="#E08A1C"/>'
    for cx in (10.5, 21.5):
        cy = 14.5 + dy
        if kind == "headup":
            out += f'<path d="M{cx - 3.6} {cy}q3.600 3.600 7.200 0" stroke="#402A32" stroke-width="1.500" fill="none" stroke-linecap="round"/>'
        else:
            out += f'<ellipse cx="{cx}" cy="{cy}" rx="4.900" ry="{4.9 * sq}" fill="#fff"/><circle cx="{cx + px}" cy="{cy + py * sq}" r="2.300" fill="#402A32"/>'
    y = 22.3 + dy * 0.8
    out += f'<path d="M12.400 {y}q3.600 2.600 7.200 0" stroke="#402A32" stroke-width="1.500" fill="none" stroke-linecap="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="800" height="800">{out}</svg>', 800, 800


def gaze_svg(kind):
    """顔のどこを見るか: 見る所を光る丸で(人=目に大きい丸、チンパンジー=目に小さい丸 → 口に大きい丸)"""
    from material_collector.flat_icon import icons
    body = icons()["person-light"]["body"]
    ring = lambda x, y, rx, ry, w: (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#00E5FF" fill-opacity="0.280" stroke="#00C8F0" stroke-width="{w}"/>')
    red = lambda s: s.replace("#00E5FF", "#FF4D5A").replace("#00C8F0", "#F0283C")
    if kind == "human":
        g = ring(16, 16.6, 10, 4, 1.1)
    else:
        g = red(ring(16, 16.6, 8.5, 2.8, 0.45)) + '<path d="M23.300 19.300q1.600 2.600-1.500 4.200" stroke="#F0283C" stroke-width="1" fill="none"/><path d="M22.900 22l-2.600 2.200 3.300.500z" fill="#F0283C"/>' + red(ring(16, 24.4, 4.6, 2.5, 1.1))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="800" height="800">{body}{g}</svg>', 800, 800


def section_svg():
    """眼球の断面: 白い強膜が外側の5分の4、前の5分の1が角膜(左を向く)"""
    def arc(r, a0, a1):
        p = lambda a: (100 + r * math.cos(math.radians(a)), 100 + r * math.sin(math.radians(a)))
        (x0, y0), (x1, y1) = p(a0), p(a1)
        return f"M{x0:.2f} {y0:.2f}A{r} {r} 0 {1 if a1 - a0 > 180 else 0} 1 {x1:.2f} {y1:.2f}"
    s = f'<circle cx="100" cy="100" r="80" fill="#F6C9B8"/><circle cx="100" cy="100" r="72" fill="#E8F4FB"/>'
    s += f'<path d="{arc(80, 216, 360)}" fill="none"/>'
    s += f'<path d="{arc(82, 216, 504)}" stroke="#FFFFFF" stroke-width="13" fill="none"/>'              # 強膜 288度 = 5分の4
    s += f'<path d="{arc(75, 220, 500)}" stroke="#D9534F" stroke-width="3" fill="none"/>'               # 脈絡膜・網膜
    x0, y0 = 100 + 82 * math.cos(math.radians(144)), 100 + 82 * math.sin(math.radians(144))
    s += f'<path d="M{x0:.1f} {y0:.1f}Q-14 100 {x0:.1f} {200 - y0:.1f}Q22 100 {x0:.1f} {y0:.1f}z" fill="#BFE9F7" fill-opacity="0.600"/>'
    s += f'<path d="M{x0:.1f} {y0:.1f}Q-14 100 {x0:.1f} {200 - y0:.1f}" stroke="#7FD3EE" stroke-width="7" fill="none" stroke-linecap="round"/>'  # 角膜
    s += '<path d="M41 57Q36 72 38 84M41 143Q36 128 38 116" stroke="#8A4F24" stroke-width="9" fill="none" stroke-linecap="round"/>'  # 虹彩
    s += '<ellipse cx="54" cy="100" rx="12" ry="27" fill="#CFE3F2" stroke="#8FB6D3" stroke-width="2"/>'  # 水晶体
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="8 8 194 184" width="1067" height="1012">{s}</svg>', 1067, 1012


def stairs_svg():
    cols = ["#5B8DB8", "#5FA3C4", "#63BBD0", "#68D4DC", "#FFD54A"]
    s = "".join(f'<rect x="{i * 40}" y="{100 - (i + 1) * 20}" width="40" height="{(i + 1) * 20}" fill="{c}"/>'
                f'<text x="{i * 40 + 20}" y="{100 - (i + 1) * 20 + 15.5}" font-size="14" font-weight="900" text-anchor="middle" font-family="Noto Sans CJK JP,Noto Sans JP,sans-serif" fill="#1B2733">{i + 1}</text>' for i, c in enumerate(cols))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100" width="1200" height="600">{s}</svg>', 1200, 600


def tansu_svg():
    s = '<rect x="0" y="0" width="70" height="92" rx="3" fill="#A8693A"/><rect x="0" y="92" width="8" height="6" fill="#7A4A26"/><rect x="62" y="92" width="8" height="6" fill="#7A4A26"/>'
    for i in range(4):
        s += f'<rect x="5" y="{5 + i * 22}" width="60" height="18" rx="2" fill="#C98A55"/><circle cx="22" cy="{14 + i * 22}" r="2.500" fill="#3A2415"/><circle cx="48" cy="{14 + i * 22}" r="2.500" fill="#3A2415"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 98" width="700" height="980">{s}</svg>', 700, 980


def render(svg, w, h):
    js = """const {chromium}=require('playwright');(async()=>{const fs=require('fs');const b=await chromium.launch();
const p=await b.newPage({viewport:{width:+process.argv[3],height:+process.argv[4]}});await p.setContent('<body style="margin:0;background:transparent">'+fs.readFileSync(process.argv[2],'utf8'));
await p.screenshot({path:process.argv[5],omitBackground:true});await b.close()})()"""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "a.svg").write_text(svg, encoding="utf-8")
        (t / "r.js").write_text(js, encoding="utf-8")
        subprocess.run(["node", t / "r.js", t / "a.svg", str(w), str(h), t / "o.png"], check=True)
        im = Image.open(t / "o.png").convert("RGBA")
    return im.crop(im.getbbox())


def grid():
    """91個の茶色い目(13×7)"""
    e = make_eye("ape").resize((132, 92), Image.LANCZOS)
    im = Image.new("RGBA", (13 * 150, 7 * 108))
    for i in range(91):
        im.alpha_composite(e, (i % 13 * 150 + 9, i // 13 * 108 + 8))
    return im


def circle(path):
    im = Image.open(path).convert("RGB")
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((800, 800), Image.LANCZOS)
    m = Image.new("L", (1600, 1600), 0)
    ImageDraw.Draw(m).ellipse((36, 36, 1563, 1563), fill=255)
    o = Image.new("L", (1600, 1600), 0)
    ImageDraw.Draw(o).ellipse((0, 0, 1599, 1599), fill=255)
    out = Image.new("RGBA", (800, 800), (255, 255, 255, 0))
    out.paste((255, 255, 255, 255), (0, 0), o.resize((800, 800), Image.LANCZOS))
    out.paste(im, (0, 0), m.resize((800, 800), Image.LANCZOS))
    return out


def make(spec, photos):
    k, *a = spec.split()
    if k == "eye":
        return make_eye(a[0], {"left": -0.24, "right": 0.24}.get(a[-1], 0.0))
    if k == "face":
        return render(*face_svg(a[0]))
    if k == "gaze":
        return render(*gaze_svg(a[0]))
    if k == "photo":
        p = photos / f"{a[0]}.jpg" if photos else None
        return circle(p) if p and p.exists() else None
    return {"section": lambda: render(*section_svg()), "stairs": lambda: render(*stairs_svg()), "tansu": lambda: render(*tansu_svg()), "grid": grid}[k]()


if __name__ == "__main__":
    table, out = Path(sys.argv[1]), Path(sys.argv[2]) / "選んだ画像"
    photos = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    out.mkdir(parents=True, exist_ok=True)
    done = {}
    for r in numbered_keywords(table.read_text(encoding="utf-8")):
        if not r["en"].startswith("fig "):
            continue
        spec = r["en"][4:].strip()
        if spec not in done:
            done[spec] = make(spec, photos)
        if done[spec] is None:
            print("★写真がない:", r["no"], spec)
            continue
        for old in out.glob(f"{r['no']:03d}_*"):
            old.unlink()
        done[spec].save(out / f"{r['no']:03d}_{safe_name(r['ja'])}.png")
    print("自作の絵:", len(done), "種類")
